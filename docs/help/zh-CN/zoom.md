---
title: Zoom
area: connections
summary: AI Companion生成的会议摘要和文字记录，适用于你主持的会议；还包括你自己的My Notes。它只读取内容。
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 9d19950677f8f5c8
---
## 它会读取什么

你主持的每场Zoom会议的AI Companion摘要，以及Zoom提供的文字记录：连接时读取最近7天的内容，之后读取新内容。它还会读取你的Zoom姓名和邮箱，以确认这些会议属于谁。

生成摘要需要付费Zoom套餐、会议期间开启AI Companion，并且未启用端到端加密。

对于由其他人主持的会议，Zoom会将你的AI笔记（My Notes）保存在你自己的Zoom账号中。只要你登录Zoom时允许读取My Notes，你的Machine就会读取日历中Zoom会议的笔记，即使会议由其他公司主持也一样。

笔记准备好后，Zoom还会给你发邮件。如果确认邮件确实来自Zoom，并且邮件中包含摘要，会议页面就会显示这份摘要，直到Zoom上的副本同步过来。如果邮件中只有链接，会议页面就会显示**Zoom中的笔记**，点击后可在Zoom中打开。

## 它会如何处理这些内容

每份摘要都会与日历中的相应会议匹配。摘要会显示在该会议的**笔记**中，文字记录会显示在**文字记录**中，并标记为**来自Zoom**，与其他你添加的内容并列。你的Machine会根据属于你的后续步骤创建待办。除非你主动发送，否则不会发送任何内容。

## 它能做什么

它只会读取你自己的会议内容，不会在Zoom中创建、更改或删除任何内容。你的Zoom登录信息会保留在你的Machine上。

## 连接

在托管的Machine上：

1. 打开设置页面app.themachine.computer/setup，然后进入**更多来源**。
2. 打开Zoom，选择工作或个人账号，然后点击**连接Zoom**。
3. 登录Zoom，并允许The Machine（由Salesflare开发）访问。

也可以在控制台中依次点击**连接**、**会议**，选择Zoom，然后点击**使用Zoom登录**。完成后，你会返回控制台。

在自己的电脑上，先[将其与你的账号配对](friends.md#a-machine-on-your-own-computer)，然后打开**连接**，再点击**会议**，选择Zoom，然后点击**使用Zoom登录**。

现有的Maton连接会继续生效。打开该连接，然后点击**使用Zoom登录**。请使用同一个Zoom账号，以保留历史记录和设置。

## 移除

- 在控制台中打开Zoom，依次点击**连接**、**详情**和**断开连接**。断开后便会停止读取，已导入的内容会保留。
- 在托管的Machine上，也可以在设置页面中点击旁边的**移除**。

## 在Zoom中卸载

登录marketplace.zoom.us，打开Manage，然后选择Added Apps并移除The Machine。之后它将无法读取任何内容。已导入的内容会继续保留在你的Machine上，直到你将其删除：请参阅[取消并删除](cancel-and-delete.md)。
