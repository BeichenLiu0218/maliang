# S04 — 技术证据核验

## 元数据
- `skill_id`: `technical_evidence_verification`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `data_processing`
- `description`: 核验信息来源、时间、原文支持程度、交叉印证情况和冲突，形成证据质量标签。

## 1. 适用场景与触发条件
存在候选事实或证据，需要进入正式分析

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`claims, evidence_candidates, verification_policy`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
S01→S02→S03→S04 的数据流水线

## 5. 执行步骤
拆分原子主张；检查来源身份和发布时间；回到原始页面/文件；判断原文是否直接支持主张；寻找独立来源交叉验证；识别冲突和过期信息；分配证据等级；输出核验结论。

## 6. 专业方法
来源权威性分层、主张-证据匹配、交叉验证、时间有效性检查

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`source_resolver, page_fetch, internal_document_lookup`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
verified_claims、unsupported_claims、conflicts、evidence_grade、核验说明。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
不能把多个转载来源视为独立交叉验证；证据不支持时必须降级或撤回主张。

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
  "skill_id": "technical_evidence_verification",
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
