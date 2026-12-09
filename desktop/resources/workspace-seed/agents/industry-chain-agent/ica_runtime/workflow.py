# -*- coding: utf-8 -*-
"""ICA 2.0 runtime — internal workflow engine.

Loads the 7 ICA workflows (ica/03_workflows/*.json), validates they orchestrate
ONLY ICA's own skills S01..S20 (never other team roles), topologically orders the
stage DAG, and executes them. Execution delegates each skill to an injectable
`skill_runner(skill_id, ctx) -> envelope`; in production the runner is the ICA
agent/LLM, in tests it is a fixture provider. The engine itself is real and
deterministic: it enforces dependencies, failure policy, and assembles the final
team_output.
"""
from __future__ import annotations
import json, os, time
from typing import Any, Callable, Dict, List, Optional

ICA_SKILLS = {f'S{i:02d}' for i in range(1, 21)}

WORKFLOW_FILES = {
    'single_query': 'single_query.json',
    'policy_research': 'policy_research.json',
    'industry_research': 'industry_research.json',
    'competition_research': 'competition_research.json',
    'topic_research': 'topic_research.json',
    'full_industry_study': 'full_industry_study.json',
    'industry_monitoring': 'industry_monitoring.json',
}

# canonical full 8-stage flow used by full_industry_study (W01..W08)
FULL_STAGES = [
    ('W01', ['S01', 'S02', 'S03'], []),
    ('W02', ['S04', 'S05', 'S06', 'S07'], ['W01']),
    ('W03', ['S08', 'S09'], ['W02']),
    ('W04', ['S10', 'S11', 'S12', 'S13'], ['W02']),
    ('W05', ['S14', 'S15', 'S16', 'S17'], ['W02']),
    ('W06', ['S18'], ['W03', 'W04', 'W05']),
    ('W07', ['S19'], ['W06']),
    ('W08', ['S20'], ['W07']),
]


class WorkflowError(Exception):
    pass


def workflow_dir(ica_dir: str) -> str:
    return os.path.join(ica_dir, '03_workflows')


def list_workflows(ica_dir: str) -> List[str]:
    d = workflow_dir(ica_dir)
    out = []
    for f in os.listdir(d):
        if f.endswith('.json') and f not in ('workflow_registry.json', 'task_modes.json'):
            out.append(f[:-5])
    return sorted(out)


def load_workflow(wf_id: str, ica_dir: str) -> Dict[str, Any]:
    fn = WORKFLOW_FILES.get(wf_id, wf_id + '.json')
    p = os.path.join(workflow_dir(ica_dir), fn)
    if not os.path.exists(p):
        raise WorkflowError(f'workflow {wf_id} not found at {p}')
    return json.load(open(p, encoding='utf-8'))


def _stages_of(wf: Dict[str, Any]) -> List[Dict[str, Any]]:
    if 'stages' in wf:
        return wf['stages']
    # simple workflows use a flat "skills" list -> single implicit stage chain
    skills = wf.get('skills', [])
    return [{'id': f'ST{i+1:02d}', 'skills': [s], 'depends_on': (
        [f'ST{i:02d}'] if i > 0 else [])} for i, s in enumerate(skills)]


def validate_workflow(wf: Dict[str, Any]) -> Dict[str, Any]:
    """Static validation: skills in-scope, DAG acyclic, no external roles."""
    stages = _stages_of(wf)
    problems: List[str] = []
    used_skills = set()
    ids = set()
    for st in stages:
        sid = st.get('id')
        if sid in ids:
            problems.append(f'duplicate stage id {sid}')
        ids.add(sid)
        for sk in st.get('skills', []):
            used_skills.add(sk)
            if sk not in ICA_SKILLS:
                problems.append(f'stage {sid} references out-of-scope skill {sk!r}')
        for dep in st.get('depends_on', []):
            if dep not in {s.get('id') for s in stages}:
                problems.append(f'stage {sid} depends on unknown stage {dep!r}')
    # external role leakage check (must not name other agents)
    blob = json.dumps(wf, ensure_ascii=False)
    for banned in ['capital-chain-agent', 'talent-chain-agent', 'innovative-ai-agent',
                   'four-chain-fusion-agent']:
        # allowed only inside a team_boundary/collaboration sentence, not as a skill target
        if f'"skills"' in blob and banned in json.dumps(
                [s.get('skills') for s in stages], ensure_ascii=False):
            problems.append(f'workflow embeds external role {banned} in skills')
    # acyclicity
    try:
        topo_sort(stages)
    except WorkflowError as e:
        problems.append(str(e))
    return {'ok': not problems, 'problems': problems,
            'skills_used': sorted(used_skills), 'stage_count': len(stages)}


def topo_sort(stages: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    by_id = {s['id']: s for s in stages}
    order, seen, visiting = [], set(), set()

    def visit(sid):
        if sid in seen:
            return
        if sid in visiting:
            raise WorkflowError(f'cycle detected at stage {sid}')
        visiting.add(sid)
        for dep in by_id[sid].get('depends_on', []):
            if dep in by_id:
                visit(dep)
        visiting.discard(sid)
        seen.add(sid)
        order.append(by_id[sid])
    for s in stages:
        visit(s['id'])
    return order


def plan(wf: Dict[str, Any], task: Dict[str, Any]) -> Dict[str, Any]:
    stages = topo_sort(_stages_of(wf))
    seq = [{'stage': s['id'], 'skills': s.get('skills', []),
            'depends_on': s.get('depends_on', []),
            'parallel_group': s.get('parallel_group')} for s in stages]
    flat = [sk for s in seq for sk in s['skills']]
    return {'workflow_id': wf.get('workflow_id'), 'task_id': task.get('task_id'),
            'mode': wf.get('mode') or task.get('requested_mode') or task.get('mode'),
            'stages': seq, 'skill_sequence': flat,
            'skill_count': len(set(flat)),
            'scope_check': 'ICA-only' if set(flat) <= ICA_SKILLS else 'OUT-OF-SCOPE'}


def _default_envelope(skill_id, ctx, status='completed'):
    return {'skill_id': skill_id, 'status': status, 'scope': {},
            'findings': [], 'structured_data': {}, 'evidence_refs': [],
            'quality_checks': [], 'limitations': [], 'next_actions': [],
            'ts': time.strftime('%Y-%m-%dT%H:%M:%S')}


def execute(wf: Dict[str, Any], task: Dict[str, Any],
            skill_runner: Optional[Callable[[str, Dict[str, Any]], Dict[str, Any]]] = None,
            on_stage: Optional[Callable[[str, Dict[str, Any]], None]] = None
            ) -> Dict[str, Any]:
    """Run the workflow DAG. skill_runner(skill_id, ctx)->envelope.
    Enforces dependencies + failure_policy; returns a run trace + team_output draft.
    """
    stages = topo_sort(_stages_of(wf))
    runner = skill_runner or (lambda sid, ctx: _default_envelope(sid, ctx))
    fp = wf.get('failure_policy', {})
    env: Dict[str, Dict[str, Any]] = {}
    trace: List[Dict[str, Any]] = []
    blocked, partial = False, False
    findings: List[Dict[str, Any]] = []
    evidence_refs: List[str] = []
    deliverables: List[Dict[str, Any]] = []
    limitations: List[str] = []
    next_actions: List[str] = []
    collab: List[str] = []

    for st in stages:
        # dependency gate
        unmet = [d for d in st.get('depends_on', [])
                 if d in env and env[d].get('status') == 'blocked']
        if unmet and fp.get('blocked_dependency', '').startswith('block'):
            env[st['id']] = {'skill_id': st['id'], 'status': 'blocked',
                             'reason': f'upstream blocked: {unmet}'}
            blocked = True
            trace.append({'stage': st['id'], 'status': 'blocked', 'reason': f'upstream {unmet}'})
            continue
        stage_ok = True
        for sk in st.get('skills', []):
            ctx = {'task': task, 'workflow_id': wf.get('workflow_id'),
                   'prior': env, 'deliverables': deliverables}
            try:
                e = runner(sk, ctx) or _default_envelope(sk, ctx)
            except Exception as ex:  # a skill failing must not crash the engine
                e = _default_envelope(sk, ctx, status='blocked')
                e['limitations'] = [f'skill exception: {ex}']
            env[sk] = e
            st_ = e.get('status', 'completed')
            trace.append({'stage': st['id'], 'skill': sk, 'status': st_})
            for f in e.get('findings', []) or []:
                if isinstance(f, dict):
                    findings.append(f)
            for r in e.get('evidence_refs', []) or []:
                rid = r.get('evidence_id') if isinstance(r, dict) else r
                if rid and rid not in evidence_refs:
                    evidence_refs.append(rid)
            for d in e.get('deliverables', []) or []:
                deliverables.append(d)
            limitations += [x for x in (e.get('limitations') or []) if x not in limitations]
            next_actions += [x for x in (e.get('next_actions') or []) if x not in next_actions]
            for c in e.get('collaboration_requests', []) or []:
                cs = c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)
                if cs not in collab:
                    collab.append(cs)
            if st_ == 'blocked':
                stage_ok = False
                blocked = True
            elif st_ == 'partial':
                partial = True
        if on_stage:
            on_stage(st['id'], env.get(st['id'], {}))
        env[st['id']] = {'skill_id': st['id'],
                         'status': 'completed' if stage_ok else ('blocked' if blocked else 'partial')}

    if blocked:
        status = 'blocked'
    elif partial or fp.get('partial_pillar'):
        status = 'partial' if partial else 'completed'
    else:
        status = 'completed'

    team_output = {
        'task_id': task.get('task_id', 'UNKNOWN'),
        'agent_role': 'ICA',
        'status': status,
        'executive_summary': task.get('_summary') or
            f'ICA 已按 {wf.get("workflow_id")} 工作流执行 {len(set(s for t in trace for s in [t.get("skill")] if s))} 个 Skill，状态 {status}。',
        'findings': findings,
        'evidence_refs': evidence_refs,
        'deliverables': deliverables,
        'collaboration_requests': collab,
        'limitations': limitations,
        'next_actions': next_actions,
    }
    return {'workflow_id': wf.get('workflow_id'), 'status': status,
            'trace': trace, 'team_output': team_output,
            'skills_executed': sorted({t['skill'] for t in trace if t.get('skill')})}
