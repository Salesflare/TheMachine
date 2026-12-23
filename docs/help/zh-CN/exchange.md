---
title: Exchange Server
area: connections
summary: 你公司运行的Exchange Server（2013至2019或Subscription Edition）中的会议。只读。
covers: connector:exchange
code: machine/sources/ews_calendar.py, machine/sources/calendar_setup.py
order: 16
translated: 13b3e249b4e7a640
---
## 读取的内容

连接时读取过去一周和未来一个月的会议，以及参会者、会议室和备注；之后读取每项更改。这些内容会显示在日历和会议准备中。

它是只读的，不会添加、移动或删除会议。暂不读取Exchange Server中的邮件。

## Microsoft 365还是Exchange Server？

Exchange Server由你的公司运行。Microsoft 365（Exchange Online）是Microsoft的云服务，使用它的话，请改选**Outlook日历**。

先输入你的地址。如果地址属于Microsoft 365，表单会提示你，并显示**使用Microsoft登录**，而不是密码栏。点击后会打开Outlook日历的登录页面，无需密码。如果几秒后仍未找到，或者你的公司运行自己的服务器，密码表单会保留。

## 连接

1. 在仪表板中打开**连接**，再打开**日历**，然后选择**Exchange Server**。
2. 填写工作邮箱地址和Windows密码。
3. 点击**连接**。

系统会根据你的地址查找服务器（Autodiscover）。找不到？打开**服务器设置**，输入IT团队提供的Outlook服务器地址，例如`mail.example.com`。如果登录名与邮箱地址不同，请在**用户名**下输入`DOMAIN\name`。

登录仅通过NTLM或Basic进行，且仅使用https。

## 连接中断时

- **日历服务器拒绝了密码**：你的Windows密码已更改。请重新连接。
- **Microsoft 365邮箱**：你的邮箱已迁移到Microsoft 365。请断开此连接，然后连接**Outlook日历**。
- **无法连接到日历服务器**：系统会自动重试。有些服务器只能通过公司网络或VPN访问。

## 移除连接

打开**连接**，选择日历，点击**详情**，然后点击**断开连接**。已导入的内容会保留。
