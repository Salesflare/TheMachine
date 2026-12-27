---
title: Signal聊天
area: connections
summary: 将Signal聊天和群组作为手机的关联设备读取。只有经过你批准后才会回复。
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: 79a5eb335203c5b4
---
## 会读取哪些内容

你的聊天和群组会像Signal Desktop一样，作为手机的关联设备读取。Signal不会向新关联的设备提供较早的消息，因此关联后才会开始读取。新消息通常会在约15秒内到达你的Machine。

在[收件箱](inbox.md)中，你发送的消息旁边会在时间处显示带圈的勾号。一个表示已发送，两个表示已送达，两个填充的勾号表示已读。在群组中，这些回执可能只来自一位成员。只有双方都开启了已读回执，Signal才会分享已读回执。

照片、语音消息和文件只会显示其类型（“发送了一张照片”），不会显示内容。阅后即焚媒体不会保留任何内容。编辑和删除会与手机上的情况同步，消失消息会在计时结束后从你的Machine中移除。

聊天会显示个人或群组的名称。Signal之后获取到名称时，较早的消息也会显示该名称。

群组中被提及的人会显示为“@”加上姓名；如果聊天中没有他们的姓名，则会显示号码。

不会读取动态、通话和Note to Self。任何消息都不会标记为已读。

## 可以发送哪些内容

向现有聊天发送文本。在对话中输入时，消息不会引用其他消息。只有在待办草稿生成后，有其他人在同一聊天中发过消息时，待办草稿才会引用原消息。消息会逐条发送，每条之间会稍作停顿。

如果待办通过电子邮件收到，但你在Signal上与发件人聊天，请在待办的聊天中说明。The Machine会找到你与对方现有的聊天，并将草稿切换到Signal，供你检查和发送。它不会新建聊天。

回应会显示在消息上。将鼠标悬停在消息上，或长按消息，即可从你关联的Signal账号发送回应。再次选择相同的表情符号即可移除回应，也可以选择其他表情符号替换它。

## 连接

1. 在控制面板中，打开**连接**，再打开**聊天**，然后选择Signal聊天。
2. 在手机的Signal中，打开“设置”>“已关联设备”>“关联新设备”，然后扫描二维码。

扫描需要第二个屏幕：Signal只能通过二维码关联设备。也可以在终端中运行`assistant connect signal`，然后扫描终端中显示的二维码。

你的Machine会将关联设备的密钥保存在本机，不会将密钥传出。

## 停止工作时

它使用signal-cli，这是一个非官方的Signal客户端。你的Machine会下载指定版本，并在运行前检查校验和。Signal可能随时停止接受该客户端。

- **Signal已取消与这台Machine的关联**：你在手机上移除了它，或Signal结束了关联。点击**连接**中的**重新连接**，然后扫描新的二维码。
- **为Signal更新The Machine**：Signal不再接受这台Machine的Signal客户端。请更新The Machine。

## 移除

打开**连接**中的Signal聊天，选择**详情**，然后选择**断开连接**。你的Machine会删除密钥以及为Signal保存的内容。然后也在手机上将其移除：打开Signal的“设置”>“已关联设备”，点击The Machine并取消关联。
