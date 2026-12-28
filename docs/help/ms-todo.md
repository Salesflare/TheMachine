---
title: Microsoft To Do
area: connections
summary: Bring your open Microsoft To Do tasks into The Machine, and see your to-dos there too. Done on either side is done on both.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
---
## Move your tasks

Connect Microsoft To Do to bring in the open tasks from your own lists. You don't need to export them first. Their titles and due dates come with them. Shared lists stay out. Each task goes to Work or Personal by what it's about, like a to-do you add. A task you put in **Work - The Machine** or **Personal - The Machine** goes to that side. Recently completed tasks are kept for context and don't become to-dos.

Move a task between those two lists and its to-do moves too. Microsoft To Do is never shared with a Work Fleet.

Large lists may take a few passes. **Activity** shows how many to-dos came in when the import is done. After that, new tasks and tasks due today or recently overdue come in as they matter. A flagged email links back to Outlook. If the same conversation already has an open to-do from your connected Outlook mailbox, the task joins it.

## What stays in sync

- Done in Microsoft To Do closes the to-do here. **Undo** brings it back.
- Reopening a task in Microsoft To Do can reopen the to-do here. Changes to the title or due date of an open task follow here too.
- Moving a task to a later day snoozes its to-do until then. Moving it to today or earlier brings a snoozed to-do back. A to-do with a Send later keeps its time.
- Deleting one of your tasks in Microsoft To Do ends the link and leaves the to-do here.

## Your to-dos in Microsoft To Do

Your open to-dos show up in Microsoft To Do too, snoozed and waiting ones included, with their due date and a link back to the to-do: Personal ones in a list called **Personal - The Machine**, Work ones in **Work - The Machine**. You can rename these lists. A to-do whose area isn't certain yet goes to Work, and moves once its area is known.

What the to-do's messages say stays here. A list called **The Machine** from before becomes **Work - The Machine**, with its tasks.

Microsoft To Do can't take an order from other apps, so copies that need you are marked important, and waiting and snoozed ones aren't. Sort a list by importance to see them on top. Change it yourself and it stays until the to-do moves.

When you snooze a to-do, its copy stays open and moves to the day it comes back. When it waits on others, its copy gets the category **Waiting** and moves to when it's time to check in. The original deadline stays on the to-do in The Machine. Your own notes stay as you wrote them.

Move a copy to a later day yourself and the to-do follows, with its other copies. A date The Machine set never counts as a new snooze.

A copy held for a scheduled notification stays open and takes that date until its to-do closes or the hold ends. Otherwise, a to-do that looks done is ticked off in Microsoft To Do and opens again if it comes back. A new title here goes to its copy too, unless you changed the title in Microsoft To Do since: then yours wins.

If one of these lists is shared, no copies go there. Moving a copy to another of your own unshared lists keeps the link. Moving a task to a shared list, or sharing its list, stops your Machine from changing it.

- Done or Not needed here completes the task in Microsoft To Do, including your own tasks when you close them yourself. **Undo** opens it again there. Your own tasks are never deleted in Microsoft To Do. Microsoft To Do can't move a task between lists, so a copy that changes area is made again in the other list and the old copy removed. A copy you added notes, a reminder or a file to stays where it is.
- Deleting a copy in Microsoft To Do closes its to-do here as Not needed, with **Undo**.
- Done in Microsoft To Do closes its to-do here, like for your own tasks.

With several task apps connected (Microsoft To Do and Todoist, or two Microsoft To Do accounts), each one gets every to-do. Done in one app closes the to-do here, and its copies in the other apps too.

To stop this, turn off **Add and close tasks** under **Details**. Your tasks still come in. Turned on again, only what you decide from then on goes to Microsoft To Do.

## Connect it

In **Connections**, open **Projects and tasks**, pick Microsoft To Do, then **Sign in with Microsoft** and allow access. You can use a personal, work, or school account. It doesn't ask Work or Personal: its card shows **Work and personal**. On a hosted Machine, you can also find it under **More sources** on the setup page. If you run The Machine yourself, pair it with your account first.

## Remove it

In **Connections**, open Microsoft To Do, then **Details** and **Disconnect**. On a hosted Machine, **Remove ↗** opens it on your setup page: press **Remove** there. The to-dos already brought in stay here and your Microsoft To Do lists stay as they are.
