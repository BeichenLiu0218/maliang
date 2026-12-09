# 平台适配说明

本工程为平台中立规格。Codex必须先检查现有项目目录、依赖、Agent/Skill加载机制和工具接口，再实现适配器。

必须适配：
- `register_skill(skill_id, skill_path, input_schema, output_schema)`
- `invoke_skill(skill_id, input, task_context)`
- `query_internal_data(dataset, filters, permission_context)`
- `search_external_sources(query, source_policy)`
- `run_deterministic_analysis(method, data_ref, parameters)`
- `persist_task_state(task_id, node_id, state, artifact_refs)`
- `emit_audit_event(event)`

接口名称为逻辑契约，不代表平台已有API。严禁凭空假设SDK或端点。
