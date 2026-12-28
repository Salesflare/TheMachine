---
title: Todoist
area: connections
summary: Your Todoist tasks that matter now become to-dos, and your to-dos show up in Todoist. Done on either side is done on both.
covers: connector:todoist
code: connectors/todoist.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
---
## What it reads

Your own tasks in Todoist. A task becomes a to-do when it matters now:

- It's due today, or was due in the last two weeks.
- It was added in the last week.

The rest of your list stays in the background: it helps answer questions and fill in your [Graph](graph.md), with no to-do. A task becomes a to-do once it comes due.

Its title stays yours, and so does its due date. The Machine fills in the rest, like for any to-do you add.

Shared projects stay out, and so do tasks someone else added or assigned to you.

Todoist holds Work and Personal alike, so each task goes to Work or Personal by what it's about, like a to-do you add. A task you put in **Work - The Machine** or **Personal - The Machine** goes to that side. Move it to the other one and its to-do moves too. Todoist is never shared with a Work Fleet.

## Done on either side

- Done in Todoist: its to-do closes by itself. **Undo** opens it again. A repeating task done there closes its to-do for that time; moved to another day, its to-do just moves too.
- Reopened in Todoist: its to-do opens again.
- A new title or due date in Todoist: its to-do takes it.
- Moved to a later day in Todoist: its to-do is snoozed until then. Moved to today or earlier, a snoozed to-do comes back. A to-do with a Send later keeps its time.
- Deleted in Todoist: its to-do stays here, no longer tied to the task.

## Your to-dos in Todoist

Your open to-dos show up in Todoist too, snoozed and waiting ones included, with their title and due date: Personal ones in a project called **Personal - The Machine**, Work ones in **Work - The Machine**. You can rename these projects. A to-do whose area isn't certain yet goes to Work, and moves once its area is known.

On Todoist's free plan, when there's no room for another project, they go to your Inbox, and so do they once you share that project. Each one has one **Open in The Machine** link in its description. A copy made without that link gets the label **machine** instead.

When you snooze a to-do, its copy stays open and moves to the day it comes back. When it waits on others, its copy moves to when it's time to check in. The original deadline stays in The Machine and in Todoist's deadline field on Pro and Business, unless you already set a deadline there.

Move a copy to a later day yourself and the to-do follows, with its other copies. A date The Machine set never counts as a new snooze.

In each project your Machine adds three sections, in the same order as your to-dos in The Machine: **Needs you** on top, then **Waiting**, then **Later** (snoozed), each with the date it comes back. They're made once and never deleted, and your own sections stay as they are. Drag a copy elsewhere and it stays there until its to-do moves to another section.

A copy held for a scheduled notification stays open and takes that date until its to-do closes or the hold ends. Otherwise, a to-do that looks done is ticked off in Todoist and opens again if it comes back. A new title here goes to its copy too, unless you changed the title in Todoist since: then yours wins.

What the to-do's messages say stays here. A project called **The Machine** from before becomes **Work - The Machine**, with its tasks.

- Moved a copy to a later day in Todoist: its to-do is snoozed until then, and its due date stays.
- Done or Not needed here: its task is done in Todoist too, also one of your own tasks. **Undo** opens it again there. Nothing is deleted in Todoist.
- Deleted the copy in Todoist: its to-do closes as Not needed, with **Undo**.
- Moved a task to a shared project, or gave it to someone else: your Machine stops changing it.
- Done in Todoist: its to-do closes here, like for your own tasks.

With several task apps connected (Todoist and Microsoft To Do, or two Todoist accounts), each one gets every to-do. Done in one app closes the to-do here, and its copies in the other apps too.

To stop this, turn off **Add and close tasks** under **Details**. Your tasks still come in. Turned on again, only what you decide from then on goes to Todoist.

## Connect it

1. In the dashboard: **Connections**, **Projects and tasks**, Todoist. Or on a hosted Machine's setup page at app.themachine.computer/setup: **More sources**, Todoist. On your own computer, pair it with your account first.
2. Press **Sign in with Todoist** and allow access.
3. Back in The Machine, it checks the sign-in right away and shows your Todoist account.

It doesn't ask Work or Personal: its card shows **Work and personal**.

## Paste an API token instead

Under **Or paste an API token**, press **Get your token**. Todoist opens **Settings**, **Integrations**, **Developer**: copy your API token, paste it and press **Connect**. On your own computer, `assistant connect todoist` asks for it too.

## Remove it

- In the dashboard: **Connections**, open Todoist, **Details**, then **Disconnect**. What it already brought in stays, and nothing changes in Todoist. Your Machine forgets the sign-in.
- On a hosted Machine you can also press **Remove** next to it on your setup page.

## Revoke it in Todoist

In Todoist: **Settings**, **Integrations**, **Connected**, then remove The Machine. A pasted token: reset it under **Developer**.
