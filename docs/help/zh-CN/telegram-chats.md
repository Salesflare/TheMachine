---
title: Telegram聊天
area: connections
summary: 以你账号的设备身份读取Telegram聊天和小群组。只有经你批准后才会回复。
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, machine/chat_stores/telegram_store.py, next_actions.py
translated: c816861f7d1c3928
---
## 读取的内容

它会像Telegram Desktop一样，作为你自己的Telegram账号中已登录的设备，读取私人聊天和最多50人的群组。连接后，它会读取最近7天的消息，以及之后收到的新消息，包括你的Machine关闭期间收到的消息。新消息通常会在约15秒内到达你的Machine。

在[收件箱](inbox.md)中，一个勾表示Telegram已收到消息。两个勾表示有人已读。在群组中，读消息的人可能是任何其他成员。Telegram不会显示单独的送达勾。

它不会读取频道、机器人、已保存的消息或Telegram自己的服务消息。已静音和已归档的聊天也会跳过。

它不会影响你的已读状态或在线状态：不会将任何消息标记为已读，你的手机仍会把新消息显示为未读。

这与[Telegram](telegram.md)是分开的，后者会通过你自己的机器人向你发送待办。

## 可以发送的内容

只有在你批准待办后，才能向已有聊天发送一条文字消息。消息会逐条发送，中间稍作停顿。

如果待办来自邮件，但你在Telegram上和对方聊天，可以在待办的聊天中说明。The Machine会找到你和对方已有的聊天，并将草稿切换到Telegram，供你检查和发送。它不会发起新聊天。

将鼠标悬停在消息上或长按消息，即可通过已关联的Telegram账号添加表情回应。再次选择该表情即可移除，选择其他表情则会替换它。聊天可能会限制可用的表情。

## 连接

1. 在控制面板中，打开**连接**，再打开**聊天**，然后选择Telegram聊天。
2. 选择**使用另一台设备上的Telegram扫描二维码**。
3. 在手机上的Telegram中，打开设置、设备，选择**关联桌面设备**，然后扫描二维码。
4. 如果账号设置了云密码，请按提示输入。密码会发送给Telegram，不会保存。

在手机上，表单会优先显示**获取手机号验证码**，因为无法在同一屏幕上扫描二维码。表单会说明Telegram将验证码发送到了哪里：你另一台设备上的Telegram应用、短信或登录邮箱。没收到验证码？点击**重新发送验证码**。

在自己的电脑上，你还需要自己的Telegram应用ID。在[my.telegram.org](https://my.telegram.org)的API development tools下创建应用，然后在表单中填写App ID (api_id)和App hash (api_hash)。

也可以在终端中运行`assistant connect telegram`，然后扫描终端中显示的二维码。

## 连接中断时

- **已退出Telegram**：Telegram结束了此设备的登录，或者你在手机上将其退出。点击**连接**中的**重新连接**。
- **Telegram不再接受此应用ID**：Telegram不再接受此Machine使用的应用ID。在点击**重新连接**并添加自己的应用ID之前，不会读取或发送任何内容。

Telegram可能会限制或结束来自The Machine等应用的登录。

## 图片

对于Graph中没有头像的人，The Machine会通过读取聊天的同一登录方式向Telegram请求他们的头像。每天最多50人，且只会请求它读取的聊天中的人。不会向他们发送任何内容。对你隐藏头像的人仍不会显示头像。

## 移除连接

打开**连接**，再打开Telegram聊天，选择**详情**，然后点击**断开连接**。你的Machine会退出Telegram，并删除为Telegram保存的内容。

也可以在手机上结束会话：在Telegram中打开设置、设备，点击The Machine，然后结束会话。
