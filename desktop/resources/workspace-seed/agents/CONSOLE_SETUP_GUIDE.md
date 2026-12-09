# 三链智能体委托排障指南（2026-11-20 v3 终版 · 注册已完成）

> ⚡ **终版机制（2026-11-20 晚，实测确认）**：delegate 委托列表 = **平台后端进程内存注册表**（`GET http://127.0.0.1:<本实例端口>/api/agents` 可查；端口从本实例 `config.json` 的 `web_port` 读取，maliang = **9881**，勿用其他实例的端口）；团队页面显示 = 实时读工作区 `agents/team.json`。**两套数据源**。后端进程只在启动时扫描一次 `agents/<id>/` 身份目录，运行中新增不感知——**新开会话无效**（v2 的"新开会话转交"方案已被实测证伪）。

## 当前状态：三链已全部注册完成，无需再操作

2026-11-20 晚已通过 API 热注册将三链写入后端内存注册表，并完成身份目录精装修（详细身份文件/正确名字/三链执行纪律/业务记忆）。若未来委托再次报错（如平台重启后注册丢失、或需新增智能体），按下面方案处理。

## 方案一：API 热注册（免重启，实测成功）

`POST http://127.0.0.1:<本实例端口>/api/agents`（maliang 当前为 9881；`ica_runtime/team_api.py` 的 `_resolve_backend()` 会按 `ICA_BACKEND` → `MALIANG_WEB_PORT`/`WEB_PORT` → `config.json` 的 `web_port` 顺序自动解析，脚本化调用直接用它，不要硬编码端口），body 示例：

```json
{"action":"create","id":"industry-chain-agent","name":"Industry Chain Agent","description":"（见下文配置包）","enabled":true,"skills":[],"knowledge_mode":"shared"}
```

- 成功后后端自动：加入内存注册表 + 生成身份目录（AGENT/BOOTSTRAP/USER/RULE/MEMORY.md 模板 + memory/scheduler/websites 目录）+ 同步 team.json
- ⚠️ 控制台 UI「创建智能体」按钮实测点击无效（原因不明），直接调 API 即可
- ⚠️ 平台模板必须后处理：AGENT.md 是空壳、BOOTSTRAP.md 写死"你的名字是马良"——用 `agents/_bak_*` 备份中的详细身份文件覆盖，并修正名字、追加三链执行纪律、写入业务记忆
- 各智能体的名称与职责描述见下文配置包

## 方案二：重启平台进程（备选，一般无需）

重启马良平台后，启动扫描会自动收录 `agents/<id>/` 身份目录。会中断当前会话，热注册可用时优先方案一。

## 附：控制台 UI 手动流程（备用参考；实测按钮点击无效，优先 API）

1. 控制台 → **智能体团队** → **创建智能体**
2. 填写名称与职责描述（见下文各智能体配置包）
3. **能力绑定**：取消"全部继承"，仅勾选指定技能（见各配置包）
4. **核心文件四件套**：AGENT / USER / RULE / MEMORY.md 按指定文件内容配置
5. 保存后**新开会话**测试委托

## Industry Chain Agent（产业链）

- **ID 建议**：`industry-chain-agent`
- **名称**：Industry Chain Agent
- **职责描述**（直接粘贴）：
  长安汽车产业链智能体（Industry Chain Agent）：围绕企业产品、技术与产业布局，提供产业链全景构建、关键主体与关系识别、供需与竞争格局分析、价值分布分析、风险与进入条件评估、产业布局与生态协同建议六类研究能力。适用场景：产业链拆解与图谱、供应商/竞争者/合作方画像、供需与利润池分析、断链风险与进入壁垒评估、进入/退出/协同环节选择、产业动态跟踪。输出结构化研究报告与可追溯证据台账；所有事实均有来源，未接入的工具显式返回 TOOL_NOT_CONFIGURED，不伪造数据。
- **能力绑定**：仅启用技能 `industry-chain-agent`
- **核心文件**：
  - AGENT.md ← `agents/industry-chain-agent/AGENT.md`（马良适配版身份文件）
  - USER.md ← `skills/industry-chain-agent/references/kit/USER.md`
  - RULE.md ← `skills/industry-chain-agent/references/kit/RULE.md`
  - MEMORY.md ← `skills/industry-chain-agent/references/kit/MEMORY.md`

## Talent Chain Agent（人才链）

- **ID 建议**：`talent-chain-agent`
- **名称**：Talent Chain Agent
- **职责描述**（直接粘贴）：
  长安汽车人才链智能体（Talent Chain Agent）：围绕企业战略、产品技术路线和关键项目，提供人才需求与能力缺口识别、授权范围内内部人才盘点、合法公开来源外部人才地图、专业团队与人才流动识别、人才供需缺口分析、培养引进合作与组织能力建设建议六类研究能力。适用场景：人才需求推导、内部人才盘点、外部人才地图、专业团队画像、人才流动监测、引进/培养/合作方案。遵守隐私与劳动合规边界；输出结构化研究报告与可追溯证据台账，未接入的工具显式返回 TOOL_NOT_CONFIGURED，不伪造数据。
- **能力绑定**：仅启用技能 `talent-chain-agent`
- **核心文件**：
  - AGENT.md ← `agents/talent-chain-agent/AGENT.md`
  - USER.md ← `skills/talent-chain-agent/references/kit/USER.md`
  - RULE.md ← `skills/talent-chain-agent/references/kit/RULE.md`
  - MEMORY.md ← `skills/talent-chain-agent/references/kit/MEMORY.md`

## Capital Chain Agent（资本链）

- **ID 建议**：`capital-chain-agent`
- **名称**：Capital Chain Agent
- **职责描述**（直接粘贴）：
  长安汽车资本链智能体（Capital Chain Agent）：围绕企业技术创新和产业发展，提供资本需求与融资时机识别、资金政策与资本市场机会解读、投资标的与资本主体发现、尽调与估值分析、组合与风险回报分析、资本配置与运作建议六类研究能力。适用场景：融资/投资/估值/IPO/并购/定增/发债情报、投资标的画像、资本主体发现、估值与可行性分析、资本配置方案、资本流向跟踪。输出结构化研究报告与可追溯证据台账；不提供个性化荐股，未接入的工具显式返回 TOOL_NOT_CONFIGURED，不伪造数据。
- **能力绑定**：仅启用技能 `capital-chain-agent`
- **核心文件**：
  - AGENT.md ← `agents/capital-chain-agent/AGENT.md`
  - USER.md ← `skills/capital-chain-agent/references/kit/USER.md`
  - RULE.md ← `skills/capital-chain-agent/references/kit/RULE.md`
  - MEMORY.md ← `skills/capital-chain-agent/references/kit/MEMORY.md`

## 注册后验证清单

1. `GET http://127.0.0.1:<本实例端口>/api/agents` 返回全部 5 个智能体（maliang + 创新链 + 三链，enabled）
2. 团队页面显示全部成员（实时读 team.json）
3. 直接在当前会话发起委托测试（小任务即可，如"自检身份"）——热注册实时生效，**无需新开会话**
4. 委托报错消失、三链各自回话 → delegate 链路打通
5. 四链融合综合报告可按「马良汇总 + 各链 delegate」模式跑通

## 备注

- 注册机制详情与热注册参数见知识库 `knowledge/entities/changan-three-chain-agents.md`；身份备份保留在 `agents/_bak_*` 与 `team.json.bak`。
- 各智能体的深度执行层（20/18/18 Skill 运行时）在工作区 `agents/<chain>_agent/`（下划线目录），测试均 12/12 全绿，委托打通后即可承接结构化研究任务。
