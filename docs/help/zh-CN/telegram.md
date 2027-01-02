---
title: Telegram
area: connections
summary: 在Telegram中接收待办，使用与控制面板相同的按钮，也可以在那里向The Machine提问。此功能为可选。
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Use a bot of your own, Add my bot, Add more any time, Disconnect Telegram
translated: 9f76a3bde95a2b41
---
## 功能介绍

在你的[工作时间](work-hours.md)内通过Telegram接收待办。每条待办都带有控制面板中的按钮：**执行**、**稍后处理**、**要求修改**、**标记为已完成**、**不需要**，以及用于发送预先拟好消息的**发送**。如果想让The Machine读取你的Telegram聊天记录，请参阅[Telegram聊天](telegram-chats.md)。

此功能为可选：手机应用也会以通知的形式发送相同的待办。

## 可以发送什么

仅适用于发给你的消息。发给其他人的消息仍需你在待办中批准。

## 连接Telegram

无需创建或复制，The Machine为每个人都准备了机器人。

1. 在“设置”>“通知”中，点击Telegram旁边的**连接**。Telegram会打开The Machine的机器人。
2. 在10分钟内点击**开始使用**。
3. 检查“设置”中的名称。如果不是你的名称，点击**撤销**。

托管版Machine的设置页面上也有**连接**。如果是在自己的电脑上使用，先[将你的Machine与账号配对](friends.md#a-machine-on-your-own-computer)。那里没有**连接**？你的Machine可能还需要更新。无论哪种情况，都可以使用自己的机器人。

一个Telegram账号只能连接一个Machine。如果将它连接到另一个Machine，之前连接的Machine就不会再向这里发送消息。

The Machine的机器人会通过我们的服务器转发你的消息。消息会加密后发送到你的Machine，你的Machine收到后就会删除，最长不超过24小时。你的Machine发给你的消息也会经过转发，但不会保留。如果你的Machine已关闭，机器人会告诉你消息正在等待处理。使用自己的机器人时，消息会直接从你的Machine发送到Telegram。Telegram可以读取你与任何机器人的所有消息。

## 改用The Machine的机器人

你创建的机器人会继续正常工作，在你选择切换前一切都不会改变。要切换，请在“设置”>“通知”中点击Telegram旁边的**使用The Machine的机器人**，然后点击**开始**。如果那里显示**连接**按钮，请点击它。

之后，新的待办会由The Machine的机器人发送。旧机器人中的最新消息会以控制面板链接替代原有按钮。前10分钟内点击**撤销**即可切回旧机器人。之后，点击**断开连接**会停用The Machine的机器人，你可以使用令牌重新添加自己的机器人。

## 改用自己的机器人

使用托管版Machine：

1. 在Telegram中给@BotFather发消息，并发送/newbot。复制它提供的令牌。
2. 在设置页面的**随时都可以添加**下，打开Telegram并点击**使用自己的机器人**。粘贴令牌，然后点击**添加我的机器人**。

随时都可以添加。

在自己的电脑上，安装程序会询问你是否要添加；也可以使用你的Telegram用户ID运行`assistant telegram on`。

## 这会如何更改你的OpenClaw

仅在你自己的电脑上生效，而且只有待办通过OpenClaw机器人发送时才会生效。安装程序会在OpenClaw中一次性设置两项内容。如果你之前没有设置过，安装程序会说明这一点：

- 关闭链接预览（`channels.telegram.linkPreview`）。否则，Telegram会在你点击消息中的第一个链接前自动打开它。
- 如果你已连接[Machine健康](gateway-log.md)，会记录哪条消息得到了回复（`logging.audit.messages`）。这项记录保存在你的电脑上，不包含消息内容。这样你就能知道哪些消息没有得到回复。

你可以随时将这些设置改回去，The Machine不会再次设置。使用专供The Machine使用的机器人（见下文）时，既不需要这两项设置，也不会设置它们。

## 为待办创建专属机器人

通过OpenClaw的机器人启用Telegram后，可以为The Machine设置一个专用机器人。这样，它的按钮就始终有效，你也可以用语音消息回复**要求修改**。

1. 在Telegram中给@BotFather发消息，并发送/newbot。复制它提供的令牌。
2. 在“设置”>“通知”中，点击Telegram旁边的**设置**或**使用自己的机器人**，粘贴令牌，然后点击**连接**。
3. 点击**打开Telegram**，然后在新机器人中点击“开始”。只有你能这样操作，你的机器人不会回复其他人。

之后，新的待办、提醒和问题都会发送到这里。旧机器人中的最新消息会用控制面板链接替代原来的按钮。你不需要在@BotFather中更改其他设置。

## 随时提问

在The Machine的机器人或你自己的机器人中，输入或说出想了解的内容，例如：“我答应Sam什么了？”它会查找你的消息、会议、人员和待办。

- 工作会立即变成待办并开始处理，例如：“告诉Sam周五没问题。”结果会发回Telegram。未经你确认，不会发送任何内容。
- 照片和文件：可以在提问时一并发送，也可以转发消息并说明要如何处理。
- 贴纸：发送爱心贴纸或爱心表情，就会收到一张来自机器人自带贴纸包的贴纸。也可以直接索要，例如：“给我发一张派对贴纸。”如果机器人找不到匹配的贴纸，或者你在等待答复时发送贴纸，它就会发到聊天中。你输入的👍可以表示同意，但贴纸不能。
- 表情回应：此功能目前正向部分用户开放测试。回应答复后，应用中也会显示这条回应。对于问题，你的回应就是答复。在应用中添加的回应不会显示在Telegram中。请参阅[用表情回应](main-chat.md#react-with-an-emoji)。
- 如果你的Machine正在重启，或Telegram暂时无法使用，等它们恢复后就会收到答复。如果答复在传送途中被截断，你的Machine会告诉你答复可能没有送达。
- 要继续，直接输入即可。这与应用中的[聊天](main-chat.md)是同一段对话，会一直保留，直到你删除它。发送/new即可重新开始。

可提问的内容和示例，请参阅：[在Slack和Telegram中向The Machine提问](ask-in-chat.md)。

在同一位置点击**断开连接**，即可切回旧机器人，并从你的Machine中移除令牌。

## 移除Telegram

- The Machine的机器人：在“设置”>“通知”中点击Telegram旁边的**断开连接**，或向机器人发送/disconnect。
- 自己的机器人，托管版Machine：在设置页面点击**断开Telegram连接**。你的Machine会移除该机器人及其令牌。
- 自己的机器人，自己的电脑：运行`assistant telegram off`。加上`--remove-bot`还会清除机器人信息。

## 在Telegram中删除自己的机器人

给@BotFather发消息，发送/deletebot，然后选择你的机器人。
