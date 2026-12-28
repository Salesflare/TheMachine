---
title: Google Tasks
area: connections
summary: Bring your open Google Tasks into The Machine, and see your to-dos there too. Done on either side is done on both.
covers: connector:google_tasks
code: connectors/google_tasks.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Google
---
## Move your tasks

Connect Google Tasks to bring in the open tasks from your lists. Their titles and due dates come with them. Each task goes to Work or Personal by what it's about, like a to-do you add. A task you put in **Work - The Machine** or **Personal - The Machine** goes to that side, and its card shows **Work and personal**. Recently completed tasks are kept for context and don't become to-dos.

Move a task between those two lists and its to-do moves too. Google Tasks is never shared with a Work Fleet.

Large lists may take a few passes. **Activity** shows how many to-dos came in when the import is done. After that, new tasks and tasks due today or recently overdue come in as they matter. A task you made from a Gmail message links back to it. If that conversation already has an open to-do from the same Gmail address, the task joins it.

## What stays in sync

- Done in Google Tasks closes the to-do here. **Undo** brings it back.
- Reopening a task in Google Tasks can reopen the to-do here. Changes to the title or due date of an open task follow here too.
- Moving a task to a later day snoozes its to-do until then. Moving it to today or earlier brings a snoozed to-do back. A to-do with a Send later keeps its time.
- Deleting one of your tasks in Google Tasks ends the link and leaves the to-do here.

## Your to-dos in Google Tasks

Your open to-dos show up in Google Tasks too, snoozed and waiting ones included, with their due date and a link back to the to-do in the task's notes: Personal ones in a list called **Personal - The Machine**, Work ones in **Work - The Machine**. You can rename these lists. A to-do whose area isn't certain yet goes to Work, and moves once its area is known.

Copies stand in the same order as your to-dos in The Machine: the ones that need you on top, then waiting ones, then snoozed ones, each with the date it comes back. Drag one elsewhere and it stays there until the order in The Machine changes.

When you snooze a to-do, its copy stays open and moves to the day it comes back. When it waits on others, its copy moves to when it's time to check in. The original deadline stays on the to-do in The Machine. A copy's notes have one **Open in The Machine** line alongside anything you added.

Google Tasks keeps the day only. Move a copy to a later day yourself and the to-do follows, with its other copies. A date The Machine set never counts as a new snooze.

A copy held for a scheduled notification stays open and takes that date until its to-do closes or the hold ends. Otherwise, a to-do that looks done is ticked off in Google Tasks and opens again if it comes back. A new title here goes to its copy too, unless you changed the title in Google Tasks since: then yours wins.

What the to-do's messages say stays here. Moving a copy to another list keeps the link, as long as its notes keep that link.

- Done or Not needed here completes the task in Google Tasks, including your own tasks when you close them yourself. **Undo** opens it again there. Nothing is deleted in Google Tasks.
- Deleting a copy in Google Tasks closes its to-do here as Not needed, with **Undo**.
- Done in Google Tasks closes its to-do here, like for your own tasks.

With several task apps connected (Google Tasks and Todoist, or two Google Tasks accounts), each one gets every to-do. Done in one app closes the to-do here, and its copies in the other apps too.

To stop this, turn off **Add and close tasks** under **Details**. Your tasks still come in. Turned on again, only what you decide from then on goes to Google Tasks.

## Connect it

In **Connections**, open **Projects and tasks**, pick Google Tasks, then **Sign in with Google** and allow access to your tasks. Google asks for this on its own, only when you add Google Tasks. Your first Google sign-in never includes it. If you say no, nothing else changes: Gmail and Calendar stay connected as they are. If you run The Machine yourself, pair it with your account first.

## Remove it

In **Connections**, open Google Tasks, then **Details** and **Disconnect**. This drops only the access to your tasks: Gmail and Calendar stay connected. The to-dos already brought in stay here and your Google Tasks lists stay as they are.
