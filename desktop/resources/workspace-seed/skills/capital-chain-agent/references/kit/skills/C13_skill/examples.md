# C13｜资本情报搜集 示例

## 用户任务示例

> 请围绕“资本情报搜集”完成研究，范围限定为默认长安汽车及汽车产业生态、中国市场；可扩展全球资本活动。分析对象包括项目资金、政府资金、产业基金、财务投资机构、战略投资者、被投企业和资本市场主体。。给出分析口径、来源证据、关键判断、数据缺口和下一步建议。

## 结构化输入示意

```json
{
  "task_id": "demo-c13",
  "business_question": "系统搜集融资、投资、基金设立、并购、上市、退出、资金政策和资本市场变化信息。",
  "scope": {
    "subject": "资本情报搜集",
    "geography": "中国",
    "period": "近三年"
  },
  "as_of": "2026-11-20",
  "data_access": {
    "internal_authorized": false,
    "authorized_datasets": []
  },
  "parameters": {
    "capital_themes": "示例capital_themes",
    "actors": [
      "某产业环节",
      "某企业"
    ],
    "geographies": [
      "某产业环节",
      "某企业"
    ],
    "time_window": "示例time_window",
    "source_classes": [
      "某产业环节",
      "某企业"
    ]
  }
}
```

## 期望输出要点

1. 先说明该任务的研究边界、统计口径和数据截止时间。
2. 对事实、分析、推断和情景分层表达。
3. 每个关键判断挂接证据ID和原始来源定位。
4. 对空值、冲突、低样本和未接通工具显式披露。
5. 按`knowledge/REPORT_VISUALIZATION_SPEC.md`选择图表，不为了丰富而强行添加图形。
