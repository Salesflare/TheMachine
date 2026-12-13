---
title: Microsoft Outlook和日历
area: connections
summary: 适用于Microsoft 365和Outlook.com的Outlook邮件和会议。只有经过你批准后才会发送邮件。
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 1681f8a64162c0f7
---
## 它会读取什么

- **Outlook**：你的所有邮件。连接时读取最近7天的邮件，之后读取所有新邮件。
- **Outlook日历**：你的会议，只读。

新邮件通常会在一分钟内收到：Microsoft会通知托管服务你的收件箱有新邮件，但不会发送邮件内容，托管服务随后会让你的Machine检查邮件。如果没有设置此通知，你的Machine会每5分钟检查一次。

“其他”文件夹中的邮件和新闻邮件会先快速查看：发件人、主题和几句话。如果其中有重要内容，系统会读取全文，并可将其转成待办。

系统也会将邮件附件中的PDF、Word、Excel和PowerPoint文件文本保存为知识，不会转成待办。请参阅[邮件中的文件](gmail.md#files-in-your-email)。

## 它可以发送和更改什么

- 只有经过你批准后，才会从待办中发送邮件。邮件会从邮箱本身的地址发出，而不是别名地址。
- 回复会放在被回复邮件所在的Outlook对话中。
- Outlook确认回复后，对话中收件箱内的邮件会移至“稍后处理”文件夹几天（除非待办另有说明，否则为3天）。之后邮件会移回来，或在有人回复时移回来，并且不会在截止日期之后继续留在该文件夹中。
- Outlook检查期间，待办会留在**待你处理**中，并显示**正在发送…**。这时无法编辑回复。如果Outlook无法确认，对话会留在原处，警告也会继续显示在**待你处理**中。再次发送前，请先检查Outlook。回复处理完毕后，点击**标记为已完成**。

日历绝不会被更改。

Gmail表情回应可能会显示在邮件上。Outlook连接无法发送邮件表情回应。

## 同事和联系人的照片

系统还会请求Microsoft读取你所在组织中的基本个人资料（姓名、邮件地址和照片）以及你的Outlook联系人。你的Machine只会用这些资料显示Graph中已有人员的照片、职位和公司，每天最多读取200张照片。没有照片的人会在30天后再次检查。

你所在组织的管理员可能需要批准读取同事照片。如果管理员没有批准，Outlook仍会连接，只是不会显示这些照片。之前已连接的账号会收到一个待办：点击**重新连接**，或点击**不需要**将其永久关闭。个人账号（Outlook.com、Hotmail）没有同事，因此待办只会请求读取联系人的照片。

## 连接

在托管版Machine上：

1. 在app.themachine.computer/setup打开设置页面。
2. 点击**连接Microsoft**并登录。
3. 如果Microsoft要求管理员批准，请将链接（**复制链接**）发给你的Microsoft 365管理员。管理员批准后，组织中的所有人都可以连接。如果你是管理员，请点击**我是管理员：立即批准**。

也可以在控制面板中操作：点击**连接**、**邮件**，选择Outlook，然后点击**使用Microsoft登录**。管理员链接就在按钮下方。

在自己的电脑上，[将Machine与你的账号配对](friends.md#a-machine-on-your-own-computer)后，打开**连接**，再点击**邮件**，选择Outlook，然后点击**使用Microsoft登录**。邮件和日历会一起连接。完成Microsoft登录后，你会回到控制面板中的**连接**页面。

如果IT团队使用自己的Microsoft Entra应用，请在该页面打开**使用你自己的应用**，或运行`assistant connect outlook`。

## 移除连接

- 在托管版Machine上：在设置页面中，点击账号旁边的**断开连接**。在“连接”页面点击**断开连接 ↗**也会打开设置页面。
- 在自己的电脑上：点击**连接**，打开账号，点击**详情**，然后点击**断开连接**。

## 在Microsoft中卸载

Microsoft不允许我们撤销登录授权，因此还要在Microsoft中移除：

- 工作或学校账号：myapps.microsoft.com
- 个人账号：account.live.com/consent/Manage
