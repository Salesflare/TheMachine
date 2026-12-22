---
title: 分享规则
area: fleet
summary: 按Fleet和问题类型设置你的Machine可以回答什么。选择先问我、始终或从不，还可以设置是否分享姓名。
covers:
code: machine/fleet/core.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: c280dbcaca274aa8
---
## 设置规则

决定你的Machine向Fleet透露什么。在**Fleet**标签页中打开**分享**。每类问题都有一条规则：

- **先问我**：每次有人提问，你都会看到问题并作出决定。
- **始终**：你的Machine会自动回答。
- **从不**：你的Machine会拒绝回答。
- **名称**：设置回答中是否可以提及具体人物，例如访客姓名，还是要隐去姓名。

你的Machine不会分享整封邮件，也不会透露会议内容。在家庭中，**问题**（例如“地毯有什么新消息吗？”）只能设为先问我或从不；对每个人也可以单独设为**始终**：请参阅[家庭](family.md#always-for-one-person)。如果对某个人要使用不同规则，点击**对某个人来说不一样？添加例外**，为这个人设置规则。

规则只能在控制面板中更改，不能通过消息更改。恢复后，如果你选择在Machine无法信任日志的情况下继续运行，规则会保持为**先问我**，直到你在**备份**中选择**保留**或**放回**。工作Fleet中也一样。

## 在工作Fleet中

在标准工作Fleet中，关于谁认识某人、会议背景和谁负责处理共享邮件的规则只有**始终**和**从不**两种。设为**始终**时，回答只会使用[Team Graph](team-graph.md)已向团队共享的信息，姓名也只会包含已共享的人员。保存为**先问我**的规则会按**始终**处理。

如果Team Graph尚未共享信息，关于谁认识某人和会议背景的规则仍会设为**先问我**。谨慎型Fleet也一样。请参阅[Fleets](fleet.md#answered-by-itself-in-a-work-fleet)。

## 第一次有人提问

需要你处理的问题会作为待办发来，你可以选择**分享一次**、**始终分享**、**拒绝**或**绝不分享**。
