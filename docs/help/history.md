---
title: History
area: connections
summary: A year of older mail, meetings, chats and Notion pages by default, or all of it, to search, read and know your people. Never a to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
---
## What it keeps

Your Machine brings in about a year of older email, meetings, [Notion](notion.md) pages and WhatsApp, Slack and Teams messages, or more if you pick it (see How far back, below). Search finds them, also by meaning, threads show them, and the [Calendar](calendar.md) shows past meetings.

Each connection in **Connections** says how far back it reaches, like **History: back to** November 2025.

## What it adds to your Graph

Your [Graph](graph.md) counts it: how close you are to people, when you last talked, who knows whom, and the people and organizations themselves. A person's or organization's Timeline shows it too, so its last contact is always there. Your Fleet's "who knows someone" answers use it from work accounts, with the same [sharing rules](sharing-rules.md) as new mail.

It counts about the last 13 months. Older history is there to search and read.

## What it never does

History alone never makes a to-do or a promise, never counts as new, never starts a check and never adds to a project. Personal history stays personal, like personal mail.

A message older than a month that turns up only now counts as history too, for example old mail you archive or move to another folder. To-dos made from such mail before this, that you haven't touched, close once as Not needed, with Undo for a day.

Apart from Search by meaning, your AI model reads it in these places:

- what a search finds, like for a question you ask or a to-do being worked on
- mail with booking details, for [trips and events](calendar.md#trips-and-events)
- a [meeting briefing](calendar.md#ready-for-your-meetings): notes of earlier meetings and a few older messages with the people you meet
- the messages you wrote yourself, to learn how you work, including lasting decisions, the reasons, alternatives and assumptions you gave
- if you add **What changed?** in [Routines](routines.md), older email and chat messages that match new ones on the same side, Work or Personal

## When it runs

It starts after the first look at your messages, and for each connection only once its first week is in, also for one you add later. It runs slowly in the background and pauses while a check or a sync runs, when a service asks it to slow down, or when your Machine is short on space. New messages always come first.

Once a mailbox's history is in, your Machine reads the mail it keeps once more for booking and ticket details, so older bookings show under [trips and events](calendar.md#trips-and-events) too. It goes just as slowly and pauses for the same reasons.

It uses the access each connection already has. Nothing new to approve.

## After time away

When a connection couldn't be read for more than a week, like a computer that was off for the holidays, the last week comes in first. Then your Machine reads back to where it stopped, up to 90 days, a little at a time. What is less than a month old can still become a to-do; older messages are kept as history.

## Notes from your own messages

Once a Gmail mailbox's history and its new messages are in, your Machine reads the mail you wrote yourself, once, and keeps how you work: your rates and terms, how you like things done, what you handle.

Reading Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X and other mail too, and what you write as it comes in about once a day, is being tried out: `history_notes_channels` in the [configuration guide](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) turns it on.

They show under **Learning**, **What I've learned**, each with where and when you wrote it and your own words. **Edit** or **Remove** any of them; a removed one never comes back, also when you say it again.

- Only your own words count. What someone else asked is not how you work, and neither is a reaction, a quote or a forward.
- Only what lasts: "I never take calls before 10" is kept, "send it tomorrow" isn't.
- Only what helps later: who your people are, your routines, what you like and how you work. What anyone would guess, like that you use a computer, isn't kept.
- What you told one client stays with that client. Only what you told your own colleagues, and no one else, holds for everyone.
- What you say about yourself, your product or your home is kept as yours, in what I've learned, never under the person you said it to. Their page only lists what is about them, like their price or their order, said about them by name.
- It reads what your Machine already has. Nothing is asked from Slack, WhatsApp or any other service for it.
- Something you told one client stays theirs, on their Graph page. It holds for everyone only when you told only your own colleagues: by email or in a direct message. Group chats and Slack channels never make a rule for everyone. Several people at one client are still one client. A deal for one client stays theirs also when you told a colleague. From other group chats, only what is about one person is kept, like who does a task.
- When a newer message of yours changes something, the newer one wins, and what it replaces moves out of what I've learned, with **Undo** under **Changes**. An older message that comes in later never replaces something newer.
- Each pass shows as one line under **Changes**, **Notes added**. **Undo** there takes back all it learned at once. What you edited since stays.
- What you wrote over a year ago about something that can change, like where you lived, says when that was.
- On Included AI, learning takes at most $0.50 of your month. The rest waits, the people closest to you and the newest messages first.
- Each connection gets its own pass, in any language you write in.
- One rule you wrote twice, in other words or from two sides, or in parts (a goal and its target), is kept once.
- A note that would only say "him" or "her" names who, from your message, or is left out.
- Work or Personal by why it is so: an evening kept free for your choir is Personal, also when you told a client. A Personal note stays out of work.
- Private matters are never kept: health, love life, faith, politics, pay, savings or debts, passwords and codes, or what is said in confidence. If one was kept before, it's removed, once. **Changes** says how many, with **Undo**.
- Never a to-do, a promise or a reply. What is over stays over.

It runs in the background after the first look, waits while a check or a to-do is being prepared, waits for your plan's limits like other background work, and uses at most 9 small turns per pass. `history_notes: false` in the settings file turns it off.

## How far back

About a year. To change it for one connection, open its card in **Connections**, then **Details**, and pick **History**: **Off**, **1 year**, **2 years** or **All**. Deeper goes on from where it stopped; shallower keeps what came in. On your own computer, `history_days` in the settings file sets it for every connection (0 turns it off, or `"all"`). Telegram and other sources don't bring in older history.

**All** goes as far back as the source has, at the same slow pace, after new messages and after every other connection's first year or two. A mailbox of 100,000 emails takes about a day and a half, and 0.3 to 1.5 GB on disk.

LinkedIn and X messages go back 90 days, read very slowly: a few small reads an hour, only in the daytime, and none for a day if the site pushes back, so your account stays safe (`social_history_days`, 0 turns it off).
