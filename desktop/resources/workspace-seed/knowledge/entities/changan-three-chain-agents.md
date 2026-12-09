# 长安汽车三链智能体（产业链/人才链/资本链）安装档案

> 关联页面：[创新链智能体](changan-innovation-chain-agent.md)（四链体系的技术域成员）

## 概览

2026-11-20 用户上传总交付包 V2.0.0（zip），内含产业链/人才链/资本链三个 Codex Kit，形态与创新链同构（AGENT/USER/RULE/MEMORY + config + skills/ + workflows + knowledge + integration + evaluation）。三链已全部构建为马良可用智能体并注册进团队页面。

| 智能体 | id | Skill 数 | 工作流 | 运行时 | 技能入口 |
|---|---|---|---|---|---|
| Industry Chain Agent | `industry-chain-agent` | 20（P01–P20） | 6（IND-WF） | `agents/industry_chain_agent/` | `skills/industry-chain-agent/SKILL.md` |
| Talent Chain Agent | `talent-chain-agent` | 18（T01–T18） | 7（TAL-WF） | `agents/talent_chain_agent/` | `skills/talent-chain-agent/SKILL.md` |
| Capital Chain Agent | `capital-chain-agent` | 18（C01–C18） | 7（CAP-WF） | `agents/capital_chain_agent/` | `skills/capital-chain-agent/SKILL.md` |

原 Kit 均保存在各自 `skills/<chain>-chain-agent/references/kit/`。

## 团队注册机制（马良平台 · 2026-11-20 最终版，经实测确认）

- **两套数据源**：① 团队**页面**显示 = 实时读工作区 `agents/team.json`；② **delegate 委托列表 = 后端进程内存注册表**（控制台 API `GET /api/agents` 可查看）。两者不同步是全部问题的根源。
- **内存注册表的更新时机**：进程启动时扫描 `agents/<id>/` 身份目录（10:38 启动只认当时的目录）；**运行中新增身份目录不会被感知**——新开会话也没用，必须让后端重新加载。
- **热注册方法（免重启，2026-11-20 实测成功）**：`POST http://127.0.0.1:<本实例端口>/api/agents`，body=`{"action":"create","id":"<连字符id>","name":"...","description":"...","enabled":true,"skills":[],"knowledge_mode":"shared"}`。创建成功后：后端内存+team.json+身份目录（AGENT/BOOTSTRAP/USER/RULE/MEMORY.md 模板+memory/scheduler/websites 目录）全部自动生成并同步。
- **控制台地址**：`http://localhost:<本实例端口>`（本地 127.0.0.1 only；端口取本实例 `config.json` 的 `web_port`，**maliang=9881**，数据目录 `E:\maliang-data` 下有 config/run.log/browser_profile）。⚠️ 9876 是同机另一个马良实例的端口，写操作打到它会污染那个实例的团队注册表。
- **身份目录模板需要后处理**：平台生成的 AGENT.md 是通用空壳模板、BOOTSTRAP.md 写死"你的名字是马良"——必须覆盖为详细专业身份文件并修正名字，否则智能体失去专业人格。RULE.md 建议追加三链执行纪律（状态词表/证据/交付/确定性计算），MEMORY.md 写入业务档案索引。
- **id 目录用连字符**（industry-chain-agent），**运行时代码目录用下划线**（industry_chain_agent）。
- **subagent 工具（explore/general-purpose）与队友委托是两套机制**，不能用于验证队友委托；验证队友注册状态用 `GET /api/agents`。

## V2.0.0 关键契约（三链统一）

1. **信封**：16 字段输出信封（additionalProperties=false），`status ∈ completed / partial / blocked`。⚠️ 与创新链 V1 词表（completed/partially_completed/failed）不同，混用是 T2 测试失败根因之一。
2. **证据台账**：合法 `source_type` 共 8 种：internal / patent_office / paper / official_release / policy / standard / industry_media / demo_fixture（**没有 document**）；A–D 分级。
3. **状态区分**：TOOL_NOT_CONFIGURED / ACCESS_DENIED / DATA_NOT_FOUND / LOW_COVERAGE / DATA_CONFLICT 五态不得混淆。
4. **逻辑工具**：三链统一 10 个（probe_tool_availability / search_external_sources / parse_documents / query_authorized_internal_data / verify_claims / resolve_entities / run_deterministic_analysis / render_html_report / audit_record_id / write_audit_log），适配映射见各链 SKILL.md 第 2 节。

## 测试与构建状态（2026-11-20 定稿）

- 三链 `run_tests.py` 各 **12/12 全绿**（T1 注册完整性 / T2 单技能信封契约 / T3 三个优先工作流端到端+报告落盘 / T4 治理机制）。
- 收尾修复：P01 候选集空时 `min()` 空序列崩溃 → 预排序保护；P03 `source_type="document"` 非法 → 按 `demo://` 前缀动态选 `demo_fixture`/`internal`；产业链 T2 测试白名单 V1→V2。
- 马良适配层：三个顶层 SKILL.md（九节结构：角色接管/工具映射/执行规则/流程持久化/Skill 路由/工作流路由/知识规范/实战方法论/版本交付），统一固化 HTML 单文件交互式详细版交付铁则（落盘 `websites/` + send，对话只做导读）。

## 各链实战方法论要点（适配层第 8 节）

- **产业链**：事件驱动研判（产业事件 10 类型学）、六维覆盖审计（来源/环节/主体/事件/地域/时间）、产能四档口径纪律、布局四象限（优先进入/重点观察/合作获取/暂缓）。
- **人才链**：合规红线（合法公开源/不采敏感信息/授权边界）、身份消歧置信三档（confirmed/probable/unconfirmed）、样本偏差披露、获取三通道（引进/培养/合作借用）。
- **资本链**：金融边界（不荐股/估值区间化/专业复核标注）、金额四口径纪律、估值三纪律（区间+假设/模型适用性/敏感性分析）、主体画像三层披露。


## 2026-11-20 五智能体升级
- 用户上传优化包升级：三链 SKILL.md 替换为优化版（精简自包含 21-22 文件，含统一契约/工作流/技能 T 或 S 编号/验收测试），原 kit+适配层转入 skills-backup-20261120-153243/。
- 新增共享引擎与调度：unified-task-router（UTR 入口）、global-intelligence-engine（GIE）、opportunity-identification-engine（OIE）、strategic-opportunity-planning-agent（SOPA）、dynamic-result-composer（DRC）。详见 [五智能体系统](maliang-five-agent-system.md)。
