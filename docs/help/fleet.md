---
title: Fleets
area: fleet
summary: A Work Fleet for your team, a Family Fleet for home. Machines that help each other, by your sharing rules.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
---
A Fleet lets your Machine work with the Machines of your team, family or friends, over The Machine Network. What they tell each other is encrypted end to end, and your Machine answers only by your rules.

With version 2 of the Network's message format, Machines use hybrid post-quantum key exchange (X25519 + ML-KEM-768) to protect new messages if someone saves them to decrypt later. Older Machines can still receive messages with version 1, which uses X25519 alone.

## Kinds of Fleet

- **Work Fleet**: your team. Hand off work, ask who knows someone, get intros and a team brief.
- **Family Fleet**: up to 6 people. When everyone's free, shared to-dos and plans, and questions to one another's Machine. Free; hosted Machines in it have a family price. See [Family](family.md).
- **Friends**: anyone on The Machine, one by one. Free. See [Friends](friends.md).

## The Fleet tab

On a hosted Machine it's always there. On your own computer it shows once you're in a Fleet. It has a pane for each Fleet, then Friends, Network, Sharing and Activity. Owners and admins also get **Manage**, and a Work Fleet that shares its Graph gets **What’s shared**.

## What it costs, leaving and starting a Fleet

Under each Fleet's name, **What it costs** shows what each member's Machine costs and the total, who pays for your Machine and, for the owner, the Fleet's billing details. **Leave this Fleet** leaves it; an owner first hands it to someone else. **Start another Fleet** starts a new one. Not in a Fleet yet? **Start a Fleet** is under **Friends**.

On a hosted Machine they open right in the app, and a new Fleet goes straight to inviting people.

Anything that changes what someone pays (starting to pay, paying for your Machine yourself, the card, invoices, canceling, or leaving a Fleet that pays for your Machine) opens that step of your account, which shows the amount to confirm first. On a self-hosted Machine they open your account in a new tab, where you sign in.

When you leave a Work Fleet, your Machine removes that company's work data and what it learned from it. Your other companies' accounts stay, and so does any account it isn't sure about: the email you get names those.

What came in from accounts of that company you disconnected earlier goes too, but only when your Machine is sure it all came from that account. For accounts you connected before the end of December 2026 it can't be sure, so what they brought in stays. The email doesn't name these.

Lessons only about how you work, naming nothing of the company, wait 7 days under **From work you left** in Learning: keep them or remove them. Unsure ones are deleted with the rest.

## Ask your Fleet

Ask "who knows someone at Acme?" from the Fleet tab, or **Ask the Fleet** on an organization in the [Graph](graph.md). Each teammate's Machine answers by their own sharing rules, and asks them first when the rule says so.

For anything else, use **Ask anything** in your Work Fleet's pane. Each teammate gets a draft answer from their own work accounts, and nothing comes back until they send it. The draft only counts what they wrote or met about. Mail that only came in, like a newsletter or a CC, shows as found but drafts nothing.

## Answered by itself in a Work Fleet

In a Standard Work Fleet, your Machine answers three kinds of teammate questions by itself: **who knows someone**, **meeting context** ("who's this guest?") and **who handles shared emails**. It uses only what the [Team Graph](team-graph.md) already shares with your team, never private, personal or sensitive threads. Each answer shows in the Fleet tab, under **Activity**.

To stop one, set it to **Never** under **Sharing**. A rule saved as **Ask me first** works as **Always**, except after a restore you chose to run without a journal the Machine can trust: then it stays **Ask me first** until you **Keep** or **Put back** it under **Backup**. While Team Graph sharing is off, who knows someone and meeting context ask you first.

Careful Work Fleets, Friends and Family still ask you first. Warm intros, handoffs and free questions keep their own rules.

## Team learnings

Your Machine writes down how your team works, from client threads the Team Graph already shares, at most once a day. For example: "Refund requests are answered from the support inbox with the refund template." They show in your Work Fleet's pane under **Team learnings**, for everyone in the Fleet, and each is logged under **Activity**. Nobody is asked first.

- Only threads someone on your team wrote in. Never private, personal or sensitive ones.
- Only what holds across several customers: a process, a tool, a writing style, or who handles what. Never something about one customer, never feedback on your own product, and never names, addresses, numbers or quotes.
- Ones it isn't sure about are dropped.

Your Machine uses the learnings that fit when it prepares a Work to-do for this company. Your own facts, rules and skills come first, and personal to-dos never use them. A to-do that used one says so, like "Used a team learning: refunds go out from the support inbox." Tap **Remove** there to take it out for the whole Fleet.

Anyone in the Fleet can **Remove** a learning: it's gone for everyone and isn't made again. To stop them, turn off **Help improve The Machine** in Settings, Security. Careful Work Fleets get none.

## Team brief

Pick **Daily** or **Weekly** for **Team brief** in the Fleet tab, under **Sharing**. Your Machine then asks your teammates' Machines for counts and dates. What needs you lands in To-dos, under Work: a customer waiting on a teammate, a company quiet for two weeks or more, two of you writing the same people, or a shared meeting.

- A to-do says who it waits on, since when, what they asked and what's at stake, like an open project. With nothing specific to say, it stays a line in the brief, not a to-do.
- The company and teammates link to their pages. **Details** shows what they wrote (tap it to read it), what's at stake, who on the team is in touch and their latest threads, only what the [Team Graph](team-graph.md) shares.
- When what they wrote is only in a teammate's mail, the to-do says who to ask.
- **Ask the team** sends them a question about it, prefilled. Their answers show on the to-do.
- **Not needed** closes it, and the brief learns. It comes back only with something new.
- When someone replies or takes it on, the to-do closes by itself. One about a company you already have a to-do for joins that to-do.

## Brief requests

A teammate with the team brief on asks your Machine for counts and dates each morning. In a Work Fleet your Machine answers by itself, with only what the [Team Graph](team-graph.md) already shares, and nothing while Team Graph sharing is off. Each answer shows in the Fleet tab, under **Activity**, never as a to-do or notification.

To stop, turn off **Share my brief facts with the team** in the Fleet tab, under **Sharing**. Their brief then lists you as not answered.

In a Careful Fleet, requests wait for you in the Fleet tab under **Brief requests**: **Share once**, **Always share**, **Decline** or **Never**. Nothing is shared until you choose, and unanswered ones expire.

## Team Graph

In a Work Fleet, client work is shared with your team, after you look it over. See [Team Graph](team-graph.md).

## Shared connections

Fleet owners and admins set up and manage Stripe and Intercom under **Shared connections** in the Fleet tab. Recipients have read-only access and can tell who granted it. See [Stripe](stripe.md) and [Intercom](intercom.md) for setup and removal.

Check account emails when picking recipients. **Admin** and **Owner** badges match the People list.

## What your Machine answers

Set it per Fleet, on the Sharing pane. See [Sharing rules](sharing-rules.md). **Settings** has a shortcut: **Fleet rules**.

## Company sign-in

Let teammates join with their company account. In a hosted Work Fleet, an owner or admin signed in with Google Workspace or Microsoft 365 can turn on **Company sign-in** under **Manage** in the Fleet tab, or on the Account page.

Teammates who sign in with that company domain see **Ask to join** at the top of their Fleet tab, and an owner or admin must **Approve** each one. **Not now** hides it for a while. Personal Gmail and Outlook.com accounts never count.

Removing someone from the Fleet signs them out everywhere.

To join a Fleet, start one, or pair a Machine on your own computer, see [Plans and billing](plans-and-billing.md) and [Friends and the Network](friends.md).

## For owners and admins

**Manage** in the Fleet tab lists each Fleet you run: its people, their roles and the invites. On a hosted Machine you invite, change roles, remove people and answer join requests right there. A change that affects the price opens your account to confirm it first. On a self-hosted Machine it shows who is in it, with a link to that Fleet's settings on your account, where you manage its people and invites.

On a hosted Machine, Manage also has each Fleet's settings, with a switch for each:

- **Careful security**: see [Security levels](security-levels.md). Turning it on asks first.
- **Ask me before starting a member's Machine**, for the owner: on, a new member's Machine waits for your OK, even in a free Fleet. Off, in a free Fleet it starts at once and you're told. A Machine that costs money always waits for you to confirm its amount.
- **Company sign-in**: see above.

Below them:

- **Removed lately**: each person removed, or who left. "Confirmed" means their Machine deleted the work data and they're signed out everywhere. Until then it says **Pending** and why.
- **Activity**: who did what and when: invites, joins, removals, roles, hosted Machines, billing, shared connections and approvals. Also every time our support team read a member's Machine report or its logs. Never message content. **Download CSV** exports it. Kept 12 months.

With a hosted Machine and a self-hosted one, **Your Machine in it**, in each Fleet's pane, picks which one answers for you there. One that adds a self-hosted Machine's Network cost opens your account to confirm it first.

**Next owner**, in Manage, asks the owner once who takes the Fleet over if they delete their account.

**Fleet settings**, under each Fleet's name in its pane and in Manage, opens the settings above for an owner or admin on a hosted Machine. For a member, and on your own computer, it opens that Fleet's settings on your account.

After **Stop sharing**, a shared connection shows "Removed, confirmed" once every Machine lost access to it.
