---
title: Google日历
area: connections
summary: 查看会议，提前做好准备并及时跟进。除非你点击操作，否则不会有任何更改。
covers: connector:calendar
code: onboarding.py, google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 61cfc2dcb28df876
---
## 读取内容

过去7天到未来30天内的日程，包括重复日程。它们会显示在[日历](calendar.md)标签页中，也会帮助你创建与会议相关的待办。邀请中附带的文件只会保留文件名和链接。

## 可以执行的操作

它不会自行执行任何操作，也不会回复邀请；只有你亲自添加的人才会收到邀请。

如果登录授权允许写入日历，你可以在自己的日历或你有权限编辑的共享日历中添加、修改或删除没有受邀者的日程。每次更改都需要你点击确认：在[日历](calendar.md)中操作，或通过提供此功能的待办操作。通过**连接Google**登录只会读取数据。

你也可以在自己的日历中通过[日历](calendar.md)表单邀请他人。按钮会显示收到邀请的人数，点击后Google会发送邀请。待办不会邀请任何人。

## 连接

在托管版Machine上，Google日历会与Gmail一起连接：在设置页面的**邮件和日历**下，点击**连接Google**。

在自己的电脑上，完成[与账号配对](friends.md#a-machine-on-your-own-computer)后，打开**连接**，再打开**日历**，选择Google日历，然后点击**使用Google登录**。它会与Gmail一起连接。

使用自己的应用：运行`assistant connect calendar`，或在此处打开**使用你自己的应用**。系统会询问要读取哪个日历。

## 移除

- 在托管版Machine上：点击设置页面中地址旁的**断开连接**。这会移除该地址对应的Gmail和日历。
- 在自己的电脑上：打开**连接**，进入日历，点击**详情**，然后点击**断开连接**。

## 在Google中卸载

在Google账号中打开“安全性”，再进入“你与第三方应用和服务的连接”，然后移除该应用。另请参阅[Gmail](gmail.md)。
