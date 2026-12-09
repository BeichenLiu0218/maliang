# ICA｜产业链智能体角色架构

## 角色边界
ICA 是 Harness 多智能体团队中的产业研究角色。团队级编排由宿主 Harness 团队层负责；ICA 仅调度自身20个专业Skills和内部工作流。

## 七层角色内部架构
1. 任务理解层：S01-S03。
2. 产业情报与证据层：S04-S07。
3. 政策研究层：S08-S09。
4. 产业研究层：S10-S13。
5. 竞争研究层：S14-S17。
6. 三端融合层：S18。
7. 知识资产、成果与质量层：S19-S20。

## 团队协作接口
- 输入：`interfaces/team_input.schema.json`
- 输出：`interfaces/team_output.schema.json`
- 协作请求：`interfaces/collaboration_contract.schema.json`
- 边界说明：`interfaces/ROLE_BOUNDARY.md`

## 核心数据流
团队派发任务 → ICA理解与规划 → 产业证据 → 政策/产业/竞争研究 → 三端融合 → 产业知识资产 → DRC HTML成果 → QA → 回传团队。

## 协作流程
当ICA发现需要其他专业角色深度介入的事项时，生成协作请求并回传Harness团队层；ICA不直接控制或启动其他角色。团队层可将其他角色结果再传回ICA，作为补充输入和待核验线索。
