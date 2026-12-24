---
title: Signal聊天
area: connections
summary: 以手机的关联设备身份读取Signal聊天和群组。只有经你批准后才会回复。
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: e184ede095f018e8
---
## 读取的内容

你的聊天和群组会像Signal Desktop一样，以手机的关联设备身份读取。Signal不会向新关联的设备提供较早的消息，因此只会从关联设备后续收到的消息开始读取。新消息通常会在约15秒内送达你的Machine。

在[收件箱](inbox.md)中，你发送的消息旁边会在时间后显示带圈的勾号。一个表示已发送，两个表示已送达，两个实心勾号表示已读。在群组中，回执可能只来自一位成员。只有双方都开启已读回执时，Signal才会分享已读回执。

照片、语音消息和文件只会显示类型（“发送了一张照片”），不会显示内容。阅后即焚媒体不会保留任何内容。消息编辑和删除会同步手机上的变化，阅后即焚消息计时结束后也会从你的Machine中消失。

群组中被提及的人会显示为“@”加姓名；如果聊天中没有对方的姓名，则显示号码。

动态、通话和Note to Self不会同步。任何消息都不会被标记为已读。

## 可以发送的内容

可以向已有聊天发送文字。在对话中输入消息时，发送的消息不会引用原消息。只有在同一聊天中有人后来发过消息，待办草稿才会引用原消息。消息会逐条发送，每条之间会稍作停顿。

如果待办来自邮件，但你在Signal上和那个人聊天，可以在待办的聊天中说明这一点。The Machine会找到你和对方已有的聊天，并将草稿切换到Signal，供你查看并发送。它不会新建聊天。

回应会显示在消息上。将鼠标悬停在消息上，或长按消息，即可通过已关联的Signal账号回应。再次选择相同的表情可移除回应，选择其他表情则会替换它。

## 连接

1. 在控制面板中打开**连接**，然后打开**聊天**，并选择Signal聊天。
2. 在手机的Signal中，打开设置、**已关联设备**、**关联新设备**，然后扫描二维码。

扫描二维码需要第二个屏幕：Signal只能通过二维码关联设备。也可以在终端中运行`assistant connect signal`，然后扫描终端中显示的二维码。

你的Machine会在本机保留关联设备的密钥。密钥不会离开你的Machine。

## 停止工作时

它使用非官方Signal客户端signal-cli。你的Machine会下载固定版本，并在运行前检查校验和。Signal随时可能停止接受该客户端。

- **Signal已取消与这台Machine的关联**：你在手机上移除了它，或者Signal结束了关联。前往**连接**，点击**重新连接**，然后扫描新二维码。
- **为Signal更新The Machine**：Signal不再接受这台Machine的Signal客户端。请更新The Machine。

## 移除

打开**连接**，选择Signal聊天，再选择**详情**，然后点击**断开连接**。你的Machine会删除密钥以及为Signal保留的内容。然后也要在手机上移除它：打开Signal、设置、**已关联设备**，点击The Machine并取消关联。
