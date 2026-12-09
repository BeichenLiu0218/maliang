# S12 — 技术布局规划

## 元数据
- `skill_id`: `technology_layout_planning`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `decision`
- `description`: 将技术机会、企业能力、短板和价值优先级转化为分阶段技术布局方案。

## 1. 适用场景与触发条件
技术战略、技术路线图、研发方向规划

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`priority_results, capability_profile, gap_analysis, strategy_constraints, planning_horizon`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
按任务计划获取前序 Skill 输出；不得假定所有前序 Skill 必须执行。

## 5. 执行步骤
确认战略目标和约束；选择优先技术方向；分析自研/合作/引进/投资等模式；拆分技术任务和阶段里程碑；明确验证指标、资源依赖、风险和退出条件；形成路线图和治理建议。

## 6. 专业方法
技术路线图、Make-or-Buy、Stage-Gate、组合管理、情景规划

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`roadmap_builder, resource_estimator, partner_search, project_system`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
技术布局组合、阶段路线图、项目建议、合作模式、里程碑、资源需求、风险和决策事项。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
不得凭空给出预算和资源承诺；资源估算需数据或专家输入；布局建议需管理层评审。

## 10. 失败处理
- 输入缺失：返回 `SCHEMA_VALIDATION_FAILED` 并指出字段。
- 工具未接入：返回 `TOOL_NOT_CONFIGURED`。
- 数据为空：返回 `DATA_NOT_FOUND`，并说明检索范围。
- 证据不足：返回 `INSUFFICIENT_EVIDENCE`，输出可确认部分。
- 来源冲突：返回 `SOURCE_CONFLICT`，并列展示冲突证据。
- 权限不足：返回 `PERMISSION_DENIED`，不得尝试绕过权限。

## 11. 标准输出 envelope
```json
{
  "task_id": "string",
  "skill_id": "technology_layout_planning",
  "skill_version": "-",
  "status": "completed|partially_completed|failed|waiting_for_human",
  "summary": "string",
  "result": {},
  "evidence_ids": [],
  "assumptions": [],
  "uncertainties": [],
  "errors": []
}
```

## 12. 示例与测试
见本目录 `examples.md` 和 `test_cases.json`。
