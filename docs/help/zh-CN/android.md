---
title: Android通知
area: connections
summary: 通过The Machine应用查看Android手机上的通知和通话记录。应用只读取信息。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 36c16ea3e1e8db54
---
## 会读取哪些内容

通过The Machine应用读取Android手机上的通知。一次性验证码和音乐等持续通知不会传入。如果你的Machine已通过自己的连接读取某个应用，例如Gmail、Slack或Signal，那么该应用的新邮件和聊天通知也不会传入，但前提是对应连接正常。来自这些应用的通话、提醒和日程事件仍会传入。

对于Gmail或Slack这类有多个账号的应用，只有通知账号栏与已连接账号的地址或工作区完全一致时，该账号的通知才不会传入。如果没有连接，或连接出现问题，这些通知就会传入。已经传入的通知会保留。

你与自己的Machine的Telegram机器人的聊天消息属于它自己的通知。这些消息会保留，但不会用于查找待办，也不会显示为待办的来源。

其他应用的通知都会传入，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取通知内容的一部分，或者无法判断通知属于哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会传入。

在Messenger、Instagram或短信中给你发消息的人也会出现在你的Graph中，即使只有手机显示了消息。完整姓名与某位你认识的人匹配时，消息会关联到此人。否则，聊天会单独显示，你可以将它合并。如果有两位你认识的人同名，消息不会关联到任何一人。只有名字、用户名，或来自陌生人的短信，都不会关联到任何人。

这些应用中的你发出的回复不会出现在通知里，因此你的Machine不会说你没有在这些应用中回复。

LinkedIn、X、Teams和Intercom的新消息通知可以让你的Machine更早检查已连接的应用。如果它能将通知预览匹配到LinkedIn、X或Teams聊天，就会先在[收件箱](inbox.md)中显示，等完整消息传入后再更新。

### 通话

The Machine应用也可以传入你的通话记录：来电、拨出、未接和拒接通话，以及号码和所属国家、来电者是否隐藏号码、手机显示的联系人姓名、时间、通话时长，以及通话所用的应用（如果不是手机自带的电话应用）。

通话记录是独立于通知的连接：在应用中，打开**连接**，再打开**其他**，选择Android通话，然后点击**允许访问通话记录**。应用会说明信息的去向，接着Android会请求访问通话记录的权限。如果手机只发送通话记录，应用会将该手机的通知状态显示为已关闭，你的Machine也不会要求你开启通知。

首先会传入最近30天的通话记录，之后在后台传入新通话。通话会显示在时间线上，并通过号码关联到联系人。通话记录只会传给你的Machine，不会传给Network。

通话记录会显示在**连接**中的手机卡片上，与该手机的通知分开计数。当手机发送通话记录时，Android通话会显示“已连接”，并标明手机名称。点击**打开对应的卡片**即可打开该卡片。如果你关闭了通话记录访问权限，手机下次连接后，状态就不再显示“已连接”。

如需停止传入通话记录，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已经传入的通话记录会保留。

## 可以做什么

不会对手机进行任何操作。应用只读取通知，并在你同意后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，再打开**其他**，选择Android通知，然后点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。页面会显示“已连接”。

通知会在到达时传入。手机离线时，应用会先保存通知，之后再发送。卡片会以手机型号命名。在手机首次发送通知前，卡片会显示“正在等待手机”。

如果Wear OS手表与同一部Android手机配对，也请在手表上安装The Machine，以使用语音记录、查看待办和记录会议笔记。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

托管版Machine：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，再打开**其他**，选择Android通知，点击**改用OpenClaw应用**，然后点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。返回控制面板，点击**批准**。
4. 应用询问时，允许通知访问权限。然后在应用设置中开启Forward Notification Events，这样通知就会在到达时传入，而不只是每10分钟检查一次。

在你自己的电脑上，先在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，再打开Android，然后点击手机旁边的**移除**。手机会立即停止发送，尚未读取的已发送内容也会被移除。已经传入的内容会保留。如需重新连接手机，请在手机上的The Machine应用中打开**再添加一个**下的**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

在手机上打开The Machine应用。在手机连接之前，卡片会显示**正在等待手机**，通常几分钟内就会连接。如果卡片显示通知访问权限已关闭，请在应用中再次点击**允许通知访问权限**。

通过OpenClaw应用配对的手机：在手机上打开OpenClaw应用。新手机需要先配对：

- 托管版Machine：点击**显示设置码**，然后在OpenClaw应用中扫描设置码，具体步骤请参阅“连接”。
- 在你自己的电脑上：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 断开连接

- 在控制面板中打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 使用托管版Machine时，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，也可以在OpenClaw应用中取消手机配对。如需停止传入通话记录，请关闭The Machine应用的通话记录访问权限。
