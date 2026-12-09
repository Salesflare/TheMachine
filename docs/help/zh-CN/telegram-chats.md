---
title: Telegram聊天
area: connections
summary: 以你账号的独立设备身份读取Telegram聊天和小群消息。只有你批准后才会回复。
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 2ef46f47031fad61
---
## 会读取哪些内容

以你Telegram账号的已登录设备身份读取你的私聊和最多50人的群组，就像Telegram Desktop一样。连接后，会读取最近7天的消息，以及之后收到的消息。新消息通常会在约15秒内到达你的Machine。

不会读取频道、机器人、已保存的消息或Telegram自己的服务消息。已静音和已归档的聊天也会跳过。

不会影响你的已读和在线状态：不会将任何消息标为已读，你的手机仍会将新消息显示为新消息。

这与[Telegram](telegram.md)是分开的。在那里，你自己的机器人会把待办发给你。

## 可以发送哪些内容

只能向已有聊天发送文字，而且需要你先在待办上批准。消息会逐条发送，中间会暂停。

如果待办是通过邮件收到的，但你在Telegram上和对方聊天，可以在待办的聊天中说明。The Machine会找到你和对方已有的聊天，并将草稿切换到Telegram，供你检查和发送。不会发起新聊天。

## 连接

1. 在控制面板中打开**连接**，然后选择**聊天**，再选择Telegram聊天。
2. 选择**用另一台设备上的Telegram扫描二维码**。
3. 在手机上打开Telegram，进入**设置**>**设备**，点击**关联桌面设备**并扫描二维码。
4. 如果你的账号设置了云密码，请按提示输入。密码会发送给Telegram，不会被保存。

在手机上，表单会优先显示**获取手机号验证码**，因为无法在同一屏幕上扫描二维码。表单会说明Telegram把验证码发送到了哪里：你另一台设备上的Telegram应用、短信或登录邮箱。如果没收到验证码，点击**重新发送验证码**。

在自己的电脑上，还需要使用你自己的Telegram应用ID。前往[my.telegram.org](https://my.telegram.org)，在API开发工具中创建应用ID，然后在表单中填写api_id和api_hash。

也可以在终端中运行`assistant connect telegram`，然后扫描终端中显示的二维码。

## 连接中断时

- **已退出Telegram**：Telegram结束了此设备的登录，或你在手机上退出了此设备。前往**连接**并点击**重新连接**。
- **Telegram不再接受此应用ID**：Telegram不再接受此Machine使用的应用ID。在点击**重新连接**并添加你自己的应用ID之前，不会读取或发送任何内容。

Telegram可能会限制或终止来自The Machine这类应用的登录。

## 图片

对于Graph中没有头像的人，The Machine会通过读取聊天时使用的同一登录，向Telegram请求他们的头像。每天最多50张，而且只针对The Machine会读取其聊天的对象。不会向他们发送任何内容。如果有人不允许你查看其头像，他们仍会显示为没有头像。

## 移除连接

打开**连接**，选择Telegram聊天，再点击**详情**，然后点击**断开连接**。你的Machine会退出Telegram，并删除为Telegram保留的数据。

也可以在手机上结束会话：在Telegram中打开**设置**>**设备**，点击The Machine并结束会话。
