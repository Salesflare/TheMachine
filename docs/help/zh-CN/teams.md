---
title: Microsoft Teams
area: connections
summary: 工作或学校账号中的Teams聊天、会议聊天和会议笔记。只有经你批准后才会回复。
covers: connector:teams
code: connectors/teams.py, teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 3fddcd89a70e6d15
---
## 会读取哪些内容

连接时会读取你在Teams中的1:1聊天、群聊和会议聊天，读取最近7天的消息；之后每隔几分钟读取新消息。大约一年的旧聊天记录，以及经管理员批准的频道对话，之后会分批作为[历史记录](history.md)导入，不会影响其他内容的处理。

经管理员批准后，还会读取：

- 你所在团队中的频道对话。
- 你组织的会议的转录稿。
- 你拥有Microsoft 365 Copilot许可证时，Copilot生成的会议笔记和待办事项。

每份转录稿或笔记都会放在日历中对应的会议下，并标记为**来自Teams**。即使没有这些内容，会议聊天仍会显示。

不会读取机器人、应用和系统消息。

## 可以做什么

可以在待办事项来源对应的1:1聊天、群聊或会议聊天中回复。你的Machine会起草回复，只有在你查看并点击**立即发送**后，才会以你的身份在该聊天中发送。不会新建聊天。

不会在频道中发帖。要回复频道对话，请点击**在Teams中打开**。

在你的Teams连接可以发送回复的聊天中，可以发送或取消回应。频道消息没有回应选择器，因为该连接没有在频道中发送消息的权限。

## 需要哪些权限

Microsoft会请求允许你的Machine读取聊天和个人资料，并以你的身份发送聊天消息。这不需要管理员批准。

如果你在Teams支持发送消息前就已连接，Teams卡片会显示**重新连接以发送回复。**点击**重新连接**并再次批准。在此之前，你可以保留草稿，然后在Teams中手动发送。

频道、转录稿和Copilot笔记需要组织管理员批准一次。在管理员批准前，Teams卡片会说明暂时无法读取哪些内容以及原因。

仅支持工作或学校Microsoft账号。个人账号没有可通过这种方式读取的Teams聊天。

## 连接

使用托管的Machine时：

1. 在控制面板中打开**连接**，然后选择**Microsoft Teams**下的**聊天**，或选择**Teams会议**下的**会议**。两者使用同一个登录账号。
2. 点击**使用Microsoft登录**并批准请求。随后会返回控制面板。
3. 如需读取频道和会议笔记，请将登录页面显示的链接发给管理员。管理员批准后，再次连接Teams。

设置过程中，设置页面也会显示**连接Microsoft Teams**。

在自己的电脑上使用时，先[将Machine与你的账号配对](friends.md#a-machine-on-your-own-computer)，然后打开**连接**，再选择**聊天**或**会议**，选择**Microsoft Teams**或**Teams会议**，并点击**使用Microsoft登录**。这样可以读取聊天和会议聊天。暂时无法读取频道和会议笔记。

## 移除连接

在控制面板中打开**连接**，选择Microsoft Teams，点击**详情**，再点击**断开连接**。已经导入的内容会保留。

## 在Microsoft中撤销权限

打开myapps.microsoft.com并移除The Machine。如果Outlook使用同一个地址连接，也会一并断开。
