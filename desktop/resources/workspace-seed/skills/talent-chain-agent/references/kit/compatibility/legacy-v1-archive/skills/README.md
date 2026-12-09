# 人才链 Skills目录

本智能体包含12个专业Skills，按“需求与发现—画像与评价—缺口与配置—战略与跟踪”形成能力链。每个Skill均包含SKILL.md、输入/输出JSON Schema、示例和测试用例。

## Skill清单
- T01 人才需求规划 (`talent_demand_planning`)
- T02 外部人才地图构建 (`external_talent_mapping`)
- T03 内部人才盘点 (`internal_talent_inventory`)
- T04 人才画像抽取 (`talent_profile_extraction`)
- T05 人才能力评价 (`competency_assessment`)
- T06 人岗匹配分析 (`person_role_matching`)
- T07 人才缺口诊断 (`talent_gap_diagnosis`)
- T08 人才培养发展规划 (`talent_development_planning`)
- T09 人才引进与外部合作建议 (`talent_acquisition_collaboration`)
- T10 人才效能与梯队评价 (`talent_effectiveness_evaluation`)
- T11 关键岗位继任与风险分析 (`succession_risk_analysis`)
- T12 人才战略与配置规划 (`talent_strategy_planning`)

## 通用契约
1. Skill是可调用的专业任务单元，不是单纯Prompt。
2. 统计、评分、优化和财务/人力指标计算由确定性服务执行。
3. 每次调用记录输入、输出、版本、证据、状态和耗时。
4. 对缺失、冲突、低质量数据进行显式降级。
5. 高影响决策必须保留人工审批。
