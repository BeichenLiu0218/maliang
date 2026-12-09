# 工具契约

| 工具 | 输入 | 输出 | 约束 |
|---|---|---|---|
| search_external_sources | query, filters, source_policy | source records | 记录来源与抓取时间 |
| query_internal_data | dataset, filters, permission_context | records + metadata | 必须鉴权 |
| parse_documents | file_refs, profile | structured content | 保留页码/段落定位 |
| resolve_entities | records, entity_type | canonical entities | 保留消歧候选 |
| run_deterministic_analysis | method, data_ref, parameters | result + diagnostics | 可复算 |
| persist_task_state | task_id, node_id, state | ack | 幂等写入 |
| emit_audit_event | event | ack | 不得记录明文敏感内容 |
