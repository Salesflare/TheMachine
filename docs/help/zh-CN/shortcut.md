---
title: Shortcut
area: connections
summary: 状态变更的事项及其负责人和截止日期。仅支持读取。
covers: connector:shortcut
code: connectors/shortcut.py
site: Sign in with Shortcut, Connect, More sources, Remove
translated: 1054739f57343832
---
## 读取的内容

Shortcut工作区中状态发生变化的事项，以及其负责人和截止日期。

## 可以执行的操作

无法在Shortcut中执行任何操作，只能读取数据。

## 连接

1. 在控制面板中，依次点击**连接**、**项目和待办**、Shortcut。也可以在托管版Machine的设置页面app.themachine.computer/setup中，点击**更多来源**、Shortcut。在自己的电脑上，先将它与你的账号配对。
2. 点击**使用Shortcut登录**并允许读取权限。它只会向Shortcut请求读取权限。
3. 返回The Machine后，它会立即检查登录状态，并显示连接所用的账号和工作区。

如果你有多个Shortcut工作区，请先在Shortcut中切换到要连接的工作区。要连接其他工作区，请再次添加Shortcut。

## 改用粘贴令牌

在**或粘贴API令牌**下方，点击**获取你的令牌**。Shortcut会在新标签页中打开API令牌页面：创建令牌，复制并粘贴，然后点击**连接**。在自己的电脑上，`assistant connect shortcut`也会向你索取令牌。令牌拥有你账号的全部权限，但The Machine只用它读取数据。

## 移除连接

- 在控制面板中，依次点击**连接**、打开Shortcut、**详情**，然后点击**断开连接**。已导入的内容会保留。
- 在托管版Machine上，也可以在设置页面中点击Shortcut旁边的**移除**。

## 在Shortcut中撤销权限

如果使用了粘贴的令牌，请在API令牌页面将其删除。如果使用了登录方式，在此处断开连接后，它就会停止读取数据。
