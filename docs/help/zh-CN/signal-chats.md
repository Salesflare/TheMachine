---
title: Signal聊天
area: connections
summary: 你的Signal聊天和群组内容会以手机关联设备的身份读取。只有你批准后才会回复。
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 6906f86b0c6fbbfd
---
## 会读取哪些内容

你的聊天和群组内容会以手机关联设备的身份读取，类似Signal Desktop。Signal不会向新关联的设备提供较早的消息，因此会从关联设备的那一刻起开始读取。新消息通常会在约15秒内到达你的Machine。

在[收件箱](inbox.md)中，你发送的消息旁边会显示带圈的勾号，位于时间旁边。一个表示已发送，两个表示已送达，两个实心勾号表示已读。在群组中，这些回执可能只来自一位成员。只有双方都开启了已读回执，Signal才会分享已读回执。

照片、语音消息和文件会显示其类型（“发送了一张照片”），不会显示内容。阅后即看媒体完全不会保留任何内容。编辑和删除会与手机上的操作保持一致，阅后即焚消息会在计时结束后从你的Machine中消失。

动态、回应、通话和Note to Self不会同步。不会将任何内容标记为已读。

## 可以发送哪些内容

向现有聊天发送文字。在对话中输入时，消息不会引用其他内容。只有在有人之后又在同一聊天中发过消息时，待办草稿才会引用原消息。Signal消息会逐条发送，每条之间会稍作停顿。

如果待办来自邮件，但你会在Signal上联系对方，请在待办的聊天中说明。The Machine会找到你与对方已有的聊天，并将草稿切换到Signal，供你检查并发送。它不会新建聊天。

## 连接

1. 在控制面板中打开**连接**，然后打开**聊天**，再选择Signal聊天。
2. 在手机上的Signal中，打开“设置”>“已关联设备”>“关联新设备”，然后扫描二维码。

扫描需要第二个屏幕：Signal只能通过二维码关联设备。也可以在终端中运行`assistant connect signal`，然后扫描终端中显示的二维码。

你的Machine会在本机保存关联设备的密钥。密钥不会离开本机。

## Signal停止工作时

The Machine使用signal-cli，这是一款非官方的Signal客户端。你的Machine会下载指定版本，并在运行前检查其校验和。Signal可能随时停止接受该客户端。

- **Signal已取消与这台Machine的关联**：你在手机上移除了关联，或Signal结束了关联。按**重新连接**，然后在**连接**中扫描新的二维码。
- **为Signal更新The Machine**：Signal不再接受这台Machine上的Signal客户端。请更新The Machine。

## 移除

打开**连接**，选择Signal聊天，然后依次选择**详情**和**断开连接**。你的Machine会删除密钥以及为Signal保留的内容。之后也要在手机上移除关联：打开Signal，进入“设置”>“已关联设备”，点击The Machine并取消关联。
