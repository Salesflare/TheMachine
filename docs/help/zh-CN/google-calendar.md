---
title: Google日历
area: connections
summary: 查看会议，提前做好准备并及时跟进。除非你点击确认，否则不会更改任何内容。
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 8c52314dfe5009eb
---
## 会读取哪些内容

读取过去7天到未来30天内的日程，并展开重复日程。日程会显示在[日历](calendar.md)标签页中，也会帮助处理与会议相关的待办。邀请中附带的文件只会保留标题和链接。

## 可以做什么

它不会自行执行任何操作。它不会回复邀请，也只会邀请你自己列出的人。

如果登录授权允许修改日历，你可以在自己的日历或你有权编辑的共享日历中添加、更改或删除没有受邀者的日程。每次更改都需要你点击确认：可以在[日历](calendar.md)中确认，也可以在提供此选项的待办中确认。通过**连接Google**登录只会读取内容。

在你自己的电脑上，待办也可能提供修改该Google账号中其他日历的选项，这些日历不在**连接**中。它会显示日历和账号名称，只有你点击确认后才会更改。你主动提出更改请求时，你的Machine也可以直接完成更改。

你也可以在自己日历的[日历](calendar.md)表单中邀请他人。按钮会显示受邀人数，Google会在你点击后发送邀请。待办不会邀请任何人。

## 连接

在托管的Machine上，连接Gmail时也会一并连接：在设置页面的**邮件和日历**下，点击**连接Google**。

在你自己的电脑上，完成[与账号配对](friends.md#a-machine-on-your-own-computer)后，打开**连接**，再打开**日历**，选择Google日历，然后点击**使用Google登录**。连接Gmail时也会一并连接日历。

使用自己的应用：运行`assistant connect calendar`，或在此处打开**使用你自己的应用**。系统会询问要读取哪个日历。

## 移除

- 在托管的Machine上：在设置页面点击地址旁边的**断开连接**。这会移除该地址对应的Gmail和日历。
- 在你自己的电脑上：打开**连接**，再打开日历，点击**详情**，然后点击**断开连接**。

## 在Google中卸载

在Google账号中打开“安全性”，再打开“你与第三方应用和服务的连接”，然后移除该应用。另请参阅[Gmail](gmail.md)。
