# 平台适配说明

## 当前已知信息
从用户提供的构建界面截图可确认存在以下核心文件入口：
- `AGENT.md`
- `USER.md`
- `RULE.md`
- `MEMORY.md`

界面展示了 `default / AGENT.md` 一类文件路径/编辑入口。

## 尚未确认的信息
目前未确认：
- Skill 的准确目录约定和发现机制；
- Skill 文件是否要求 YAML frontmatter；
- Skill 如何声明工具；
- 工具调用的函数签名和权限模型；
- 多 Skill 编排是否由平台原生支持；
- 记忆文件如何读写、何时加载；
- 核心文件的最大长度和编码要求；
- Agent 发布、运行和调试 API。

## Codex 必须执行的适配动作
1. 在现有平台/仓库中检查 Skill 示例和官方接口。
2. 优先遵循平台原生格式。
3. 将本包的 Skill 内容映射到平台要求的文件格式，不丢失业务规则。
4. 如平台不支持原生多 Skill 调度，先实现外部 orchestrator 或受控路由层。
5. 将工具调用封装为 Adapter，避免业务 Skill 直接绑定平台专有 API。
6. 记录实际确认的配置方式到 `PLATFORM_DISCOVERY.md`。
7. 对未知项提出具体问题，不得自行假设并宣称已接通。

## 推荐映射
- `AGENT.md`：主智能体系统设定。
- `USER.md`：用户交互和默认业务语境。
- `RULE.md`：安全、证据、质量和执行规则。
- `MEMORY.md`：记忆治理规则。
- `skills/*/SKILL.md`：专业技能定义（需按平台实际发现机制适配）。
- `knowledge/*`：知识文件或检索知识库。
- `workflows/*`：多 Skill 编排模板。
