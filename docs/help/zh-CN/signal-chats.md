---
title: Signal聊天
area: connections
summary: 将你的Signal聊天和群组作为手机的关联设备读取。只有经你批准后才会回复。
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: a507ab1e3671faa1
---
## 会读取哪些内容

你的聊天和群组会像Signal Desktop一样，作为手机的关联设备读取。Signal不会向新关联的设备提供较早的消息，因此它会从关联时开始读取。新消息通常会在约15秒内送达你的Machine。

在[收件箱](inbox.md)中，你发送的消息旁边会在时间处显示带圈的勾号。一个表示已发送，两个表示已送达，两个填充的勾号表示已读。在群组中，这些回执可能只来自一位成员。只有双方都开启已读回执时，Signal才会分享已读回执。

照片、语音消息和文件会显示其类型（“发送了一张照片”），不会显示内容。“查看一次”的媒体不会保留任何内容。编辑和删除会与手机上的操作保持一致，限时消息到期后也会从你的Machine中消失。

动态、通话和Note to Self不会读取。消息不会被标记为已读。

## 可以发送哪些内容

向现有聊天发送文字。在对话中输入时，消息不会引用其他消息。只有在同一聊天中有人在之后发过消息，待办草稿才会引用原始消息。消息会逐条发送，发送之间会稍作停顿。

如果待办是通过邮件收到的，但你会在Signal上联系对方，请在待办的聊天中说明。The Machine会找到你与对方已有的聊天，并将草稿切换到Signal，供你查看和发送。它不会发起新聊天。

回应会显示在消息上。将鼠标悬停在消息上，或长按消息，即可通过关联的Signal账号回应。再次选择同一个表情即可移除回应，选择其他表情则会替换它。

## 连接

1. 在控制面板中，打开**连接**，再打开**聊天**，然后选择Signal聊天。
2. 在手机的Signal中，打开“设置”>“关联设备”>“关联新设备”，然后扫描二维码。

扫描二维码需要第二块屏幕：Signal只能通过二维码关联设备。你也可以在终端中运行`assistant connect signal`，然后扫描终端显示的二维码。

你的Machine会在本机保存关联设备的密钥。密钥不会离开你的Machine。

## 停止工作时

它使用非官方Signal客户端signal-cli。你的Machine会下载指定版本，并在运行前校验校验和。Signal随时可能停止接受这个客户端。

- **Signal已取消与这台Machine的关联**：你在手机上移除了它，或Signal结束了关联。按**重新连接**，然后扫描新二维码。
- **为Signal更新The Machine**：Signal不再接受这台Machine上的Signal客户端。请更新The Machine。

## 移除

打开**连接**，选择Signal聊天，点击**详情**，然后点击**断开连接**。你的Machine会删除密钥以及为Signal保存的内容。之后也要在手机上移除它：打开Signal，进入“设置”>“关联设备”，点击The Machine并取消关联。
