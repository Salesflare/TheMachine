---
title: Microsoft Outlook和日历
area: connections
summary: 适用于Microsoft 365和Outlook.com的Outlook邮件和会议。只有经你批准后才会发送邮件。
covers: connector:outlook, connector:outlook_calendar
code: machine/sources/ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b300978d022b8565
---
## 读取的内容

- **Outlook**：连接时读取最近7天的所有邮件，之后读取所有新邮件。
- **Outlook日历**：读取你的会议，不会修改日历。

通常一分钟内就能收到新邮件：Microsoft会通知托管服务收件箱有新邮件，但不会发送邮件内容，托管服务再通知你的Machine检查邮件。如果没有设置这项通知，你的Machine每5分钟检查一次。

“其他”文件夹里的邮件和新闻邮件会先快速查看，只读取发件人、主题和几句话。发现重要邮件后，才会完整读取，也可以将其变成待办。

邮件附件中的PDF、Word、Excel和PowerPoint文件文本也会作为知识保存，不会变成待办。请参阅[邮件中的文件](gmail.md#files-in-your-email)。

## 可以发送和修改的内容

- 只有经你批准后，才会发送待办中的邮件。邮件会从邮箱本身的地址发出，而不是别名地址。
- 回复会出现在所回复邮件所在的Outlook对话中。
- 可以随邮件发送文件，所有文件合计不超过18 MB。如果有文件无法添加，就不会发送任何内容。
- Outlook确认回复已发送后，对话中收件箱里的邮件会移到“稍后处理”文件夹几天（默认3天，待办另有说明时除外）。到期后，或有人回复时，邮件会移回来，并且不会一直搁置到截止日期之后。
- Outlook检查期间，待办会留在**待你处理**中，并显示**正在发送…**。此时无法编辑回复。如果Outlook无法确认，对话会留在原处，警告也会继续显示在**待你处理**中。再次发送前，请先检查Outlook。回复处理完毕后，点击**标记为已完成**。

日历绝不会被修改。

Gmail表情回应可能会显示在邮件上。Outlook连接无法发送邮件表情回应。

## 同事和联系人的照片

Microsoft还会被要求读取你所在组织中的基本个人资料（姓名、邮件地址和照片）以及Outlook联系人。你的Machine只会将这些信息用于显示Graph中已有联系人的照片、职位和公司，每天最多读取200张照片。没有照片的人会在30天后再次检查。

你的组织管理员可能需要批准读取同事照片。如果没有批准，Outlook仍会连接，只是不会显示这些照片。此前已连接的账号会收到一个待办：点击**重新连接**，或点击**不需要**将其永久关闭。个人账号（Outlook.com、Hotmail）没有同事，因此待办只会请求读取联系人的照片。

## 连接

使用托管的Machine：

1. 前往app.themachine.computer/setup打开设置页面。
2. 点击**连接Microsoft**并登录。
3. 如果Microsoft要求管理员批准，请将链接（**复制链接**）发给你的Microsoft 365管理员。管理员批准后，组织中的所有人都可以连接。如果你是管理员，点击**我是管理员：立即批准**。

也可以在仪表盘中打开**连接**>**邮件**，选择Outlook，然后点击**使用Microsoft登录**。管理员链接就在按钮下方。

使用自己的电脑时，先[将它与你的账号配对](friends.md#a-machine-on-your-own-computer)，然后打开**连接**>**邮件**，选择Outlook并点击**使用Microsoft登录**。邮件和日历会一起连接。完成Microsoft登录后，你会回到仪表盘的**连接**页面。

使用自有Microsoft Entra应用的IT团队：在那里打开**使用你自己的应用**，或运行`assistant connect outlook`。

## 如果组织屏蔽了连接

如果连接页面显示**已被你的组织屏蔽**，说明公司的Microsoft规则阻止了The Machine。再次尝试连接也无济于事，请联系管理员将其设为允许。你的Machine每15分钟重试一次，并会自动补齐遗漏内容。

管理员可以在Microsoft Entra中执行以下操作：

1. 打开此人的登录日志，并在非交互式登录中查找应用**The Machine**。
2. 登录失败记录会显示阻止登录的条件访问策略。在该策略中允许此应用或此人。
3. 如果没有显示策略名称，请在企业应用程序中检查The Machine是否已启用，以及此人是否有权使用它。

The Machine会从自己的电脑或服务器读取邮件，而不是从你的工作电脑读取。要求使用公司设备或公司办公网络的策略会阻止连接。

## 移除连接

- 使用托管的Machine：在**连接**中打开该连接，然后点击**详情**>**断开连接**。这会移除该账号的Outlook邮件和日历连接。
- 使用自己的电脑：打开**连接**，选择账号，再点击**详情**>**断开连接**。

## 在Microsoft中移除授权

Microsoft不允许我们撤销登录，因此还需要在Microsoft中移除授权：

- 工作或学校账号：myapps.microsoft.com
- 个人账号：account.live.com/consent/Manage
