# 证据与可信度标准

## 1. 证据对象

```json
{
  "evidence_id": "EV-000001",
  "claim_id": "CL-000001",
  "source_type": "official_company|government|patent|paper|standard|media|internal_document|other",
  "title": "来源标题",
  "publisher": "发布机构",
  "author": null,
  "url": null,
  "internal_document_id": null,
  "published_at": null,
  "accessed_at": "ISO-8601",
  "page_or_section": null,
  "quote_or_fact": "支持主张的简短摘录或事实摘要",
  "supports": "supported|partially_supported|contradicts|context_only",
  "independence_group": "source-group-id",
  "quality_notes": [],
  "confidence": "high|medium|low"
}
```

## 2. 证据等级建议

- A：原始、权威、直接证据，如官方公告、正式专利记录、论文原文、内部正式记录。
- B：可信机构的二手材料，且能定位到原始信息或多源印证。
- C：行业媒体、会议报道、企业宣传材料，适合作为线索或辅助证据。
- D：社交媒体、未署名转载、无法核实的说法，只能作为待核实线索。

等级不是机械评分。应结合具体主张判断来源是否适用。

## 3. 结论置信度

- 高：有直接证据且关键事实得到独立交叉验证。
- 中：有可信证据，但覆盖不完整或存在一定推断。
- 低：证据稀少、来源间接或存在冲突。

## 4. 证据使用规则

- 一条结论可由多个证据支持。
- 一条证据可能只支持结论的一部分。
- 转载同一新闻稿的多个网页不能算独立来源。
- 证据必须保存发布时间和访问时间。
- 报告中的关键数字应能追溯到原始来源。
