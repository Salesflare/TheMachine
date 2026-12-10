---
title: The Machine: Tasks
area: connections
summary: 一款浏览器扩展，可让你在网页上的Todoist、Microsoft To Do和Google Tasks待办中使用The Machine。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: dbb692edd935ef3e
---
## 功能

在网页上的Todoist、Microsoft To Do和Google Tasks中，它会在待办旁添加一个小按钮：

- 如果某项待办已经是你Machine上的待办，会显示**The Machine**。点击后会打开这项待办，显示它的草稿、发现的内容和**执行**。
- 如果某项待办是你自己的任务，但还不是待办，会显示**交给The Machine**。你的Machine会将它作为待办接收并做好准备，就像一项即将到期的任务。

不会自动发送或执行任何内容。你仍需在你的Machine中逐步批准每一步。

你当前打开的任务右下角也会显示一个按钮。在Microsoft To Do中，只有这个按钮。

它适用于你连接的任务应用：[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)或[Google Tasks](google-tasks.md)。你的Machine尚未接收的任务不会显示按钮。添加任务后，过几分钟再试。

## 读取的内容

它只会读取这些页面上任务的ID，以及你当前打开的任务地址。不会读取任务标题、备注或页面上的其他内容。它只会将ID发送给你的Machine，并且只记录连接的是哪台Machine。

这是一个独立于[浏览器历史记录](browser.md)的扩展，不会请求访问你的浏览历史记录。

## 连接

1. 从Chrome网上应用店添加[The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd)。Edge、Brave和Arc也可以从那里安装。随后会打开扩展的设置页面。
2. 在同一浏览器中登录你的Machine。
3. 输入你的Machine地址，然后点击**连接**。

在自己的电脑上运行的Machine需要使用`https`地址。连接时，扩展会请求访问该地址。

如需停止使用，请在扩展的设置页面点击**断开连接**，或移除扩展。

如果你在扩展上架前从ZIP压缩包手动加载了它，请移除该版本，再安装应用商店版本。只有应用商店版本会自动更新。
