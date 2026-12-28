---
title: The Machine: Tasks
area: connections
summary: 一款浏览器扩展，可在网页上的Todoist、Microsoft To Do和Google Tasks中，把The Machine带到你的待办上。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 5675de61e08da0d6
---
## 功能介绍

在网页上的Todoist、Microsoft To Do和Google Tasks中，扩展会在待办行的日期旁，以及打开的待办详情中显示你的Machine的状态：

- 状态可能是**草稿已备好**、**需要你回复**或**等待对方回复**。点击状态即可查看草稿、结果或问题，无需离开列表。
- 对于你创建但尚未成为待办的任务，可以点击**交给The Machine**。你的Machine会将它作为待办接收并做好准备，就像处理一项即将截止的任务一样。

阅读草稿，如有需要，请滚动到末尾，这样才能启用**发送**。出现**执行**时，点击即可开始处理。点击**编辑**会在你的Machine中打开该待办，你可以在这里回答问题、修改草稿，以及查看需要更大视图的步骤。

点击**稍后处理**，选择它何时再次出现；也可以点击**不需要**将其忽略，并使用**撤销**恢复。按Escape键或点击弹出窗口外部即可关闭。

连接后，待办备注中的**Open in The Machine**链接会被状态替代。即使没有安装扩展，该链接仍会打开待办。旧副本会在同步时清理。你自己的备注会保留。

扩展适用于你已连接的任务应用：[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)或[Google Tasks](google-tasks.md)。如果你的Machine还没有接收某项任务，该任务不会显示按钮。添加任务几分钟后再试。

## 扩展会读取哪些内容

扩展只会将任务ID发送给你的Machine。它会识别页面上显示的备注中的链接和旧标记，并在本地将其隐藏。它不会发送你在这些网站上的备注或任务标题，也只会保留与Machine的连接。

这是一个独立于[浏览历史记录](browser.md)的扩展，不会请求访问你的浏览历史记录。

## 连接扩展

1. 从Chrome网上应用店添加[The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)。Edge、Brave和Arc也可以从该商店安装。随后会打开扩展的设置页面。
2. 在同一个浏览器中登录你的Machine。
3. 输入你的Machine地址，然后点击**连接**。

如果Machine安装在你自己的电脑上，需要使用`https`地址。连接时，扩展会请求访问该地址。

要停止使用，请在扩展的设置页面点击**断开连接**，或移除扩展。

如果你在扩展上架前从zip文件手动安装了它，请移除该版本并从商店重新添加。只有商店版本会自动更新。
