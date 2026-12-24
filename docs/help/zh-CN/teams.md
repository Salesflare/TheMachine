---
title: Microsoft Teams
area: connections
summary: 工作或学校账号中的Teams聊天、会议聊天和会议笔记。只有你批准后才会发送回复。
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 1bff400d8ba71d9c
---
## 会读取哪些内容

连接时会读取你在Teams中的1:1聊天、群聊和会议聊天，范围为最近7天；之后每隔几分钟读取新消息。大约一年的旧聊天记录，以及经管理员批准的频道对话，会在之后分批作为[历史记录](history.md)导入，不会影响其他内容的处理。

经管理员批准后，还会读取：

- 你所在团队中的频道对话。
- 你组织的会议的文字记录。
- 你有Microsoft 365 Copilot许可证时，Copilot生成的会议笔记和待办事项。

每份文字记录或笔记都会添加到日历中对应的会议，并标记为**来自Teams**。没有这些内容时，会议聊天仍会保留。

不会读取机器人、应用和系统消息。

## 可以执行哪些操作

可以在待办事项来源的1:1聊天、群聊或会议聊天中回复。The Machine会起草回复，只有你查看并点击**立即发送**后，才会以你的身份发送到该聊天中。它不会发起新聊天。

不能在频道中发帖。要回复频道对话，请点击**在Teams中打开**。

在Teams连接可以发送回复的聊天中，可以发送和撤回应。在频道消息中不会显示回应选择器，因为此连接没有在频道中发送消息的权限。

## 需要哪些权限

Microsoft会请求允许The Machine读取你的聊天和个人资料，并以你的身份发送聊天消息。这不需要管理员批准。

如果你在Teams获得发送权限之前就已连接，卡片会显示**重新连接以发送回复。**点击**重新连接**，再次批准即可。在此之前，你可以在Teams中手动发送草稿。

频道、文字记录和Copilot笔记需要你所在组织的管理员批准一次。在管理员批准之前，Teams卡片会说明目前无法读取哪些内容以及原因。

此功能仅适用于工作或学校Microsoft账号。个人账号没有可通过此方式读取的Teams聊天。

## 连接

在托管的Machine上：

1. 在控制面板中打开**连接**，然后为**Microsoft Teams**选择**聊天**，或为**Teams会议**选择**会议**。两者使用同一个登录方式。
2. 点击**使用Microsoft登录**并批准。随后会返回控制面板。
3. 如需读取频道和会议笔记，请将登录页面显示的链接发给管理员。管理员批准后，再次连接Teams。

设置过程中，设置页面也会显示**连接Microsoft Teams**。

在自己的电脑上，如果已[与账号配对](friends.md#a-machine-on-your-own-computer)：打开**连接**，然后选择**聊天**或**会议**，再选择**Microsoft Teams**或**Teams会议**，并点击**使用Microsoft登录**。此时可以读取聊天和会议聊天。目前无法读取频道和会议笔记。

## 移除连接

在控制面板中打开**连接**，选择Microsoft Teams，然后打开**详情**并点击**断开连接**。已导入的内容会保留。

## 在Microsoft中撤销权限

打开myapps.microsoft.com并移除The Machine。如果Outlook使用同一地址连接，也会一并断开。
