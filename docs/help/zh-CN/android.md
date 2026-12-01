---
title: Android通知
area: connections
summary: 通过The Machine应用查看Android手机上的通知和通话。它只读取信息。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: c3462cc43df079d3
---
## 会读取哪些内容

通过The Machine应用读取Android手机上的通知。一次性验证码不会转发，音乐等持续通知也不会转发。如果你的Machine已通过自己的连接读取某个应用（例如Gmail、Slack或Signal），那么该应用的新邮件和聊天通知也不会转发，但仅限该连接正常工作时。来自这些应用的通话、提醒和活动仍会转发。

对于有多个账号的应用（例如Gmail或Slack），只有通知中的账号一栏与已连接账号的地址或工作区完全一致时，该账号的通知才不会转发。没有连接或连接出现问题时，这些通知会转发。已经转发的通知会保留。

其他应用的通知始终会转发，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取它们通知内容的一部分，或无法判断通知对应哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会转发。

### 通话

The Machine应用也可以转发你的通话记录，包括来电、拨出、未接和已拒接通话，以及号码和国家、来电者是否隐藏号码、手机显示的联系人姓名、通话时间、时长，以及非手机自带拨号应用的名称。

通话使用单独的连接，与通知分开设置：在应用中打开**连接**，然后点击**其他**，选择Android通话，再点击**允许访问通话记录**。应用会说明数据的去向，然后Android会请求访问通话记录的权限。如果手机只发送通话记录，应用会显示通知已关闭，你的Machine也不会要求你开启通知。

系统会先导入最近30天的通话记录，然后在后台接收新通话。通话会显示在时间线上，并根据号码关联联系人。通话记录只会发送到你的Machine，不会发送到Network。

在“连接”中，通话记录会显示在手机对应的卡片上，并与通知分开计数。手机发送通话记录期间，Android通话会显示“已连接”以及手机名称。点击**打开对应的卡片**即可打开该卡片。如果你关闭通话记录访问权限，手机下次连接后，“已连接”状态就会消失。

要停止发送通话记录，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已导入的通话记录会保留。

## 它能做什么

不会对手机进行任何操作。它只读取通知，以及你允许访问后读取通话记录。

## 连接手机

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，然后点击**其他**，选择Android通知，再点击**允许通知访问权限**。
3. 在Android的通知使用权页面中开启The Machine，然后返回应用。页面随后会显示“已连接”。

之后，通知会在收到时转发。手机离线时，应用会暂存通知，等手机上线后再发送。卡片会以手机型号命名；在手机首次发送通知前，卡片会显示**正在等待手机**。

### 或通过OpenClaw应用连接

托管的Machine：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，然后点击**其他**，选择Android通知，点击**改用OpenClaw应用**，再点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。然后返回控制面板，点击**批准**。
4. 应用询问时，允许通知访问权限。然后在应用设置中开启“转发通知事件”，这样通知会在收到时转发，而不只是每10分钟检查一次。

在自己的电脑上，先在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，再打开Android，然后点击手机旁边的**移除**。手机会立即停止发送，尚未读取的已发送内容也会一并删除。已经导入的内容会保留。要重新连接，请在手机上的The Machine应用中，打开**再添加一个**下的**Android通知**。如果页面显示**正在等待手机**，点击**重试**即可重新设置。

## 手机未连接

打开手机上的The Machine应用。如果卡片显示通知访问权限已关闭，请在应用中再次点击**允许通知访问权限**。

如果手机是通过OpenClaw应用配对的，请在手机上打开OpenClaw应用。新手机需要先配对：

- 托管的Machine：点击**显示设置码**，然后在OpenClaw应用中扫描设置码，步骤与“连接手机”相同。
- 在自己的电脑上：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 断开连接

- 在控制面板中打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 在托管的Machine上，也可以在设置页面中点击手机旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限，或关闭OpenClaw应用的通知访问权限，也可以在OpenClaw应用中取消手机配对。要停止发送通话记录，请关闭The Machine应用的通话记录访问权限。
