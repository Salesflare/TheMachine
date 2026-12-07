---
title: Android通知
area: connections
summary: 通过The Machine应用接收Android手机上的通知和来电。应用只读取信息。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 6bb4a35c4853bc5d
---
## 会读取哪些内容

通过The Machine应用接收Android手机上的通知。一次性验证码和音乐等持续通知不会发送。你的Machine已通过自身连接读取的应用（如Gmail、Slack或Signal）发来的新邮件和聊天通知也不会发送，但仅限连接正常时。来自这些应用的来电、提醒和日程事件仍会发送。

对于有多个账号的应用（如Gmail或Slack），只有通知中的账号一栏与已连接账号的地址或工作区完全一致时，该账号的通知才不会发送。没有连接或连接出现问题时，这些通知仍会发送。已经收到的通知会保留。

其他应用的通知始终会发送，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取它们通知内容的一部分，或者无法判断通知对应哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会发送。

### 来电

The Machine应用也可以接收来电信息，包括呼入、呼出、未接和拒接来电，以及电话号码和国家/地区、来电者是否隐藏号码、手机显示的联系人姓名、来电时间、通话时长，以及来电使用的应用（如果不是手机自带的电话应用）。

来电使用独立于通知的连接：在应用中打开**连接**，然后打开**其他**，选择Android来电，再点击**允许访问通话记录**。应用会说明数据会发送到哪里，然后Android会请求访问通话记录的权限。只发送来电信息的手机会显示通知已关闭，你的Machine不会要求你开启通知。

首先会同步最近30天的来电，然后在后台接收新来电。来电会显示在时间线上，并通过电话号码关联到联系人。来电只会发送到你的Machine，不会发送到Network。

在**连接**中，你手机的卡片会显示来电状态，来电与通知分开计数。只要手机还在发送来电，Android来电就会显示“已连接”，并附上手机名称。点击**打开对应的卡片**即可打开该卡片。如果关闭了通话记录访问权限，手机下次连接后，“已连接”状态就会消失。

如要停止接收来电，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已收到的来电会保留。

## 它能做什么

不会对手机执行任何操作。它只会读取通知，以及你同意后读取来电信息。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，然后打开**其他**，选择Android通知，再点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。页面会显示“已连接”。

通知会在收到时发送。手机离线时，应用会先保存通知，之后再发送。卡片会以手机型号命名，在手机首次发送数据前显示“正在等待手机”。

如果Wear OS手表已与同一部Android手机配对，也请在手表上安装The Machine，以便使用语音记录、查看置顶待办和会议笔记。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

如果使用托管版Machine：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，然后打开**其他**，选择Android通知，点击**改用OpenClaw应用**，再点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。然后返回控制面板，点击**批准**。
4. 应用提示时允许通知访问权限。然后在应用设置中开启Forward Notification Events，这样通知就会在收到时发送，而不只是每10分钟检查一次时发送。

如果使用自己的电脑，请在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，再打开Android，然后点击手机旁边的**移除**。手机会立即停止发送，尚未读取的已发送内容也会一并删除。已经接收的内容会保留。如要重新连接手机，请在手机上的The Machine应用中打开**再添加一个**下的**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

打开手机上的The Machine应用。如果卡片显示通知访问权限已关闭，请再次点击应用中的**允许通知访问权限**。

如果手机通过OpenClaw应用配对，请在手机上打开OpenClaw应用。新手机需要先配对：

- 使用托管版Machine：点击**显示设置码**，然后像“连接”部分所述，在OpenClaw应用中扫描设置码。
- 使用自己的电脑：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 使用托管版Machine时，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，也可以在OpenClaw应用中取消手机配对。如要停止接收来电，请关闭The Machine应用的通话记录访问权限。
