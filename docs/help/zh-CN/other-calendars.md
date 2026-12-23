---
title: iCloud和其他日历（CalDAV）
area: connections
summary: 来自iCloud日历或任何CalDAV日历（如Fastmail、Nextcloud或Zoho）的会议。仅可读取。
covers: connector:icloud_calendar, connector:caldav
code: machine/sources/caldav_calendar.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 14
translated: 265ca7be3a970814
---
## 读取的内容

连接时读取过去一周和未来一个月的会议，包括参会者、会议室和备注，之后读取每次变更。会议会显示在日历和会议准备中，和Google或Outlook会议一样。系统会读取账号中的所有日历，也可以只读取你指定的日历。

此连接仅可读取，不会添加、移动或删除会议。

## 连接iCloud日历

1. 前往[appleid.apple.com](https://appleid.apple.com)，在**登录与安全性**中创建应用专用密码。你为iCloud Mail创建的密码也可以使用。
2. 在控制面板中，打开**连接**，再打开**日历**，然后选择**iCloud日历**。
3. 填写你的Apple ID和应用专用密码，然后点击**连接**。

## 连接其他日历

1. 打开**连接**，再打开**日历**，然后选择**其他日历**。
2. 填写你的邮箱地址和密码。许多服务商要求在这里使用应用专用密码，可在账号设置中创建。
3. 点击**连接**。

系统会自动查找Fastmail、Yahoo、Zoho以及主动提供地址的服务器。找不到你的服务器？打开**服务器设置**，输入它的CalDAV地址，例如`nextcloud.example.com/remote.php/dav`。选择**仅此日历**，即可按名称只读取一个日历。

使用Google或Microsoft日历？请改选**Google日历**或**Outlook日历**。

## 遇到问题时

- **日历服务器拒绝了密码**：你更改了密码，或者应用专用密码已被移除。请使用新密码重新连接。
- **无法连接到日历服务器**：系统会自动重试。如果仍然失败，请检查**服务器设置**中的地址。

## 移除日历

打开**连接**，选择该日历，再打开**详情**，然后点击**断开连接**。已导入的内容会保留。也请在服务商处移除应用专用密码。
