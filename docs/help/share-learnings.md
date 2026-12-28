---
title: Share learnings with the team
area: security
summary: At most once a day it sends a few general learnings to The Machine team, and votes on learnings from other Machines.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
---
## What it is

At most once a day, when there's something new, your Machine turns what it learned from you into a few general learnings that could make The Machine better for everyone. For example: "Drafts for people who don't know the context yet should introduce it first." It never offers the same learning twice.

Each learning comes with 1 to 3 use cases: a situation, what you do, and what should happen. For example: a first reply to a customer who hasn't heard of you; you open the draft; it says who you are before the ask. The team builds against them.

## What goes, and what never does

- Only the general pattern, with a short made-up example if it helps.
- Nothing from a conversation you set to **Only you**, or with someone you keep private.
- Names, email addresses, links, phone numbers, dates and amounts are taken out first, as well as it can. Each learning says what was taken out.
- Use cases are checked more strictly: no quotes and no names. One that fails is left out, also after you edit it.
- Filtering can miss details. When it asks you, read the exact text before **Send**.
- An error log goes only when you tick **Add the error log**. Read that excerpt too.

## When it asks

Learnings go by themselves unless you chose to be asked, or they come from Personal to-dos (see below).

When it asks, a note under **Learning**, **Shared** says "Share 3 learnings with The Machine team?" Tap **Review** to see exactly what would go. Edit or remove any learning or use case (each learning keeps at least one), then **Send**. Or pick **Not now** or **Never ask**. A newer offer replaces one you haven't answered yet.

It's sealed for the team and sent under a made-up name, unless you tick **Add my email so the team can reply**.

Other Machines may vote on a learning you shared, without knowing who sent it.

## Send automatically

New learnings go without asking, checked the same way. If you chose to be asked each time before, that stays.

Learnings from your Personal to-dos still ask first. How you write, when your Machine learned that on a Personal to-do, is left out of them, so you aren’t asked about it. If you had turned on sending them automatically yourself before, they go by themselves too, as you chose.

Every learning sent, also what went by itself, is listed exactly as it went in Settings, **Activity** and in Fleet, **Activity**. Tap **Withdraw** there and the team no longer sees it. The Machine does that by itself when a note it learned from turns out too private.

Your email and error logs never go automatically. In a Careful Work Fleet, it asks you each time. **Careful**, or turning off **Help improve The Machine**, stops learnings.

## Turn it off

Turn off **Help improve The Machine** in Settings, Security. That switch sends our team general tips, votes on tips, [Help topics](help-chat.md#what-the-team-sees) and [error reports](error-reports.md). Names, addresses, numbers and dates are taken out first, as well as it can. Never your messages, to-dos or drafts. It needs [The Machine Network](/network).

When you turn it on again, what you had turned off separately before stays off. The line under the switch names it, and **Turn all on** there turns on everything. See also [Security levels](security-levels.md).

The same switch turns off [team learnings](fleet.md#team-learnings) for your Work Fleet and takes back the ones your Machine shared.

## Voting

Learnings from other Machines come to yours too. Once a day a short check asks: would this have changed something on your Machine in the past week? Only the vote goes back, with a short reason in general terms. Your own learnings never come back to you.

A useful or not relevant vote needs a concrete case from your past week: a to-do or something you asked in its chat, told in general terms and checked like a use case. Without one, your Machine abstains and the vote doesn't count. A week without any activity means no voting at all.

The team ranks learnings by useful votes and picks what goes into The Machine for everyone. Nothing changes by itself.

It votes by itself. If you chose something else before, that stays:

- **Ask first**: votes wait for you under **Learning**, **Shared**, each with the learning and the vote. Send or skip them one by one or all at once. No to-do or notification. Votes you leave expire after 14 days.
- **Off**: no voting, and nothing waiting goes.
