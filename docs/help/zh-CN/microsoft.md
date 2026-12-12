---
title: Microsoft Outlook和日历
area: connections
summary: 适用于Microsoft 365和Outlook.com的Outlook邮件和会议。只有经你批准后才会发送邮件。
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 0d97bc7babdbf595
---
## 读取的内容

- **Outlook**：连接时读取最近7天的所有邮件，之后读取所有新邮件。
- **Outlook日历**：读取你的会议，不会进行更改。

新邮件通常会在一分钟内收到：Microsoft会通知托管服务你的收件箱有新邮件，但不会把邮件内容发给它；托管服务再通知你的Machine进行检查。如果未设置此功能，你的Machine会每5分钟检查一次。

“其他”文件夹中的邮件和新闻邮件会先快速查看：发件人、主题和少量正文。发现重要邮件后，才会读取全文，并可能将其转为待办。

## 可以发送和更改的内容

- 从待办发送邮件，但必须先经你批准。邮件会从邮箱本身的地址发出，不会使用别名。
- 回复会显示在被回复邮件所在的Outlook对话中。
- Outlook确认回复后，对话中“收件箱”里的邮件会移至“稍后处理”文件夹几天（默认3天，除非待办另有说明）。到期后，或有人回复时，这些邮件会移回来；不会在截止日期之后仍留在该文件夹中。
- Outlook检查期间，待办会保留在**待你处理**中，并显示**正在发送…**。此时无法编辑回复。如果Outlook无法确认，邮件仍会留在原处，**待你处理**中也会继续显示警告。再次发送前，请先检查Outlook。回复处理完毕后，点击**标记为已完成**。

日历不会有任何更改。

Gmail表情回应可能会显示在邮件上。Outlook连接无法发送邮件表情回应。

## 同事和联系人的照片

此外，我们还会请求Microsoft读取你所在组织中的基本个人资料（姓名、邮箱和照片）以及Outlook联系人。你的Machine只会将这些资料用于显示Graph中已有人员的照片、职位和公司，每天最多读取200张照片。没有照片的人会在30天后重新检查。

你所在组织的管理员可能需要批准读取同事的照片。如果未获批准，Outlook仍会连接，只是不会显示这些照片。之前已连接的账号会收到一个待办：点击**重新连接**，或点击**不需要**永久关闭待办。个人账号（Outlook.com、Hotmail）没有同事，因此它的待办只会请求读取联系人的照片。

## 连接

在托管版Machine上：

1. 在app.themachine.computer/setup打开设置页面。
2. 点击**连接Microsoft**并登录。
3. 如果Microsoft要求管理员批准，请将链接发给你的Microsoft 365管理员（**复制链接**）。管理员批准后，你所在组织中的所有人都可以连接。如果你是管理员，请点击**我是管理员：立即批准**。

也可以在控制面板中操作：点击**连接**、**邮件**，选择Outlook，然后点击**使用Microsoft登录**。管理员链接就在按钮下方。

在自己的电脑上，[将Machine与你的账号配对](friends.md#a-machine-on-your-own-computer)后，打开**连接**，再点击**邮件**，选择Outlook，然后点击**使用Microsoft登录**。邮件和日历会一起连接。完成Microsoft登录后，你会返回控制面板中的**连接**页面。

使用自有Microsoft Entra应用的IT团队：在该页面打开**使用你自己的应用**，或运行`assistant connect outlook`。

## 移除连接

- 在托管版Machine上：在设置页面中，点击账号旁的**断开连接**。在“连接”页面点击**断开连接 ↗**也会打开设置页面。
- 在自己的电脑上：打开**连接**，选择账号，点击**详情**，再点击**断开连接**。

## 在Microsoft中卸载

Microsoft不允许我们撤销登录授权，因此还需要在Microsoft中移除：

- 工作或学校账号：myapps.microsoft.com
- 个人账号：account.live.com/consent/Manage
