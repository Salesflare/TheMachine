---
title: Microsoft Outlook和日历
area: connections
summary: 适用于Microsoft 365和Outlook.com的Outlook邮件和会议。只有经过你批准后才会发送邮件。
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b22dcb908b65ee63
---
## 会读取的内容

- **Outlook**：你的所有邮件。连接时读取最近7天的邮件，之后读取所有新邮件。
- **Outlook日历**：你的会议，只读。

新邮件通常会在1分钟内收到：Microsoft会通知托管服务收件箱有新邮件，但不会发送邮件内容；托管服务再通知你的Machine检查邮件。如果没有设置这项功能，你的Machine每5分钟检查一次。

“其他”文件夹中的邮件和新闻邮件会先快速查看：发件人、主题和几句话。如果邮件重要，就会完整读取，并可转成待办。

## 可以发送和更改的内容

- 只有经过你批准后，才会从待办发送邮件。邮件会通过邮箱本身的地址发出，而不是别名。
- 回复会放入被回复邮件所在的Outlook对话中。
- 回复发出后，对话中的邮件会在Outlook中移到“稍后处理”文件夹，存放几天（除非待办另有说明，否则为3天），之后会回到收件箱；如果有人回复，也会提前回来。邮件不会一直移出收件箱，超过待办截止日期。发送前，审核页面会说明这一点。

日历绝不会被更改。

## 同事和联系人的照片

Microsoft还会被要求读取你组织内人员的基本资料（姓名、邮件地址和照片），以及你的Outlook联系人。你的Machine只会将这些资料用于Graph中已有人员的照片、职位和公司信息，每天最多读取200张照片。没有照片的人员会在30天后再次检查。

你组织的管理员可能需要批准读取同事照片。如果管理员未批准，Outlook仍会连接，只是不会读取这些照片。之前已连接的账号会收到一个待办：点击**重新连接**，或点击**不需要**永久关闭待办。个人账号（Outlook.com、Hotmail）没有同事，因此待办只会要求读取联系人的照片。

## 连接

在托管的Machine上：

1. 在app.themachine.computer/setup打开设置页面。
2. 点击**连接Microsoft**并登录。
3. 如果Microsoft要求管理员批准，请将链接（**复制链接**）发给你的Microsoft 365管理员。管理员批准后，组织中的所有人都可以连接。如果你是管理员，请点击**我是管理员：立即批准**。

也可以在控制面板中点击**连接**，再点击**邮件**，选择Outlook，然后点击**使用Microsoft登录**。管理员链接就在按钮下方。

在自己的电脑上，完成[与你的账号配对](friends.md#a-machine-on-your-own-computer)后，打开**连接**，再点击**邮件**，选择Outlook，然后点击**使用Microsoft登录**。邮件和日历会一起连接。完成Microsoft登录后，你会返回控制面板中的**连接**。

使用自有Microsoft Entra应用的IT团队：在这里打开**使用你自己的应用**，或运行`assistant connect outlook`。

## 移除连接

- 在托管的Machine上：在设置页面中，点击账号旁边的**断开连接**。在“连接”页面点击**断开连接 ↗**也会打开该页面。
- 在自己的电脑上：点击**连接**，打开账号，点击**详情**，再点击**断开连接**。

## 在Microsoft中卸载

Microsoft不允许我们撤销登录授权，因此也需要在Microsoft中移除：

- 工作或学校账号：myapps.microsoft.com
- 个人账号：account.live.com/consent/Manage
