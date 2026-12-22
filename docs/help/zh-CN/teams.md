---
title: Microsoft Teams
area: connections
summary: 工作或学校账号的Teams聊天、会议聊天和会议记录。只有你批准后才会回复。
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: ed251e9c4aa37cfd
---
## 它会读取什么

连接时，它会读取你在Teams中的一对一聊天、群聊和会议聊天中最近7天的消息，之后每隔几分钟读取新消息。大约一年的较早聊天记录，以及经管理员批准的频道对话，会稍后分批作为[历史记录](history.md)导入，不会影响其他内容的处理。

经管理员批准后，它还会读取：

- 你所在团队中的频道对话。
- 你组织的会议的文字记录。
- 你有Microsoft 365 Copilot许可证时，Copilot生成的会议记录和行动项。

每份文字记录或会议记录都会显示在日历中对应的会议下，并标记为**来自Teams**。即使没有这些内容，会议聊天仍会显示。

机器人、应用和系统消息不会导入。

## 它能做什么

在待办来源的一对一聊天、群聊或会议聊天中回复。The Machine会起草回复，只有你审核并点击**立即发送**后，才会以你的身份在该聊天中发送。它不会发起新聊天。

它不会在频道中发帖。要回复频道对话，请点击**在Teams中打开**。

在Teams连接可以发送回复的聊天中发送和撤回回应。频道消息没有回应选择器，因为该连接没有权限在频道中发送消息。

## 它需要哪些权限

Microsoft会请求允许The Machine读取你的聊天和个人资料，并以你的身份发送聊天消息。这不需要管理员批准。

如果你在Teams连接尚不能发送消息时就已连接，卡片会显示**重新连接以发送回复。**点击**重新连接**并再次批准。完成前，你可以在Teams中发送草稿。

频道、文字记录和Copilot会议记录需要组织管理员批准一次。在此之前，Teams卡片会说明目前无法读取哪些内容以及原因。

它仅适用于工作或学校Microsoft账号。个人账号没有可通过此方式读取的Teams聊天。

## 连接

使用托管的Machine时：

1. 在仪表板中打开**连接**，然后选择**Microsoft Teams**下的**聊天**，或选择**Teams会议**下的**会议**。这两个选项使用相同的登录方式。
2. 点击**使用Microsoft登录**并批准请求。随后会返回仪表板。
3. 要读取频道和会议记录，请将登录页面显示的链接发给管理员。管理员批准后，再次连接Teams。

设置期间，设置页面也会显示**连接Microsoft Teams**。

在自己的电脑上，[与账号配对](friends.md#a-machine-on-your-own-computer)后，打开**连接**，再打开**聊天**或**会议**，选择**Microsoft Teams**或**Teams会议**，然后点击**使用Microsoft登录**。在这里，它会读取你的聊天和会议聊天。目前无法读取频道和会议记录。

## 移除连接

在仪表板中打开**连接**，选择Microsoft Teams，然后依次点击**详情**和**断开连接**。已导入的内容会保留。

## 在Microsoft中撤销权限

打开myapps.microsoft.com并移除The Machine。如果Outlook使用同一地址连接，也会一并断开。
