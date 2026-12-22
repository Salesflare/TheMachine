---
title: Telegram聊天
area: connections
summary: 读取你的Telegram聊天和小群组，就像你账号中的一台设备。只有你批准后才会回复。
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: f7bce3034a1358aa
---
## 读取的内容

以你Telegram账号中已登录设备的身份读取你的私聊和最多50人的群组，类似Telegram Desktop。连接后会读取最近7天的消息，之后读取新消息。新消息通常会在约15秒内到达你的Machine。

在[收件箱](inbox.md)中，一个勾表示Telegram已收到消息，两个勾表示有人已读。在群组中，任何其他成员读过都算。Telegram不会显示单独的送达勾。

不会读取频道、机器人、已保存的消息或Telegram自己的服务消息。已静音和已归档的聊天也会跳过。

不会影响你的已读状态和在线状态：消息不会被标记为已读，手机上的新消息仍会显示为新消息。

这与[Telegram](telegram.md)是分开的。在那里，你自己的机器人会把待办发给你。

## 可以发送的内容

只能向已有聊天发送文本，而且必须先由你在待办中批准。消息会逐条发送，中间会有间隔。

如果待办是通过邮件收到的，但你会在Telegram上联系对方，请在待办的聊天中说明。The Machine会找到你和对方已有的聊天，并将草稿切换到Telegram，供你审核和发送。它不会发起新聊天。

将鼠标悬停在消息上，或长按消息，即可通过你已关联的Telegram账号添加表情回应。再次选择该表情即可移除，选择其他表情则会替换它。聊天可能会限制可用的表情。

## 连接

1. 在控制面板中打开**连接**，再打开**聊天**，然后选择Telegram聊天。
2. 选择**使用另一台设备上的Telegram扫描二维码**。
3. 在手机上的Telegram中，打开“设置”>“设备”>**关联桌面设备**，然后扫描二维码。
4. 如果你的账号设有云密码，请按提示输入。密码会发送给Telegram，不会保存。

在手机上，表单会优先显示**获取手机号码验证码**，因为无法在同一屏幕上扫描二维码。表单会说明Telegram将验证码发送到了哪里：另一台设备上的Telegram应用、短信或你的登录邮箱。没有收到验证码？点击**重新发送验证码**。

在自己的电脑上，还需要一个属于自己的Telegram应用ID。在[my.telegram.org](https://my.telegram.org)的API development tools中创建，然后在表单中填写App ID（api_id）和App hash（api_hash）。

也可以在终端中运行`assistant connect telegram`，然后扫描终端显示的二维码。

## 连接中断时

- **已退出Telegram**：Telegram结束了此设备的登录，或者你在手机上将其退出。前往**连接**，点击**重新连接**。
- **Telegram不再接受此应用ID**：Telegram不再接受此Machine使用的应用ID。在点击**重新连接**并添加自己的应用ID之前，不会读取或发送任何内容。

Telegram可能会限制或结束来自The Machine等应用的登录。

## 图片

对于Graph中没有头像的人，The Machine会通过读取聊天时使用的同一登录，向Telegram请求他们的个人资料图片。每天最多请求50张，而且只针对其聊天会被读取的人。不会向他们发送任何内容。对你隐藏了头像的人仍不会显示头像。

## 移除

打开**连接**中的Telegram聊天，选择**详情**，然后点击**断开连接**。你的Machine会在Telegram退出登录，并删除为Telegram保留的内容。

也可以在手机上结束登录：在Telegram中打开“设置”>“设备”，点击The Machine，然后结束会话。
