---
name: ica-s13-barriers-value
description: >
  ICA专属·S13｜产业技术与竞争壁垒研究（产业壁垒与价值分布分析）：分析产业技术与竞争壁垒：技术/专利/认证/资本/供应链/客户验证/数据/生态壁垒的事实、成因、强度与突破案例，结合价值分布与利润池迁移判断进入门槛；技术深度评估可发协作请求给创新链智能体。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S13"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S13｜产业技术与竞争壁垒研究（产业壁垒与价值分布分析）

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
从产业研究视角识别技术格局、专利态势、材料/设备/工艺依赖、认证、渠道和生态壁垒；不替代技术创新链智能体开展技术原理、研发路线或技术可行性的深度专项研究。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
产业链、主体、专利/标准/市场证据

## 3. 输出契约
barriers.json；壁垒清单、热力矩阵、案例

## 4. 执行流程
分析产业层面的壁垒事实、产业影响、进入门槛、依赖环节和公开突破案例；超出产业层面的技术深挖通过协作接口提出请求。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
无可靠量化依据不打分；区分事实、解释和判断。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S13",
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
- industry_research / full_industry_study W04 的壁垒与价值分布分析；
- 任务涉及"进入该产业的门槛/难度"评估；
- 机会线索研判前的结构性障碍识别（为 S18 供料）；
- 监测中发现壁垒结构变化（专利悬崖/产能过剩/标准切换）。

## 12. 详细执行步骤（ICA 细化）
1. 壁垒清单（九维扫描，适用性裁剪）：技术壁垒、专利与IP、认证与准入（法规/临床/车规等）、资本强度、制造与工艺know-how、供应链控制、客户验证与转换成本、渠道与品牌、数据与生态锁定。
2. 逐维事实收集：每维登记可验证事实（专利数量与布局来源、认证要求原文、单线投资额、验证周期报道等），evidence_id 挂接。
3. 强度评级：每维 {very_high, high, moderate, low, n/a} + 判据（事实而非印象）；评级口径全文一致。
4. 成因分析：壁垒形成的历史路径与机制（先发积累/规模经济/网络效应/监管塑造），区分结构性壁垒与策略性壁垒（在位者行为）。
5. 突破案例：历史上成功突破壁垒的主体与路径（技术跃迁/资本密集投入/政策窗口/并购进入），每案例要素完整（谁/何时/怎么突破/结果）；失败案例同样登记（幸存者偏差矫正）。
6. 价值分布与利润池：链上价值量分布（引用 S10 value_notes）、利润池位置与迁移方向（历史对比）、议价权分析（集中度×转换成本矩阵）；无数据处定性分档+判据。
7. 壁垒动态性：识别正在升高/降低的壁垒及驱动事件（技术迭代/政策变化/产能周期），标注方向与时间窗。
8. 输出 T16（壁垒清单）/T17（事实与成因）/T18（数据看板）/T19（突破案例）填充数据。
9. 边界：技术壁垒的 TRL/技术路线深度评估→创新链协作请求；资本强度的融资可行性→资本链。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S13",
  "status": "completed|partial|blocked",
  "barriers": [{"dimension": "tech|ip|certification|capital|manufacturing|supply_chain|customer_validation|channel_brand|data_ecosystem", "applicable": true, "strength": "very_high|high|moderate|low", "facts": [{"fact": "", "evidence_refs": []}], "formation_mechanism": "", "barrier_kind": "structural|strategic", "trend": {"direction": "rising|stable|falling", "driver": "", "evidence_refs": []}}],
  "breakthrough_cases": [{"actor": "ENT-...", "period": "", "path": "tech_leap|capital|policy_window|ma", "outcome": "", "evidence_refs": []}],
  "failure_cases": [{"actor": "", "period": "", "failure_note": "", "evidence_refs": []}],
  "value_distribution": [{"segment_id": "", "share_or_tier": "", "year": "", "caliber": "", "margin_pool_note": "", "evidence_refs": []}],
  "bargaining_power": [{"pair": ["SEG-01", "SEG-02"], "balance": "", "basis": ""}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 每维强度评级都有 ≥1 条事实判据（无判据=n/a）；
- [ ] 突破与失败案例并存，无幸存者偏差叙事；
- [ ] 价值分布数字带口径年份，定性分档有判据；
- [ ] 壁垒趋势判断标注驱动事件与时间窗；
- [ ] 技术/资本深评需求已转协作请求而非越权完成。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 某维壁垒无公开数据 | applicable=uncertain+检索过程留痕，不臆测强度 |
| 案例主体拒绝归因（信息冲突） | 并列信源+conflict 标注 |
| 利润池数据全缺 | 降级为议价权定性分析+缺口披露 |
| 专利数据工具未接入 | TOOL_NOT_CONFIGURED（专利库），改用公开报道的专利事实+声明局限 |
| 壁垒评估被用于进入决策 | ICA 只出壁垒事实与强度；决策归团队层，输出中显式声明 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层2→层4 价值捕获
- **七步环节**：R5
- **必调框架与用法**：
  - **Profit Pool 利润池**：各节点收入份额×利润率份额，画利润池分布；指认利润池迁移方向与驱动力——只有市场规模无利润分布=未穿透。
  - **微笑曲线＋壁垒分类**：技术/资本/认证/客户锁定/规模/政策壁垒逐类评估，壁垒决定利润池可持续性。
  - **价值迁移方向**（Slywotzky）：价值流出区/流入区/稳定区判断，交 S18 与机会原型对接。
- **输出落点**：利润池图＋壁垒与价值分布（T19）。
