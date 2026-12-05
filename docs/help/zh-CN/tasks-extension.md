---
title: The Machine: Tasks
area: connections
summary: 一款浏览器扩展，可在网页端的Todoist、Microsoft To Do和Google Tasks任务中使用The Machine。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: a869d7ef654eb330
---
## 功能介绍

在网页端的Todoist、Microsoft To Do和Google Tasks中，它会在任务旁添加一个小按钮：

- 如果任务是你Machine上的待办，按钮会显示为**The Machine**。点击后会打开该待办，显示草稿、找到的内容和**执行**。
- 如果是你自己的任务，还不是待办，按钮会显示为**交给The Machine**。你的Machine会将它作为待办接收并做好准备，就像有截止日期的任务一样。

所有操作都不会自动发送或执行。你仍需在你的Machine中逐步确认。

你当前打开的任务右下角也会显示一个按钮。在Microsoft To Do中，只会显示这个按钮。

它适用于你已连接的任务应用：[Todoist](todoist.md)、[Microsoft To Do](ms-todo.md)或Google Tasks。你的Machine尚未接收的任务不会显示按钮。添加任务几分钟后再试。

## 它会读取哪些内容

它只会读取这些页面上任务的ID，以及你当前打开的任务地址。不会读取任务标题、备注或页面上的其他内容。它只会将ID发送给你的Machine，并且只保存它连接的是哪个Machine。

这是一个独立于[浏览器历史记录](browser.md)的扩展，不会请求访问你的浏览历史记录。

## 连接扩展

1. 在Chrome或Edge中安装The Machine: Tasks。随后会打开它的设置页面。
2. 在同一个浏览器中登录你的Machine。
3. 输入你的Machine地址，然后点击**连接**。

在自己的电脑上运行的Machine需要一个`https`地址。连接时，扩展会请求访问该地址。

如要停止使用，请在扩展的设置页面点击**断开连接**，或移除扩展。

## 上架前

从[GitHub](https://github.com/Salesflare/TheMachine/releases)下载最新版本中的`the-machine-tasks-extension-<version>.zip`并解压。打开`chrome://extensions`（在Edge中打开`edge://extensions`），启用开发者模式，点击“加载已解压的扩展程序”，然后选择解压后的文件夹。
