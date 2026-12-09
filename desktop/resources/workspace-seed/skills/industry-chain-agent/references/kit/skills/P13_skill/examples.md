# P13｜产业趋势与机会识别 示例

## 用户任务示例

> 请围绕“产业趋势与机会识别”完成研究，范围限定为默认长安汽车及汽车产业生态、中国市场；可按任务扩展全球与跨行业范围。汽车及相关新能源、智能网联、智能制造和关键零部件为默认重点，但不强制将所有产业结论归因于汽车。。给出分析口径、来源证据、关键判断、数据缺口和下一步建议。

## 结构化输入示意

```json
{
  "task_id": "demo-p13",
  "business_question": "识别产业结构、技术替代、需求变化、供给重构和政策变化带来的中长期机会。",
  "scope": {
    "subject": "产业趋势与机会识别",
    "geography": "中国",
    "period": "近三年"
  },
  "as_of": "2026-11-20",
  "data_access": {
    "internal_authorized": false,
    "authorized_datasets": []
  },
  "parameters": {
    "industry_scope": "示例industry_scope",
    "trend_signals": "示例trend_signals",
    "drivers": "示例drivers",
    "time_horizon": "示例time_horizon",
    "scenarios": [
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
