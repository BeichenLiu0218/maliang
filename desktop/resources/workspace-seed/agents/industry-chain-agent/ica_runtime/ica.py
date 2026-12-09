# -*- coding: utf-8 -*-
"""ICA 2.0 runtime — top-level orchestrator.

run_task(team_input, skill_runner) drives the whole ICA pipeline:
  1. validate team_input (interfaces/team_input.schema.json)
  2. route task -> mode -> workflow (S01 mode-judgement logic)
  3. static-validate the workflow (ICA-only skills S01..S20, acyclic DAG)
  4. build an execution plan
  5. execute the DAG via the injectable skill_runner
  6. render declared deliverables with the HTML5 template engine
  7. persist knowledge assets, assemble + validate team_output

In production `skill_runner` is the ICA agent (LLM) producing real research
envelopes; the engine, validation, rendering and interface plumbing are real and
run identically in tests with a fixture runner.
"""
from __future__ import annotations
import json, os, time
from typing import Any, Callable, Dict, List, Optional

try:
    from . import workflow as WF
    from .render import render as render_template
    from .schema import SchemaStore
    from .kb import KnowledgeBase
    from .team_api import TeamAPI
except ImportError:
    import workflow as WF
    from render import render as render_template
    from schema import SchemaStore
    from kb import KnowledgeBase
    from team_api import TeamAPI

# ---- S01 mode-judgement: map a task to one of the 7 workflows ----
MODE_TO_WORKFLOW = {
    'single_query': 'single_query',
    'single_domain': 'industry_research',   # refined below by domain hint
    'topic_study': 'topic_research',
    'full_industry_study': 'full_industry_study',
    'monitoring': 'industry_monitoring',
}
DOMAIN_WORKFLOW = {
    'policy': 'policy_research',
    'industry': 'industry_research',
    'competition': 'competition_research',
}


def route_workflow(task: Dict[str, Any]) -> Dict[str, Any]:
    """Determine workflow_id + mode from the task (S01 logic, deterministic core)."""
    mode = task.get('requested_mode') or task.get('mode')
    domain = (task.get('domain') or '').lower()
    rationale = ''
    if mode == 'single_domain' and domain in DOMAIN_WORKFLOW:
        wf = DOMAIN_WORKFLOW[domain]
        rationale = f'single_domain + domain={domain}'
    elif mode in MODE_TO_WORKFLOW:
        wf = MODE_TO_WORKFLOW[mode]
        rationale = f'requested_mode={mode}'
    else:
        # heuristic fallback from goal/questions keywords
        blob = json.dumps(task, ensure_ascii=False).lower()
        if any(k in blob for k in ['监测', '动态跟踪', 'monitor', '周期']):
            wf, rationale = 'industry_monitoring', 'keyword: monitoring'
        elif any(k in blob for k in ['竞争', '竞对', 'competitor', 'rival']):
            wf, rationale = 'competition_research', 'keyword: competition'
        elif any(k in blob for k in ['政策', 'policy', '补贴', '法规']):
            wf, rationale = 'policy_research', 'keyword: policy'
        elif any(k in blob for k in ['完整', '全景', '进入评估', 'full', 'comprehensive']):
            wf, rationale = 'full_industry_study', 'keyword: full study'
        else:
            wf, rationale = 'industry_research', 'default single-domain industry'
    mode_final = wf.replace('_research', '_domain') if wf.endswith('_research') else wf
    return {'workflow_id': wf, 'mode': mode or mode_final, 'rationale': rationale}


class ICAOrchestrator:
    def __init__(self, ws_dir: str):
        """ws_dir = agents/industry-chain-agent (the ICA workspace root)."""
        self.ws = ws_dir
        self.ica = os.path.join(ws_dir, 'ica')
        self.artifacts = os.path.join(ws_dir, 'artifacts')
        os.makedirs(self.artifacts, exist_ok=True)
        self.schemas = SchemaStore(self.ica)
        self.kb = KnowledgeBase(self.ica)
        self.team = TeamAPI(self.ica)

    def run_task(self, task: Dict[str, Any],
                 skill_runner: Optional[Callable[[str, Dict[str, Any]], Dict[str, Any]]] = None,
                 render_deliverables: bool = True) -> Dict[str, Any]:
        t0 = time.strftime('%Y-%m-%dT%H:%M:%S')
        task_id = task.get('task_id') or f'ICA-{time.strftime("%Y%m%d-%H%M%S")}'
        task = dict(task); task['task_id'] = task_id

        # 1. validate input
        vin = self.team.parse_task(task)
        if not vin['valid']:
            return {'status': 'blocked', 'stage': 'input_validation',
                    'errors': vin['errors'], 'task_id': task_id}

        # 2. route
        route = route_workflow(task)
        wf_id = route['workflow_id']
        try:
            wf = WF.load_workflow(wf_id, self.ica)
        except WF.WorkflowError as e:
            return {'status': 'blocked', 'stage': 'workflow_load', 'error': str(e),
                    'task_id': task_id}

        # 3. static validation (ICA-only + acyclic)
        wcheck = WF.validate_workflow(wf)
        if not wcheck['ok']:
            return {'status': 'blocked', 'stage': 'workflow_validation',
                    'problems': wcheck['problems'], 'task_id': task_id}

        # 4. plan
        exec_plan = WF.plan(wf, task)

        # 5. execute DAG
        task_dir = os.path.join(self.artifacts, task_id)
        os.makedirs(task_dir, exist_ok=True)
        result = WF.execute(wf, task, skill_runner=skill_runner)

        # 6. render deliverables declared by skills (S19 puts them on envelopes)
        rendered = []
        if render_deliverables:
            for d in result['team_output'].get('deliverables', []):
                tid = d.get('template_id')
                if not tid:
                    continue
                data = d.get('data') or {}
                data.setdefault('research_subject', task.get('subject', ''))
                data.setdefault('status', result['status'])
                out = os.path.join(task_dir, f'{tid}.html')
                r = render_template(tid, data, self.ica, out)
                if r.get('status') == 'ok':
                    rendered.append({'template_id': tid, 'path': r['path'],
                                     'bytes': r.get('bytes'),
                                     'validation': r['validation']})
                    self.kb.record_deliverable(task_id, tid, d.get('title', tid),
                                               os.path.relpath(out, self.ws),
                                               status=result['status'])

        # 7. assemble team_output
        to = self.team.build_output(
            task_id=task_id, status=result['status'],
            executive_summary=result['team_output'].get('executive_summary', ''),
            findings=result['team_output'].get('findings', []),
            evidence_refs=result['team_output'].get('evidence_refs', []),
            deliverables=[{'template_id': r['template_id'], 'title': r['template_id'],
                           'path': r['path'], 'format': 'HTML5'} for r in rendered]
            or result['team_output'].get('deliverables', []),
            collaboration_requests=result['team_output'].get('collaboration_requests', []),
            limitations=result['team_output'].get('limitations', []),
            next_actions=result['team_output'].get('next_actions', []),
        )

        run = {
            'task_id': task_id, 'workflow_id': wf_id, 'route': route,
            'plan': exec_plan, 'workflow_check': wcheck,
            'execution_status': result['status'], 'trace': result['trace'],
            'skills_executed': result['skills_executed'],
            'rendered': rendered, 'team_output': to['team_output'],
            'team_output_valid': to['valid'], 'team_output_errors': to['errors'],
            'started_at': t0, 'finished_at': time.strftime('%Y-%m-%dT%H:%M:%S'),
        }
        # persist run record
        with open(os.path.join(task_dir, 'run.json'), 'w', encoding='utf-8') as f:
            json.dump(run, f, ensure_ascii=False, indent=2)
        return run
