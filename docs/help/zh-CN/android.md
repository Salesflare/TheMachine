---
title: Android通知
area: connections
summary: 通过The Machine应用读取Android手机上的通知和通话记录，只读取，不做更改。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 8eac8c361d85eb41
---
## 可读取的内容

通过The Machine应用读取Android手机上的通知。一次性验证码不会传入，音乐等持续通知也不会传入。如果你的Machine已通过自己的连接读取某个应用中的新邮件和聊天通知，例如Gmail、Slack或Signal，那么只要该连接正常，这些通知也不会传入。来自这些应用的通话、提醒和日程仍会传入。

对于有多个账号的应用，例如Gmail或Slack，只有通知中账号一栏与已连接账号的地址或工作区完全一致时，该账号的通知才不会传入。如果没有连接，或连接出现问题，这些通知就会传入。已经传入的通知会保留。

其他应用的通知始终会传入，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取其通知内容的一部分，或者无法判断通知属于哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会传入。

### 通话

The Machine应用还可以传入你的通话记录：来电、拨出、未接和拒接通话，以及号码和国家、来电者是否隐藏号码、手机显示的联系人姓名、通话时间、时长，还有通话所用的应用（如果不是手机自带的通话应用）。

通话和通知使用不同的连接。要连接通话记录，请在应用中打开**连接**，再打开**其他**，选择Android通话，然后点击**允许访问通话记录**。应用会说明数据的去向，然后Android会请求访问通话记录的权限。只发送通话记录的手机会显示通知已关闭，你的Machine不会要求你开启通知。

系统会先传入最近30天的通话记录，然后在后台传入新通话。通话会显示在时间线中，并通过号码关联到联系人。通话记录只会传到你的Machine，不会传到Network。

在**连接**中，你可以在手机对应的卡片上查看通话连接状态，通话记录和通知分别计数。只要手机正在发送通话记录，Android通话就会显示为“已连接”，并显示手机名称。点击**打开对应的卡片**即可打开该卡片。如果关闭了通话记录访问权限，手机下次连接时，状态就不再显示为“已连接”。

如要停止传入通话记录，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已经传入的通话记录会保留。

## 可执行的操作

不会对你的手机进行任何操作。应用只会读取通知，以及你同意后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，再打开**其他**，选择Android通知，然后点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。页面会显示“已连接”。

此后，通知会在到达时传入。手机离线时，应用会暂存通知，之后再发送。卡片会以手机型号命名，在手机首次发送通知前显示**正在等待手机**。

如果Wear OS手表已与同一部Android手机配对，也请在手表上安装The Machine，以便录制语音、查看待办和会议笔记。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

在托管的Machine上：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，再打开**其他**，选择Android通知，点击**改用OpenClaw应用**，然后点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。返回控制面板后，点击**批准**。
4. 应用提示时，允许访问通知。然后在应用设置中开启Forward Notification Events，这样通知就会在到达时传入，而不是每10分钟检查一次才传入。

在自己的电脑上，先在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，再打开Android，然后点击手机旁边的**移除**。手机会立即停止发送，尚未读取的已发送内容也会一并删除。已经传入的内容会保留。如要重新连接手机，请在手机上的The Machine应用中打开**再添加一个**下的**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

打开手机上的The Machine应用。如果卡片显示通知访问权限已关闭，请再次点击应用中的**允许通知访问权限**。

如果手机是通过OpenClaw应用配对的，请在手机上打开OpenClaw应用。新手机需要先配对：

- 在托管的Machine上，点击**显示设置码**，然后在OpenClaw应用中扫描，步骤与“连接”一节相同。
- 在自己的电脑上，在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 断开连接

- 在控制面板中打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 在托管的Machine上，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，或在OpenClaw应用中取消手机配对。如要停止传入通话记录，请关闭The Machine应用的通话记录访问权限。
