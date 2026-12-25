---
title: Android通知
area: connections
summary: 通过The Machine应用读取Android手机上的通知和通话，只读。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## 读取的内容

通过The Machine应用读取Android手机上的通知。一次性验证码不会转发，音乐等持续通知也不会。对于你的Machine已通过自身连接读取的应用（例如Gmail、Slack或Signal），新邮件和聊天通知也不会转发，但前提是该连接正常。来自这些应用的通话、提醒和日程事件仍会转发。

对于有多个账号的应用，例如Gmail或Slack，只有连接的账号所对应的通知不会转发，而且通知中的账号一栏必须与该账号的地址或工作区完全一致。如果没有连接，或连接出现问题，这些通知就会转发。已经转发的通知会保留。

你和你的Machine自己的Telegram机器人之间的聊天消息属于它自己的通知。这些消息会保留，但不会用于识别待办事项，也不会显示为待办事项的来源。

其他应用的通知始终会转发，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取通知中的部分内容，或者无法判断通知属于哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会转发。

在Messenger、Instagram或短信中给你发消息的人，也会进入你的Graph，即使只有手机显示了这些消息。如果完整姓名能唯一匹配到你认识的人，就会关联到此人。否则，这段聊天会单独显示，你可以将它合并。如果你认识的两个人同名，则不会关联到任何一人。只有名字、用户名，或来自陌生人的短信，都不会关联到任何人。

这些应用中的你自己的回复不会出现在通知里，因此你的Machine绝不会说你没有在这些应用中回复。

LinkedIn、X、Teams和Intercom的新消息通知可以让你的Machine提前检查已连接的应用。如果它能将通知预览与LinkedIn、X或Teams中的聊天匹配，就会先在[收件箱](inbox.md)中显示，直到收到完整消息。

### 通话

The Machine应用还可以接收你的通话记录：来电、拨出电话、未接来电和拒接来电，包括号码及其国家/地区、来电者是否隐藏号码、手机显示的联系人姓名、通话时间和时长，以及非手机自带的通话应用名称。

通话与通知是分开的独立连接：在应用中打开**连接**，然后选择**其他**，选择Android通话，再点击**允许访问通话记录**。应用会说明数据的用途，然后Android会请求访问通话记录的权限。只发送通话记录的手机会显示通知已关闭，你的Machine不会要求你开启通知。

首先会导入最近30天的通话记录，之后会在后台接收新通话。通话会显示在时间线上，并通过号码关联到联系人。通话记录只会发送给你的Machine，不会发送到Network。

通话会显示在**连接**中的手机卡片上，与该手机的通知分开计数。手机发送通话记录时，Android通话会显示为“已连接”，并注明手机名称。点击**打开对应的卡片**即可打开该卡片。如果你关闭了通话记录访问权限，手机下次连接后，“已连接”状态就会消失。

如要停止接收，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已经接收的通话记录会保留。

## 可以执行的操作

不会对手机执行任何操作。它只会读取通知，以及在你同意后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，然后选择**其他**，选择Android通知，再点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。此时页面会显示“已连接”。

通知会在收到时转发。手机离线时，应用会先保存通知，之后再发送。卡片会以手机型号命名，并显示“正在等待手机”，直到手机首次发送通知。

如果Wear OS手表已与同一部Android手机配对，也请在手表上安装The Machine，以便使用语音记录、待办事项和会议记录。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

使用托管的Machine时：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，然后选择**其他**，选择Android通知，点击**改用OpenClaw应用**，再点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。然后返回控制面板，点击**批准**。
4. 应用询问时，允许通知访问权限。然后在应用设置中开启Forward Notification Events，这样通知收到时就会转发，而不是等到每10分钟检查一次时才转发。

在自己的电脑上，先在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，选择Android，然后点击手机旁边的**移除**。手机会立即停止发送，已发送但尚未读取的内容也会一并移除。已经导入的内容会保留。如要重新连接，请在手机上的The Machine应用中，在**再添加一个**下打开**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

打开手机上的The Machine应用。卡片会显示**正在等待手机**，直到手机连接，通常只需几分钟。如果卡片显示通知访问权限已关闭，请在应用中再次点击**允许通知访问权限**。

如果手机是通过OpenClaw应用配对的，请在手机上打开OpenClaw应用。新手机需要先配对：

- 使用托管的Machine时：点击**显示设置码**，然后按照“连接”中的说明，在OpenClaw应用中扫描设置码。
- 使用自己的电脑时：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中打开**连接**，选择Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 使用托管的Machine时，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限。如果你通过OpenClaw应用连接了手机，请关闭该应用的通知访问权限，或在OpenClaw应用中取消手机配对。如要停止接收通话记录，请关闭The Machine应用的通话记录访问权限。
