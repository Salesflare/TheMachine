---
title: Intercom
area: connections
summary: Customer conversations in your Intercom workspace. It replies only after you send, as you.
covers: connector:intercom
code: connectors/intercom.py, machine/sending/intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
---
## What it reads

Customer conversations in your Intercom workspace: the last 7 days when you connect, then new ones as they come in. It also reads which workspace and teammate the sign-in belongs to, and, for a conversation your team started, the one customer it went to, so it shows their name.

The Inbox and message viewer leave space between paragraphs in each bubble, including on a read-only connection shared with you. Single line breaks stay single. Older conversations regain their spacing when they come through a regular sync.

## What it can do

With your own **Sign in with Intercom**, it can reply in a conversation as you, only after you press **Send** on that exact text. It never assigns, closes, tags or writes notes. Sharing your own Intercom with your Fleet keeps your replies. An Intercom shared with you through your Fleet only reads.

Files on the draft go with the reply, in the same conversation: up to 10, 18 MB together. Open them from the to-do before you send. If Intercom refuses a file, the to-do says so and nothing goes out.

This connection doesn’t support message reactions.

## To-dos from Intercom

A to-do from Intercom shows the customer, and **Read message** opens the conversation, with **Open in Intercom** in its **⋮** menu. Each message is under who wrote it: the customer on one side, your team and its bot on the other, also when a teammate or a campaign started the conversation. Its reply goes out in that conversation, with its files, unless you clearly ask for another channel.

A conversation in a shared support inbox stays with the team unless it's assigned to you, asks for you, or a teammate hands it to you. When a teammate takes one in Intercom, its to-do closes by itself, with **Undo**. On an Intercom shared with you, your conversations are the ones assigned to the teammate you write as.

An Intercom to-do also closes by itself once someone on the team closes the conversation in Intercom, or answers it and the customer hasn't written since, when a reply was all the to-do asked. That also counts when you answered just before the to-do came, before The Machine read your reply. A note, a snooze or a bot's answer never counts.

When your Machine can't reply in Intercom (shared with you to read only, replies not turned on, or not connected), the draft goes by email instead. The to-do says why and asks **Send by email instead?** To reply in Intercom, tap **Connect your own Intercom** on the to-do and sign in. The to-do is then written again as a reply in Intercom. Nothing goes out before you send it.

Your own Intercom and one shared with you for the same workspace don't both read: the shared one rests, and its conversations move to yours, each once.

## Connect it

1. In the dashboard: **Connections**, **Customers**, Intercom. Or on a hosted Machine's setup page at app.themachine.computer/setup: **More sources**, Intercom. On your own computer, pair it with your account first.
2. Press **Sign in with Intercom**.
3. Approve The Machine (made by Salesflare) in Intercom. You come back where you started.

Signing in to another workspace adds a second Intercom account.

Connected before December 2026? Intercom may not let The Machine read contacts yet, so a conversation your team started shows Unknown sender. If so, a to-do asks you to **Reconnect** once. After that, the conversations it already brought in get their customer's name too, a few at a time.

Still there after you reconnect? Then you can't approve apps in that workspace: ask an Intercom admin who can install apps to sign in instead.

Intercom always counts as work, for the company its workspace names.

## Share with your Work Fleet

In **Fleet**, open your Work Fleet, go to **Shared connections**, and choose **Share Intercom**. Check the names and email addresses to pick who gets access. Press **Sign in to share**, sign in to the same workspace, and approve **The Machine (Read Only)**. Teammates get a separate sign-in that can only read. Your own connection still replies. If read-only sign-in isn't available yet, sharing waits.

Already sharing your own sign-in? In **Connections**, open Intercom and choose **Switch to read-only**. Teammates can keep reading while you sign in. Their Machines replace the old copy the next time they sync. To revoke any old copy outside The Machine, uninstall **The Machine** in Intercom and reconnect your own connection to restore replies.

When someone leaves or you stop sharing, their Machine deletes its shared copy. To revoke a read-only sign-in in Intercom, go to **Settings**, **Apps**, **Installed apps**, and uninstall **The Machine (Read Only)**. Your own replies still work. If you're still sharing, sign in again so teammates can keep reading.

If you shared a token you pasted in the CLI, replace it with a token from a dedicated read-only app when someone leaves. Revoke the old token in Intercom.

## Remove it

- In the dashboard: **Connections**, open Intercom, **Details**, then **Disconnect**. It stops reading. What it already brought in stays.
- On a hosted Machine you can also press **Remove** next to it on your setup page.

## Uninstall it on Intercom

In Intercom, open Settings, Apps, Installed apps, and remove The Machine.
