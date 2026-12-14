---
title: The Machine: Tasks
area: connections
summary: 一款浏览器扩展，可在网页上的Todoist、Microsoft To Do和Google Tasks待办事项中使用The Machine。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 9e3f0b449d2eed4e
---
## 功能介绍

在网页上的Todoist、Microsoft To Do和Google Tasks中，扩展会在待办事项旁边的日期处，以及打开的待办事项详情中显示你的Machine的状态：

- 显示**草稿已备好**、**需要你回复**或**等待对方回复**等状态。点击状态，即可在不离开列表的情况下查看草稿、结果或问题。
- 对于你自己创建、还不是待办的事项，可以选择**交给The Machine**。你的Machine会将它作为待办接收并做好准备，就像一项有截止日期的任务一样。

阅读草稿，必要时滚动到末尾，即可启用**发送**。出现**执行**时，点击即可开始处理。点击**编辑**会在你的Machine中打开这项待办，你可以在其中回答问题、修改草稿，并查看需要更大视图的步骤。

选择**稍后处理**，即可设置它何时再次出现；也可以选择**不需要**将其忽略，并可使用**撤销**恢复。按Escape键或点击弹出窗口外部即可关闭。

连接后，待办事项备注中的**在The Machine中打开**一行会被状态替代。即使没有安装扩展，该链接仍会打开这项待办。旧副本会在同步时清理，你自己的备注会保留。

扩展可配合你已连接的待办应用使用：[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)或[Google Tasks](google-tasks.md)。如果你的Machine还没接收某项待办，就不会显示按钮。添加待办几分钟后再试。

## 读取的内容

扩展只会将待办事项ID发送给你的Machine。它会识别网页上显示的备注中的链接和旧标记，并在本地将它们隐藏。它不会从这些网站发送你的备注或待办事项标题，只会保存与Machine的连接信息。

这是一个独立于[浏览器历史记录](browser.md)的扩展，不会请求访问你的浏览历史记录。

## 连接扩展

1. 从Chrome网上应用店添加[The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)。Edge、Brave和Arc也可以从这里安装。安装后会打开扩展的设置页面。
2. 在同一个浏览器中登录你的Machine。
3. 输入你的Machine地址，然后点击**连接**。

在自己的电脑上运行的Machine需要使用`https`地址。连接时，扩展会请求访问该地址。

如需停止使用，请在扩展的设置页面点击**断开连接**，或移除扩展。

如果你在扩展上架前从zip文件手动安装了它，请移除该副本并安装应用商店版本。只有应用商店版本会自动更新。
