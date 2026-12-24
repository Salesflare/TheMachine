---
title: Microsoft Teams
area: connections
summary: 工作或学校账号中的Teams聊天、会议聊天和会议笔记。只有经你批准后才会发送回复。
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: b60338585f792a6a
---
## 读取的内容

连接时会读取你在Teams中的一对一聊天、群聊和会议聊天，范围为最近7天；之后每隔几分钟读取新消息。约一年的较早聊天记录，以及经管理员批准后读取的频道对话，会稍后分批导入为[历史记录](history.md)，不会影响其他内容的读取。

经管理员批准后，还会读取：

- 你所在团队中的频道对话。
- 你组织的会议的转录文本。
- 如果你有Microsoft 365 Copilot许可证，还会读取Copilot生成的会议笔记和行动项。

每份转录文本或笔记都会显示在日历中的对应会议下，并标记为**来自Teams**。即使没有这些内容，会议聊天仍会显示。

机器人、应用和系统消息不会读取。

## 可以做什么

在待办来源的一对一聊天、群聊或会议聊天中回复。The Machine会起草回复，只有你查看并点击**立即发送**后，才会以你的身份在该聊天中发送。它不会发起新聊天。

它不会在频道中发帖。要回复频道对话，请点击**在Teams中打开**。

在你的Teams连接可以发送回复的聊天中，可以发送和撤回表情回应。频道消息没有回应选择器，因为该连接没有权限在频道中发送消息。

## 需要哪些权限

Microsoft会请求允许The Machine读取你的聊天和个人资料，并以你的身份发送聊天消息。这不需要管理员批准。

如果你在Teams尚不支持发送消息时就已连接，Teams卡片会显示**重新连接以发送回复。**点击**重新连接**并再次批准。重新连接前，你可以在Teams中自行发送草稿。

频道、转录文本和Copilot笔记需要你所在组织的管理员批准一次。在管理员批准前，Teams卡片会说明暂时无法读取哪些内容以及原因。

此功能仅适用于Microsoft工作或学校账号。个人账号没有可通过此方式读取的Teams聊天。

## 连接

在托管的Machine上：

1. 在控制面板中打开**连接**，然后为**Microsoft Teams**选择**聊天**，或为**Teams会议**选择**会议**。两者使用同一登录方式。
2. 点击**使用Microsoft登录**并批准请求。之后会返回控制面板。
3. 要读取频道和会议笔记，请将登录页面显示的链接发给管理员。管理员批准后，再次连接Teams。

设置过程中，设置页面也会显示**连接Microsoft Teams**。

在自己的电脑上，先[将Machine与你的账号配对](friends.md#a-machine-on-your-own-computer)，然后打开**连接**，再选择**聊天**或**会议**，选择**Microsoft Teams**或**Teams会议**，并点击**使用Microsoft登录**。此时可以读取聊天和会议聊天，但暂时无法读取频道和会议笔记。

## 移除

在控制面板中打开**连接**，选择Microsoft Teams，点击**详情**，然后选择**断开连接**。在托管的Machine上，点击**移除 ↗**前往设置页面，然后在那里点击**移除**。已导入的内容会保留。

## 在Microsoft中撤销权限

打开myapps.microsoft.com并移除The Machine。如果Outlook使用同一地址连接，也会一并断开。
