---
title: iMessage
area: connections
summary: Mac上“信息”中的iMessage和短信对话。只有经你批准后才会回复。
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1f4b11e800021c15
---
## 会读取哪些内容

Mac上“信息”中的对话和群聊，包括iMessage和短信。“信息”会将它们保存在Mac上，因此Mac会直接读取其中的内容，只读不写。连接后，它会先读取此前一周的消息，然后读取新收到的消息。

每个对话都会显示名称：群聊显示群组名称或成员名称，个人对话显示“通讯录”中的姓名，否则显示对方的电话号码或地址。群聊和个人对话会标明类型。

在[收件箱](inbox.md)中，时间旁的勾号会显示你发送的消息是否已送达和已读。

照片、语音消息和文件只会显示内容类型，例如“发送了一张照片”，不会显示实际内容。文件不会离开你的Mac。Tapback会显示在对应的消息上。不会收到一次性验证码。消息不会被标记为已读。

## 可以发送哪些内容

通过Mac上的“信息”，向现有对话发送文本。每条消息都要等你确认才能发送，取消时间窗口与其他聊天相同。它不会发起新对话，也不能发送Tapback。

首次使用时，macOS会询问是否允许The Machine控制“信息”。选择**好**。

iMessage默认为个人，除非你在它的卡片上将其切换为工作。你的Machine判断对话内容与工作有关后，该对话也会归为工作。

## 连接

在**连接**中，选择**+ 添加**，然后选择**iMessage（Mac）**。

### 桌面应用

适用于托管的Machine，或运行在Linux或Windows上的Machine。

1. 在Mac上安装[The Machine桌面应用](desktop-app.md)，然后登录你的Machine。
2. 打开应用的**设置**，然后开启**iMessage**。
3. 按照提示授予完全磁盘访问权限。

只要Mac处于开机状态，应用每30秒读取一次新消息。从Mac App Store下载的桌面应用无法读取“信息”。请使用从网站下载的版本。

### 在这台Mac上的Machine

如果你的Machine就运行在Mac上，点击**+ 添加**后会显示**这台Mac**。为你的Machine运行所用的程序授予完全磁盘访问权限，然后选择**设置**。也可以在终端中运行`assistant connect imessage`。

## 完全磁盘访问权限

macOS会通过完全磁盘访问权限保护“信息”中的内容。打开“系统设置”>“隐私与安全性”>“完全磁盘访问权限”，然后开启The Machine（或你的Machine运行所用的程序）。接着返回应用，或再次选择**设置**。

## 替代你自己的连接器

如果你自己搭建了iMessage连接器，这个连接器会接替它。原连接器导入的内容会保留，也不会重复导入：新连接器会从最新的消息开始读取。

## 你的Mac尚未连接

如果Mac处于睡眠、关机状态，或应用已关闭，卡片会显示**你的Mac尚未连接**。不会丢失任何内容：Mac恢复连接后，应用会读取这期间收到的消息。Mac离线时你批准的回复不会发送。等Mac恢复连接后，请重新发送。

## 移除

依次选择**连接**，打开iMessage，选择**详情**，然后选择**断开连接**。接着在桌面应用的**设置**中关闭**iMessage**。
