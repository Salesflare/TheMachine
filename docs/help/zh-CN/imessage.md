---
title: iMessage
area: connections
summary: 你在Mac“信息”中的iMessage和短信聊天记录。只有你批准后才会回复。
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, machine/sending/imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 052aa10ada899f8e
---
## 会读取的内容

你在Mac“信息”中的聊天和群组，包括iMessage和短信。“信息”会将内容保存在Mac上，因此Mac会直接读取，且仅可读取。连接前会读取最近一周的内容，之后会读取新收到的消息。

每个对话都会显示名称：群组自己的名称或成员姓名、通讯录中的联系人姓名，或者对方的号码或地址。群组和私人聊天会标明类型。

在[收件箱](inbox.md)中，时间旁边的勾号会显示你发出的消息是否已送达和已读。

照片、语音消息和文件会显示其类型，例如“发送了一张照片”，不会显示内容。文件不会离开你的Mac。轻点回应会显示在对应的消息上。一次性验证码不会被读取。消息不会被标记为已读。

## 可以发送的内容

通过Mac上的“信息”，向现有对话发送文字。每条消息都需要你确认后才会发送，取消等待时间与你的其他聊天相同。它不会发起新对话，也不能发送轻点回应。

首次使用时，macOS会询问是否允许The Machine控制“信息”。请选择**好**。

iMessage默认为个人用途，你可以在它的卡片上将其切换为工作用途。即使某个聊天内容与工作有关，也要等你的Machine判断出它的主题后，才会归为工作用途。

## 连接

在**连接**中打开**聊天**，然后选择**iMessage（Mac）**。

### 桌面应用

适用于托管的Machine，或运行在Linux或Windows上的Machine。

1. 在Mac上安装[The Machine桌面应用](desktop-app.md)，然后登录你的Machine。
2. 打开应用的**设置**，启用**iMessage**。
3. 按照提示授予完全磁盘访问权限。

只要Mac处于开机状态，应用每30秒就会读取一次新消息。Mac App Store中的桌面应用无法读取“信息”，请使用网站上的版本。

### 在这台Mac上运行的Machine

当你的Machine本身运行在Mac上时，**iMessage（Mac）**会显示为**这台Mac**。请为运行你的Machine的程序授予完全磁盘访问权限，然后选择**设置**。也可以在终端中运行`assistant connect imessage`。

## 完全磁盘访问权限

macOS会通过完全磁盘访问权限保护“信息”中的内容。打开“系统设置”>“隐私与安全性”>“完全磁盘访问权限”，然后启用The Machine（或你的Machine所运行的程序）。接着返回应用，或再次选择**设置**。

## 替代你自己的连接器

如果你编写了自己的iMessage连接器，这个连接器会取代它。原连接器导入的内容会保留，也不会重复导入：新连接器会从最新消息开始读取。

## 你的Mac尚未连接

如果Mac处于睡眠状态、已关机或应用已关闭，卡片会显示**你的Mac尚未连接**。内容不会丢失：Mac恢复连接后，应用会读取这段时间收到的消息。Mac断开连接时，你批准的回复不会发送。等Mac恢复连接后，请重新发送。

## 移除

打开**连接**，选择iMessage，再选择**详情**，然后选择**断开连接**。接着在桌面应用的**设置**中关闭**iMessage**。
