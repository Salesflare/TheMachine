---
title: Fireflies
area: connections
summary: Summaries and transcripts of the meetings Fireflies recorded. It only reads.
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
---
## What it reads

The summaries and transcripts Fireflies made of meetings you were in: the last 7 days when you connect, then new ones as they come in. A meeting Fireflies is still summarizing comes in once it's done.

Each one lands on its meeting in your Calendar: the one Fireflies names, else the meeting with the same Zoom or Google Meet link, else the meeting at the same time. Fireflies' overview, action items and keywords go under Notes, the transcript with its speakers under Transcript, marked **From Fireflies**. What you added yourself stays.

After the meeting, The Machine reads them for what was promised, decided or still owed, like "I'll send the deck", and makes to-dos only for clear next steps. People in the meeting link to your [Graph](graph.md) by their email address.

## What it can do

Nothing in Fireflies. It only reads, and never changes, shares or deletes a meeting.

## What it asks for

Your Fireflies API key. It reads the meetings you can see in Fireflies; only the ones you were in come in. Fireflies' free plan allows 500 API requests a day, which is enough: The Machine checks every 15 minutes and reads each meeting once.

## Connect it

1. In Fireflies: **Integrations**, **Fireflies API**. Copy your API key.
2. In the dashboard: **Connections**, **Meetings**, Fireflies. Or on a hosted Machine's setup page at app.themachine.computer/setup: **More sources**, Fireflies. On your own computer, `assistant connect fireflies` asks for it too.
3. Paste the key, pick **Work** or **Personal** and press **Connect**.

It checks the key right away and names the connection after your Fireflies address. If Fireflies later refuses the key, Fireflies in **Connections** asks for a new one. If Fireflies is busy or offline for a while, it tries again by itself.

## Remove it

- In the dashboard: **Connections**, open Fireflies, **Details**, then **Disconnect**. What it already brought in stays.
- On a hosted Machine you can also press **Remove** next to it on your setup page.
