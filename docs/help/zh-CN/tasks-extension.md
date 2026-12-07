---
title: The Machine: Tasks
area: connections
summary: 一款浏览器扩展，可将The Machine接入网页上的Todoist、Microsoft To Do和Google Tasks任务。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 73d63f0fbdb08c83
---
## 功能

在网页上的Todoist、Microsoft To Do和Google Tasks中，它会在任务旁添加一个小按钮：

- 如果任务是你Machine上的待办，会显示**The Machine**。点击后会打开该待办，其中包含草稿、找到的内容和**执行**。
- 如果是你自己的任务，还不是待办，会显示**交给The Machine**。你的Machine会将它作为待办接收并进行准备，就像处理一项即将到期的任务一样。

所有操作都不会自动发送或执行。你仍需在你的Machine中逐步确认。

你当前打开的任务右下角也会显示一个按钮。在Microsoft To Do中，只会显示这个按钮。

它适用于你已连接的任务应用：[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)或Google Tasks。你的Machine尚未接收的任务不会显示按钮。添加任务几分钟后再试。

## 读取的内容

它只读取这些页面上的任务ID，以及你当前打开的任务地址。不会读取任务标题、备注或页面上的任何其他内容。它只会将ID发送给你的Machine，并且只保存已连接的Machine信息。

这是一个独立于[浏览历史](browser.md)的扩展，不会请求访问你的浏览历史记录。

## 连接扩展

1. 从Chrome网上应用店添加[The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)。Edge、Brave和Arc也可以从那里安装。随后会打开扩展的设置页面。
2. 在同一个浏览器中登录你的Machine。
3. 输入你的Machine地址，然后点击**连接**。

在自己的电脑上运行的Machine需要使用`https`地址。连接时，扩展会请求访问该地址。

要停止使用，请在扩展的设置页面点击**断开连接**，或移除扩展。

如果你在扩展上架前从zip文件手动安装了它，请移除该版本，再从应用商店添加。只有应用商店版本会自动更新。
