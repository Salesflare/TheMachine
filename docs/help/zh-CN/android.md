---
title: Android通知
area: connections
summary: 通过The Machine应用查看Android手机上的通知和通话记录。只读取，不会执行其他操作。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: e266ad36d7db15d7
---
## 会读取哪些内容

通过The Machine应用读取Android手机上的通知。一次性验证码不会同步，音乐等持续通知也不会同步。如果你的Machine已通过自己的连接读取某个应用的通知，那么该应用的新邮件和聊天通知也不会同步，例如Gmail、Slack或Signal，前提是该连接正常。这些应用的通话、提醒和活动仍会同步。

对于Gmail或Slack这类支持多个账号的应用，只有当通知中的账号一栏与已连接账号的地址或工作区完全一致时，该账号的通知才不会同步。如果没有连接，或者连接出现问题，这些通知就会同步。已经同步的通知会保留。

你在Telegram中与自己的Machine机器人聊天时收到的消息通知会保留，但不会用于识别待办，也不会显示为待办的来源。

其他应用的通知始终会同步，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取部分通知内容，或者无法判断通知属于哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会同步。

LinkedIn、X、Teams和Intercom的新消息通知可以让你的Machine更快检查已连接的应用。如果它能将通知预览与LinkedIn、X或Teams中的聊天匹配，就会在完整消息到达前将预览显示在[收件箱](inbox.md)中。

### 通话

The Machine应用也可以同步你的通话记录：来电、拨出电话、未接来电和拒接电话，以及号码和所属国家、来电者是否隐藏号码、手机显示的联系人姓名、通话时间、时长，以及通话使用的应用（如果不是手机自带的通话应用）。

通话记录与通知是分开的连接。在应用中打开**连接**，然后打开**其他**，选择Android通话并点击**允许访问通话记录**。应用会说明数据的去向，然后Android会请求访问通话记录。只发送通话记录的手机会显示通知功能已关闭，你的Machine不会要求你开启通知功能。

首次会同步最近30天的通话记录，然后在后台同步新通话。通话会显示在时间线中，并通过号码关联到联系人。通话记录只会发送给你的Machine，不会发送到Network。

在**连接**中，通话记录会显示在手机对应的卡片上，并与通知分别计数。手机发送通话记录期间，Android通话会显示**已连接**和手机名称。点击**打开对应的卡片**可打开该卡片。如果你关闭了通话记录访问权限，手机下次连接后就不会再显示**已连接**。

如需停止同步，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已同步的通话记录会保留。

## 可以执行哪些操作

不会对手机执行任何操作。它只会读取通知，并在你同意后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，然后打开**其他**，选择Android通知并点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。页面会显示**已连接**。

之后，通知会在收到时同步。手机离线时，应用会先保存通知，等手机重新联网后再发送。卡片会以手机型号命名，在手机首次发送通知前显示**正在等待手机**。

如果Wear OS手表已与同一部Android手机配对，也请在手表上安装The Machine，以便进行语音记录、管理待办和记录会议笔记。请参阅[Wear OS 手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

如果使用托管的Machine：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，然后打开**其他**，选择Android通知，点击**改用OpenClaw应用**，再点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。返回控制面板后，点击**批准**。
4. 应用询问时，允许访问通知。然后在应用设置中开启Forward Notification Events，这样通知就会在收到时同步，而不只是每10分钟检查一次。

如果使用自己的电脑，请在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，再打开Android，然后点击手机旁边的**移除**。手机会立即停止发送，已发送但尚未读取的内容也会被移除。已经同步的内容会保留。如需重新连接，请在手机上的The Machine应用中打开**再添加一个**下的**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

打开手机上的The Machine应用。如果卡片显示通知访问权限已关闭，请在应用中再次点击**允许通知访问权限**。

如果手机通过OpenClaw应用配对，请在手机上打开OpenClaw应用。新手机需要先配对：

- 如果使用托管的Machine：点击**显示设置码**，然后像“连接”部分所述，在OpenClaw应用中扫描设置码。
- 如果使用自己的电脑：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 如果使用托管的Machine，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，也可以在OpenClaw应用中取消手机配对。如需停止同步通话记录，请关闭The Machine应用的通话记录访问权限。
