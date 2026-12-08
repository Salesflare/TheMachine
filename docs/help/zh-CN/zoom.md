---
title: Zoom
area: connections
summary: AI Companion生成的会议摘要和文字记录，以及你自己的笔记。它只读取数据。
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 2827abc29672d027
---
## 会读取哪些内容

你主持的每场Zoom会议的AI Companion摘要，以及Zoom提供的文字记录：连接时最近7天的内容，之后新增的内容也会读取。它还会读取你的Zoom姓名和邮箱，以识别哪些会议由你主持。

要读取摘要，你需要付费版Zoom套餐、在会议期间开启AI Companion，并且会议未使用端到端加密。

如果会议由其他人主持，Zoom会将你的AI笔记（My Notes）保存在你自己的Zoom账号中。只要你的Zoom登录授权允许读取My Notes，你的Machine就会读取日历中Zoom会议的笔记，即使会议由其他公司主持也一样。

笔记准备好后，Zoom也会给你发邮件。确认邮件确实来自Zoom且包含摘要后，在Zoom自己的副本同步过来之前，会议中会显示邮件里的摘要。如果邮件中只有链接，会议中会显示**Zoom中的笔记**，点击后会在Zoom中打开笔记。

## 会如何处理这些内容

每份摘要都会与日历中的对应会议匹配。摘要会显示在该会议的**笔记**中，文字记录会显示在**文字记录**中，并标记为**来自Zoom**，与您添加的其他内容并列。你的Machine会根据属于你的后续步骤创建待办。你发送之前，任何内容都不会发出去。

## 能做什么

它只会读取你自己的会议内容，不会在Zoom中创建、更改或删除任何内容。你的Zoom登录信息会保留在你的Machine上。

## 连接

在托管的Machine上：

1. 打开设置页面app.themachine.computer/setup，然后前往**更多来源**。
2. 打开Zoom，选择工作或个人账号，然后点击**连接Zoom**。
3. 登录Zoom，并授权The Machine（由Salesflare制作）。

也可以在控制面板中依次打开**连接**、**会议**，选择Zoom，然后点击**使用Zoom登录**。完成后，你会回到控制面板。

在自己的电脑上，[与账号配对](friends.md#a-machine-on-your-own-computer)后，打开**连接**，再打开**会议**，选择Zoom，然后点击**使用Zoom登录**。

## 移除

- 在控制面板中打开**连接**，选择Zoom，点击**详情**，然后点击**断开连接**。它会停止读取，已读取的内容会保留。
- 如果使用托管的Machine，也可以在设置页面中点击它旁边的**移除**。

## 在Zoom中卸载

登录marketplace.zoom.us，打开“管理”，再打开“已添加的应用”，然后移除The Machine。它将无法再读取任何内容。已读取的内容会继续保留在你的Machine上，直到你将其删除：请参阅[取消并删除](cancel-and-delete.md)。
