---
title: Telegram聊天
area: connections
summary: 读取你Telegram账号作为登录设备可访问的聊天和小群组。只有你批准后才会回复。
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 474076162fdfb5b2
---
## 会读取什么

你的私聊和最多50人的群组，读取方式和Telegram Desktop类似，是以你自己的Telegram账号登录的设备。连接后会读取最近7天的消息，之后读取新消息。新消息通常会在约15秒内到达你的Machine。

在[收件箱](inbox.md)中，一个勾表示Telegram已收到消息。两个勾表示有人已读。在群组中，任何其他成员都可能是已读的人。Telegram不会显示单独的送达勾。

它不会读取频道、机器人、已保存的消息或Telegram自己的服务消息。已静音和已归档的聊天也会跳过。

它不会影响你的已读和在线状态：消息不会被标记为已读，你的手机仍会把新消息显示为未读。

这与[Telegram](telegram.md)是分开的，后者会通过你自己的机器人发送待办。

## 可以发送什么

只有在你批准待办后，才会向已有聊天发送文字。消息会逐条发送，中间会稍作停顿。

如果待办来自邮件，但你在Telegram上和对方聊天，可以在待办的聊天中说明。The Machine会找到你和对方已有的聊天，并将草稿切换到Telegram，供你检查和发送。它不会发起新聊天。

## 连接

1. 在控制面板中打开**连接**，再打开**聊天**，然后选择Telegram聊天。
2. 选择**用另一台设备上的Telegram扫描二维码**。
3. 在手机上打开Telegram，进入设置、设备，点击**关联桌面设备**，然后扫描二维码。
4. 如果你的账号设有云密码，请在提示时输入。密码会发送给Telegram，不会被保存。

在手机上，表单会首先显示**获取手机号验证码**，因为无法在同一屏幕上扫描二维码。页面会说明Telegram将验证码发送到了哪里：另一台设备上的Telegram应用、短信或登录邮箱。没有收到验证码？点击**重新发送验证码**。

在自己的电脑上，你还需要一个自己的Telegram应用ID。前往[my.telegram.org](https://my.telegram.org)，在API开发工具中创建应用ID，然后在表单中填写api_id和api_hash。

或者在终端中运行`assistant connect telegram`，然后扫描终端中显示的二维码。

## 连接中断时

- **已退出Telegram**：Telegram结束了此设备的登录，或者你在手机上退出了该设备。点击**连接**中的**重新连接**。
- **Telegram不再接受此应用ID**：Telegram不再接受此Machine使用的应用ID。点击**重新连接**并添加自己的应用ID之前，不会读取或发送任何内容。

Telegram可能会限制或结束The Machine这类应用的登录。

## 图片

对于Graph中没有头像的人，The Machine会通过读取聊天所用的同一登录方式，向Telegram请求他们的头像。每天最多请求50张，而且只针对出现在它读取的聊天中的人。不会向他们发送任何内容。如果有人不让你查看头像，头像仍会留空。

## 移除连接

打开**连接**，再打开Telegram聊天，点击**详情**，然后点击**断开连接**。你的Machine会退出Telegram，并删除为Telegram保留的内容。

也可以在手机上结束连接：在Telegram中打开设置、设备，点击The Machine，然后结束该会话。
