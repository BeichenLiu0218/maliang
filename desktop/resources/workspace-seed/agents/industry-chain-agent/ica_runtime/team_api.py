# -*- coding: utf-8 -*-
"""产业链智能体 runtime — team interface adapter.

Standardizes how ICA talks to the Harness team:
  * inbound  : validate a team task against interfaces/team_input.schema.json
  * outbound : build + validate a team_output against team_output.schema.json
  * collab   : build + validate a collaboration_request (routed by team layer)
  * registry : read the live team roster via the backend HTTP API
               (POST/GET http://127.0.0.1:<web_port>/api/agents) so ICA can address
               teammates and confirm its own registration. The port is resolved
               from this instance's own config — never hard-coded, so a second
               isolated install cannot reach the first one's backend.

ICA never commands other roles directly; collaboration requests name a target
ROLE only as a hint — the team layer resolves routing (see ROLE_BOUNDARY.md).
"""
from __future__ import annotations
import json, os, time, urllib.request, urllib.error
from typing import Any, Dict, List, Optional
try:
    from .schema import SchemaStore
except ImportError:
    from schema import SchemaStore

DEFAULT_PORT = 9876


def _resolve_backend() -> str:
    """This instance's own backend URL.

    Resolution order (first hit wins):
      1. env ICA_BACKEND  — explicit override for tooling/tests
      2. env MALIANG_WEB_PORT / WEB_PORT — injected by the host
      3. ``config.json`` walked upward from this file, then from cwd
         (the backend starts with cwd = its data dir, so cwd/config.json
         is the authoritative copy for the running instance)
      4. DEFAULT_PORT fallback — keeps the module importable offline

    Never points at another instance: an isolated install reads its own
    config.json, which carries its own web_port.
    """
    env = os.environ.get('ICA_BACKEND')
    if env:
        return env
    for key in ('MALIANG_WEB_PORT', 'WEB_PORT'):
        v = os.environ.get(key)
        if v and v.isdigit():
            return f'http://127.0.0.1:{v}'

    candidates: List[str] = []
    here = os.path.dirname(os.path.abspath(__file__))
    for base in (here, os.getcwd()):
        d = base
        for _ in range(8):
            candidates.append(os.path.join(d, 'config.json'))
            parent = os.path.dirname(d)
            if parent == d:
                break
            d = parent
    for path in candidates:
        try:
            if not os.path.isfile(path):
                continue
            with open(path, encoding='utf-8') as fh:
                cfg = json.load(fh)
        except (OSError, ValueError):
            continue
        port = cfg.get('web_port')
        if isinstance(port, int) and port > 0:
            return f'http://127.0.0.1:{port}'
    return f'http://127.0.0.1:{DEFAULT_PORT}'


BACKEND = _resolve_backend()
AGENT_ID = 'industry-chain-agent'
ROLE = 'ICA'


class TeamAPI:
    def __init__(self, ica_dir: str, backend: str = BACKEND):
        self.schemas = SchemaStore(ica_dir)
        self.backend = backend.rstrip('/')

    # ---------- inbound ----------
    def parse_task(self, raw: Dict[str, Any]) -> Dict[str, Any]:
        errs = self.schemas.validate(raw, 'team_input')
        return {'valid': not errs, 'errors': errs, 'task': raw}

    # ---------- outbound ----------
    def build_output(self, task_id: str, status: str, executive_summary: str,
                     findings: List[Dict], evidence_refs: List[str],
                     deliverables: List[Dict], collaboration_requests: Optional[List[str]] = None,
                     limitations: Optional[List[str]] = None,
                     next_actions: Optional[List[str]] = None) -> Dict[str, Any]:
        out = {
            'task_id': task_id, 'agent_role': ROLE, 'status': status,
            'executive_summary': executive_summary, 'findings': findings or [],
            'evidence_refs': evidence_refs or [], 'deliverables': deliverables or [],
            'collaboration_requests': collaboration_requests or [],
            'limitations': limitations or [], 'next_actions': next_actions or [],
        }
        errs = self.schemas.validate(out, 'team_output')
        return {'valid': not errs, 'errors': errs, 'team_output': out}

    def build_collaboration(self, request_type: str, topic: str, reason: str,
                            requested_output: List[str], to_role: Optional[str] = None,
                            priority: str = 'normal', status: str = 'proposed',
                            industry_research_impact: str = '') -> Dict[str, Any]:
        req = {
            'request_id': f'CR-{ROLE}-{time.strftime("%Y%m%d%H%M%S")}',
            'from_role': ROLE, 'request_type': request_type, 'topic': topic,
            'reason': reason, 'requested_output': requested_output, 'status': status,
            'industry_research_impact': industry_research_impact, 'priority': priority,
        }
        if to_role:
            req['to_role'] = to_role  # hint only; team layer resolves
        errs = self.schemas.validate(req, 'collaboration_contract')
        return {'valid': not errs, 'errors': errs, 'collaboration_request': req}

    # ---------- registry (backend HTTP) ----------
    def _http(self, method: str, path: str, payload: Optional[Dict] = None) -> Dict[str, Any]:
        data = json.dumps(payload).encode() if payload is not None else None
        r = urllib.request.Request(self.backend + path, data=data,
                                   headers={'Content-Type': 'application/json'}, method=method)
        try:
            return json.loads(urllib.request.urlopen(r, timeout=20).read().decode())
        except urllib.error.HTTPError as e:
            return {'status': 'error', 'http_error': e.code, 'body': e.read().decode()[:200]}
        except Exception as e:
            return {'status': 'error', 'error': str(e)}

    def roster(self) -> Dict[str, Any]:
        return self._http('GET', '/api/agents')

    def teammates(self) -> List[Dict[str, Any]]:
        r = self.roster()
        if r.get('status') != 'success':
            return []
        return [{'id': a['id'], 'name': a.get('name'), 'enabled': a.get('enabled')}
                for a in r.get('agents', [])]

    def is_registered(self) -> bool:
        return any(a['id'] == AGENT_ID for a in
                   (self.roster().get('agents', []) if self.roster().get('status') == 'success' else []))

    def self_profile(self) -> Optional[Dict[str, Any]]:
        r = self.roster()
        if r.get('status') != 'success':
            return None
        for a in r.get('agents', []):
            if a['id'] == AGENT_ID:
                return a
        return None

    def read_core_file(self, filename: str) -> Dict[str, Any]:
        return self._http('GET', f'/api/agents/{AGENT_ID}/files/{filename}')

    def write_core_file(self, filename: str, content: str, revision: Optional[str] = None) -> Dict[str, Any]:
        payload = {'content': content}
        if revision is not None:
            payload['revision'] = revision
        return self._http('PUT', f'/api/agents/{AGENT_ID}/files/{filename}', payload)
