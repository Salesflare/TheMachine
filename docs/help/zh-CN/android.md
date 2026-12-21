---
title: Android通知
area: connections
summary: 通过The Machine应用读取Android手机上的通知和通话记录。只读取，不会进行其他操作。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 760428889144c288
---
## 会读取哪些内容

通过The Machine应用读取Android手机上的通知。一次性验证码和音乐等持续通知不会同步。如果某个应用的通知已通过你Machine的连接读取，例如Gmail、Slack或Signal，那么该应用的新邮件和聊天通知也不会同步，前提是连接正常。这些应用的通话、提醒和日程仍会同步。

对于有多个账号的应用，例如Gmail或Slack，只有通知中账号一栏与已连接账号的地址或工作区完全一致时，该通知才不会同步。如果没有连接，或连接出现问题，通知就会同步。已经同步的通知会保留。

其他应用的通知始终会同步，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取部分通知内容，或者无法判断通知属于哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会同步。

LinkedIn、X、Teams和Intercom的新消息通知可以让你的Machine更早检查已连接的应用。如果你的Machine能将通知预览匹配到LinkedIn、X或Teams聊天，就会先在[收件箱](inbox.md)中显示，直到完整消息同步过来。

### 通话记录

The Machine应用还可以同步你的通话记录，包括来电、拨出电话、未接来电和拒接来电，以及电话号码和国家/地区、来电者是否隐藏号码、手机显示的联系人姓名、通话时间和时长。如果通话不是通过手机自带的应用进行的，也会显示对应的通话应用。

通话记录与通知使用独立连接：在应用中打开**连接**，然后点击**其他**，选择Android通话记录，再点击**允许访问通话记录**。应用会说明数据的去向，然后Android会请求访问通话记录的权限。如果手机只同步通话记录，通话记录以外的通知会显示为已关闭，你的Machine也不会要求你开启通知。

首先同步最近30天的通话记录，然后在后台同步新通话记录。通话记录会显示在时间线上，并通过电话号码关联到联系人。它们只会发送到你的Machine，不会发送到Network。

在“连接”中的手机卡片上可以查看通话记录，其数量与通知分开统计。手机同步通话记录时，Android通话记录会显示“已连接”和手机名称。点击**打开对应的卡片**即可打开该卡片。如果你关闭了通话记录访问权限，手机下次连接时，状态就不再显示“已连接”。

如要停止同步，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已同步的通话记录会保留。

## 可以执行哪些操作

不会对手机进行任何操作。它只会读取通知，并在你同意后读取通话记录。

## 连接手机

1. 从Google Play安装The Machine应用，然后登录。
2. 在应用中打开**连接**，然后点击**其他**，选择Android通知，再点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。页面会显示“已连接”。

之后，通知会在收到时同步。手机离线时，应用会暂存通知，等手机重新连接后再发送。手机卡片会使用手机型号作为名称，并显示**正在等待手机**，直到手机首次发送通知。

如果Wear OS手表已与同一部Android手机配对，也请在手表上安装The Machine，以便进行语音记录、查看待办和记录会议笔记。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

在托管版Machine上：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，然后点击**其他**，选择Android通知，点击**改用OpenClaw应用**，再点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。然后返回控制面板，点击**批准**。
4. 应用提示时允许访问通知。然后在应用设置中开启Forward Notification Events，这样通知会在收到时同步，而不只是每10分钟检查一次。

在你自己的电脑上，在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中，打开**连接**，再打开Android，然后点击手机旁边的**移除**。手机会立即停止发送，尚未读取的已发送内容也会被移除。已同步的内容会保留。如要重新连接，请在手机上的The Machine应用中打开**添加另一个**下的**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

在手机上打开The Machine应用。如果卡片显示通知访问权限已关闭，请再次点击应用中的**允许通知访问权限**。

通过OpenClaw应用配对的手机：在手机上打开OpenClaw应用。新手机需要先配对：

- 在托管版Machine上：点击**显示设置码**，然后在OpenClaw应用中扫描设置码，操作与“连接手机”中的说明相同。
- 在你自己的电脑上：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中，打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 在托管版Machine上，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，也可以在OpenClaw应用中取消手机配对。如要停止同步通话记录，请关闭The Machine应用的通话记录访问权限。
