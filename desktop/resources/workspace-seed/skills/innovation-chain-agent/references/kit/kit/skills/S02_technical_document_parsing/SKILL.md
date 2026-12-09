# S02 — 技术文档解析

## 元数据
- `skill_id`: `technical_document_parsing`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `data_acquisition`
- `description`: 将PDF、DOCX、网页、PPT等材料解析为可检索文本、章节、表格和图像引用。

## 1. 适用场景与触发条件
用户上传技术文档或S01获得文档

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`document_id, file_uri, mime_type, parse_options`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
S01→S02→S03→S04 的数据流水线

## 5. 执行步骤
识别格式；提取文本与结构；保留页码/段落/表格位置；对扫描件执行OCR；对图表保留图像引用和上下文；检查解析完整性；返回解析状态。

## 6. 专业方法
版面分析、OCR、表格结构识别、章节切分、元数据提取

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`document_parser, ocr_service, table_extractor`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
章节文本、页码、表格、图像引用、解析置信度、错误列表。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
不完整解析必须标注；OCR低置信度文本不可作为强证据；不得丢弃页码定位信息。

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
  "skill_id": "technical_document_parsing",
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
