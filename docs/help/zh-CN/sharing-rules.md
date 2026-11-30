---
title: 分享规则
area: fleet
summary: 按Fleet和问题类型设置你的Machine可以回答什么。可设为先问我、始终或从不，并决定是否分享名称。
covers:
code: fleet.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: 57adaf97ca0e2c9f
---
## 设置规则

决定你的Machine向Fleet透露什么。在**Fleet**标签页中，打开**分享**。每种问题都有一条规则：

- **先问我**：每次有人提问，你都可以查看并决定。
- **始终**：你的Machine会自行回答。
- **从不**：你的Machine会拒绝回答。
- **名称**：决定回答中能否提及身份信息，例如访客姓名，或是否省略姓名。

你的Machine绝不会分享整封邮件或会议内容。在你的家庭Fleet中，**问题**（例如“地毯有什么新消息吗？”）只能设为先问我或从不；只有针对某个人时，才能设为**始终**。详情请参阅[家庭](family.md#always-for-one-person)。**对某个人来说不一样？添加例外**可以为某个人单独设置规则。

规则只能在控制面板中更改，不能通过消息更改。恢复后，如果没有你的Machine可以信任的日志，那么规则会保持为**先问我**，直到你在**备份**下选择**保留**或**放回**。工作Fleet也一样。

## 在工作Fleet中

在标准工作Fleet中，“谁认识某人”“会议背景”和“谁处理共享邮件”这几类问题只能设为**始终**或**从不**。设为**始终**时，回答只会使用[Team Graph](team-graph.md)已经与团队分享的信息，提及的也只会是已分享的人员。保存为**先问我**的规则会按**始终**处理。

如果Team Graph尚未开始分享，“谁认识某人”和“会议背景”也会保留为**先问我**。谨慎Fleet同样如此。详情请参阅[Fleets](fleet.md#answered-by-itself-in-a-work-fleet)。

## 第一次有人提问时

需要你处理的问题会以待办的形式出现，并提供**分享一次**、**始终分享**、**拒绝**或**绝不分享**选项。
