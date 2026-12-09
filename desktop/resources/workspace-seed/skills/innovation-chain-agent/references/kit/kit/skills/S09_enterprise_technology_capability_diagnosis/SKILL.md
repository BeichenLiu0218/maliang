# S09 — 企业技术能力诊断

## 元数据
- `skill_id`: `enterprise_technology_capability_diagnosis`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `diagnosis`
- `description`: 基于企业内部授权数据，构建技术能力画像，判断技术资产、研发活动和应用能力。

## 1. 适用场景与触发条件
企业技术盘点、能力画像、内部技术基础分析

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`enterprise_id, technology_taxonomy, internal_data_scope, assessment_period`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
按任务计划获取前序 Skill 输出；不得假定所有前序 Skill 必须执行。

## 5. 执行步骤
确认内部数据权限和范围；查询技术储备、专利、项目、产品应用、试验平台、合作和人才数据（如获授权）；实体消歧；按技术分类汇总；判断能力证据层次；形成能力画像和数据缺口。

## 6. 专业方法
技术资产盘点、能力成熟度矩阵、技术组合分析、证据分级

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`internal_tech_db, patent_asset_db, rd_project_db, product_db`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
企业技术能力画像、技术资产清单、研发活动分布、应用证据、数据缺口。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
无内部记录不等于无能力；必须标注数据库覆盖范围和更新时间；权限不足不返回数据。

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
  "skill_id": "enterprise_technology_capability_diagnosis",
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
