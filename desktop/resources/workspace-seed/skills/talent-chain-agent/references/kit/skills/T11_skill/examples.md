# T11｜关键岗位继任与风险分析 示例

## 用户任务示例

> 请围绕“关键岗位继任与风险分析”完成研究，范围限定为默认长安汽车及汽车产业生态、中国市场；可扩展全球专业人才与科研团队。内部人才/组织数据必须经过明确授权；外部人才只使用合法公开或授权数据。。给出分析口径、来源证据、关键判断、数据缺口和下一步建议。

## 结构化输入示意

```json
{
  "task_id": "demo-t11",
  "business_question": "识别关键岗位单点依赖、继任覆盖、接替准备度和组织连续性风险。",
  "scope": {
    "subject": "关键岗位继任与风险分析",
    "geography": "中国",
    "period": "近三年"
  },
  "as_of": "2026-11-20",
  "data_access": {
    "internal_authorized": false,
    "authorized_datasets": []
  },
  "parameters": {
    "critical_roles": [
      "某产业环节",
      "某企业"
    ],
    "authorized_successor_data": {},
    "role_requirements": [
      "某产业环节",
      "某企业"
    ],
    "continuity_scenarios": [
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
