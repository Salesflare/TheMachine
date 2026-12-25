---
title: Telegram
area: connections
summary: 用自己的机器人在Telegram接收待办，按钮与控制面板相同，也可以在那里向The Machine提问。此功能为可选。
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: c3f57d1bec794d67
---
## 功能介绍

通过自己的机器人，在Telegram中接收待办，且只会在你的[工作时间](work-hours.md)内发送。每条待办都附有与控制面板相同的按钮：**执行**、**稍后处理**、**要求修改**、**标记为已完成**、**不需要**，以及用于发送预先编辑好的消息的**发送**。如果想让The Machine读取你的Telegram聊天内容，请参阅[Telegram聊天](telegram-chats.md)。

此功能为可选：手机应用也会通过通知发送相同的待办。

## 可发送的内容

机器人只会向你发送消息。发给其他人的消息仍需你在待办中批准。

## 连接

如果使用托管版Machine：

1. 在Telegram中给@BotFather发消息，并发送/newbot。复制它提供的令牌。
2. 在设置页面的**随时添加更多**下，打开Telegram，粘贴令牌，然后点击**添加我的机器人**。

想什么时候添加都可以。

如果在自己的电脑上使用，安装程序会询问令牌；也可以运行`assistant telegram on`并提供你的Telegram用户ID。

## 为待办单独设置机器人

启用Telegram后，可以为The Machine设置一个专用机器人。这样，它的按钮就会始终有效，你也可以通过语音消息回复**要求修改**。

1. 在Telegram中给@BotFather发消息，并发送/newbot。复制它提供的令牌。
2. 在“设置”>“通知”中，点击Telegram旁边的**设置**，粘贴令牌，然后点击**连接**。
3. 点击**打开Telegram**，然后在新机器人中点击“开始”。只有你能这样做，机器人不会回复其他人。

从那以后，新的待办、提醒和问题都会发送到这里。旧机器人的最新消息会显示控制面板链接，替代原来的按钮。你不需要在@BotFather中更改其他内容。

## 随时向它提问

在这个机器人中输入或说出你想了解的内容，例如：“我答应Sam什么了？”它会查找你的消息、会议、联系人和待办。

- 工作会立即变成待办并开始执行：“告诉Sam，周五可以。”结果会在Telegram中发回。未经你确认，不会发送任何内容。
- 照片和文件：可以连同问题一起发送，也可以转发一条消息，并说明要如何处理。
- 想继续聊，直接发消息即可。它会记住最近一周的消息。发送/new即可重新开始。

在同一位置点击**断开连接**，即可切回旧机器人，并从你的Machine中移除令牌。

## 移除

- 托管版Machine：在设置页面点击**断开Telegram连接**。你的机器人及其令牌会从你的Machine中移除。
- 自己电脑上的Machine：`assistant telegram off`。如要同时忘记该机器人，请添加`--remove-bot`。

## 在Telegram中删除机器人

给@BotFather发消息，发送/deletebot，然后选择你的机器人。
