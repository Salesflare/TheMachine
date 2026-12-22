---
title: Trakkr
area: connections
summary: Daily scores on how AI answers mention your brand, from Trakkr. It only reads.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
---
## What it reads

The scores Trakkr keeps for your brands in AI answers like ChatGPT, Claude, Perplexity and Gemini: the last 30 days when you connect, then each new day.

For each day: your visibility score (0 to 100, higher when AI answers name you earlier), presence (how many answers mention you at all), your average rank and mentions, and your competitors' scores. Each day also refreshes a 30-day overview with your score per AI model and the sites AI answers cite most.

[Pages](pages.md) and chat can use these numbers and link to them as sources. They never make to-dos.

## What it can do

Nothing in Trakkr. It only reads, and never changes your brands, prompts or settings.

## What it asks for

A Trakkr API key. Trakkr's API comes with its Scale plan. It reads up to five active brands the key can see.

## Connect it

1. In Trakkr: **Exports**, **API keys**. Create a key and copy it.
2. In the dashboard: **Connections**, **+ Add**, Trakkr. On your own computer, `assistant connect trakkr` asks for it too.
3. Paste the key, keep **Work** (or pick **Personal**) and press **Connect**.

It checks the key right away and names the connection after your brand. If Trakkr later refuses the key, Trakkr in **Connections** asks for a new one.

Trakkr is being tried out on a few Machines first, so it may not show under **+ Add** yet.

## Remove it

In the dashboard: **Connections**, open Trakkr, **Details**, then **Disconnect**. What it already brought in stays.
