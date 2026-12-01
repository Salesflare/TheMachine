---
title: Android通知
area: connections
summary: 通过The Machine应用读取Android手机上的通知和通话记录。应用只读取，不会进行其他操作。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 33d9fe97e6b7740f
---
## 会读取的内容

通过The Machine应用读取Android手机上的通知。一次性验证码不会传入，音乐等持续通知也不会传入。对于你的Machine已经通过自己的连接读取的应用，例如Gmail、Slack或Signal，只要该连接正常运行，这些应用的新邮件和聊天通知也不会传入。来自这些应用的通话、提醒和事件仍会传入。

对于有多个账号的应用，例如Gmail或Slack，只有通知账号一栏与已连接账号的地址或工作区完全一致时，该账号的通知才不会传入。如果没有连接，或连接出现问题，这些通知就会传入。已经传入的通知会保留。

其他应用的通知始终会传入，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取它们通知内容的一部分，或无法判断通知对应哪个账号。通过OpenClaw应用时，WhatsApp、Telegram、Signal和Discord的通知不会传入。

### 通话

The Machine应用也可以传入通话记录：来电、拨出、未接和已拒接的通话，包括号码及其国家/地区、来电者是否隐藏号码、手机显示的联系人姓名、通话时间和时长，以及非手机自带拨号应用的名称。

通话记录和通知使用不同的连接：在应用中打开**连接**，再打开**其他**，选择Android通话，然后点击**允许访问通话记录**。应用会说明数据会传到哪里，随后Android会请求访问通话记录。只发送通话记录的手机会显示通知功能已关闭，你的Machine不会要求你开启通知功能。

首先会传入最近30天的通话记录，之后在后台传入新通话记录。通话记录会显示在时间线中，并通过号码关联到联系人。它们只会传到你的Machine，不会传到Network。

如要停止传入，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已经传入的通话记录会保留。

## 可以做什么

不会对手机进行任何操作。应用只读取通知，并在你同意后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，再打开**其他**，选择Android通知，然后点击**允许通知访问权限**。
3. 在Android的通知使用权页面开启The Machine，然后返回应用。页面随后会显示“已连接”。

通知会在收到时传入。手机离线时，应用会暂存通知，等手机恢复连接后再发送。连接卡片会以手机型号命名，并显示“等待手机连接”，直到手机首次发送通知。

### 或通过OpenClaw应用连接

在托管的Machine上：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，再打开**其他**，选择Android通知，点击**改用OpenClaw应用**，然后点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。返回控制面板后，点击**批准**。
4. 应用请求时，允许访问通知。然后在应用设置中开启Forward Notification Events，这样通知会在收到时传入，而不只是每10分钟检查一次。

在自己的电脑上，在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，再打开Android，点击手机旁边的**移除**。手机会立即停止发送，尚未读取的已发送内容也会被移除。已经传入的内容会保留。

## 手机未连接

在手机上打开The Machine应用。如果卡片显示通知访问权限已关闭，请再次在应用中点击**允许通知访问权限**。

通过OpenClaw应用配对的手机：在手机上打开OpenClaw应用。新手机需要先配对：

- 在托管的Machine上：点击**显示设置码**，然后像“连接”部分所述，在OpenClaw应用中扫描设置码。
- 在自己的电脑上：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 在托管的Machine上，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，也可以在OpenClaw应用中取消手机配对。如要停止传入通话记录，请关闭The Machine应用的通话记录访问权限。
