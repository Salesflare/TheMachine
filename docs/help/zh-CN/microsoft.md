---
title: Microsoft Outlook和日历
area: connections
summary: 适用于Microsoft 365和Outlook.com的Outlook邮件和会议。只有经过你批准后才会发送邮件。
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 86c8f4ffa737780e
---
## 读取的内容

- **Outlook**：你的所有邮件。连接时读取最近7天的邮件，之后读取所有新邮件。
- **Outlook日历**：你的会议，只读。

新邮件通常会在一分钟内收到：Microsoft会通知托管服务收件箱有新邮件，但不会发送邮件内容，托管服务再通知你的Machine检查邮件。如果没有设置此功能，你的Machine会每5分钟检查一次。

“其他”文件夹中的邮件和新闻邮件会先快速查看：发件人、主题和几句话。如果邮件很重要，就会完整读取，并可能成为待办。

邮件中附带的PDF、Word、Excel和PowerPoint文件，其文本也会作为知识保留，绝不会变成待办。请参阅[邮件中的文件](gmail.md#files-in-your-email)。

## 可以发送和更改的内容

- 只有经过你批准后，才会根据待办发送邮件。邮件会从邮箱本身的地址发出，而不是别名。
- 回复会进入被回复邮件所在的Outlook对话。
- 邮件可以附带文件，总大小不超过18 MB。如果有任何文件无法添加，就不会发送邮件。
- Outlook确认回复后，对话中收件箱里的邮件会移至“稍后处理”文件夹，停留几天（通常为3天，除非待办另有说明）。之后邮件会移回来，或者有人回复时移回来，并且绝不会在截止日期之后仍留在该文件夹中。
- Outlook检查期间，待办会留在**待你处理**中，并显示**正在发送…**。此时无法编辑回复。如果Outlook无法确认，对话会留在原处，警告也会继续显示在**待你处理**中。再次发送前，请先检查Outlook。回复处理完毕后，点击**标记为已完成**。

日历绝不会被更改。

Gmail表情回应可能会显示在邮件中。Outlook连接无法发送邮件回应。

## 同事和联系人的照片

Microsoft还会被要求读取你所在组织中的基本个人资料（姓名、邮箱和照片）以及你的Outlook联系人。你的Machine只会使用这些资料，为Graph中已有的人显示照片、职位和公司信息；每天最多读取200张照片。没有照片的人会在30天后重新检查。

你的组织管理员可能需要批准读取同事照片。如果管理员不批准，Outlook仍会连接，只是不会显示这些照片。此前已连接的账号会收到一个待办：点击**重新连接**，或点击**不需要**永久关闭此待办。个人账号（Outlook.com、Hotmail）没有同事，因此待办只会询问是否读取联系人照片。

## 连接

在托管的Machine上：

1. 在app.themachine.computer/setup打开设置页面。
2. 点击**连接Microsoft**并登录。
3. 如果Microsoft要求管理员批准，请把链接（**复制链接**）发给你的Microsoft 365管理员。管理员批准后，组织中的所有人都可以连接。如果你是管理员，请点击**我是管理员：立即批准**。

也可以在控制面板中操作：依次点击**连接**、**邮件**，选择Outlook，然后点击**使用Microsoft登录**。管理员链接就在按钮下方。

在自己的电脑上，先[将其与你的账号配对](friends.md#a-machine-on-your-own-computer)，然后依次打开**连接**、**邮件**，选择Outlook并点击**使用Microsoft登录**。邮件和日历会一起连接。完成Microsoft登录后，你会回到控制面板中的**连接**页面。

使用自有Microsoft Entra应用的IT团队：在此处打开**使用你自己的应用**，或运行`assistant connect outlook`。

## 如果你的组织屏蔽了连接

“连接”页面显示**已被你的组织屏蔽**，表示公司的Microsoft规则阻止了The Machine。重新连接也无济于事。请联系管理员允许连接。你的Machine会每15分钟重试一次，并自动补齐遗漏内容。

管理员可以在Microsoft Entra中进行以下操作：

1. 打开此人的登录日志，在非交互式登录中查找应用**The Machine**。
2. 登录失败记录会显示阻止连接的条件访问策略。在该策略中允许此应用或此人。
3. 如果没有列出相关策略，请在“企业应用程序”中检查The Machine是否已启用，以及此人是否有权使用。

The Machine会从自己的电脑或服务器读取邮件，而不是从你的工作电脑读取。要求使用公司设备或办公网络的策略会阻止连接。

## 断开连接

- 在托管的Machine上：在设置页面中，点击账号旁边的**断开连接**。在“连接”页面点击**断开连接 ↗**即可前往设置页面。
- 在自己的电脑上：依次点击**连接**、打开账号、**详情**，然后点击**断开连接**。

## 在Microsoft中卸载

Microsoft不允许我们撤销登录，因此还需要在Microsoft中移除应用：

- 工作或学校账号：myapps.microsoft.com
- 个人账号：account.live.com/consent/Manage
