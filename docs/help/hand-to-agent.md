---
title: Hand to Claude Code or Codex
area: cards
summary: Send a coding to-do to Claude Code or Codex. The result comes back on the to-do.
covers: hand-to-agent
code: machine/agents/jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
---
## Hand off a to-do

1. On the to-do, open **…**, then **Hand off…**, and pick **Codex** or **Claude Code**. Only the tools you set up show.
2. Check the summary and what it gets, add a note if you like, and press **Hand off**. **See the full job** shows the whole brief.

The to-do shows it's working, then the result, with **What it did** and **Show changes**. **Ask for changes** sends it what to change. **Hand off…** in **…** starts over. **Hide** puts the result away. A stuck to-do you hand off shows **Working…** instead of **Stuck** while the job runs.

A job never sends anything for you. When it leaves a publish or deploy step for you, **Do it** on the to-do runs that step. A reply it wrote stays a draft you send yourself.

## In the Codex app

- **Open in Codex** opens the job's thread in the Codex app, once the job is done.
- **Ask for changes** goes on in that same Codex conversation, and the to-do follows it.
- If the agent rewrites a draft, it can also update a description that no longer matches. You still read and send the draft yourself.
- A job stops after 30 minutes without progress, or 6 hours in all. A restart doesn't stop it.

## Set it up

In **Settings**, **Model**, under **Codex and Claude Code**:

- **Codex**: where it runs. On your Machine or your computer it needs nothing more here; **Change** opens your setup page.
- **Codex cloud**: its environment ID, from Codex, and optionally a **Branch** to start from.
- **Claude Code**: the link of a Claude Code session.

Claude sends its result back through The Machine connector. Add it once in claude.ai, Settings, Connectors, Add custom connector, with the address shown under the session.

## Where Codex runs

On a hosted Machine, pick it on your setup page, under **Add more any time**, **Codex**:

- **On your Machine** (the default): press **Connect Codex** and enter the code it shows at OpenAI. It uses the same ChatGPT plan as your model, and jobs run on your Machine. No terminal needed. Signed in to the same ChatGPT account, it also lets your Machine see and use your usage limit resets.
- **Other ways**, **On my computer**: the job runs on your own computer, with the Codex signed in there. It travels encrypted, for that computer only. Install The Machine there, pair it on your Account page, run `codex login` and keep The Machine running. The result comes back on the to-do. When the computer is off, jobs wait.
- **Other ways**, **Codex cloud**: the job runs in OpenAI's cloud. Press **Connect Codex**. It uses the same ChatGPT plan as your model, and OpenAI asks for one more code, for Codex. Then enter the Codex cloud environment in Settings.

Or sign in from your dashboard: **Connections**, **Code**, **Codex**, then **Copy code and open OpenAI**. A self-hosted Machine runs that same sign-in itself.

On a hosted Machine, **Codex and Claude Code** shows in Settings once GitHub or Codex is connected. For developers: the [agents guide](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
