---
name: ica-s16-competitor-products
description: >
  ICA专属·S16｜竞争对手产品与产业布局研究（竞争者产品与产业布局分析）：研究竞争对手产品与产业布局：产品矩阵/参数/定价/上市节奏（product.schema）、产能基地/区域布局/供应链布局图谱；参数只录官方或实测来源，不臆造。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S16"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S16｜竞争对手产品与产业布局研究（竞争者产品与产业布局分析）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：competition_research / full_industry_study W05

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
研究产品组合、产业链布局、产能、基地、供应链和客户应用。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
竞争者档案、产品/基地/订单证据

## 3. 输出契约
product_portfolios.json、footprints.json；产品与产业布局图

## 4. 执行流程
记录型号、参数、场景、发布时间、制造/研发/销售基地、供应商客户关系。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
关系必须有证据；产能、产量、销量不可混用。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S16",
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
- competition_research W05 产品与布局深研；
- 任务要求竞对产品矩阵/车型对比/产能布局图谱；
- 竞对新品发布后的快速建档（监测升级）；
- S15 战略研判需要产品与产能证据支撑时。

## 12. 详细执行步骤（ICA 细化）
1. 产品矩阵盘点：按品类/价格带/动力形式（或产业对应维度：规格/代际/应用场景）建立矩阵，逐产品登记名称/代际/上市时间/定位。
2. 参数登记：仅采官方配置表/权威测评/法定披露；逐参数带来源与日期（product.schema）；第三方改装/选装区分标配；参数缺失留空不推测。
3. 定价与销量：官方指导价/实际成交价区间（有据时）、月度/年度销量（来源+口径）；销量口径冲突（上险/批发/交付）显式区分。
4. 上市节奏分析：新品频率、代际周期、区域投放顺序（母国→出海序列），识别产品战略节奏。
5. 产能与基地布局：工厂/基地清单（地点/产能/投产时间/状态：在建/投产/停产），产能利用率仅有据时登记。
6. 供应链布局：关键部件自制/外采结构、核心供应商名单（公开披露级）、垂直一体化程度事实。
7. 区域布局图谱：按 geography 绘制产品投放×产能落位×渠道模式的区域矩阵。
8. 输出 T23（产品布局图谱）与 T24（产业布局图谱）填充数据；产品档案入知识库。
9. 更新管理：产品参数与产能状态标注 as_of 日期，监测触发更新。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S16",
  "status": "completed|partial|blocked",
  "competitor_id": "ENT-...",
  "product_matrix": [{"product_id": "PRD-...", "name": "", "category": "", "generation": "", "launch_date": "", "positioning": "", "params": [{"param": "", "value": "", "unit": "", "source_type": "official|review|disclosure", "as_of": "", "evidence_refs": []}], "price": {"official": "", "actual_range": "", "evidence_refs": []}, "sales": [{"period": "", "value": 0, "caliber": "insurance|wholesale|delivery", "evidence_refs": []}]}],
  "launch_rhythm": [{"year": "", "new_products": 0, "note": ""}],
  "capacity_layout": [{"site": "", "region": "", "capacity": "", "unit": "", "status": "planned|building|operating|halted", "start_date": "", "evidence_refs": []}],
  "supply_chain_posture": [{"component": "", "mode": "in_house|sourced", "suppliers_public": [], "evidence_refs": []}],
  "regional_matrix": [{"region": "", "products": [], "capacity": [], "channel_note": ""}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 参数 100% 带 source_type 与 as_of，无来源参数=0；
- [ ] 销量口径三分（上险/批发/交付）不混用；
- [ ] 基地状态四态明确（planned/building/operating/halted），公告产能与建成产能分列；
- [ ] 产品矩阵覆盖竞对官方在售全系（或声明抽样口径）；
- [ ] 图谱数据可由结构化 JSON 完整重建（图数同源）。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 参数表版本冲突（年款差异） | 按 as_of 分行保留，不覆盖 |
| 销量数据源打架 | 口径标注+并列，选用时声明依据 |
| 未上市产品（预告/谍照） | announced/unconfirmed 分区登记，不入在售矩阵 |
| 海外基地信息语言障碍 | 英文源优先+当地源缺口标注 |
| 产能数字疑似宣传口径 | 标 nominal_capacity+寻找投产验证事件（S06）交叉 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层3 竞争格局／层4 价值捕获
- **七步环节**：R5
- **必调框架与用法**：
  - **四维对标**：产品性能/成本/产能/客户锁定逐维量化对比（参数差距给数值与口径，不给形容词）。
  - **UE 对比**：竞对单位经济（成本结构/毛利/定价）对比，识别成本领先来源。
- **输出落点**：产品与产业布局对标表（T25–T26）。
