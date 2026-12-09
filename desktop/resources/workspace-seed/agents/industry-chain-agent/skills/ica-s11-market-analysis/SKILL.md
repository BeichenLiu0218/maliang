---
name: ica-s11-market-analysis
description: >
  ICA专属·S11｜产业发展现状与市场研究（产业发展现状与市场分析）：研究产业发展现状与市场：规模/增速/渗透率/区域分布/发展阶段/驱动与制约因素，全部指标记录年份、地域、单位、统计口径与来源（metric.schema）；数据不足时给定性区间并披露缺口，不伪造数字。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S11"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S11｜产业发展现状与市场研究（产业发展现状与市场分析）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：industry_research / full_industry_study W04

## 0. Harness 运行时适配（宿主专节，先读）
- 本 Skill 是 **Industry Chain Agent（agent id: `industry-chain-agent`）** 的专属技能，仅由 ICA 会话加载执行；其他智能体不得调用。
- 角色包根目录：`ica/`（相对 ICA 工作区 `agents/industry-chain-agent/`）。
- 数据契约：`ica/05_schemas/*.schema.json`；团队接口：`ica/interfaces/`（team_input / team_output / collaboration_contract）。
- 成果输出目录：ICA 工作区 `artifacts/`；正式 HTML 交付复制/生成到马良工作区 `websites/` 并 send 给用户。
- 证据台账：`ica/knowledge_base/evidence/`；实体库：`ica/knowledge_base/entities/`。
- 状态词表（三态）：`completed` / `partial` / `blocked`；工具缺失输出 `TOOL_NOT_CONFIGURED`，绝不假装执行。
- 边界纪律：技术创新链→innovative-ai-agent；资本链→capital-chain-agent；人才链→talent-chain-agent；跨链融合→four-chain-fusion-agent；机会筛选与投资/进入决策→团队层。超出边界一律产出 collaboration_request。
### 宿主工具映射（Harness 原生）
| 逻辑能力 | 宿主工具 | 缺失时行为 |
|---|---|---|
| web_search | web_search / browser(cn.bing.com?ensearch=1) | 标记覆盖缺口，TOOL_NOT_CONFIGURED |
| web_open | web_fetch / browser(get_text,snapshot) | 换可访问源或标记 source_unavailable |
| workspace_read | read / ls / search_files | blocked（必需源文件不可得时） |
| workspace_write | write / edit | 内容内联返回并标记 artifact_generation_blocked |
| html_render_or_write | write(模板填充产物) + send(交付) | 生成HTML源码内联返回 |
| structured_data_store | write(JSON/CSV 至 ica/knowledge_base/) | 文件持久化替代数据库 |
| clock | time 工具 / bash | 显式声明假定日期 |
| team_message | agent_delegate(经团队层路由) | 协作请求写入产出 collaboration_requests 字段 |
| data_analysis | bash(python) | 降级为定性分析并披露 |


## 1. 职责定位
研究发展阶段、市场规模、需求供给、区域分布、商业化和趋势。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
industry_chain.json、指标与事件证据

## 3. 输出契约
industry_status.json；产业现状报告

## 4. 执行流程
统一市场口径；区分存量/增量、出货/收入、全球/区域；解释统计差异。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
市场数据必须记录年份、币种、单位、地域、口径和来源。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S11",
  "status": "completed|partial|blocked",
  "scope": {},
  "findings": [],
  "structured_data": {},
  "evidence_refs": [],
  "quality_checks": [],
  "limitations": [],
  "next_actions": []
}
```

## 11. 适用场景与触发条件（ICA 细化）
- industry_research / full_industry_study W04 的市场现状分析；
- 任务方询问产业规模/增速/渗透率/区域格局；
- 专题研究中市场规模测算需求；
- 监测模式的指标周期刷新（与 T35 指标中心联动）。

## 12. 详细执行步骤（ICA 细化）
1. 指标体系设计：规模类（产量/销量/产值/市场规模）、增长类（同比/复合增速）、结构类（渗透率/集中度 CR3/CR5/区域分布）、阶段类（生命周期位置判据）。
2. 多源取值：同一指标至少采集 2-3 个来源（官方统计/行业协会/头部研究机构），逐值记录：数值+单位+年份+地域+统计口径+来源+evidence_id。
3. 口径对齐：不同来源口径差异（出厂价/终端价、含/不含出口、统计范围）逐项标注；不可对齐时并列呈现，禁止混用序列计算增速。
4. 冲突处理：数值冲突>±15% 时并列各值+差异归因（口径/时点/估算方法），交 S07 登记 conflict；不做平均。
5. 增速与预测：仅在有明确来源时引用第三方预测（标 forecast+机构+发布日）；自行推算必须公示计算式与输入值（可复算），推断标 inference。
6. 区域格局：按 geography 拆分布局（产能/销量/企业数/政策力度），识别区域集群。
7. 发展阶段判定：用可验证判据（渗透率区间/增速拐点/企业进入退出密度/技术迭代速度）给出阶段判断（导入/成长/成熟/衰退或转型），判据与结论分离呈现。
8. 驱动与制约：需求侧/供给侧/政策侧/技术侧驱动因素与制约因素，每项挂证据。
9. 输出 T13（产业发展现状分析）与 T20（产业核心信息卡）填充数据；指标入 `ica/knowledge_base/metrics/`（metric.schema）。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S11",
  "status": "completed|partial|blocked",
  "metrics": [{"metric_id": "MET-XX-001", "name": "", "value": 0, "unit": "", "year": "", "geography": "", "caliber": "", "source_org": "", "evidence_refs": [], "conflicts": [{"value": 0, "source_org": "", "caliber": "", "evidence_refs": []}]}],
  "growth_analysis": [{"metric_id": "", "cagr": "", "period": "", "method": "sourced|computed", "formula": "", "kind": "fact|inference"}],
  "forecasts_quoted": [{"org": "", "published_at": "", "metric": "", "value": "", "evidence_refs": []}],
  "regional_layout": [{"region": "", "metrics": [], "cluster_note": ""}],
  "stage_assessment": {"stage": "", "criteria": [{"criterion": "", "observation": "", "evidence_refs": []}], "confidence": ""},
  "drivers": [{"side": "demand|supply|policy|tech", "factor": "", "evidence_refs": []}],
  "constraints": [{"side": "", "factor": "", "evidence_refs": []}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 每个指标五要素齐备（值/单位/年份/地域/口径）+来源（Q04 high）；
- [ ] 冲突值零平均、零静默取舍，差异归因明确；
- [ ] 自算增速有可复算公式与输入证据；
- [ ] 引用预测全部标 forecast+机构+日期，不冒充事实；
- [ ] 阶段判定判据与结论分离，置信度标注。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 指标无任何可靠来源 | 指标位保留+值=null+gap 登记，绝不用"业内估计约"搪塞 |
| 口径无法对齐 | 并列口径矩阵呈现，明确"不可直接比较"警示 |
| 数据年份过旧（>3年） | 使用+显著标注 stale_data+外推风险声明 |
| 新兴市场无统计数据 | 降级为代理指标（产能公告/融资事件/出货量新闻）+代理性质声明 |
| 数值疑似造假（明显异常） | 登记 anomaly+不采用+多源复核记录 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层2 产业结构
- **七步环节**：R5
- **必调框架与用法**：
  - **供需产能剪刀差**：剥离名义签约水分还原真实有效产能；价格周期拐点判断。
  - **自下而上测算**：市场空间写清测算公式与假设（metric 五要素齐备）；自上而下数字仅作交叉验证。
  - **经验曲线成本推演**：累计产量×学习率推演成本下降，给区间不拍脑袋。
- **输出落点**：市场测算（metric.schema，T13–T16）：公式+假设+证据链。
