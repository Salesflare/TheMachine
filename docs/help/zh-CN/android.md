---
title: Android通知
area: connections
summary: 通过OpenClaw应用读取Android手机上的通知。只能读取。
covers: connector:android
code: onboarding.py, android-notifications.mjs
site: Show a setup code, Approve, Remove
translated: daab521544125e31
---
## 会读取哪些内容

通过OpenClaw应用读取Android手机上的通知。不会读取一次性验证码，也不会读取WhatsApp、Telegram、Signal和Discord的通知。

## 可以做什么

无法对手机执行任何操作，只能读取通知。

## 连接

在托管的Machine上：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，然后选择**其他**，选中Android通知，再点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。然后返回控制面板，点击**批准**。
4. 应用询问时，允许访问通知。然后在应用设置中开启**转发通知事件**，这样通知一到就会转发，而不是每10分钟检查一次才转发。

在你自己的电脑上，在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 手机未连接

在手机上打开OpenClaw应用，然后重试。

新手机需要先配对：

- 在托管的Machine上：点击**显示设置码**，然后像“连接”一节中那样，在OpenClaw应用中扫描设置码。
- 在你自己的电脑上：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中：打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。
- 在托管的Machine上，也可以在设置页面中点击旁边的**移除**。

## 在手机上移除连接

在Android设置中关闭OpenClaw应用的通知访问权限，或在OpenClaw应用中取消手机配对。
