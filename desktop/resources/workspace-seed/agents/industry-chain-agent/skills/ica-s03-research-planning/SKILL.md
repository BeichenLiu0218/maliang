---
name: ica-s03-research-planning
description: >
  ICA专属·S03｜产业研究边界与框架设计（研究计划与任务调度）：基于任务意图与对象边界设计研究框架与执行计划：拆解研究问题、编排本角色 Skills 与工作流阶段、分配交付物模板（T01-T40）、设定质量门槛与时间表；只调度 ICA 自己的 Skills，不调度团队其他角色。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S03"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S03｜产业研究边界与框架设计（研究计划与任务调度）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：全部工作流（立项阶段）/ full_industry_study W01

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
将研究目标拆成可执行任务，建立依赖、并行关系、交付清单和验收点。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
research_scope.json

## 3. 输出契约
research_plan.json；立项书；调度图

## 4. 执行流程
按任务模式选择 Skill；设置依赖和优先级；定义完成条件、工具需求、时限与风险。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
任务与交付一一对应；不存在未分配的必需交付。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S03",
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
- S01/S02 完成后，需要为任务设计研究框架与执行计划时；
- 大型任务（full_industry_study / topic_study）立项，须产出立项书（T03）时；
- 任务中途因证据缺口、工具缺失或范围调整需要重排计划时；
- 监测任务的周期计划与触发器设计。

## 12. 详细执行步骤（ICA 细化）
1. 研究问题分解：把 task_goal 拆为 MECE 的研究问题清单（每题可独立验证、可映射证据）。
2. 模式→工作流映射：按 S01 判定的模式选择 `ica/03_workflows/` 对应工作流，列出阶段序列（W01-W08 或裁剪版）。
3. Skill 编排：为每个阶段绑定 ICA 专属 Skill（仅限 S01-S20，禁止编排其他智能体的能力），标注阶段产物。
4. 交付物规划：对照 `ica/04_templates/template_registry.json` 为每个研究问题与阶段匹配模板（立项 T01-T03 / 情报 T04-T07 / 政策 T08-T11 / 产业 T12-T20 / 竞争 T21-T28 / 融合 T29-T32 / 知识 T33-T36 / QA T37-T39 / 交付 T40）。
5. 质量门禁预设：从 `quality_gates.json` 选取本任务适用的 Q 项，定义验收阈值（如证据核验率≥80%）。
6. 工具可用性检查：对照 `06_tool_adapters/tool_contracts.json` 的逻辑能力逐项确认宿主工具状态，缺口记 TOOL_NOT_CONFIGURED 并给出降级路径。
7. 时间与优先级：为阶段排序（THREE_PILLARS 可并行），标注关键路径与降级顺序（时间不足时先保产业端，再政策端，最后竞争端深度）。
8. 输出 `research_plan.json` + T03 立项书数据；计划确认后进入执行。
9. 计划变更：执行中偏差>1 个阶段或模板清单变化时，更新计划并记录变更时间与原因。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S03",
  "status": "completed|partial|blocked",
  "plan_id": "<task_id>-plan-v<N>",
  "questions": [{"qid": "Q1", "question": "", "pillar": "policy|industry|competition|fusion"}],
  "workflow_id": "",
  "stages": [{"id": "W01", "skills": ["S01"], "outputs": [], "templates": ["T03"], "depends_on": []}],
  "qa_gates": [{"id": "Q02", "threshold": "关键结论证据核验率100%"}],
  "tool_gaps": [{"capability": "", "impact": "", "fallback": ""}],
  "priority_order": [], "plan_versions": [{"v": 1, "date": "", "change": ""}],
  "evidence_refs": [], "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 每个研究问题至少被一个 Skill+一个模板覆盖，无孤儿问题；
- [ ] 计划只引用 S01-S20 与 ICA 工作流，零越权编排；
- [ ] 工具缺口显式列出且有降级路径，不假设工具存在；
- [ ] 并行阶段（W03/W04/W05）依赖关系正确（均只依赖 W02）；
- [ ] 计划变更留痕，变更可追溯。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 关键工具缺失（如检索不可用） | 计划降级为"内部知识+受限在线"模式，显式 TOOL_NOT_CONFIGURED，重大缺口 blocked |
| 任务过大无法单期完成 | 拆分分期计划，首期交付最小可用成果集（partial），后续期次列入 next_actions |
| 模板注册表中无匹配模板 | 选用最近似模板+声明改造点，或组合多模板；禁止现造无规格模板 |
| 执行中发现计划失效 | 冻结受影响阶段，重排计划（记录变更时间），已产出成果标注计划更新时间 |
| 并行支柱之一失败 | 按 full_industry_study.failure_policy：其余支柱继续，整体标记 partial |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：全程骨架
- **七步环节**：R2 MECE 分解＋R3 优先级＋R4 工作计划
- **必调框架与用法**：
  - **MECE 议题树＋假设驱动**：决策问题拆成不重不漏议题树（一级分支参照五层按模式裁剪）；每个叶子先立可证伪初始假设，再定采集计划——禁止先采集后找结论。
  - **80/20 优先级**：按「对结论的影响×不确定性×数据可得性」排序，聚焦 2–3 个能改变结论的关键议题；砍掉的分支记录理由。
  - **假设-证据映射表**：每条假设←所需证据类型/来源/核验方式；每个采集动作必须对应假设（防 ghost work）。
- **输出落点**：议题树＋假设清单＋优先级工作计划（T03），是 R4 采集与 R5 分析的输入。
