---
title: Android通知
area: connections
summary: 通过The Machine应用读取Android手机上的通知和通话记录。只读取，不做更改。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: b9149214f3273260
---
## 读取的内容

通过The Machine应用接收Android手机上的通知。一次性验证码和音乐等持续通知不会发来。你的Machine已通过自身连接读取的应用（如Gmail、Slack或Signal）发来的新邮件和聊天通知也不会发来，但仅限连接正常时。这些应用的通话、提醒和活动仍会发来。

对于有多个账号的应用（如Gmail或Slack），只有通知中的账号信息与对应邮箱地址或工作区完全一致时，该账号的通知才不会发来。如果没有连接或连接出问题，这些通知就会发来。已经收到的通知会保留。

你和自己的Machine的Telegram机器人聊天时收到的消息属于机器人通知。这些通知会保留，但不会用于识别待办，也不会显示为待办的来源。

其他应用的通知都会发来，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取部分通知内容，或无法判断通知属于哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会发来。

收到LinkedIn、X、Teams和Intercom的新消息通知时，你的Machine可以更早检查已连接的应用。如果它能将通知预览匹配到LinkedIn、X或Teams聊天，就会先显示在[收件箱](inbox.md)中，直到完整消息到达。

### 通话

The Machine应用也可以接收通话记录，包括来电、去电、未接和已拒接的通话，以及号码和所属国家、来电者是否隐藏号码、手机显示的联系人姓名、通话时间、时长，以及非手机自带的通话应用名称。

通话记录与通知使用不同的连接。在应用中打开**连接**，然后点击**其他**，选择Android通话，再点击**允许访问通话记录**。应用会说明数据的去向，随后Android会请求访问通话记录的权限。只发送通话记录的手机会显示通知已关闭，你的Machine不会要求你开启通知。

系统会先同步最近30天的通话记录，然后在后台接收新记录。通话记录会显示在时间线中，并通过号码关联到联系人。通话记录只会发送到你的Machine，不会发送到Network。

在**连接**中，通话记录会显示在手机对应的卡片上，并与通知分开计数。手机发送通话记录期间，Android通话会显示为**已连接**，并显示手机名称。点击**打开对应的卡片**可打开该卡片。如果关闭了通话记录访问权限，手机下次连接后就不会再显示为已连接。

如要停止接收，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已经收到的通话记录会保留。

## 它能做什么

不会对手机执行任何操作。它只会读取通知，以及在你允许后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，然后点击**其他**，选择Android通知，再点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。页面会显示**已连接**。

通知到达后会立即发送。手机离线时，应用会暂存通知，等手机上线后再发送。卡片会以手机型号命名，在手机首次发送通知前显示**正在等待手机**。

如果Wear OS手表已与同一部Android手机配对，也请在手表上安装The Machine，以便语音记录、管理待办和记录会议笔记。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

使用托管版Machine时：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，然后点击**其他**，选择Android通知，点击**改用OpenClaw应用**，再点击**显示设置码**。
3. 在OpenClaw应用中添加一个Gateway并扫描设置码。然后返回控制面板，点击**批准**。
4. 应用询问时，允许访问通知。然后在应用设置中开启**转发通知事件**，这样通知到达后就会立即发送，而不是每10分钟检查一次。

在自己的电脑上，先在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，再打开Android，然后点击手机旁边的**移除**。手机会立即停止发送，已发送但尚未读取的内容也会一并删除。已经接收的内容会保留。如要重新连接，请在手机上的The Machine应用中，点击**再添加一个**下的**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

打开手机上的The Machine应用。手机连接前，卡片会显示**正在等待手机**，通常几分钟内就会连接。如果卡片显示通知访问权限已关闭，请在应用中再次点击**允许通知访问权限**。

通过OpenClaw应用配对的手机：在手机上打开OpenClaw应用。新手机需要先配对：

- 使用托管版Machine：点击**显示设置码**，然后在OpenClaw应用中扫描，步骤与“连接”部分相同。
- 使用自己的电脑：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 使用托管版Machine时，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，也可以在OpenClaw应用中取消手机配对。如要停止发送通话记录，请关闭The Machine应用的通话记录访问权限。
