---
title: Proton Calendar和日历链接（ICS）
area: connections
summary: 读取日历分享链接中的会议：Proton Calendar、已发布的日历、学校或体育日历。仅供查看。
covers: connector:proton_calendar, connector:ics
code: machine/sources/ics_feed.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 15
translated: 4d06005da669f706
---
## 读取内容

读取链接所指日历中的活动，包括重复活动和时区：过去一周和未来一个月的活动，以及之后的每次更改。活动会显示在日历和会议准备中。

链接仅供读取，不会更改会议。系统最多每15分钟检查一次链接。Proton表示，链接中的更改可能需要几小时才会更新。

## 连接Proton Calendar

Proton Calendar没有提供其他应用接入方式，因此需要使用分享链接。

1. 在网页上打开Proton Calendar，网址为calendar.proton.me。无法在手机应用中创建分享链接。
2. 依次前往“设置”>“所有设置”>“日历”，然后选择日历。
3. 在“与任何人分享”下，点击“创建链接”，然后选择“完整视图”。“有限视图”只会显示你的忙碌状态。
4. 点击“复制链接”。
5. 在控制面板中打开**连接**，然后选择**日历**，选择**Proton Calendar**，粘贴链接并点击**连接**。

## 连接其他日历链接

选择**日历链接（ICS）**并粘贴链接。链接应为以.ics结尾的https或webcal地址，例如iCloud公开日历、Outlook已发布的日历或孩子的学校日历。

## 保持链接私密

任何拥有链接的人都可以查看日历。The Machine会像保管密码一样保管链接，不会将其记录在日志中或显示在屏幕上。要停止连接，请在创建链接的位置删除链接，然后在此处点击**断开连接**。

## 链接失效时

- **日历链接已失效**：链接已删除或更改。请重新创建链接并再次连接。
- **无法连接到日历服务器**：系统会自动重试。
