# 技术价值与优先级评价 示例

## 示例任务
年度重点技术评选、技术布局优先级、技术机会排序。

## 示例输入
```json
{
  "task_id": "demo-s11-001",
  "scope": {
    "geography": "中国及全球",
    "time_range": "近五年",
    "industry": "汽车"
  },
  "parameters": {
    "technology_name": "示例技术主题",
    "note": "此处为结构示例，不代表真实检索或分析结果"
  },
  "evidence_ids": [],
  "context": {
    "enterprise_context": "长安汽车（仅在用户明确要求企业视角时启用）"
  }
}
```

## 示例输出要求
返回符合 `output.schema.json` 的结构。若没有接入真实数据工具，必须标记未配置或使用明确标识的 Mock 数据，不能输出虚构的事实结论。
