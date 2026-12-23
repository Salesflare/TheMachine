---
title: Microsoft Outlook和日历
area: connections
summary: 适用于Microsoft 365和Outlook.com的Outlook邮件和会议。只有经过你批准后才会发送邮件。
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 7967d8017f8861f9
---
## 会读取哪些内容

- **Outlook**：连接时读取所有邮件和最近7天的邮件，之后读取所有新邮件。
- **Outlook日历**：读取你的会议，不会进行任何更改。

新邮件通常会在一分钟内送达：Microsoft会通知托管服务你的收件箱有新邮件，但不会传送邮件内容，随后托管服务会通知你的Machine进行检查。如果没有设置这项通知，你的Machine会每5分钟检查一次。

“其他”文件夹中的邮件和新闻邮件会先快速查看：发件人、主题和少量内容。如果邮件有用，就会完整读取，并可能成为待办。

邮件附件中的PDF、Word、Excel和PowerPoint文件文本也会作为知识保存，不会成为待办。请参阅[邮件中的文件](gmail.md#files-in-your-email)。

## 可以发送和更改的内容

- 只有在你批准后，才会发送待办中的邮件。邮件会从邮箱本身的地址发出，而不是别名地址。
- 回复会出现在所回复邮件对应的Outlook对话中。
- 可以随邮件发送文件，总大小最多18 MB。如果有文件无法添加，就不会发送任何内容。
- Outlook确认回复后，该对话中收件箱里的邮件会移到“稍后处理”文件夹几天（默认3天，待办另有说明时除外）。到期后或有人回复时，邮件会移回来，而且不会在截止日期之后继续保留在文件夹中。
- Outlook检查期间，待办会留在**待你处理**中，并显示**正在发送…**。这时无法编辑回复。如果Outlook无法确认，邮件会留在原处，警告也会继续显示在**待你处理**中。再次发送前，请先检查Outlook。回复处理完毕后，点击**标记为已完成**。

日历不会被更改。

Gmail表情回应可能会显示在对应邮件上。Outlook连接无法发送邮件表情回应。

## 同事和联系人的照片

Microsoft还会被请求读取你所在组织中的基本个人资料（姓名、邮箱和照片）以及Outlook联系人。你的Machine只会将这些资料用于显示Graph中已有人员的照片、职位和公司信息，每天最多读取200张照片。没有照片的人会在30天后重新检查。

你的组织管理员可能需要批准读取同事的照片。如果未获批准，Outlook仍会连接，只是不显示这些照片。此前已连接的账号会收到一个待办：点击**重新连接**，或点击**不需要**永久关闭待办。个人账号（Outlook.com、Hotmail）没有同事，因此待办只会询问是否读取联系人的照片。

## 连接

在托管的Machine上：

1. 在app.themachine.computer/setup打开设置页面。
2. 点击**连接Microsoft**并登录。
3. 如果Microsoft要求管理员批准，请将链接（**复制链接**）发给你的Microsoft 365管理员。管理员批准后，组织中的所有人都可以连接。如果你是管理员，请点击**我是管理员：立即批准**。

也可以在控制面板中依次点击**连接**、**邮件**，选择Outlook，然后点击**使用Microsoft登录**。管理员链接就在按钮下方。

在自己的电脑上，先[将电脑与你的账号配对](friends.md#a-machine-on-your-own-computer)，然后打开**连接**，再点击**邮件**，选择Outlook并点击**使用Microsoft登录**。邮件和日历会一起连接。完成Microsoft登录后，你会返回控制面板中的**连接**页面。

如果IT团队使用自己的Microsoft Entra应用，请在此处打开**使用你自己的应用**，或运行`assistant connect outlook`。

## 如果组织屏蔽了连接

如果“连接”页面显示**已被你的组织屏蔽**，说明公司的Microsoft规则阻止了The Machine。重新连接也无法解决。请联系管理员允许连接。你的Machine每15分钟会重试一次，并自动补齐遗漏内容。

管理员可以在Microsoft Entra中执行以下操作：

1. 打开此人的登录日志，在非交互式登录中查找应用**The Machine**。
2. 失败的登录记录会显示阻止连接的条件访问策略。请在该策略中允许此应用或此人。
3. 如果没有显示策略名称，请在“企业应用程序”中检查The Machine是否已启用，以及此人是否有权使用它。

The Machine会从自己的电脑或服务器读取邮件，而不是从你的工作电脑读取。要求使用公司设备或公司网络的策略会阻止连接。

## 移除连接

- 在托管的Machine上：在设置页面中，点击账号旁边的**断开连接**。“连接”页面中的**断开连接 ↗**会带你前往设置页面。
- 在自己的电脑上：依次点击**连接**、打开账号、**详情**，然后点击**断开连接**。

## 在Microsoft中移除

Microsoft不允许我们撤销登录授权，因此还需要在Microsoft中移除：

- 工作或学校账号：myapps.microsoft.com
- 个人账号：account.live.com/consent/Manage
