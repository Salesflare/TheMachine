---
title: Telegram
area: connections
summary: 通过自己的机器人在Telegram中接收待办，使用与控制面板相同的按钮，也可以在那里向The Machine提问。此功能为可选。
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: 2d385d0461f784bd
---
## 功能介绍

在Telegram中，通过自己的机器人接收待办，并且只会在你的[工作时间](work-hours.md)内发送。每条待办都附有控制面板上的按钮：**执行**、**稍后处理**、**要求修改**、**标记为已完成**、**不需要**，以及用于发送预先编辑好消息的**发送**。如果想让The Machine读取你的Telegram聊天记录，请参阅[Telegram聊天](telegram-chats.md)。

此功能为可选：手机应用也会以通知的形式发送相同的待办。

## 可以发送什么

机器人只会向你发送消息。向其他人发送消息，仍需要你在待办中批准。

## 连接Telegram

使用托管版Machine：

1. 在Telegram中给@BotFather发消息，并发送/newbot。复制它提供的令牌。
2. 在设置页面的**随时添加更多**下，打开Telegram，粘贴令牌，然后点击**添加我的机器人**。

随时都可以添加。

在自己的电脑上，安装程序会询问你是否要添加；也可以使用你的Telegram用户ID运行`assistant telegram on`。

## 这会如何更改你的OpenClaw

仅在你自己的电脑上生效，而且只有待办通过OpenClaw机器人发送时才会生效。安装程序会在OpenClaw中一次性设置两项内容。如果你之前没有设置过，安装程序会说明这一点：

- 关闭链接预览（`channels.telegram.linkPreview`）。否则，Telegram会在你点击消息中的第一个链接前自动打开它。
- 如果你已连接[Machine健康](gateway-log.md)，会记录哪条消息得到了回复（`logging.audit.messages`）。这项记录保存在你的电脑上，不包含消息内容。这样你就能知道哪些消息没有得到回复。

你可以随时将这些设置改回去，The Machine不会再次设置。使用专供The Machine使用的机器人（见下文）时，既不需要这两项设置，也不会设置它们。

## 为待办创建专属机器人

启用Telegram后，The Machine可以有一个仅供它使用的机器人。这样，它的按钮就能始终正常使用，你也可以通过语音消息回复**要求修改**。

1. 在Telegram中给@BotFather发消息，并发送/newbot。复制它提供的令牌。
2. 在“设置”>“通知”中，找到Telegram，点击**设置**，粘贴令牌，然后点击**连接**。
3. 点击**打开Telegram**，然后在新机器人中点击**开始**。只有你能这样做，机器人不会回复其他人。

之后，新的待办、提醒和问题都会发送到这里。旧机器人中的最新消息会用控制面板链接替代原来的按钮。你不需要在@BotFather中更改其他设置。

## 随时提问

在这个机器人中输入或说出你想知道的内容，例如：“我答应Sam什么了？”它会搜索你的消息、会议、联系人和待办。

- 工作会立即变成待办并开始处理，例如：“告诉Sam周五没问题。”结果会发回Telegram。未经你确认，不会发送任何内容。
- 照片和文件：可以在提问时一并发送，也可以转发消息并说明要如何处理。
- 如果你的Machine正在重启，或Telegram暂时不可用，恢复后就会收到答复。
- 想继续聊，直接输入即可。它会记住最近一周的消息。发送/new即可重新开始。

可提问的内容和示例，请参阅：[在Slack和Telegram中向The Machine提问](ask-in-chat.md)。

在同一位置点击**断开连接**，即可切回旧机器人，并从你的Machine中移除令牌。

## 移除Telegram

- 使用托管版Machine：在设置页面点击**断开连接Telegram**。你的机器人及其令牌会从你的Machine中移除。
- 在自己的电脑上：运行`assistant telegram off`。添加`--remove-bot`还会清除机器人信息。

## 在Telegram中删除机器人

给@BotFather发消息，发送/deletebot，然后选择你的机器人。
