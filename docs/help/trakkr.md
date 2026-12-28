---
title: Trakkr
area: connections
summary: Daily scores on how AI answers mention your brand, from Trakkr. It only reads.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove, API and MCP
---
## What it reads

The scores Trakkr keeps for your brands in AI answers like ChatGPT, Claude, Perplexity and Gemini: the last 30 days when you connect, then each new day.

For each day: your visibility score (0 to 100, higher when AI answers name you earlier), presence (how many answers mention you at all), your average rank and mentions, and your competitors' scores. Each day also refreshes a 30-day overview with your score per AI model and the sites AI answers cite most.

Ask about these numbers in chat, or find them in Search. They never make to-dos.

## What it can do

Nothing in Trakkr. It only reads, and never changes your brands, prompts or settings.

## What it asks for

Your OK at Trakkr, on any of its paid plans. Without the Scale plan you need no API key. It reads up to five active brands you can see there.

If your plan leaves out competitors or cited sites, those stay out here too. On the Scale plan you can use an API key instead.

## Connect it

1. In the dashboard: **Connections**, **Analytics**, Trakkr. On your own computer, `assistant connect trakkr` works too.
2. Keep **Work** (or pick **Personal**) and press **Sign in with Trakkr**.
3. Press **Open Trakkr** and allow access there. This goes on by itself. If your browser shows a page that doesn't open, copy its address and paste it here.

To use a key: press **Use an API key instead**. Create one in Trakkr under **Exports**, **API keys**, paste it and press **Connect**.

It reads your brands right away and names the connection after them. If Trakkr ends the sign-in or refuses the key, Trakkr in **Connections** asks you to connect again. Another Trakkr workspace is a connection of its own: pick Trakkr again under **Add another**.

Already connected with a key? Sign in the same way. The connection keeps its history, and nothing comes in twice.

## Remove it

In the dashboard: **Connections**, open Trakkr, **Details**, then **Disconnect**. What it already brought in stays. A sign-in is removed from your Machine; you can also end it in Trakkr under **Settings**, **API and MCP**.
