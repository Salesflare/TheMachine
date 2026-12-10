---
title: 分享规则
area: fleet
summary: 按Fleet和问题类型设置你的Machine可以回答的内容。选择先问我、始终或从不，并决定是否包含姓名。
covers:
code: fleet.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: 6e85b33dc1eaebf2
---
## 设置规则

决定你的Machine可以告诉Fleet什么。在**Fleet**标签页中，打开**分享**。每种问题都有一条规则：

- **先问我**：每次有问题时都先让你查看并决定。
- **始终**：你的Machine会自动回答。
- **从不**：你的Machine会拒绝回答。
- **名称**：决定回答是否可以透露对象身份，例如访客姓名，还是要隐去姓名。

它绝不会分享整封邮件，也不会透露会议内容。在你的家庭中，**问题**（例如“地毯有什么新消息吗？”）只能设为“先问我”或“从不”；只有针对某个人时才能设为**始终**：请参阅[家庭](family.md#always-for-one-person)。**对某个人来说不一样？添加例外**可以为某个人单独设置规则。

规则只能在控制面板中更改，不能通过消息更改。如果恢复后选择在没有Machine可以信任的日志的情况下运行，规则会保持为**先问我**，直到你在**备份**下选择**保留**或**放回**。工作Fleet也一样。

## 在工作Fleet中

在标准工作Fleet中，对于谁认识某人、会议背景以及由谁处理共享邮件，只能选择**始终**或**从不**。选择**始终**时，回答只会包含[Team Graph](team-graph.md)已与你的团队分享的信息，也只会提及已分享的人员。保存为**先问我**的规则会按**始终**处理。

Team Graph尚未开始分享时，谁认识某人和会议背景也会保持为**先问我**；谨慎Fleet同样如此。请参阅[Fleets](fleet.md#answered-by-itself-in-a-work-fleet)。

## 第一次有人提问时

需要你处理的问题会以待办的形式出现，并提供**分享一次**、**始终分享**、**拒绝**或**绝不分享**选项。
