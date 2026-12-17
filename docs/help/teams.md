---
title: Microsoft Teams
area: connections
summary: Teams chats, meeting chats and meeting notes for a work or school account. Replies only after you approve.
covers: connector:teams
code: connectors/teams.py, teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
---
## What it reads

Your 1:1, group and meeting chats in Teams: the last 7 days when you connect, then new messages every few minutes. About a year of older chats, and of channel threads with your admin's OK, comes in later as [history](history.md), a little at a time, without holding anything up.

With your admin's OK, it also reads:

- Channel threads in your teams.
- Meeting transcripts of meetings you organized.
- Copilot's meeting notes and action items, when you have a Microsoft 365 Copilot license.

Each transcript or set of notes lands on its meeting in your Calendar, marked **From Teams**. Without them, the meeting chat is still there.

For calls without Teams notes, the [desktop app](desktop-app.md#record-a-meeting) can record on Windows and Linux without a bot.

Bots, apps and system messages are left out.

## What it can do

Reply in a 1:1, group or meeting chat a to-do came from. The Machine drafts the reply; it goes only after you review it and press **Send now**, as you, in that chat. It never starts a new chat.

It doesn't post in channels. To reply in a channel thread, open it with **Open in Teams**.

Send and take back reactions in chats where your Teams connection can send replies. Channel messages don’t have a picker because the connection doesn’t have permission to send there.

## What it asks for

Microsoft asks to let The Machine read your chats and your profile, and send chat messages as you. That needs no admin.

If you connected Teams before it could send, its card says **Reconnect to send replies.** Press **Reconnect** and give the OK again. Until then, the draft stays for you to send in Teams.

Channels, transcripts and Copilot notes need your organization's admin to approve them once. Until then, the Teams card says what it can't read yet and why.

It works only with a work or school Microsoft account. Personal accounts have no Teams chats to read this way.

## Connect it

On a hosted Machine:

1. In the dashboard, open **Connections**, then **Chat** for **Microsoft Teams** or **Meetings** for **Teams meetings**. Both are the same sign-in.
2. Press **Sign in with Microsoft** and give the OK. You're back in the dashboard.
3. For channels and meeting notes, send your admin the link the sign-in page shows. Once they approve, connect Teams again.

While setting up, the setup page has **Connect Microsoft Teams** too.

On your own computer, once it's [paired with your account](friends.md#a-machine-on-your-own-computer): open **Connections**, then **Chat** or **Meetings**, pick **Microsoft Teams** or **Teams meetings** and press **Sign in with Microsoft**. There it reads your chats and meeting chats. Channels and meeting notes aren't available there yet.

## Remove it

In the dashboard: **Connections**, open Microsoft Teams, **Details**, then **Disconnect**. What it already brought in stays.

## Revoke it in Microsoft

Open myapps.microsoft.com and remove The Machine. If Outlook is connected with the same address, that disconnects it too.
