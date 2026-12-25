---
title: Android通知
area: connections
summary: 通过The Machine应用接收Android手机上的通知和来电。
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/phone_threads.py, machine/sending/phone_reply.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: dfb0dac260bbdbec
---
## 读取的内容

通过The Machine应用接收Android手机上的通知。一次性验证码和音乐等持续通知不会传入。对于你的Machine已通过自身连接读取的应用，例如Gmail、Slack或Signal，其中的新邮件和聊天通知也不会传入，但仅限对应连接正常时。来自这些应用的电话、提醒和日程仍会传入。

对于有多个账号的应用，例如Gmail或Slack，只有当通知中的账号行与对应账号地址或工作区完全一致时，该账号的通知才不会传入。没有连接或连接出现问题时，这些通知会传入。已经传入的通知会保留。

你和自己的Machine的Telegram机器人的聊天消息属于它自己的通知。这些消息会保留，但不会用于提取待办，也不会显示为待办的来源。

其他应用的通知都会传入，包括WhatsApp、Teams、LinkedIn、X、Salesflare和Google Calendar，因为这些应用的连接只能读取它们通知内容的一部分，或者无法判断通知属于哪个账号。通过OpenClaw应用连接时，WhatsApp、Telegram、Signal和Discord的通知不会传入。

在Messenger、Instagram或短信中给你发消息的人也会加入你的Graph，即使只有手机显示了消息。完整姓名与一位你认识的人匹配时，消息会关联到此人。否则，对话会单独显示，你可以将它合并。如果有两位你认识的人姓名相同，消息不会关联到任何一位。只有名字、昵称或来自陌生人的短信，都不会关联到任何人。

这些应用不会通过通知显示你自己的回复，因此你的Machine不会说你没有在这些应用中回复。

LinkedIn、X、Teams和Intercom的新消息通知可以让你的Machine更早检查已连接的应用。如果它能将通知预览匹配到LinkedIn、X或Teams中的对话，就会先在[收件箱](inbox.md)中显示，直到完整消息传入。

### 电话

The Machine应用也可以接收你的通话记录，包括接听、拨出、未接和拒接的电话，以及电话号码和国家/地区、来电者是否隐藏号码、手机显示的联系人姓名、通话时间和时长，以及非手机自带的通话应用名称。

通话记录使用独立于通知的连接。在应用中打开**连接**，再打开**其他**，选择Android通话，然后点击**允许访问通话记录**。应用会先说明数据的去向，然后Android会请求访问通话记录的权限。只发送通话记录的手机会显示通知功能已关闭，你的Machine不会要求你开启通知。

系统会先传入最近30天的通话记录，然后在后台传入新记录。通话记录会显示在时间线上，并通过电话号码关联到联系人。它们只会发送给你的Machine，不会发送到Network。

在**连接**中，你手机对应的卡片会显示通话记录连接状态，计数与通知分开。手机持续发送通话记录时，Android通话会显示“已连接”和手机名称。点击**打开对应的卡片**即可打开卡片。如果你关闭了通话记录访问权限，手机下次连接后，“已连接”状态就会消失。

如需停止发送，请在Android设置中关闭The Machine应用的通话记录访问权限，或移除手机。已经传入的通话记录会保留。

## 可以执行的操作

它会读取通知，并在你同意后读取通话记录。它不会打开或忽略通知。

### Messenger和Instagram对话

此功能正在试用，尚未向所有人开放。如已开放，请在手机应用中打开**连接**，再打开Android，然后点击Messenger和Instagram对话旁的**开启**。应用会先说明数据的去向。

- 传入内容：Messenger或Instagram通知中包含的消息、发送者和时间，也包括你自己的回复。较早的消息、照片和文件不会传入。
- 回复：你批准的回复会通过手机上的聊天通知，以你自己的账号发出。仅支持文字。
- 无法发送的情况：通知消失后，例如你已读对话或将通知滑掉，就无法从这里发送回复。此时你的Machine会说明消息未发送，并提供打开Messenger或Instagram的选项。如果手机已关机或无法连接，也会如此。如果你自行托管Machine且未使用我们的中继服务，它就无法唤醒手机：发送消息时请保持手机应用打开，否则消息不会发出，待办也会说明这一点。

在同一位置点击**关闭**即可停止。已经传入的消息会保留。这只会停止当前手机；卡片会显示仍在发送对话的其他手机。

## 连接

1. 从Google Play安装The Machine应用并登录。
2. 在应用中打开**连接**，再打开**其他**，选择Android通知，然后点击**允许通知访问权限**。
3. 在Android的通知访问权限页面中开启The Machine，然后返回应用。此时页面会显示“已连接”。

通知会在收到时传入。手机离线时，应用会先保存通知，之后再发送。卡片会使用手机型号命名，在手机首次发送通知前显示“正在等待手机”。

如果Wear OS手表已与同一台Android手机配对，也请在手表上安装The Machine，以便录音、查看待办和会议记录。请参阅[Wear OS手表应用](wear-os.md)。

### 或通过OpenClaw应用连接

适用于托管的Machine：

1. 在手机上从Google Play安装OpenClaw。
2. 在控制面板中打开**连接**，再打开**其他**，选择Android通知，点击**改用OpenClaw应用**，然后点击**显示设置码**。
3. 在OpenClaw应用中添加Gateway并扫描设置码。返回控制面板后，点击**批准**。
4. 应用询问时允许访问通知。然后在应用设置中开启“转发通知事件”，这样通知收到后就会传入，而不只是每10分钟检查一次。

在自己的电脑上，先在OpenClaw应用中配对手机，然后运行`assistant connect android`。

## 移除手机

在控制面板中打开**连接**，再打开Android，然后点击手机旁的**移除**。手机会立即停止发送，尚未读取的已发送内容也会一并移除。已经传入的内容会保留。如需重新连接，请在手机上的The Machine应用中打开**再添加一个**下的**Android通知**。页面显示**正在等待手机**时，点击**重试**即可重新设置。

## 手机未连接

在手机上打开The Machine应用。手机连接前，卡片会显示**正在等待手机**，通常几分钟内就会连接。如果卡片显示通知访问权限已关闭，请再次点击应用中的**允许通知访问权限**。

如果手机通过OpenClaw应用配对，请在手机上打开OpenClaw应用。新手机需要先配对：

- 托管的Machine：点击**显示设置码**，然后在OpenClaw应用中扫描，操作方法请参阅“连接”。
- 自己的电脑：在终端中运行`openclaw qr`，然后在OpenClaw应用中扫描设置码。

## 移除连接

- 在控制面板中打开**连接**，再打开Android，点击**详情**，然后点击**断开连接**。所有手机都会停止发送。
- 对于托管的Machine，也可以在设置页面中点击它旁边的**移除**。

## 在手机上移除

在Android设置中关闭The Machine应用的通知访问权限。如果通过OpenClaw应用连接，请关闭该应用的通知访问权限，或在其中取消配对手机。如需停止发送通话记录，请关闭The Machine应用的通话记录访问权限。
