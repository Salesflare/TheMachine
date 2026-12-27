---
title: Stop using OpenClaw on your own computer
area: getting-started
summary: Let a Machine you installed with OpenClaw do its work by itself, with the model and keys you already have.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
---
For a Machine on a computer of your own that was installed with OpenClaw. It can do all its work itself, and you set nothing up again. OpenClaw stays yours: its own AI, keys, tools, chats and files stay as they are. Only The Machine's plugin is turned off there, and a small one goes in that keeps keys out of its saved chats, as before. Don't want that? Add `--without-key-guard` in step 3.

## If you use OpenClaw and want The Machine to work without it

1. In a terminal, run `assistant openclaw unused`. It changes nothing yet: it lists what comes along, what doesn't, and what does less.
2. If it asks for a sign-in, run `assistant openclaw sign-ins` and open the link. A **ChatGPT plan** needs a sign-in for The Machine itself, with **Also for work it does by itself** turned on. A **Claude plan** goes on through Claude Code on that computer.
3. Fine with the list? Run `assistant openclaw unused --yes`. Your Machine asks each key and address one short question first. If one doesn't answer, it keeps using OpenClaw and says why.

A model that only steps in when the main one fails, and that isn't signed in here, stays behind. The list names it.

From then on you choose the AI in **Settings**, **Model**. What you change in OpenClaw no longer counts for The Machine.

Keep OpenClaw's folder, `~/.openclaw`. Your assistant's notes and skills, its rules for tools and your tool servers are still there. The OpenClaw program itself may stop. If the folder is gone, the dashboard says what is missing.

## Use The Machine from your OpenClaw

Your chats with OpenClaw lose The Machine's plugin tools. To use The Machine there again, connect it as an AI: see “From OpenClaw” in [AI connections](ai-connections.md).

- Works again: your to-dos, what The Machine learned, remembering something, routines, and changing a draft.
- Only on the dashboard: forgetting something, watching a web page and reporting a bug.

## Go back

To go back, start OpenClaw, then run `assistant openclaw back`. That turns The Machine's plugin on again there. If your Machine doesn't start that way, it goes on without OpenClaw as before. Otherwise it uses OpenClaw's settings again and deletes its own copy of the keys, so also one you added in The Machine since.
