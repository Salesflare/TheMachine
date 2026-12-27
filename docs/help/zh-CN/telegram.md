---
title: Telegram
area: connections
summary: 通过自己的机器人在Telegram上接收待办，使用与控制面板相同的按钮，还可以在那里向The Machine提问。此功能为可选项。
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: d51225b1e54e4973
---
## 功能介绍

通过自己的机器人在Telegram上接收待办，时间限于你的[工作时间](work-hours.md)。每条待办都带有与控制面板相同的按钮：**执行**、**稍后处理**、**要求修改**、**标记为已完成**、**不需要**，以及用于发送预先准备好的消息的**发送**。如果想让The Machine读取你的Telegram聊天，请参阅[Telegram聊天](telegram-chats.md)。

此功能为可选项：手机应用也会通过通知发送相同的待办。

## 可以发送的内容

机器人只会向你发送消息。发给其他人的消息仍需你在待办中批准。

## 连接Telegram

在托管版Machine上：

1. 在Telegram中给@BotFather发消息，并发送/newbot。复制它提供的令牌。
2. 在设置页面的**随时添加更多**下，打开Telegram，粘贴令牌，然后点击**添加我的机器人**。

想什么时候添加都可以。

在自己的电脑上，安装程序会提示你输入令牌；也可以使用你的Telegram用户ID运行`assistant telegram on`。

## 为待办单独创建机器人

启用Telegram后，The Machine可以使用一个专属机器人。这样，机器人的按钮就会一直有效，你也可以通过语音消息回复**要求修改**。

1. 在Telegram中给@BotFather发消息，并发送/newbot。复制它提供的令牌。
2. 在设置中，点击Telegram旁边的**通知**里的**设置**，粘贴令牌，然后点击**连接**。
3. 点击**打开Telegram**，然后在新机器人中点击“开始”。只有你能这样做，机器人不会回复其他人。

之后，新的待办、提醒和问题都会发送到这个机器人。旧机器人中最新的消息会改为显示指向控制面板的链接，不再显示按钮。你不需要在@BotFather中做其他更改。

## 随时向它提问

在这个机器人中输入或说出你想知道的内容，例如：“我答应Sam什么了？”它会查找你的消息、会议、联系人和待办。

- 工作会变成待办并立即开始执行，例如：“告诉Sam，星期五没问题。”结果会返回到Telegram。未经你确认，不会发送任何内容。
- 照片和文件：可以和问题一起发送，也可以转发一条消息并说明要对它做什么。
- 如果你的Machine正在重启，或Telegram暂时不可用，等恢复后就会收到回答。
- 想继续聊，只要发消息即可。它会记住最近一周的消息。发送/new即可重新开始。

在同一位置点击**断开连接**，即可切回旧机器人，并从你的Machine中移除令牌。

## 移除机器人

- 在托管版Machine上：在设置页面点击**断开Telegram连接**。机器人及其令牌会从你的Machine中移除。
- 在自己的电脑上：`assistant telegram off`。再加上`--remove-bot`，也会删除机器人的信息。

## 在Telegram中删除机器人

给@BotFather发消息，发送/deletebot，然后选择你的机器人。
