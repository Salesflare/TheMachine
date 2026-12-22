---
title: Zoom
area: connections
summary: 读取你主持的会议的AI Companion摘要和文字记录，以及你自己的My Notes。仅读取。
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 97c39c353b9563fb
---
## 读取的内容

你主持的每场Zoom会议的AI Companion摘要，以及Zoom提供的文字记录：连接时读取最近7天的记录，此后读取新生成的记录。还会读取你的Zoom姓名和邮箱地址，以确认会议属于谁。

摘要需要付费Zoom套餐、会议期间开启AI Companion，并且会议未启用端到端加密。

如果会议由其他人主持，Zoom会将你的AI笔记（My Notes）保存在你自己的Zoom账号中。只要你的Zoom登录授权读取My Notes，你的Machine就会读取日历中Zoom会议的这些笔记，即使会议由其他公司主持也一样。

笔记准备好后，Zoom也会给你发邮件。邮件经过验证，确认确实来自Zoom且包含摘要后，会议会显示邮件中的摘要，直到Zoom中的副本同步过来。如果邮件中只有链接，会议会显示**Zoom中的笔记**，点击后会在Zoom中打开。

## 如何使用这些内容

每份摘要都会与日历中的对应会议匹配。摘要会显示在该会议的**笔记**中，文字记录会显示在**文字记录**中，并标记为**来自Zoom**，与添加的其他内容并列。你的Machine会根据属于你的后续步骤创建待办。除非你发送内容，否则不会发送任何内容。

## 可以执行的操作

它只会读取你自己的会议，不会在Zoom中创建、修改或删除任何内容。你的Zoom登录信息会保留在你的Machine上。

## 连接

在托管的Machine上：

1. 打开设置页面 app.themachine.computer/setup，然后前往**更多来源**。
2. 打开Zoom，选择工作或个人，然后点击**连接Zoom**。
3. 登录Zoom，并授权The Machine（由Salesflare开发）。

也可以在控制面板中依次选择**连接**、**会议**，再选择Zoom并点击**使用Zoom登录**。完成后会返回控制面板。

在自己的电脑上，与账号[配对](friends.md#a-machine-on-your-own-computer)后，打开**连接**，再打开**会议**，选择Zoom并点击**使用Zoom登录**。

现有的Maton连接会继续使用。打开该连接，然后点击**使用Zoom登录**。请使用同一个Zoom账号，以保留历史记录和设置。

## 移除

- 在控制面板中打开**连接**，选择Zoom，依次点击**详情**和**断开连接**。之后将停止读取，已导入的内容会保留。
- 在托管的Machine上，也可以在设置页面中点击旁边的**移除**。

## 在Zoom中卸载

登录marketplace.zoom.us，打开**管理**，再打开**已添加的应用**，然后移除The Machine。之后它将无法读取任何内容。已导入的内容会保留在你的Machine上，直到你将其删除。请参阅[取消和删除](cancel-and-delete.md)。
