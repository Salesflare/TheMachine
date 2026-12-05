---
title: Trello
area: connections
summary: 读取一个Trello看板上的卡片变更、评论和动态。仅读取信息。
covers: connector:trello
code: connectors/trello.py
site: Sign in with Trello, Connect, More sources, Remove
translated: e746b6dccc4491ac
---
## 读取的内容

每个连接读取一个Trello看板上的卡片变更、评论和动态。不会将看板标记为已查看。

## 可以执行的操作

无法在Trello中执行任何操作，只能读取信息。

## 连接

1. 在控制面板中，依次选择**连接**、**项目和待办**、Trello。也可以在托管版Machine的设置页面 app.themachine.computer/setup 中选择**更多来源**、Trello。在自己的电脑上使用时，请先将它与你的账号配对。
2. 点击**使用Trello登录**并允许读取权限。Trello会显示该应用由Salesflare开发。
3. 选择要关注的看板，然后点击**连接**。要连接其他看板，请再次添加Trello。

## 移除

- 在控制面板中，选择**连接**，打开看板，再选择**详情**，然后点击**断开连接**。已导入的内容会保留。
- 使用托管版Machine时，也可以在设置页面中点击它旁边的**移除**。

## 在Trello中撤销授权

在Trello账号设置的“应用”下撤销The Machine的授权。
