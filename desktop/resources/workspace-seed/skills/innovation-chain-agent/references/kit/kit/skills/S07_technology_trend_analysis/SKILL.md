# S07 — 技术趋势研判

## 元数据
- `skill_id`: `technology_trend_analysis`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `analysis`
- `description`: 判断技术发展现状、阶段、演进方向、驱动因素、瓶颈和未来情景。

## 1. 适用场景与触发条件
技术趋势、技术路线、未来发展研判

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`technology_name, technology_scope, industry, geography, analysis_period, enterprise_context, evidence_cutoff`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
按任务计划获取前序 Skill 输出；不得假定所有前序 Skill 必须执行。

## 5. 执行步骤
定义技术边界；获取多源证据；梳理主流路线与关键参数；识别突破和瓶颈；判断成熟度；分析历史演进；构建基准/乐观/审慎情景；转化为企业影响与建议。

## 6. 专业方法
文献计量、专利计量、技术路线分析、TRL、S曲线、情景分析、德尔菲（需专家参与）

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`search_tech_info, query_patent_db, query_paper_db, query_enterprise_db, calculate_trl, fit_s_curve`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
现状、路线、关键突破、成熟度、驱动因素、瓶颈、未来情景、企业影响、建议、证据。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
S曲线需要足够时间序列数据；TRL必须有验证证据；预测给出假设和区间。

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
  "skill_id": "technology_trend_analysis",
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
