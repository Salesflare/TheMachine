---
title: The Machine: Tasks
area: connections
summary: A browser extension that puts The Machine on your tasks in Todoist, Microsoft To Do and Google Tasks on the web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
---
## What it does

In Todoist, Microsoft To Do and Google Tasks on the web, it adds a small button to your tasks:

- **The Machine** on a task that is a to-do on your Machine. It opens that to-do, with its draft, what it found and **Do it**.
- **Hand to The Machine** on one of your own tasks that isn't a to-do yet. Your Machine takes it in as a to-do and prepares it, like a task that comes due.

Nothing is sent or done by itself. You still approve each step in your Machine.

The task you have open also gets one at the bottom right. In Microsoft To Do, only that one does.

It works with the task apps you connected: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) or Google Tasks. A task your Machine hasn't brought in yet gets no button. Try again a few minutes after you add it.

## What it reads

Only the ids of the tasks on those pages, and the address of the task you have open. Never a task's title, notes or anything else on the page. It sends the ids only to your Machine, and keeps only which Machine it's connected to.

It is a separate extension from [Browser history](browser.md), and asks for no access to your history.

## Connect it

1. Install The Machine: Tasks in Chrome or Edge. Its settings page opens.
2. Sign in to your Machine in the same browser.
3. Enter your Machine's address and press **Connect**.

A Machine on your own computer needs an `https` address. The extension asks for access to that address when you connect.

To stop, press **Disconnect** on the extension's settings page, or remove the extension.

## Before it's in the store

Download `the-machine-tasks-extension-<version>.zip` from the newest release on [GitHub](https://github.com/Salesflare/TheMachine/releases) and unzip it. Open `chrome://extensions` (in Edge, `edge://extensions`), turn on Developer mode, click Load unpacked and pick the unzipped folder.
