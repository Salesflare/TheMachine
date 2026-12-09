---
title: Signal聊天
area: connections
summary: 你的Signal聊天和群组会作为手机的关联设备读取。只有经你批准后才会回复。
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 394f040be6187ec4
---
## 读取内容

你的聊天和群组会像Signal Desktop一样，作为手机的关联设备读取。Signal不会向新关联的设备提供旧消息，因此只有关联后收到的消息才会被读取。新消息大约15秒内会到达你的Machine。

照片、语音消息和文件只会显示类型（“已发送照片”），不会显示内容。阅后即焚媒体不会保留任何内容。编辑和删除会同步手机上的变化，阅后即焚消息的计时结束后，也会从你的Machine中消失。

动态、表情回应、通话和Note to Self会被跳过。不会将任何消息标记为已读。

## 可发送的内容

只有在你批准待办后，才会向已有聊天发送文本。适用时，回复会引用所回复的消息。消息会逐条发送，每条之间会稍作停顿。

如果待办来自邮件，但你想在Signal上联系对方，可以在待办的聊天中说明。The Machine会找到你和对方已有的聊天，并将草稿切换为Signal，供你查看和发送。它不会发起新聊天。

## 连接

1. 在控制面板中，打开**连接**，再打开**聊天**，然后选择Signal聊天。
2. 在手机的Signal中，打开“设置”>**关联设备**>**关联新设备**，然后扫描二维码。

扫描二维码需要第二个屏幕：Signal只能通过二维码关联设备。你也可以在终端中运行`assistant connect signal`，然后扫描终端显示的二维码。

你的Machine会在本机保存关联设备的密钥，不会将密钥传出。

## 连接停止工作时

它使用非官方Signal客户端signal-cli。你的Machine会下载指定版本，并在运行前校验其校验和。Signal可能随时停止接受这个客户端。

- **Signal已取消与这台Machine的关联**：你在手机上移除了它，或Signal结束了关联。在**连接**中点击**重新连接**，然后扫描新二维码。
- **为Signal更新The Machine**：Signal不再接受这台Machine上的Signal客户端。请更新The Machine。

## 移除连接

打开**连接**中的Signal聊天，点击**详情**，然后点击**断开连接**。你的Machine会删除密钥和为Signal保存的内容。然后也在手机上移除它：打开Signal，进入“设置”>**关联设备**，点击The Machine并取消关联。
