---
name: ica-s01-task-intent
description: >
  ICA专属·S01｜产业研究任务理解（研究任务识别与模式判定）：接收团队派发的产业研究需求，解析任务目标/对象/地域/时间/交付要求，判定任务模式（单项查询、单端研究、专题研究、完整产业研究、持续监测），输出 task_intent.json 与缺失信息清单；超出产业研究边界时生成协作请求而非自行处理。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S01"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S01｜产业研究任务理解（研究任务识别与模式判定）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：single_query / policy_research / industry_research / competition_research / topic_research / full_industry_study / industry_monitoring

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
接收用户需求，判定任务模式、对象类型、预期用途和交付深度。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
用户原始需求、已知约束

## 3. 输出契约
task_intent.json；任务模式与缺失信息清单

## 4. 执行流程
识别产业/企业/区域/专题；区分查询、单端、专题、完整研究、监测；仅询问阻断任务的必要信息。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
对象与任务模式明确；不得擅自扩大范围。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S01",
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
- 团队层（default/马良 或 UTR 路由）派发产业研究任务，收到符合 `team_input.schema.json` 的任务对象时；
- 用户直接向 ICA 提出产业研究请求，但需求要素不完整、模式不明确时；
- 监测工作流（industry_monitoring）产生告警需要升级为新研究任务时；
- 任务执行中途发现范围/模式需要变更，必须重新判定并留痕时。

## 12. 详细执行步骤（ICA 细化）
1. 对照 `ica/interfaces/team_input.schema.json` 解析输入，校验必填字段 task_id / task_goal / subject；schema 校验失败直接返回校验错误清单。
2. 提取任务五要素：研究对象（subject + subject_type）、地域（geography）、时间窗（time_range）、交付要求（deliverables）、约束（constraints）。
3. 按判定树确定任务模式：
   - 单一事实问题、无需体系研究 → `single_query`；
   - 仅政策端/仅产业端/仅竞争端 → `single_domain`（对应 policy_research / industry_research / competition_research 工作流）；
   - 跨端但围绕特定议题 → `topic_study`；
   - 要求完整产业画像或进入评估支撑 → `full_industry_study`；
   - 要求周期性跟踪 → `monitoring`。
4. 输入携带 `requested_mode` 且与判定结果冲突时：尊重请求方指定模式，但在 task_intent.json 中记录分歧与建议。
5. 识别越界内容（技术深度评估/资本估值/人才画像/最终决策），逐项生成 collaboration_request 草案（`collaboration_contract.schema.json`），不得自行处理。
6. 缺失信息分级：阻断性缺失（无对象、无目标）→ 提出澄清问题（≤3 个，一次性提出）；非阻断缺失 → 记入 missing_inputs 并按保守口径继续。
7. 输出 `task_intent.json` 并登记到 ICA 工作区 `artifacts/tasks/<task_id>/`。
8. 状态判定：要素齐全且模式明确 → completed；带 missing_inputs 或已发协作请求 → partial；阻断性缺失未解决 → blocked。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S01",
  "status": "completed|partial|blocked",
  "task_id": "任务唯一ID（团队派发沿用，直接请求生成 ICA-YYYYMMDD-NN）",
  "mode": "single_query|single_domain|topic_study|full_industry_study|monitoring",
  "mode_rationale": "模式判定依据（一句话）",
  "subject": {"name": "", "subject_type": "industry|sub_industry|industry_chain|region|company_group|topic|other"},
  "geography": [], "time_range": {"from": "", "to": ""},
  "questions": ["拆解后的研究问题清单"],
  "deliverables": ["期望交付模板ID，如 T12"],
  "constraints": [],
  "missing_inputs": [{"field": "", "blocking": true, "question": ""}],
  "out_of_scope_requests": [{"topic": "", "collaboration_draft": {}}],
  "evidence_refs": [], "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 模式判定给出可复核依据，非拍脑袋；
- [ ] 五要素齐全或全部登记 missing_inputs，无静默忽略；
- [ ] 越界请求 100% 转化为 collaboration_draft，ICA 未越权执行；
- [ ] 澄清问题 ≤3 个且全部为阻断级；
- [ ] task_intent.json 通过 schema 自检并落盘 artifacts/tasks/。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 输入不符合 team_input schema | 返回结构化校验错误，status=blocked，列出缺失/非法字段 |
| 研究对象无法识别或不存在 | blocked + missing_inputs，不做猜测性替换 |
| requested_mode 与判定冲突 | 采用请求方模式 + 记录分歧 + 在 limitations 说明资源影响 |
| 任务含越界深度研究要求 | 边界内部分继续（partial），越界部分发 collaboration_request |
| 澄清后仍无法确定模式 | 默认降级 single_query 起步并在 next_actions 建议升级路径（须向派发方声明） |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：全程入口
- **七步环节**：R1 定义问题
- **必调框架与用法**：
  - **决策问题界定**：把「了解/研究 X 产业」改写为「为谁、支持什么决策、回答什么问题」；研究问题≠决策问题，改写不了就向派发方澄清一次。
  - 模式判定（7 类工作流路由）时同步确定五层穿透规格（哪几层必穿、哪几层声明裁剪），写入研究简报。
- **输出落点**：研究简报（决策问题陈述+模式+穿透规格），供 S02/S03 承接。
