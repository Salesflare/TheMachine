---
title: The Machine: Tasks
area: connections
summary: 一款浏览器扩展，可在网页上的Todoist、Microsoft To Do和Google Tasks待办中使用The Machine。
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: c1d81dfe47bea020
---
## 功能介绍

在网页上的Todoist、Microsoft To Do和Google Tasks中，它会在待办旁添加一个小按钮：

- 如果待办已在你的Machine中，按钮会显示为**The Machine**。点击后可打开这条待办，查看草稿、发现的内容和**执行**。
- 如果这是你自己的任务，还不是待办，按钮会显示为**交给The Machine**。你的Machine会将它添加为待办并做好准备，就像一条即将到期的任务。

所有内容都不会自动发送或执行。每一步仍需你在你的Machine中确认。

在Microsoft To Do中，按钮只会显示在当前打开的任务上。

扩展适用于你已连接的任务应用：[Todoist](todoist.md)、[Microsoft To Do](ms_todo.md)或Google Tasks。你的Machine尚未导入的任务不会显示按钮。添加任务几分钟后再试。

## 读取的内容

扩展只会读取这些页面上任务的ID，以及你当前打开的任务地址。不会读取任务标题、备注或页面上的其他内容。它只会将ID发送给你的Machine，并且只记录已连接的Machine。

这是一个独立于[浏览器历史记录](browser.md)的扩展，不会请求访问你的浏览记录。

## 连接扩展

1. 在Chrome或Edge中安装The Machine: Tasks。安装后会打开设置页面。
2. 在同一浏览器中登录你的Machine。
3. 输入你的Machine地址，然后点击**连接**。

在自己的电脑上运行的Machine需要使用`https`地址。连接时，扩展会请求访问该地址。

如要停止使用，请在扩展的设置页面点击**断开连接**，或移除扩展。

## 上架前

从[GitHub](https://github.com/Salesflare/TheMachine/releases)下载最新版本中的`the-machine-tasks-extension-<version>.zip`并解压。打开`chrome://extensions`（在Edge中为`edge://extensions`），开启开发者模式，点击“加载已解压的扩展程序”，然后选择解压后的文件夹。
