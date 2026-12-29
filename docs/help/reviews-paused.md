---
title: No new to-dos
area: troubleshooting
summary: Checks are off, waiting, or stopped on your model's usage limit. How to tell and what to do.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, machine/models/budget.py, machine/app/ahead_hold.py
order: 3
---
To-dos come from checks: your Machine looks at what came in within about 15 minutes.

## Just signed up

On a new hosted Machine, checks start by themselves once your AI and mail are connected. To-dos shows a progress bar for the first look, with no count until reading starts. Once the timing is known, it says roughly how long: "First to-dos in about 2 min." If a step is missing, **Needs you** names it, like **Connect mail**, with a link to that step.

While it reads, To-dos shows how far it got ("Read 20 of 132 messages. Reading the next 40…"), a few of the people and organizations it came across, and your first to-do as soon as it's in. The number counts messages it has finished reading; the bar keeps moving while it reads the next ones. The names come from your own mail, and only you see them.

When the first look finds nothing for you, it says what it read and offers next steps, like connecting a service that mails you often or asking what changed this week. Until your first to-do that stays for up to a week, with how many messages it has read so far.

When your past week gives fewer than three to-dos, the first look goes straight on with your email from the past month, once. It reads up to 40 of those emails: questions you never answered, and bills and bookings with a date still ahead. To-dos says so while it looks. A to-do from one says how long ago it was written. With [History](history.md) off for a mailbox, it is left out.

## Checks are off

The top of To-dos says "Checks are off, so no to-dos arrive yet." On a hosted Machine, press **Turn on checks**. On your own computer, run `./install.sh --activate`.

## Your model's limit

To keep room for your own chats, checks pause at about 65% of your AI plan's 5-hour limit and 90% of its weekly limit. With a backup model on another plan, checks don't wait. See [Model](model.md).

While checks wait, the top of the dashboard says until when, like "Checks wait until 07:15 to save your ChatGPT week." **Check now** starts one anyway. **Settings**, **Model** shows your limits.

Nothing is lost: what came in is checked once it can. After a long wait, recent messages from people go first, and part of each check works through the oldest.

Until it has caught up, new to-dos come in without a draft, so your plan goes to your messages first. The drafts follow later, and urgent ones don't wait for it. Press **Do it** to get one now.

## At night

From 00:00 until 06:30, checks pause and new messages wait. They're checked together at 06:30, before your morning summary. **Checks** says "Paused for the night, catches up at 06:30". Use the app, write in chat or tap a to-do and checks run again until you've been away for an hour. **Check now** checks right away.

## A run failed

**Recent runs** under **Connections**, **Checks** shows each run. A failed one is tried again by itself. When your AI stops answering, for example because its sign-in ran out, sign in again under **Settings**, **Model**: checks start again right after.

A run that stopped at your AI plan's usage limit says **The AI usage limit was reached.** and when it lifts. That is a pause, not a failure: its messages wait and are checked after the reset. Nothing goes to [error reports](error-reports.md).

## Set aside

When a check puts a message off twice, it is set aside. **Connections**, **Checks** shows how many, and **Set aside** lists them.

A message that makes every check fail while your AI works is set aside the same way, so the rest is checked.

One from a person writing to you, someone you know or a customer gets one more look about 3 days after it came in. That look makes a to-do or closes it. What you dismissed or snoozed stays that way.
