---
title: TickTick
area: connections
summary: Bring in your TickTick tasks and keep them in step with your to-dos.
covers: connector:ticktick
code: connectors/ticktick.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
---
## Connect TickTick

In **Connections**, open **Projects and tasks**, then **TickTick**. Choose **Sign in with TickTick** if it’s available. Or open TickTick’s **Settings**, then **Account**, then **API Token**. Copy the token and paste it into The Machine. Choose **Add another** for a different account. The Machine refuses a sign-in it recognizes as already connected.

When TickTick gives your sign-in an expiry, its connection asks you to reconnect a week before it runs out. Reconnect with the same TickTick account. If The Machine can’t verify it’s the same account, it keeps the old sign-in and asks you to add another account instead.

If The Machine took over your self-built TickTick connection, it still only reads tasks. Turn on **Add and close tasks** or reconnect to sync changes back.

When you disconnect TickTick, The Machine deletes the saved sign-in and asks TickTick to withdraw it. An API token you pasted stays valid in TickTick until you replace it there.

## What comes in

The Machine reads open tasks in your own projects and Inbox, including tasks with no date. Shared projects, tasks assigned to someone else, and notes stay out. The Machine’s copies don’t come back as new to-dos.

A task due today or in the last two weeks becomes a to-do. So does a newly seen task after the first check.

Ticking off a task in TickTick usually closes its linked to-do within a minute or two, including for repeating tasks. Moving or skipping a repeating task’s date without ticking it off just changes the date.

## What goes back

With **Add and close tasks** on, your other to-dos get copies in **Work - The Machine** or **Personal - The Machine**. A copy carries its title, date and, when available, a link back. The Machine never deletes anything in TickTick.

Done, Not needed, and reopening sync where TickTick supports them. A rename or date change in TickTick comes back to the to-do. Snoozing a copy moves its due date and leaves its start date, time zone, and all-day setting alone. When it comes back, so does its previous due date, unless you changed it in TickTick.

Deleting your own task in TickTick leaves the to-do here and ends its link. Deleting a copy can mark the to-do Not needed when The Machine can confirm the deletion. If it can’t tell whether a task was deleted or moved out of view, it leaves the to-do alone.

A task that moves to another private project keeps its link when The Machine sees the move. Archiving a project pauses its links until you unarchive it. The Machine stops following tasks in a project that becomes shared.

## What TickTick doesn’t let The Machine do

The Machine can order copies in a project, but TickTick doesn’t let it put them into sections. Full checks run about every five minutes. If a check can’t confirm what happened to a task, The Machine leaves the to-do alone.

For a repeating task, The Machine waits until you can no longer undo Done before completing that occurrence in TickTick. It doesn’t end the series. TickTick doesn’t let The Machine undo a completed occurrence. If a finished occurrence could belong to more than one series, The Machine leaves the to-do alone unless the previous due date settles it.

The Machine’s Tasks browser extension doesn’t add buttons to TickTick.
