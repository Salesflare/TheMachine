---
title: Android通知
area: connections
summary: 通过The Machine应用接收Android手机上的通知和来电。它只读取信息。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 55399c81b63599d0
---
## 它会读取什么

通过The Machine应用读取Android手机上的通知。一次性验证码不会传入，音乐等持续通知也不会传入。如果你的Machine已通过自己的连接读取某个应用的通知，那么该应用的新邮件和聊天通知也不会传入，例如Gmail、Slack或Signal，前提是连接正常。这些应用的来电、提醒和日程事件仍会传入。

对于有多个账号的应用，例如Gmail或Slack，只有连接的账号对应的通知不会传入，而且通知中的账号一栏必须与该账号的邮箱地址或工作区名称完全一致。没有连接或连接出问题时，这些通知会传入。已经传入的通知会保留。

其他应用的通知都会传入，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取它们通知内容的一部分，或者无法判断通知对应哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会传入。

### 来电

The Machine应用还可以传入来电记录：包括呼入、呼出、未接和已拒接的电话，以及号码和国家/地区、来电者是否隐藏号码、手机显示的联系人姓名、时间、通话时长，以及使用的通话应用（如果不是手机自带的应用）。获得通知访问权限后，应用会询问一次，然后Android会询问是否允许访问通话记录。

首次会传入最近30天的通话记录，之后在后台传入新通话。通话会显示在时间线上，并通过号码关联到联系人。通话记录只会传到你的Machine，不会传到Network。

如要停止传入通话记录，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已经传入的通话记录会保留。

## 它能做什么

不会对手机进行任何操作。它只读取通知，以及在你同意后读取通话记录。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，再打开**其他**，选择Android通知，然后点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。

通知会在到达时传入。如果手机处于离线状态，应用会暂存通知，之后再发送。

### 或通过OpenClaw应用连接

如果使用托管的Machine：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，再打开**其他**，选择Android通知，点击**改用OpenClaw应用**，然后点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。返回控制面板后，点击**批准**。
4. 应用提示时，允许访问通知。然后在应用设置中开启“转发通知事件”，这样通知到达时就会传入，而不只是每10分钟检查一次时才传入。

如果使用自己的电脑，请在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，选择Android，然后点击手机旁边的**移除**。手机会立即停止发送，已发送但尚未读取的内容也会删除。已经传入的内容会保留。

## 手机未连接

在手机上打开The Machine应用。如果卡片显示通知访问权限已关闭，请再次点击应用中的**允许通知访问权限**。

如果手机是通过OpenClaw应用配对的，请在手机上打开OpenClaw应用。新手机需要先配对：

- 如果使用托管的Machine：点击**显示设置码**，然后像“连接”部分所述，在OpenClaw应用中扫描设置码。
- 如果使用自己的电脑：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中打开**连接**，选择Android，再打开**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 如果使用托管的Machine，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，也可以在OpenClaw应用中取消配对手机。如要停止传入通话记录，请关闭The Machine应用的通话记录访问权限。
