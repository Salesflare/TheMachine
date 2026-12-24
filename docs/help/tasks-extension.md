---
title: The Machine: Tasks
area: connections
summary: A browser extension that puts The Machine on your tasks in Todoist, Microsoft To Do and Google Tasks on the web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
---
## What it does

In Todoist, Microsoft To Do and Google Tasks on the web, the extension puts your Machine's status on the task row, next to its date, and in the open task's details:

- A status such as **Draft ready**, **Needs your answer** or **Waiting on them**. Select it to see the draft, result or question without leaving the list.
- **Hand to The Machine** on one of your own tasks that isn't a to-do yet. Your Machine takes it in as a to-do and prepares it, like a task that comes due.

Read the draft, scrolling to the end if needed, to enable **Send**. Use **Do it** to start work when offered. **Edit** opens the to-do on your Machine, where you can answer questions, change drafts and review steps that need a bigger view.

Use **Snooze** to choose when it comes back, or **Not needed** to dismiss it, with **Undo**. Press Escape or click outside to close the popover.

While connected, the status replaces the **Open in The Machine** line in the task's notes. Without the extension, the link still opens the to-do. Older copies are cleaned up as they sync. Your own notes stay.

It works with the task apps you connected: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) or [Google Tasks](google-tasks.md). A task your Machine hasn't brought in yet gets no button. Try again a few minutes after you add it.

## What it reads

The extension sends task IDs only to your Machine. It recognizes the link and old marker in displayed notes on the page to hide them locally. It does not send your notes or task titles from those sites, and keeps only its connection to your Machine.

It is a separate extension from [Browser history](browser.md), and asks for no access to your history.

## Connect it

1. Add [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) from the Chrome Web Store. Edge, Brave and Arc install it from there too. Its settings page opens.
2. Sign in to your Machine in the same browser.
3. Enter your Machine's address and press **Connect**.

A Machine on your own computer needs an `https` address. The extension asks for access to that address when you connect.

To stop, press **Disconnect** on the extension's settings page, or remove the extension.

Loaded it by hand from a zip before it was in the store? Remove that copy and add the store's: only the store's updates by itself.
