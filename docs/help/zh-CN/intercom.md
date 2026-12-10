---
title: Intercom
area: connections
summary: 你Intercom工作区中的客户对话。只有你发送后，它才会以你的身份回复。
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 8b1935d7768bf2cc
---
## 它会读取哪些内容

连接时，你Intercom工作区中最近7天的客户对话，以及之后收到的新对话。它还会读取登录信息所属的工作区和队友；如果某段对话是由团队发起的，它也会读取对话发给了哪位客户，以便显示客户姓名。

## 它能做什么

连接你自己的Intercom并登录后，它可以在对话中以你的身份回复，但只有在你按下**发送**发送那段具体文字后才会回复。它不会分配对话、关闭对话、添加标签或写备注。通过Fleet与你共享的Intercom只能读取内容。

## Intercom中的待办

Intercom待办会显示客户信息。点击**阅读消息**会打开对话，并附上该对话在Intercom中的链接。每条消息都归在发送者名下：客户的消息在一侧，团队及其机器人发的消息在另一侧。即使对话是由队友或营销活动发起的，也是如此。回复会发到该对话中，除非你选择通过电子邮件发送。

只有分配给你或尚未分配给任何人的对话才会生成待办。队友在Intercom中接手对话后，对应的待办会自动关闭，并显示**撤销**。对于与你共享的Intercom，你写消息时所用队友名下的对话就是你的对话。

如果团队成员在Intercom中关闭了对话，或回复了对话且客户之后没有再发消息，那么Intercom待办也会自动关闭；如果待办只要求回复，也会如此。即使你在待办出现前、The Machine读取你的回复前就已经回复，也算作已完成。备注、稍后处理或机器人的回复都不算。

如果你的Machine无法在Intercom中回复（例如，与你共享的Intercom仅供读取、未开启回复功能，或未连接），草稿就会改为通过电子邮件发送。待办会说明原因，并询问你是否**改用电子邮件发送？**若要在Intercom中回复，请点击待办中的**连接你自己的Intercom**并登录。之后，待办会重新显示为Intercom中的一条回复。你发送之前，内容不会发出。

同一工作区中，你自己的Intercom和与你共享的Intercom不会同时读取内容：共享的Intercom会暂停读取，其中的对话会转到你自己的Intercom中，每段对话只转一次。

## 连接

1. 在控制面板中，依次点击**连接**、**客户**和Intercom。或者，在托管的Machine设置页面app.themachine.computer/setup中，点击**更多来源**和Intercom。在自己的电脑上使用时，请先将Machine与你的账号配对。
2. 点击**使用Intercom登录**。
3. 在Intercom中授权The Machine（由Salesflare开发）。然后会返回到你开始操作的位置。

登录另一个工作区会添加第二个Intercom账号。

在2026年12月之前连接的？如果对话是由团队发起的，可能会在你再次登录前不显示客户信息。如果是这样，待办会要求你**重新连接**一次。之后，已导入的对话也会逐步显示客户姓名。

Intercom始终会计入工作，并归属于其工作区名称所对应的公司。

## 移除

- 在控制面板中，点击**连接**，打开Intercom，依次点击**详情**和**断开连接**。断开后将不再读取内容，已导入的内容会保留。
- 在托管的Machine上，也可以在设置页面中点击Intercom旁边的**移除**。

## 在Intercom中卸载

在Intercom中打开Settings、Apps、Installed apps，然后移除The Machine。
