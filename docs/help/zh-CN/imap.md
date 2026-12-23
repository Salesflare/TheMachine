---
title: 其他邮箱（IMAP）
area: connections
summary: 通过IMAP连接任意邮件服务商，例如iCloud、Yahoo、Fastmail、Telenet或你自己的域名。
covers: connector:imap
code: machine/sources/imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 317aed59bd1697b4
---
## 会读取哪些内容

连接时会读取收件箱和已发送文件夹中最近7天的邮件，之后读取所有新邮件。如果你的服务商支持（大多数都支持），新邮件会在几秒内送达你的Machine；否则最长需要5分钟。你发送的邮件也会被读取，这样它就能了解你的写作风格和承诺。不会读取其他文件夹。

不会更改邮箱中的任何内容，但The Machine发送的邮件会在已发送文件夹中保留一份副本。邮件不会被标记为已读。

邮件附件中的PDF、Word、Excel和PowerPoint文件文本也会作为知识保留，不会变成待办。查看[邮件中的文件](gmail.md#files-in-your-email)。

## 可以做什么

只有经过你批准，才会通过你的服务商邮件服务器（SMTP）发送邮件，并使用同一个密码。邮件副本会保存在已发送文件夹中。回复会保留在原对话中；签名会使用“设置”中的签名，如果没有，则使用你已发送邮件末尾的签名。

Gmail的表情回应可以显示在邮件中。IMAP无法发送邮件回应。

## 连接

1. 在控制面板中打开**连接**，然后选择**邮件**，再选择**其他邮箱**。
2. 填写你的邮箱地址和密码。
3. 点击**连接**。

许多服务商要求邮件应用使用应用专用密码，而不是你的常用密码。你可以在服务商的账号设置中创建：

- iCloud：在account.apple.com创建应用专用密码。
- Yahoo：打开Account security，选择Generate app password。
- Fastmail：打开Settings、Privacy and security、App passwords。
- Telenet：使用你的常用Telenet邮件密码。
- 启用了双重身份验证的Zoho Mail：在Zoho账号的Security中创建应用专用密码。
- Proton Mail：在同一台电脑上运行Proton Mail Bridge，并使用Bridge显示的密码。只有在同一台电脑上使用The Machine时才有效。The Machine会显示Bridge证书的指纹，并且只信任该证书。

大多数服务商的服务器设置会自动填写。没找到你的服务商？打开**服务器设置**，填写服务商提供给邮件应用的信息：IMAP和SMTP服务器、端口以及安全方式（SSL/TLS或STARTTLS）。The Machine始终通过TLS连接。

如果你使用Gmail或Microsoft邮件，包括自有域名邮箱，请改选**Gmail**或**Outlook**。这两种方式无需密码即可登录。服务器设置中填写的服务器也适用于这两种方式：Microsoft不再允许邮件应用使用密码登录。

如果填写的是Microsoft 365邮箱地址，表单会提示你，并用**使用Microsoft登录**替代密码栏。点击后会打开Outlook登录页面。如果几秒内没有识别出来，密码表单仍会保留。

## 连接中断时

- **邮件服务器拒绝了密码**：你更改了密码，或应用专用密码已被移除。请使用新密码重新连接。
- **邮件服务器拒绝了发送邮件所用的密码**：邮件未发送。请重新连接；如果仍被拒绝，请检查“服务器设置”中的SMTP服务器。在解决问题前，仍可读取邮件。
- 发送失败时如果显示了某个地址，表示邮件服务器拒绝了该地址，因此没有邮件发送给任何人。更正或移除该地址，然后重新发送。
- **邮件服务器暂时无法接收邮件**：已尝试发送一小时，但邮件未能发出。稍后点击**重新发送**。
- **无法连接到邮件服务器**：系统会自动重试。如果持续失败，请检查“服务器设置”中的服务器名称。
- **邮件服务器证书对应的名称是**另一个名称：共享主机通常会用自己的服务器名称响应。请在“服务器设置”中填写显示的名称。The Machine绝不会跳过证书检查。

## 移除

打开**连接**，选择账号，再点击**详情**，然后选择**断开连接**。断开后将停止读取，已读取的内容会保留。也请在服务商处移除应用专用密码。
