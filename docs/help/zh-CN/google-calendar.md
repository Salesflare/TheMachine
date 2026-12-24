---
title: Google日历
area: connections
summary: 你的会议安排，助你提前做好准备并跟进。只有你点击后才会进行更改。
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: b0a93849ef62743a
---
## 读取的内容

过去7天到未来30天的活动，并自动展开重复活动。这些活动会显示在[日历](calendar.md)标签页中，也会为会议相关的待办提供帮助。邀请中附带的文件只会保留标题和链接。

## 可以执行的操作

它不会自行执行任何操作。它不会回复邀请，也只会邀请你亲自添加的人。

如果登录授权包含日历写入权限，你可以在自己的日历或你有权限编辑的共享日历中添加、更改或删除活动，且不能添加受邀者。每项更改都需要你点击确认：在[日历](calendar.md)中，或在提供此操作的待办中。通过**连接Google**登录只会读取日历。

你也可以在自己的日历中通过[日历](calendar.md)表单邀请他人。按钮会显示受邀人数，点击后Google会发送邀请。待办不会邀请任何人。

## 连接

在托管版Machine上，连接日历时也会同时连接Gmail：在设置页面的**邮件和日历**下，点击**连接Google**。

在自己的电脑上，先[与账号配对](friends.md#a-machine-on-your-own-computer)，然后打开**连接**，再打开**日历**，选择Google日历并点击**使用Google登录**。日历会与Gmail同时连接。

使用自己的应用：运行`assistant connect calendar`，或在那里打开**使用你自己的应用**。系统会询问要读取哪个日历。

## 移除

- 在托管版Machine上：在设置页面中，点击地址旁边的**断开连接**。这会移除该地址对应的Gmail和日历。
- 在自己的电脑上：打开**连接**，选择日历，点击**详情**，然后点击**断开连接**。

## 在Google中卸载

在Google账号中，打开“安全性”，然后打开“与第三方应用和服务的连接”，并移除该应用。请参阅[Gmail](gmail.md)。
