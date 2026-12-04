---
title: Microsoft To Do
area: connections
summary: Bring your open Microsoft To Do tasks into The Machine.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
---
## Move your tasks

Connect Microsoft To Do to bring in the open tasks from your own lists. You don't need to export them first. Their titles and due dates come with them. Shared lists stay out. Recently completed tasks are kept for context and don't become to-dos.

Large lists may take a few passes. **Activity** shows how many to-dos came in when the import is done. After that, new tasks and tasks due today or recently overdue come in as they matter. A flagged email links back to Outlook. If the same conversation already has an open to-do from your connected Outlook mailbox, the task joins it.

## What stays in sync

- Done in Microsoft To Do closes the to-do here. **Undo** brings it back.
- Reopening a task in Microsoft To Do can reopen the to-do here. Changes to the title or due date of an open task follow here too.
- Deleting a task in Microsoft To Do ends the link and leaves the to-do here.

Changes you make in The Machine don't go back to Microsoft To Do.

## Connect it

In **Connections**, press **+ Add**, choose Microsoft To Do, then **Sign in with Microsoft** and allow access. You can use a personal, work, or school account. On a hosted Machine, you can also find it under **More sources** on the setup page. If you run The Machine yourself, pair it with your account first.

## Remove it

In **Connections**, open Microsoft To Do, then **Details** and **Disconnect**. On a hosted Machine, use **Remove** on the setup page. The to-dos already brought in stay here and your Microsoft To Do lists stay as they are.
