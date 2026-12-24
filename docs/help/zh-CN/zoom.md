---
title: Zoom
area: connections
summary: AI Companion为你主持的会议生成的摘要和文字记录，以及你自己的“我的笔记”。它只读取内容。
covers: connector:zoom
code: connectors/zoom.py, machine/meetings/meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 1b9b7e274fc81df6
---
## 会读取哪些内容

你主持的每场Zoom会议的AI Companion摘要，以及Zoom提供的文字记录：连接时最近7天的内容，之后的新内容也会读取。它还会读取你的Zoom姓名和邮箱，以确认会议属于谁。

生成摘要需要付费Zoom套餐、会议期间开启AI Companion，并且未启用端到端加密。

对于由其他人主持的会议，Zoom会将你的AI笔记（我的笔记）保存在你的Zoom账号中。只要你的Zoom登录授权允许读取“我的笔记”，你的Machine就会读取日历中Zoom会议的这些笔记，包括由其他公司主持的会议。

笔记准备好后，Zoom也会给你发邮件。确认邮件确实来自Zoom且包含摘要后，会议中会显示该摘要，直到Zoom自己的副本同步过来。如果邮件中只有链接，会议中会显示**Zoom中的笔记**，点击后会在Zoom中打开笔记。

## 会如何使用这些内容

每份摘要都会与日历中的对应会议匹配。摘要会显示在该会议的**笔记**中，文字记录会显示在**文字记录**中，并标记为**来自Zoom**，与添加的其他内容并列。你的Machine会根据属于你的后续步骤创建待办。你发送之前，不会发送任何内容。

## 可以做什么

它只会读取你自己的会议，不会在Zoom中创建、修改或删除任何内容。你的Zoom登录信息会保留在你的Machine上。

## 连接

在托管的Machine上：

1. 打开设置页面 app.themachine.computer/setup，然后前往**更多来源**。
2. 打开Zoom，选择工作或个人账号，然后点击**连接Zoom**。
3. 登录Zoom，并授权The Machine（由Salesflare开发）。

也可以在控制面板中依次打开**连接**、**会议**，选择Zoom，然后点击**使用Zoom登录**。完成后会返回控制面板。

在自己的电脑上，先[将Machine与账号配对](friends.md#a-machine-on-your-own-computer)，然后打开**连接**，再打开**会议**，选择Zoom并点击**使用Zoom登录**。

现有的Maton连接仍可使用。打开该连接，然后点击**使用Zoom登录**。请使用同一个Zoom账号，以保留历史记录和设置。

## 移除连接

- 在控制面板中打开**连接**，选择Zoom，点击**详情**，然后点击**断开连接**。断开后将停止读取，但已导入的内容会保留。
- 在托管的Machine上，也可以在设置页面中点击它旁边的**移除**。

## 在Zoom中卸载

登录marketplace.zoom.us，打开Manage，然后打开Added Apps，并移除The Machine。之后它将无法读取任何内容。已导入的内容会继续保留在你的Machine上，直到你将其删除。请参阅[取消并删除](cancel-and-delete.md)。
