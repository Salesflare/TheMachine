---
title: Signal聊天
area: connections
summary: 像手机的关联设备一样读取你的Signal聊天和群组。只有你批准后才会回复。
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 799a81f9fe51f3cc
---
## 读取内容

像Signal Desktop一样，作为手机的关联设备读取你的聊天和群组。Signal不会向新关联的设备发送旧消息，因此它会从关联时开始读取。新消息通常会在约15秒内到达你的Machine。

在[收件箱](inbox.md)中，一个带圈的勾号表示已发送，两个表示已送达，两个实心勾号表示已读。在群组中，这些回执可能只来自一位成员。只有双方都开启已读回执时，Signal才会分享已读回执。

照片、语音消息和文件只会显示类型（“发送了一张照片”），不会显示内容。阅后即焚媒体不会保留任何内容。编辑和删除会同步手机上的更改，阅后即焚消息的计时结束后，也会从你的Machine中消失。

动态、表情回应、通话和“发给自己”消息会跳过。不会有任何消息被标记为已读。

## 可发送内容

向已有对话发送文字。在对话中输入时，消息不会引用其他内容。只有在待办草稿创建后，有其他人在同一对话中发过消息时，草稿才会引用原消息。消息会逐条发送，每条之间会稍作停顿。

如果待办通过电子邮件收到，但你会在Signal上联系那个人，可以在待办的聊天中说明。The Machine会找到你和对方已有的对话，并将草稿切换为Signal，供你检查和发送。它不会新建对话。

## 连接

1. 在控制面板中打开**连接**，然后打开**聊天**，并选择Signal聊天。
2. 在手机的Signal中，打开“设置”>**已关联设备**>**关联新设备**，然后扫描二维码。

扫描需要第二个屏幕：Signal只能通过二维码关联设备。也可以在终端中运行`assistant connect signal`，然后扫描终端显示的二维码。

你的Machine会将关联设备的密钥保存在本机，不会将密钥发送到其他地方。

## 停止工作时

它使用非官方Signal客户端signal-cli。你的Machine会下载指定版本，并在运行前检查校验和。Signal可能随时停止接受该客户端。

- **Signal已取消与这台Machine的关联**：你在手机上移除了关联设备，或Signal结束了关联。点击**连接**中的**重新连接**，然后扫描新二维码。
- **为Signal更新The Machine**：Signal不再接受这台Machine的Signal客户端。请更新The Machine。

## 移除

打开**连接**，选择Signal聊天，然后点击**详情**>**断开连接**。你的Machine会删除密钥以及为Signal保留的内容。然后也在手机上移除它：打开Signal，进入“设置”>**已关联设备**，点击The Machine并取消关联。
