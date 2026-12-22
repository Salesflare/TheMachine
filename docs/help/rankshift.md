---
title: Rankshift
area: connections
summary: Daily numbers on how often AI answers mention your brand, from Rankshift. It only reads.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
---
## What it reads

The numbers Rankshift tracks for your own brand in AI answers like ChatGPT, Perplexity and Gemini: the last 30 days when you connect, then each new day.

For each day: your visibility (in how many AI answers your brand came up), your share of voice, how often your site was cited, visibility per AI model and the competitors Rankshift tracks next to you. Each day also refreshes a 30-day overview with the sites AI answers cite most.

[Pages](pages.md) and chat can use these numbers and link to them as sources. They never make to-dos.

## What it can do

Nothing in Rankshift. It only reads, and never changes your prompts, brands or settings.

## What it asks for

A Rankshift API token. One token reads one project. API access comes with Rankshift's paid plans.

## Connect it

1. In Rankshift: **Integrations**, **API**. Create a token and copy it.
2. In the dashboard: **Connections**, **+ Add**, Rankshift. On your own computer, `assistant connect rankshift` asks for it too.
3. Paste the token, keep **Work** (or pick **Personal**) and press **Connect**.

It checks the token right away and names the connection after your brand. If the project marks no brand as your own yet, it tells you to mark it in Rankshift first. If Rankshift later refuses the token, Rankshift in **Connections** asks for a new one.

Rankshift is being tried out on a few Machines first, so it may not show under **+ Add** yet.

## Remove it

In the dashboard: **Connections**, open Rankshift, **Details**, then **Disconnect**. What it already brought in stays.
