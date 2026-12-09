# 长安汽车资本链智能体 Codex构建包 v1.0.0

本包用于在Codex中构建企业级资本链智能体，采用平台中立的Agent + Skills + Tools + Knowledge架构。

## 目录
- `AGENT.md`：智能体职责、规划与输出规范
- `USER.md`：业务上下文
- `RULE.md`：执行与合规规则
- `MEMORY.md`：长期业务记忆治理
- `skills/`：12个专业Skills，每个含说明、Schema、示例和测试
- `workflows/`：端到端工作流
- `architecture/`：逻辑架构
- `integration/`：平台适配和工具契约
- `knowledge/`：方法与数据治理规范
- `evaluation/`：质量指标与测试场景
- `implementation/`：Codex实施计划和待确认事项

## 使用
解压后将整个目录放入Codex工作区，先让Codex读取`CODEX_BUILD_INSTRUCTIONS.md`，再按BUILD_PLAN实施。

## 重要说明
本包提供专业规范和工程构建蓝图，不代表已连接企业内部系统或外部数据源。真实部署需按目标平台适配工具接口、鉴权和数据权限。
