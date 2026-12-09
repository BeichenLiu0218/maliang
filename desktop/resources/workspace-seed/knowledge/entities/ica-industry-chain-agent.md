# 产业链智能体（industry-chain-agent）

> 类型：entities ｜ 创建：2026-11-23 ｜ 状态：已部署，**v4.0 模板更新后 51/51 测试绿**（同日晚用户上传优化包）
> 完整档案：`agents/industry-chain-agent/DEPLOYMENT_REPORT.md`（第 10 节=v4 更新；副本 `websites/ICA2_DEPLOYMENT_REPORT.md` 为部署初版）

## 一句话定位

Harness 多智能体团队中的**产业研究专业角色**（非总控）：任务自主、职责受限、协作开放。产业链/产业市场/政策影响/竞争者研究归它；技术深度归创新链、资本运作归资本链、人才归人才链、团队级机会筛选与最终决策归团队层（越界一律发结构化协作请求，不自行处理）。

## 部署位置（全在 Agent 自己工作区，不污染团队共享库）

| 资产 | 位置 |
|---|---|
| Agent 工作区/身份 | `agents/industry-chain-agent/`（AGENT/USER/RULE/MEMORY.md 经原生 files API 写入） |
| 专属 Skills ×21 | `agents/industry-chain-agent/skills/`（ica-main + ica-s01~s20，仅本工作区加载） |
| 角色包 | `agents/industry-chain-agent/ica/`（7 工作流 JSON + T01-T40 模板&规格 + 12 Schema + interfaces + 质量门禁 Q01-Q10 + knowledge_base/） |
| 运行时引擎 | `agents/industry-chain-agent/ica_runtime/`（schema/kb/render/workflow/team_api/harness_tools/ica/fixtures，真实可执行 Python） |
| 测试 | `python agents/industry-chain-agent/run_tests.py` → 51/51 PASS（含 v4 契约专项 T05e/f/g） |
| demo 成果 | `websites/ICA2_DEMO_T32/T40/T12/T06.html`（demo_fixture 数据，非真实情报） |

## 架构要点

- **7 类工作流**：single_query / policy_research / industry_research / competition_research / topic_research / full_industry_study（W01立项→W02情报证据→W03/04/05 政策·产业·竞争三端并行→W06 融合→W07 成果组装→W08 QA交付，覆盖 S01-S20）/ industry_monitoring。状态词表 completed/partial/blocked。
- **团队接口**：team_input（task_id/task_goal/subject 必填）、team_output（agent_role=ICA，findings 五类 kind）、collaboration_contract（to_role 由团队层解析）、ROLE_BOUNDARY.md。传输=agent_delegate 或团队注册表 API `POST/GET http://127.0.0.1:<本实例端口>/api/agents`（端口取本实例 `config.json` 的 `web_port`，maliang=9881；`ica_runtime/team_api.py` 会自动解析，勿硬编码）。
- **渲染诚实纪律**：缺数据渲染为缺口提示，不造假图（Q08）；证据必须可追溯进 HTML 证据索引表。

## v4.0 模板契约（2026-11-23 晚更新，替代旧占位符契约）

- 用户上传优化包：40 套模板全部升级出版级 v4.0（对标 Gartner/CB Insights/McKinsey/Bloomberg，原生 SVG、零 CDN）。逐文件哈希比对：仅 40 模板+README+skills registry 路径命名变化，其余 124 文件未动。
- **新契约**：T02–T39 共享通用渲染 JS，数据在页底 `<script id="report-data" type="application/json">`，schema=`{meta, hero, telemetry, bands}`，16 种区块（network/gantt/heatmap/quadrant/radar/area/bar/grouped_bar/world_hubs/chain_flow/harvey_table/filter_table/cards/bars/scope_split/timeline）；T01 独立契约（entity/scurve/momentum/value_chain/...）；T40 静态交互交付门户。
- **render.py v4**（旧版 .bak-v3）：API 不变；原生模式 `data['report_data']` 直注；兼容模式旧平铺数据自动映射；运行时追加「证据索引与口径局限」附录（v4 模板本体无证据区）；缺数据→缺口卡；未评分→置 0+未评级（不沿用模板默认 85 分）；`render_section()` 已移除。
- 成果升级：机器人 T12/T32 正式件以同一核验数据集原生重渲染（artifacts/render_v4_robotics.py）；画廊重建（gen_gallery_v4.py）；websites/templates/ 40 副本+v4 zip 更新；浏览器实测通过。备份 tmp/ICA2_pre_v4_update_20261123-180108.zip。
- 平台技能同步会把全局共享技能并入 Agent 工作区 skills_config（21 ICA 专属+10 共享=31 属正常，测试断言已改为 ICA 专属计数）。

## ⚠️ 关键契约陷阱（部署期真实踩坑）

**产业链智能体的 evidence source_type 是自带 7 类枚举**（government / company / academic / industry_association / media / database / other），**与四链 V2 Ledger 的 8 类词表（internal/patent_office/paper/official_release/policy/standard/industry_media/demo_fixture）不同**。曾因混用导致测试红，修正涉及 S07 skill、RULE.md、fixtures.py 三处。给产业链智能体写证据记录前先查 `ica/05_schemas/evidence.schema.json`。

## 注册方式备忘

部署前该 Agent 已从 team.json 掉线且身份文件缺失（memory db 被后端进程锁定 → create API 报 workspace must be empty）。解法：**team.json 原生重注册 + `/api/agents` update 验证**，memory 向量库原样保留（历史记忆未破坏）。四核心文件用 files API（GET 取 revision → PUT 带乐观锁写入）。

## 待办

- 可复用备份 zip：在有 shell 的会话运行 `python tmp/gen_report.py` 即生成（排除 memory/db/pycache）。
- 真实产业研究：接入检索工具后由 ICA 会话执行（当前验证产物均为 demo_fixture）。
- 专利/论文/商业数据库未接入（TOOL_NOT_CONFIGURED 降级）。

## 关联

- [三链智能体](changan-three-chain-agents.md)（旧版产业链运行时 `agents/industry_chain_agent/` 仍在，ica/ 角色包是身份工作区内的新架构，二者勿混淆）
- [创新链智能体](ica-legacy-innovation-chain-agent.md)（同期安装的创新链角色；创新链与产业链同用 ICA 缩写，注意区分）
- [五智能体系统](maliang-five-agent-system.md)
