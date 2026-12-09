# S03 — 技术信息抽取与分类

## 元数据
- `skill_id`: `technical_information_extraction_classification`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `data_processing`
- `description`: 从解析材料中抽取技术实体、参数、路线、主体、事件和关系，并映射到统一技术分类。

## 1. 适用场景与触发条件
有解析文本或网页正文，需要结构化入库或分析

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`source_document, taxonomy_version, extraction_targets`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
S01→S02→S03→S04 的数据流水线

## 5. 执行步骤
识别技术实体和别名；抽取技术原理、参数、应用、主体、时间、地点、研发阶段；识别技术路线和上下游关系；映射分类树；标记原文证据位置；输出结构化记录。

## 6. 专业方法
NER实体识别、关系抽取、受控词表映射、主题分类、人工抽样校验

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`llm_extract, taxonomy_lookup, entity_resolution`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
技术实体、属性、关系、分类路径、原文定位、置信度。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
关键参数必须附原文位置；分类不确定时输出候选类别，不得强行归类。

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
  "skill_id": "technical_information_extraction_classification",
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
