---
name: ica-s02-scope-definition
description: >
  ICA专属·S02｜产业对象识别与分类（研究对象与边界定义）：识别并分类产业研究对象（产业/细分行业/产业链/区域/企业群/专题），定义研究边界、纳入排除口径与相邻领域，说明口径选择对结论的影响，防止范围蔓延。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S02"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S02｜产业对象识别与分类（研究对象与边界定义）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：全部工作流（立项阶段）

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
建立产业研究对象、分类口径、产业链边界、地域和时间范围。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
task_intent.json、用户补充

## 3. 输出契约
research_scope.json；对象识别卡、边界说明书

## 4. 执行流程
定义纳入/排除范围；列出产品技术、上中下游、地域、时间、统计口径；记录边界争议。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
边界可复核；口径冲突显式列出。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S02",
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
- S01 完成任务判定后、研究立项前，需要固化研究对象与口径时；
- 研究对象名称存在多义、中英文差异、母子/品牌混淆时；
- 研究过程中发现口径需要拓宽/收窄（须经任务方确认）时；
- 监测工作流需要定义监测对象边界时。

## 12. 详细执行步骤（ICA 细化）
1. 名称规范化：确定法定/标准名称、英文名、常用别名与缩写，标注首选引用名。
2. 按 subject_type 分类并说明分类依据（对照 `entity.schema.json` 的实体类型词表）。
3. 定义核心产品/服务范围：列出构成该产业的核心产品与服务（这是"是什么"的正面清单）。
4. 划定排除清单：明确相邻但不纳入的领域，逐项给出排除理由（防止范围蔓延与结论污染）。
5. 选择产业分类标准并记录版本号（如 GB/T 4754-2017、NAICS 2022、GICS、公司战略口径），多标准冲突时说明取舍。
6. 口径敏感性分析：给出宽口径与窄口径两个变体，说明各自对市场规模、竞争者集合、政策适用范围的影响方向。
7. 与 S05 共享实体消歧结果：对象若涉及企业群，须先经实体消歧再定边界。
8. 输出 `scope_definition.json` 并生成 T01（研究对象识别卡）/T02（边界说明书）填充数据。
9. 口径变更管理：研究中变更口径必须留痕（变更前/后/理由/影响），重大变更回问任务方确认。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S02",
  "status": "completed|partial|blocked",
  "subject_canonical": "标准名称",
  "aliases": [{"name": "", "lang": "", "type": "abbr|former|brand|translation"}],
  "subject_type": "",
  "classification_standard": {"name": "", "version": "", "code": ""},
  "in_scope": ["核心产品/服务正面清单"],
  "out_of_scope": [{"item": "", "reason": ""}],
  "adjacent_domains": [{"item": "", "relation": ""}],
  "caliber_variants": [{"name": "wide|narrow", "definition": "", "impact": ""}],
  "scope_changes": [{"date": "", "from": "", "to": "", "reason": "", "approved_by": ""}],
  "evidence_refs": [], "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 分类标准带名称+版本+编码，可复核；
- [ ] 排除清单每项有理由，不存在"隐含排除"；
- [ ] 至少提供宽/窄两种口径并说明结论影响方向；
- [ ] 别名与消歧结果与实体库（S05）一致，无孤儿别名；
- [ ] 口径变更 100% 留痕。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 对象不存在或无法核验 | blocked，报告核验过程与来源缺口，不虚构对象 |
| 同名多对象（如"固态电池"既指技术也指产业） | 列出全部候选含义 + 请任务方澄清，默认采用产业含义并声明 |
| 对象过宽（如"新能源"） | 不拒绝，给出 2-3 个可行的收窄方案供选择，partial 状态待确认 |
| 分类标准互相冲突 | 采用任务方指定标准或最权威标准，冲突写入 limitations |
| 研究中途必须变更口径 | 影响小→留痕继续；影响大→暂停并回问（Q01 范围一致性门禁） |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：全程入口
- **七步环节**：R1 定义问题
- **必调框架与用法**：
  - **MECE 范围划分**：地域/时间/口径/排除四定，边界不重不漏；替代链与互补链是否纳入须显式决定。
  - 范围即穿透前提：scope 中写明本次五层穿透的层组合与裁剪理由（供 S20 Q11 对照）。
- **输出落点**：scope 契约（含穿透层组合声明）。
