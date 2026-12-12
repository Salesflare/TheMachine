---
title: Telegram聊天
area: connections
summary: 读取你Telegram账号中的聊天和小群组，就像一台已登录的设备。只有你批准后才会回复。
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 08acb70bc3207c6a
---
## 读取的内容

你的私人聊天和最多有50人的群组。它会像Telegram Desktop一样，以你Telegram账号中已登录设备的身份读取内容。连接后会读取最近7天的消息，之后读取新消息。新消息通常会在约15秒内到达你的Machine。

在[收件箱](inbox.md)中，一个勾表示Telegram已收到消息，两个勾表示有人已读。在群组中，这个人可以是任何其他成员。Telegram不会显示单独的送达勾号。

它不会读取频道、机器人、已保存的消息或Telegram自己的服务消息。静音和归档的聊天也会跳过。

它不会影响你的已读和在线状态：消息不会被标记为已读，你的手机仍会将新消息显示为未读。

这与[Telegram](telegram.md)是分开的。在那里，你自己的机器人会把待办发给你。

## 可以发送的内容

只有在你批准待办后，才能向已有聊天发送文本。消息会逐条发送，中间会稍作停顿。

如果待办是通过邮件收到的，但你平时会在Telegram上联系这个人，请在待办的对话中说明。The Machine会找到你和对方已有的聊天，并将草稿切换为Telegram，供你查看和发送。它不会新建聊天。

将鼠标悬停在消息上，或按住消息，即可通过已关联的Telegram账号添加表情回应。再次选择同一个表情即可移除，选择其他表情则会替换它。聊天可以限制可用的表情。

## 连接

1. 在控制面板中，打开**连接**，再打开**聊天**，然后选择Telegram聊天。
2. 选择**使用另一台设备上的Telegram扫描二维码**。
3. 在手机上打开Telegram，进入“设置”>“设备”，点击**关联桌面设备**，然后扫描二维码。
4. 如果你的账号设置了云密码，请按提示输入。密码会发送给Telegram，不会被保存。

在手机上，由于无法在同一屏幕上扫描二维码，表单会优先显示**获取手机号验证码**。页面会说明Telegram将验证码发送到了哪里：另一台设备上的Telegram应用、短信或登录邮箱。没有收到验证码？点击**重新发送验证码**。

如果使用自己的电脑，还需要一个自己的Telegram应用ID。前往[my.telegram.org](https://my.telegram.org)，在API development tools中创建应用ID，然后在表单中填写api_id和api_hash。

也可以在终端中运行`assistant connect telegram`，然后扫描终端中显示的二维码。

## 连接中断时

- **已退出Telegram**：Telegram结束了此设备的登录，或你在手机上退出了登录。前往**连接**，点击**重新连接**。
- **Telegram不再接受此应用ID**：Telegram不再接受此Machine使用的应用ID。在点击**重新连接**并添加自己的应用ID之前，不会读取或发送任何内容。

Telegram可能会限制或结束来自The Machine等应用的登录。

## 头像

对于Graph中没有头像的人，The Machine会通过读取聊天时使用的同一登录，向Telegram请求他们的个人资料照片。每天最多50张，而且只会为它读取的聊天中的人请求。不会向这些人发送任何内容。如果有人不让你查看其头像，他们仍会没有头像。

## 移除连接

打开**连接**，选择Telegram聊天，再点击**详情**>**断开连接**。你的Machine会退出Telegram，并删除为Telegram保留的内容。

也可以在手机上结束会话：在Telegram中打开“设置”>“设备”，点击The Machine，然后结束会话。
