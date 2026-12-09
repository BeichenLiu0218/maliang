# 工具接口契约（建议，不代表已接通）

| 接口 | 输入 | 输出/状态 |
|---|---|---|
| `probe_tool_availability` | tool_id, permission_scope | available/not_configured/access_denied/schema_mismatch |
| `search_external_sources` | query, source_types, filters, date_range | source records, pagination, failures, limits |
| `query_authorized_internal_data` | dataset_id, filters, field_scope, user_context | records, permission, data_as_of, row_count |
| `parse_documents` | file_refs, extraction_profile | parsed text/tables, locators, confidence, errors |
| `resolve_entities` | candidates, entity_type, resolution_policy | entity_ids, match_confidence, unresolved_candidates |
| `verify_claims` | claims, evidence_candidates | status, conflicts, evidence_strength |
| `run_deterministic_analysis` | method, dataset_ref, parameters, code_version | result, units, diagnostics, reproducibility_ref |
| `render_html_report` | report_model, visualization_specs, evidence_index | html_path, warnings, embedded_assets |
| `write_audit_log` | task_id, actor, action, status, payload_refs | audit_record_id |

必须记录API版本、工具状态、查询范围、配额、错误码和数据许可。
