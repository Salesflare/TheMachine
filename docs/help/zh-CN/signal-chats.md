---
title: Signal聊天
area: connections
summary: 作为手机的关联设备读取你的Signal聊天和群组。只有你批准后才会回复。
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: aeff4b209d06c870
---
## 读取内容

你的聊天和群组会像Signal Desktop一样，作为手机的关联设备读取。Signal不会向新关联的设备提供更早的消息，因此它会从关联时开始读取。新消息通常会在15秒内到达你的Machine。

在[收件箱](inbox.md)中，你发送的消息旁边会在时间处显示带圆圈的勾号。一个表示已发送，两个表示已送达，两个实心勾号表示已读。在群组中，这些回执可能只来自一位成员。只有双方都开启了已读回执时，Signal才会分享已读回执。

照片、语音消息和文件只会显示类型（“发送了一张照片”），不会显示内容。阅后即焚媒体不会保留任何内容。编辑和删除会与手机上的操作保持一致，限时消息到期后也会从你的Machine中消失。

群组中被提及的人会显示为“@”和姓名；如果聊天中没有为对方设置姓名，则会显示号码。

动态、通话和Note to Self不会同步。消息不会被标记为已读。

## 可以发送的内容

可以向已有聊天发送文字。在对话中输入时，消息不会引用其他消息。只有在待办草稿生成后，有其他人在同一聊天中发过消息时，待办草稿才会引用原始消息。消息会逐条发送，每条之间会稍作停顿。

如果待办通过邮件收到，但你在Signal上和对方聊天，请在待办的聊天中说明。The Machine会找到你和对方已有的聊天，并将草稿切换到Signal，供你查看和发送。它不会新建聊天。

回应会显示在消息上。将鼠标悬停在消息上，或长按消息，即可通过关联的Signal账号回应。再次选择相同的表情即可移除，也可以选择其他表情进行替换。

## 连接

1. 在仪表板中打开**连接**，再打开**聊天**，然后选择Signal聊天。
2. 在手机的Signal中打开“设置”>“已关联设备”>“关联新设备”，然后扫描二维码。

扫描需要第二个屏幕：Signal只能通过二维码关联设备。也可以在终端中运行`assistant connect signal`，然后扫描终端中显示的二维码。

你的Machine会将关联设备的密钥保存在本机，不会将密钥传出去。

## 停止工作时

它使用非官方Signal客户端signal-cli。你的Machine会下载指定版本，并在运行前检查校验和。Signal可能随时停止接受该客户端。

- **Signal已取消与这台Machine的关联**：你在手机上移除了它，或Signal结束了关联。按**连接**中的**重新连接**，然后扫描新的二维码。
- **为Signal更新The Machine**：Signal不再接受这台Machine的Signal客户端。请更新The Machine。

## 移除连接

打开**连接**，选择Signal聊天，然后依次选择**详情**和**断开连接**。你的Machine会删除密钥以及为Signal保留的内容。然后也在手机上移除它：打开Signal，进入“设置”>“已关联设备”，点击The Machine并取消关联。
