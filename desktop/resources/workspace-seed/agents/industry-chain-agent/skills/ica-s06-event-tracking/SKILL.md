---
name: ica-s06-event-tracking
description: >
  ICA专属·S06｜产业事件与动态追踪（产业事件发现与时间线）：追踪产业事件与动态（产能/投资/并购/政策发布/产品上市/技术突破/人事变动），区分事件日期与发布日期，构建事件时间线（event.schema），标注事件类型、强度与影响面。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S06"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S06｜产业事件与动态追踪（产业事件发现与时间线）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：full_industry_study W02 / industry_monitoring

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
识别政策发布、投资、扩产、产品发布、合作、专利、并购、订单等事件。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
搜集结果、实体库

## 3. 输出契约
events.json；事件时间轴

## 4. 执行流程
抽取事件主体、时间、地点、类型、对象、金额/数量（如有）、来源和状态。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
事件日期与报道日期分离；未证实事件标记待核验。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S06",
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
- W02 情报阶段构建产业事件时间线时；
- 产业动态监测（industry_monitoring）的例行事件采集与告警判定；
- 竞争研究中竞对重大动作序列梳理（与 S15 协同）；
- 政策发布/产品上市/产能投产等触发点复核。

## 12. 详细执行步骤（ICA 细化）
1. 事件抽取：从证据候选集识别事件，归入类型词表——产能/投资扩产、并购重组、政策发布、产品上市、技术突破、合作协议、人事变动、财务事件、供应链中断、其他。
2. 双日期分离：event_date（事件实际发生日）与 published_date（信息发布日）分别记录；仅有其一时另一置 null 并注明。
3. 主体挂接：事件关联 entity_id（S05 产物），未建档主体先走 S05 快速建档。
4. 强度评估：按影响范围（全球/区域/单一企业）与量级（金额/产能/份额变化）给 intensity ∈ {major, significant, routine}，判据写明。
5. 时间线构建：按主题/主体聚合排序，识别事件簇（密集期）与空窗期。
6. 交叉验证：major 级事件须 ≥2 独立来源；单一来源降级 significant 并标 single_source。
7. 登记：按 `event.schema.json` 写入 `ica/knowledge_base/events/`；谣言/传闻仅当有可信度依据时以 unverified 状态登记，永不混入事实时间线。
8. 触发器设置（监测模式）：定义升级阈值（如"头部企业产能公告>10GWh"→升级专题研究），写入监测配置。
9. 输出 T06（事件时间轴）与 T35（事件与指标中心）填充数据。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S06",
  "status": "completed|partial|blocked",
  "events": [{
    "event_id": "EVT-<yyyymm>-<seq>", "type": "capacity|ma|policy|product|tech|partnership|people|financial|supply|other",
    "subject_ids": ["ENT-XX-0001"], "event_date": "YYYY-MM-DD|null", "published_date": "",
    "region": "", "summary": "", "intensity": "major|significant|routine", "intensity_rationale": "",
    "verification": "multi_source|single_source|unverified", "evidence_refs": []
  }],
  "timeline_clusters": [{"period": "", "theme": "", "event_ids": []}],
  "monitor_triggers": [{"condition": "", "action": "escalate_topic_study", "qid": ""}],
  "evidence_refs": [], "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 事件日期与发布日期 100% 分离记录（Q04）；
- [ ] major 事件均有 ≥2 独立来源，否则已降级标注；
- [ ] 类型词表封闭使用，自造类型=0；
- [ ] unverified 事件与事实时间线物理隔离；
- [ ] 监测触发器条件可机判（有明确阈值与数据源）。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 事件日期不可考 | event_date=null + note，按 published_date 排序并标注日期缺失 |
| 多来源日期冲突 | 并列记录各来源日期，verification=conflict，交 S07 裁决流程 |
| 监测周期内零事件 | 如实输出空时间线+检索证明（查询式与时间窗），不制造事件 |
| 传闻被广泛传播但无实锤 | unverified 登记+传播度备注，禁止进入结论与图表 |
| 事件量爆炸（热点期） | 按 intensity 分层收录：major/significant 全收，routine 抽样+声明抽样率 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：跨层事件归因
- **七步环节**：R4 采集（监测模式为主循环）
- **必调框架与用法**：
  - **政策生命周期定位**：政策类事件标注阶段（倡议/出台/细则/执行/退坡/退出），识别硬日期变量（倒计时/退坡/禁令生效日）。
  - **事件→穿透层归因**：每条事件标注影响的层（政策/结构/竞争/价值/能力）与节点；监测告警必须带决策含义（触发什么门/止损），禁止「有动态请知悉」。
- **输出落点**：事件库（event.schema）＋时间线（T06–T07）＋带决策含义的告警。
