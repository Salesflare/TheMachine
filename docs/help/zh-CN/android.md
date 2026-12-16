---
title: Android通知
area: connections
summary: 通过The Machine应用读取Android手机上的通知和通话记录，只读取，不会操作手机。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 0f4453c2579c9e1d
---
## 读取哪些内容

通过The Machine应用读取Android手机上的通知。一次性验证码和音乐等持续通知不会传入。如果某个应用（如Gmail、Slack或Signal）已通过自己的连接接入你的Machine，那么它的新邮件和聊天通知也不会传入，但前提是该连接正常。这些应用的通话、提醒和日程事件仍会传入。

对于Gmail或Slack这类拥有多个账号的应用，只有通知账号一栏与已连接账号的地址或工作区完全一致时，该账号的通知才不会传入。如果没有连接，或连接出现问题，通知就会传入。已经传入的通知会保留。

其他应用的通知始终会传入，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取它们通知内容的一部分，或者无法判断通知对应哪个账号。通过OpenClaw应用接入时，WhatsApp、Telegram、Signal和Discord的通知不会传入。

LinkedIn、X、Teams和Intercom的新消息通知可以让你的Machine更早检查已连接的应用。如果它能根据预览匹配到LinkedIn、X或Teams的聊天，就会先将其显示在[收件箱](inbox.md)，等完整消息传入后再更新。

### 通话

The Machine应用还可以传入你的通话记录，包括来电、去电、未接和拒接通话，以及号码和国家/地区、来电者是否隐藏号码、手机显示的联系人姓名、通话时间和时长。如果通话来自其他应用，也会显示该应用的名称。

通话记录与通知是分开的连接。在应用中，打开**连接**，再选择**其他**，选择Android通话，然后点击**允许访问通话记录**。应用会说明数据的去向，然后Android会请求访问通话记录的权限。只发送通话记录的手机会显示通知已关闭，你的Machine不会要求你开启通知。

系统会先传入最近30天的通话记录，然后在后台传入新通话。通话会显示在时间线中，并通过号码关联到联系人。通话记录只会传给你的Machine，不会传到Network。

在**连接**中，通话记录会显示在手机的卡片上，与通知分开计数。只要手机还在发送通话记录，Android通话就会显示为“已连接”，并显示手机名称。点击**打开对应的卡片**即可打开该卡片。如果关闭了通话记录访问权限，下次手机连接时，“已连接”状态就会消失。

如需停止传送，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已经传入的通话记录会保留。

## 可以做什么

不会对手机进行任何操作。它只会读取通知，并在你同意后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，再选择**其他**，选择Android通知，然后点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。页面随后会显示“已连接”。

通知会在收到时传入。如果手机处于离线状态，应用会暂存通知，之后再发送。卡片会以手机型号命名，并显示**正在等待手机**，直到手机首次发送通知。

如果Wear OS手表与同一部Android手机配对，也请在手表上安装The Machine，以便进行语音记录、管理待办和记录会议笔记。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

使用托管的Machine时：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，再选择**其他**，选择Android通知，点击**改用OpenClaw应用**，然后点击**显示设置码**。
3. 在OpenClaw应用中添加网关并扫描设置码。返回控制面板后，点击**批准**。
4. 应用询问时，允许访问通知。然后在应用设置中开启**转发通知事件**，这样通知就会在收到时传入，而不只是每10分钟检查一次。

在自己的电脑上，在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中，打开**连接**，再打开Android，然后点击手机旁边的**移除**。手机会立即停止发送，尚未读取的已发送内容也会被移除。已经传入的内容会保留。如需重新连接，请在手机上的The Machine应用中，在**再添加一个**下打开**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

在手机上打开The Machine应用。如果卡片显示通知访问权限已关闭，请在应用中再次点击**允许通知访问权限**。

通过OpenClaw应用配对的手机：在手机上打开OpenClaw应用。新手机需要先配对：

- 使用托管的Machine时：点击**显示设置码**，然后按照“连接”中的说明，在OpenClaw应用中扫描设置码。
- 在自己的电脑上：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 断开连接

- 在控制面板中，打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 使用托管的Machine时，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，也可以在OpenClaw应用中取消手机配对。如需停止传送通话记录，请关闭The Machine应用的通话记录访问权限。
