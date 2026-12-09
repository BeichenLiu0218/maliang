---
name: ica-s08-policy-catalog
description: >
  ICA专属·S08｜产业政策名录研究（政策名录与档案研究）：建立产业政策名录与档案：按地域/层级/时间检索政策原文，登记发文机关、文号、效力级别、发布时间与实施时间，保存原文摘录，形成政策档案（policy.schema）。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S08"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S08｜产业政策名录研究（政策名录与档案研究）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：policy_research / full_industry_study W03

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
建立政策产业名录，提取政策档案元数据、有效状态及原始文件。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
政策证据、产业范围

## 3. 输出契约
policy_catalog.json；政策名录与档案

## 4. 执行流程
识别政策层级、发布部门、文号、发布日期、实施日期、有效性、适用产业和环节。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
政策原文优先；有效状态不明时标注待核验。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S08",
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
- policy_research 工作流立项后建立政策名录（W03）；
- full_industry_study 的政策端证据建设；
- 产业研究中需要政策依据支撑（补贴/准入/标准/目标）时；
- 监测模式下新政策发布告警建档。

## 12. 详细执行步骤（ICA 细化）
1. 政策域界定：按研究对象确定相关政策域（产业规划/财政补贴/税收/准入监管/技术标准/贸易/地方招商），并确定地域层级（国际组织/国家/省/市）。
2. 政策库检索：发文机关官网优先（国务院/部委/省市政府公报），政策聚合库补充；检索式含对象别名（S02 产物）×政策文种词（规划/意见/办法/通知/公告/条例）。
3. 元数据登记：标题、文号、发文机关（含联合发文全部机关）、效力级别（法律/行政法规/部门规章/规范性文件/地方性法规等）、发布日期、实施日期、失效日期（如有）。
4. 效力状态核验：in_effect / amended（关联修订文件）/ repealed（关联废止文件）/ draft（征求意见稿单独立档，严禁与正式文件混同）。
5. 原文摘录保存：核心条款原文摘录（非转述），标注条款号/章节定位符。
6. 政策谱系构建：上位法→实施办法→地方细则→配套标准的纵向谱系；同域政策的横向时间演进（上一版→本版差异要点）。
7. 建档持久化：按 `policy.schema.json` 写入 `ica/knowledge_base/policies/`（policy_id 规则 `POL-<层级>-<年份>-<seq>`）。
8. 输出 T08（政策产业名录）与 T09（政策基础档案）填充数据。
9. 边界声明：本 Skill 只做产业研究视角的政策事实建档；政策合规判定、法律效力意见不在 ICA 职责内。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S08",
  "status": "completed|partial|blocked",
  "policy_catalog": [{
    "policy_id": "POL-CN-2026-001", "title": "", "doc_number": "",
    "issuers": ["发文机关全称"], "level": "law|admin_regulation|department_rule|normative_doc|local_regulation|standard|intl",
    "effect_status": "in_effect|amended|repealed|draft", "published_at": "", "effective_at": "", "expires_at": null,
    "domain": "规划|补贴|税收|准入|标准|贸易|其他", "region": "",
    "key_excerpts": [{"clause": "", "text": "", "locator": ""}],
    "lineage": {"parent": "POL-...", "children": [], "supersedes": null},
    "evidence_refs": []
  }],
  "draft_watch": [{"title": "", "stage": "征求意见|待发布", "expected": "", "evidence_refs": []}],
  "evidence_refs": [], "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 文号/发文机关/效力级别零错误（对照原文核验）；
- [ ] draft 与正式文件物理分档，结论 never 引用 draft 作为现行政策；
- [ ] 修订/废止关联完整，无"僵尸政策"（已废止仍标 in_effect）；
- [ ] 核心条款保留原文摘录而非转述；
- [ ] 国际政策附原文语种出处，翻译件标注译源。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 找不到政策原文只有新闻转述 | 建档为 secondary_record，effect_status=pending_verification，转述来源降级标注 |
| 疑似已废止但无废止文件 | effect_status=uncertain+最后核验日期，提示使用方风险 |
| 地方政策库不可达 | unavailable 登记+上级政策替代视角，缺口写入审计报告 |
| 政策翻译歧义 | 附原文条款+两种译法并列，不做单一解释 |
| 需要法律合规意见 | 边界外——collaboration_request 至团队层（法务/政策智能体），ICA 仅提供事实档案 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层1 宏观政策
- **七步环节**：R4/R5
- **必调框架与用法**：
  - **政策工具类型学**：按工具分类（补贴/税收/配额/禁令/标准/政府采购/管制），而非按发文机构罗列。
  - **政策生命周期分类**：每条政策标注阶段与硬日期变量；政府原文 verified 优先，媒体线索须回溯原文。
- **输出落点**：政策名录（policy.schema，T08–T09），供 S09 传导分析。
