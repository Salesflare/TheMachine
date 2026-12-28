---
title: Android通知
area: connections
summary: 通过The Machine应用查看Android手机上的通知和通话记录。The Machine只读取信息。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: bda1a3e8b2a76951
---
## 会读取哪些内容

通过The Machine应用读取Android手机上的通知。一次性验证码不会传入，音乐等持续播放类通知也不会传入。如果你的Machine已通过自己的连接读取某个应用，例如Gmail、Slack或Signal，那么该应用的新邮件和聊天通知也不会传入，但前提是对应连接正常。来自这些应用的通话、提醒和活动仍会传入。

对于有多个账号的应用，例如Gmail或Slack，只有当通知中的账号行与已连接账号的地址或工作区完全一致时，该账号的通知才不会传入。没有连接或连接出现问题时，这些通知会传入。已经传入的通知会保留。

你和自己的Machine的Telegram机器人聊天时收到的消息属于机器人自己的通知。这些消息会保留，但不会用于识别待办，也不会显示为待办的来源。

其他应用的通知始终会传入，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取通知内容的一部分，或者无法判断通知属于哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会传入。

同一对话中连续收到的多条消息都会传入，最多显示最近30条，即使通知只显示最新一条也一样。

在Messenger、Instagram或短信中联系你的人也会加入你的Graph，即使只有手机显示了相关信息。完整姓名如果能对应到你认识的一个人，就会关联到这个人。否则，这段聊天会单独显示，你可以将其合并。如果你认识的两个人同名，就不会关联到任何一人。只有名字、用户名，或来自陌生人的短信都不会关联到任何人。

这些应用中的你自己的回复不会出现在通知里，所以你的Machine不会说你没有在这些应用中回复。

LinkedIn、X、Teams和Intercom的新消息通知可以让你的Machine更早检查已连接的应用。如果它能将通知预览与LinkedIn、X或Teams中的聊天匹配，就会在完整消息到达前将其显示在[收件箱](inbox.md)中。

### 通话

The Machine应用还可以传入你的通话记录，包括来电、去电、未接和拒接通话，以及号码和所属国家、来电者是否隐藏号码、手机显示的联系人姓名、通话时间和时长。如果通话不是通过手机自带的应用进行，还会显示通话应用。

通话记录与通知是分开的连接。在应用中，打开**连接**，再打开**其他**，选择Android通话，然后点击**允许访问通话记录**。应用会说明数据的去向，随后Android会询问是否允许访问通话记录。如果手机只发送通话记录，应用会显示通知已关闭，你的Machine不会要求你开启通知。

系统会先传入最近30天的通话记录，然后在后台传入新通话。通话记录会显示在时间线中，并通过号码关联到联系人。它们只会传到你的Machine，不会传到Network。

每通电话只会显示一次，即使你重新安装应用、换新手机或连接第二部手机也是如此。重复列出的通话会自动合并为一条。

通话记录会显示在**连接**中的手机卡片上，与通知分开计数。只要手机仍在发送通话记录，Android通话就会显示为“已连接”，并附上手机名称。点击**打开对应的卡片**即可打开该卡片。如果关闭了通话记录访问权限，手机下次连接后，“已连接”状态就会消失。

如需停止传送，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已经传入的通话记录会保留。

## 可以做什么

不会对手机进行任何操作。它只会读取通知，以及在你同意后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，再打开**其他**，选择Android通知，然后点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中启用The Machine，然后返回应用。页面随后会显示“已连接”。

通知会在到达时传入。手机离线时，应用会暂存通知，并在之后发送。卡片会以手机型号命名，在手机首次发送信息前显示“正在等待手机”。

如果Wear OS手表与同一部Android手机配对，也请在手表上安装The Machine，以便使用语音记录、待办和会议笔记。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

这只适用于仍在使用OpenClaw的Machine。其他情况下，请使用The Machine应用。

托管版Machine：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，再打开**其他**，选择Android通知，点击**改用OpenClaw应用**，然后点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。返回控制面板后，点击**批准**。
4. 应用询问时，允许访问通知。然后在应用设置中开启Forward Notification Events，这样通知就会在到达时传入，而不只是每10分钟检查一次。

在自己的电脑上，先在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中，打开**连接**，再打开Android，然后点击手机旁边的**移除**。手机会立即停止发送，尚未读取的已发送内容也会一并移除。已经传入的内容会保留。要重新连接，请在手机上的The Machine应用中打开**再添加一个**下的**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

在手机上打开The Machine应用。卡片会显示**正在等待手机**，直到手机连接，通常只需几分钟。如果卡片显示通知访问权限已关闭，请在应用中再次点击**允许通知访问权限**。

如果手机是通过OpenClaw应用配对的，请在手机上打开OpenClaw应用。新手机需要先配对：

- 托管版Machine：点击**显示设置码**，然后像“连接”一节所述，在OpenClaw应用中扫描设置码。
- 在自己的电脑上：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中，打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 托管版Machine也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限。如果通过OpenClaw应用连接，请在该应用中关闭通知访问权限，或取消手机配对。如需停止发送通话记录，请关闭The Machine应用的通话记录访问权限。
