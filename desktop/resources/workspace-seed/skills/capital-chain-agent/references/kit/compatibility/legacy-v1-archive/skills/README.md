# 资本链 Skills目录

本智能体包含12个专业Skills，按“需求与发现—画像与评价—缺口与配置—战略与跟踪”形成能力链。每个Skill均包含SKILL.md、输入/输出JSON Schema、示例和测试用例。

## Skill清单
- C01 资本需求识别 (`capital_demand_assessment`)
- C02 政策与资金机会搜集 (`policy_funding_opportunity_scan`)
- C03 投资标的发现 (`investment_target_discovery`)
- C04 投资标的尽职调查 (`investment_due_diligence`)
- C05 技术与项目价值评估 (`technology_valuation`)
- C06 投资可行性分析 (`investment_feasibility_analysis`)
- C07 融资工具与资金匹配 (`financing_matchmaking`)
- C08 投资组合配置 (`investment_portfolio_optimization`)
- C09 投资风险监测 (`investment_risk_monitoring`)
- C10 投资里程碑跟踪 (`investment_milestone_tracking`)
- C11 资本回报评价 (`capital_return_evaluation`)
- C12 资本战略与配置规划 (`capital_strategy_planning`)

## 通用契约
1. Skill是可调用的专业任务单元，不是单纯Prompt。
2. 统计、评分、优化和财务/人力指标计算由确定性服务执行。
3. 每次调用记录输入、输出、版本、证据、状态和耗时。
4. 对缺失、冲突、低质量数据进行显式降级。
5. 高影响决策必须保留人工审批。
