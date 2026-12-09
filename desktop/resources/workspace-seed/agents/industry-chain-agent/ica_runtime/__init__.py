# -*- coding: utf-8 -*-
"""ICA 2.0 runtime package — the executable backbone of the Industry Chain Agent.

Modules:
  schema        : self-contained JSON-Schema validator + SchemaStore
  kb            : KnowledgeBase (entities/relationships/events/metrics/policies/
                  evidence/products + deliverables_index, CSV export)
  render        : HTML5 template renderer for the 40 T## templates
  workflow      : internal workflow engine (7 workflows, DAG, ICA-only guard)
  team_api      : team_input/team_output/collaboration + backend registry
  harness_tools : logical capability -> host tool mapping + gap reporting
  ica           : top-level orchestrator (run_task / mode router)
"""
from . import schema, kb, render, workflow, team_api, harness_tools  # noqa: F401

__version__ = '2.0.0'
__all__ = ['schema', 'kb', 'render', 'workflow', 'team_api', 'harness_tools']
