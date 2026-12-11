---
title: Signal聊天
area: connections
summary: 将Signal聊天和群组作为手机的关联设备读取。仅在你批准后才会回复。
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 608a541188a59407
---
## 读取的内容

你的聊天和群组会像Signal Desktop一样，作为手机的关联设备读取。Signal不会向新关联的设备提供更早的消息，因此只有关联后收到的消息才会被读取。新消息通常会在约15秒内到达你的Machine。

在[收件箱](inbox.md)中，一个带圈的对勾表示已发送，两个表示已送达，两个实心对勾表示已读。在群组中，这些回执可能只来自一位成员。只有双方都开启已读回执时，Signal才会分享已读回执。

照片、语音消息和文件会显示其类型（“发送了一张照片”），不会显示内容。阅后即焚媒体不会保留任何内容。编辑和删除会与手机上的操作保持一致，限时消息到期后也会从你的Machine中消失。

动态、表情回应、通话和Note to Self不会同步。消息不会被标记为已读。

## 可以发送的内容

只能向已有聊天发送文本，而且必须先在待办中批准。如果有帮助，回复会引用所回复的消息。消息会逐条发送，每条之间会有间隔。

如果待办来自电子邮件，但你在Signal上与对方聊天，请在待办的聊天中说明。The Machine会找到你和对方已有的聊天，并将草稿切换到Signal，供你检查和发送。它不会发起新聊天。

## 连接

1. 在控制面板中，打开**连接**，然后打开**聊天**，再选择Signal聊天。
2. 在手机的Signal中，打开设置，依次点击**已关联设备**和**关联新设备**，然后扫描二维码。

扫描需要第二个屏幕，因为Signal只能通过二维码关联设备。或者，在终端中运行`assistant connect signal`，然后扫描终端中显示的二维码。

你的Machine会在本机保存关联设备的密钥。密钥不会离开你的Machine。

## 停止工作时

The Machine使用signal-cli，这是一个非官方的Signal客户端。你的Machine会下载指定版本，并在运行前检查其校验和。Signal随时可能停止接受该客户端。

- **Signal已取消与这台Machine的关联**：你在手机上移除了关联，或Signal终止了关联。按**重新连接**，然后扫描新二维码。
- **为Signal更新The Machine**：Signal不再接受此Machine的Signal客户端。请更新The Machine。

## 移除

打开**连接**，选择Signal聊天，再选择**详情**，然后点击**断开连接**。你的Machine会删除密钥以及为Signal保存的内容。然后也在手机上移除关联：打开Signal，进入设置，点击**已关联设备**，再点击The Machine并取消关联。
