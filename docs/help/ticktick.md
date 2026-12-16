---
title: TickTick
area: connections
summary: Bring in your TickTick tasks and keep them in step with your to-dos.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
---
## Connect TickTick

In **Connections**, choose **+ Add**, then **TickTick**. Choose **Sign in with TickTick** if it’s available. Or open TickTick’s **Settings**, then **Account**, then **API Token**. Copy the token and paste it into The Machine. To connect a second account, add TickTick again.

When TickTick gives your sign-in an expiry, its connection asks you to reconnect a week before it runs out. When it stops accepting your sign-in, reconnect from its connection. If you have more than one TickTick account, paste the token for the account you’re reconnecting.

When you disconnect TickTick, The Machine deletes its sign-in and asks TickTick to withdraw it. An API token you pasted stays valid in TickTick until you replace it there.

## What comes in

The Machine reads open tasks in your own projects and Inbox, including tasks with no date. Shared projects, tasks assigned to someone else, and notes stay out. The Machine’s copies don’t come back as new to-dos.

A task due today or in the last two weeks becomes a to-do. So does a newly seen task after the first check. TickTick doesn’t tell The Machine when a task was created, so it can’t tell which undated tasks were new before you connected.

## What goes back

With **Can do things** on, your other to-dos get copies in **Work - The Machine** or **Personal - The Machine**. A copy carries its title, date and, when available, a link back. The Machine never deletes anything in TickTick.

Done, Not needed, and reopening sync where TickTick supports them. A rename or date change in TickTick comes back to the to-do. A snoozed copy stays open with its date set to when it comes back. All-day dates stay all-day.

Deleting your own task in TickTick leaves the to-do here and ends its link. Deleting a copy can mark the to-do Not needed when The Machine can confirm the deletion. If it can’t tell whether a task was deleted or moved out of view, it leaves the to-do alone.

## What TickTick doesn’t let The Machine do

The Machine can order copies in a project, but TickTick doesn’t let it put them into sections. Checks run about every five minutes. When a check returns only part of the history, The Machine doesn’t guess which tasks were completed or deleted.

For a repeating task, The Machine waits until you can no longer undo Done before completing that occurrence in TickTick. It doesn’t end the series. TickTick doesn’t let The Machine undo a completed occurrence or always match it to its next one.

The Machine’s Tasks browser extension doesn’t add buttons to TickTick.
