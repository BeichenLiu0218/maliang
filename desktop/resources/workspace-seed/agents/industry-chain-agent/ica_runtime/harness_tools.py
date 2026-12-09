# -*- coding: utf-8 -*-
"""产业链智能体 runtime — Harness tool capability mapping.

Maps the logical capabilities declared in ica/06_tool_adapters/tool_contracts.json
onto the concrete tools the Harness host exposes. Because tool availability is
resolved at agent session runtime, this module carries the canonical mapping and a
checker: given the set of host tools actually present in a session, it reports
which logical capabilities are satisfied and which must degrade to
TOOL_NOT_CONFIGURED (ICA never pretends a missing tool ran).
"""
from __future__ import annotations
import json, os
from typing import Any, Dict, List, Set

# logical capability -> ordered list of acceptable host tools (first match wins)
CAPABILITY_MAP: Dict[str, List[str]] = {
    'web_search': ['web_search', 'browser', 'bocha_search'],
    'web_open': ['web_fetch', 'browser'],
    'workspace_read': ['read', 'ls', 'search_files'],
    'workspace_write': ['write', 'edit'],
    'html_render_or_write': ['write', 'bash', 'send'],
    'structured_data_store': ['write', 'bash', 'edit'],
    'clock': ['time', 'bash'],
    'team_message': ['agent_delegate', 'bash'],  # bash -> backend /api/agents
    'data_analysis': ['bash'],
    'delivery': ['send'],
    'vision_ocr': ['vision'],
}

# capabilities that enhance but are not required for core industry research
OPTIONAL_CAPS = {'vision_ocr', 'data_analysis'}

TOOL_NOT_CONFIGURED = 'TOOL_NOT_CONFIGURED'


def load_contracts(ica_dir: str) -> List[Dict[str, Any]]:
    p = os.path.join(ica_dir, '06_tool_adapters', 'tool_contracts.json')
    if not os.path.exists(p):
        return []
    return json.load(open(p, encoding='utf-8')).get('capabilities', [])


def check_capabilities(available_tools: Set[str], ica_dir: str | None = None) -> Dict[str, Any]:
    """Report satisfied vs missing logical capabilities given host tools present."""
    available_tools = set(available_tools or set())
    caps = CAPABILITY_MAP
    satisfied, missing, mapping = {}, [], {}
    for cap, tools in caps.items():
        hit = next((t for t in tools if t in available_tools), None)
        mapping[cap] = hit or TOOL_NOT_CONFIGURED
        if hit:
            satisfied[cap] = hit
        else:
            missing.append(cap)
    # cross-check against declared contracts (required_for skills) if available
    contract_notes = []
    if ica_dir:
        for c in load_contracts(ica_dir):
            cid = c.get('id')
            if cid in mapping and mapping[cid] == TOOL_NOT_CONFIGURED and not c.get('optional'):
                contract_notes.append(
                    f'{cid} required by {c.get("required_for")} is {TOOL_NOT_CONFIGURED}; '
                    f'fallback: {c.get("fallback", "mark gap")}')
    return {
        'available_tools': sorted(available_tools),
        'mapping': mapping,
        'satisfied': satisfied,
        'missing': missing,
        'missing_required': [c for c in missing if c not in OPTIONAL_CAPS],
        'missing_optional': [c for c in missing if c in OPTIONAL_CAPS],
        'required_gaps': contract_notes,
        'fully_provisioned': not [c for c in missing if c not in OPTIONAL_CAPS],
    }


def require(capability: str, available_tools: Set[str]) -> str:
    """Return the concrete host tool for a capability, or TOOL_NOT_CONFIGURED."""
    hit = next((t for t in CAPABILITY_MAP.get(capability, [])
                if t in set(available_tools or set())), None)
    return hit or TOOL_NOT_CONFIGURED


def capability_report_markdown(available_tools: Set[str], ica_dir: str | None = None) -> str:
    r = check_capabilities(available_tools, ica_dir)
    lines = ['| 逻辑能力 | 宿主工具 | 状态 |', '|---|---|---|']
    for cap, tool in r['mapping'].items():
        st = '✅' if tool != TOOL_NOT_CONFIGURED else f'⚠ {TOOL_NOT_CONFIGURED}'
        lines.append(f'| {cap} | {tool} | {st} |')
    return '\n'.join(lines)
