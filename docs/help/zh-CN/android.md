---
title: Android通知
area: connections
summary: 通过The Machine应用读取Android手机上的通知和通话记录。只读取，不做更改。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## 会读取哪些内容

通过The Machine应用读取Android手机上的通知。一次性验证码和音乐等持续通知不会导入。你的Machine已通过自身连接读取的应用（如Gmail、Slack或Signal）所发来的新邮件和聊天通知也不会导入，但仅限对应连接正常工作时。来自这些应用的通话、提醒和日程仍会导入。

对于Gmail或Slack这类有多个账号的应用，只有当通知中的账号一栏与已连接账号的地址或工作区完全一致时，该账号的通知才不会导入。如果没有连接，或连接出现问题，通知就会导入。已经导入的通知会保留。

你和你的Machine自己的Telegram机器人之间的聊天消息属于它自身的通知。这些消息会保留，但不会被读取为待办，也不会显示为待办的来源。

其他应用的通知都会导入，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取通知内容的一部分，或者无法判断通知对应哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会导入。

在Messenger、Instagram或短信中给你发消息的人也会计入你的Graph，即使只有手机显示了这些消息。完整姓名如果对应你认识的某一个人，就会关联到此人。否则，这段聊天会单独显示，你可以将它合并。如果你认识的两个人同名，就不会关联到任何一人。只有名字、昵称，或来自陌生人的短信，都不会关联到任何人。

这些应用不会在通知中显示你自己的回复，因此你的Machine不会说你没有在这些应用中回复。

LinkedIn、X、Teams和Intercom的新消息通知可以让你的Machine更早检查已连接的应用。如果它能将通知预览匹配到LinkedIn、X或Teams聊天，就会在完整消息到达前将其显示在[收件箱](inbox.md)中。

### 通话

The Machine应用还可以导入你的通话记录：来电、去电、未接和已拒接通话，以及电话号码和国家、来电者是否隐藏号码、手机显示的联系人姓名、通话时间和时长。如果通话不是通过手机自带的应用拨打，也会显示拨打通话的应用。

通话记录和通知是两种独立的连接：在应用中依次打开**连接**、**其他**，选择Android通话，然后点击**允许访问通话记录**。应用会说明数据的去向，随后Android会请求访问通话记录的权限。如果手机只发送通话记录，应用会显示通知功能处于关闭状态，你的Machine也不会要求你开启通知功能。

系统会先导入最近30天的通话记录，然后在后台导入新通话。通话会显示在时间线中，并根据电话号码关联到联系人。通话记录只会发送给你的Machine，不会发送到Network。

在**连接**中，你手机对应的卡片会显示通话记录，且与通知分开计数。手机发送通话记录时，Android通话会显示“已连接”以及手机名称。点击**打开对应的卡片**即可打开该卡片。如果你关闭了通话记录访问权限，手机下次检查连接状态后，“已连接”状态就会消失。

如需停止发送，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已导入的通话记录会保留。

## 可以做什么

不会对手机进行任何操作。它只会读取通知，以及你同意后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中依次打开**连接**、**其他**，选择Android通知，然后点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。页面随后会显示“已连接”。

通知会在到达时导入。手机离线时，应用会暂存通知，之后再发送。卡片会以手机型号命名，并显示**正在等待手机**，直到手机首次发送通知。

如果Wear OS手表与同一部Android手机配对，也请在手表上安装The Machine，以便使用语音记录、待办和会议记录。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

在托管版Machine上：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中依次打开**连接**、**其他**，选择Android通知，点击**改用OpenClaw应用**，然后点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。然后返回控制面板，点击**批准**。
4. 应用提示时允许访问通知。然后在应用设置中开启Forward Notification Events，这样通知就会在到达时导入，而不只是每10分钟检查一次。

在自己的电脑上，先在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中依次打开**连接**、Android，然后点击手机旁边的**移除**。手机会立即停止发送，尚未读取的已发送内容也会一并移除。已经导入的内容会保留。如需重新连接，请在手机上的The Machine应用中打开**再添加一个**下的**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

在手机上打开The Machine应用。卡片会显示**正在等待手机**，直到手机连接，通常只需几分钟。如果卡片显示通知访问权限已关闭，请在应用中再次点击**允许通知访问权限**。

如果手机通过OpenClaw应用配对，请在手机上打开OpenClaw应用。新手机需要先配对：

- 在托管版Machine上：点击**显示设置码**，然后按照“连接”中的说明，在OpenClaw应用中扫描设置码。
- 在自己的电脑上：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中依次打开**连接**、Android、**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 在托管版Machine上，也可以在设置页面点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限。如果你通过OpenClaw应用连接，请关闭该应用的通知访问权限，或在其中取消手机配对。如需停止发送通话记录，请关闭The Machine应用的通话记录访问权限。
