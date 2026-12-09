# 产业链 Skills目录

本智能体包含12个专业Skills，按“需求与发现—画像与评价—缺口与配置—战略与跟踪”形成能力链。每个Skill均包含SKILL.md、输入/输出JSON Schema、示例和测试用例。

## Skill清单
- I01 产业链全景图谱构建 (`industry_landscape_mapping`)
- I02 企业与供应商识别 (`enterprise_supplier_discovery`)
- I03 供应链依赖度分析 (`supply_chain_dependency_analysis`)
- I04 产业链风险与断点识别 (`industrial_chain_risk_identification`)
- I05 合作伙伴匹配 (`partner_matching`)
- I06 产业化条件评价 (`industrialization_readiness_assessment`)
- I07 自研自制外购合作决策 (`make_buy_partner_decision`)
- I08 产业生态协同设计 (`ecosystem_cooperation_design`)
- I09 供应链韧性评价 (`supply_chain_resilience_evaluation`)
- I10 产业趋势与结构演变研判 (`industrial_trend_forecasting`)
- I11 产业成本与价值分布分析 (`industrial_cost_value_analysis`)
- I12 产业链优化与布局规划 (`industrial_chain_optimization`)

## 通用契约
1. Skill是可调用的专业任务单元，不是单纯Prompt。
2. 统计、评分、优化和财务/人力指标计算由确定性服务执行。
3. 每次调用记录输入、输出、版本、证据、状态和耗时。
4. 对缺失、冲突、低质量数据进行显式降级。
5. 高影响决策必须保留人工审批。
