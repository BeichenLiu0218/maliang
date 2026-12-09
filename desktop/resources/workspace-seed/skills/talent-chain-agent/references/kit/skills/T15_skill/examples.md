# T15｜人才身份消歧与证据核验 示例

## 用户任务示例

> 请围绕“人才身份消歧与证据核验”完成研究，范围限定为默认长安汽车及汽车产业生态、中国市场；可扩展全球专业人才与科研团队。内部人才/组织数据必须经过明确授权；外部人才只使用合法公开或授权数据。。给出分析口径、来源证据、关键判断、数据缺口和下一步建议。

## 结构化输入示意

```json
{
  "task_id": "demo-t15",
  "business_question": "解决同名同姓、姓名变体、跨语言姓名、历史任职与成果归属问题。",
  "scope": {
    "subject": "人才身份消歧与证据核验",
    "geography": "中国",
    "period": "近三年"
  },
  "as_of": "2026-11-20",
  "data_access": {
    "internal_authorized": false,
    "authorized_datasets": []
  },
  "parameters": {
    "person_candidates": [
      "某产业环节",
      "某企业"
    ],
    "identity_attributes": {},
    "evidence_refs": [
      "某产业环节",
      "某企业"
    ],
    "resolution_threshold": 100
  }
}
```

## 期望输出要点

1. 先说明该任务的研究边界、统计口径和数据截止时间。
2. 对事实、分析、推断和情景分层表达。
3. 每个关键判断挂接证据ID和原始来源定位。
4. 对空值、冲突、低样本和未接通工具显式披露。
5. 按`knowledge/REPORT_VISUALIZATION_SPEC.md`选择图表，不为了丰富而强行添加图形。
