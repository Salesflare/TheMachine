# The Machine for Claude

The Machine is an open source personal assistant that follows your mail, chats and calendar, keeps track of your to-dos, promises and people, and prepares work for you to approve. This plugin connects Claude to your own Machine, with skills that put it to work. What you teach one AI, your others know too: your rules, facts about you and how you write live in your Machine, where you can read and change them. One finds what you promised, what others owe you and who waits for your reply, and checks what is already settled. Another briefs you on anyone before you meet or call them from your own history together, one sets up what you keep asking for so it starts by itself, after a try on your past messages, and one catches you up after time away: what still needs you and what changed, without what others settled. Two more go through a to-do list that fills itself, one to-do at a time with its reply ready, and answer from a CRM nobody has to fill in. The last turns a meeting's notes into what was decided and who does what, with your part as to-dos.

## What you can ask

- "What's on my list today?" or "Is there anything I should decide?"
- "What did I promise people that I haven't done yet?"
- "Did the accountant ever send those documents, or do I need to chase them?"
- "What needs me today? Let's go through it."
- "Who's who at Greenline Markets, and where do we stand with them?"
- "I was off for a week. What did I miss?"
- "What did we agree in this morning's meeting, and who does what?"
- "Brief me on my 3 o'clock." or "Who is this person who just emailed me, and have we talked before?"
- "Run this skill whenever an invoice comes in, and try it on last week's messages first."
- "Draft a reply the way I'd write it." The draft waits in The Machine until you send it.

## What's in it

- **The connection** (`.mcp.json`): your Machine's MCP server, at `https://mcp.themachine.computer/mcp`.
- **The skills** (`skills/`): plain instructions, no scripts. They load when a request fits them.
- **The coding chat uploader** (`uploader/`, `hooks/`): off until you sign it in. See below.

## Connect it

1. Install the plugin. In Claude Code: `/plugin install the-machine --marketplace Salesflare/TheMachine`
2. Sign in when Claude asks. You choose on The Machine's own page what Claude may see: Work, Personal or both, read only or read and edit, for how long, and whether it may read messages.
3. Ask one of the questions above.

You need a Machine: run it on your own computer, or use a hosted one. [How connecting works](https://themachine.computer/help/ai-connections).

## What it sends and what it can't do

- Claude calls your Machine's server with what a request needs (a name to look up, a to-do's text). Your Machine answers with what you allowed this connection to see. Unless you sign in the uploader, the plugin runs nothing on your computer and sends nothing anywhere else.
- It can't send a message, pay or book. A draft or a to-do it adds waits for you in The Machine.
- Every change shows in The Machine under Activity, most with Undo. You can narrow or end the connection there at any time.

## Coding chats from this computer (optional)

If your Machine reads your coding chats, the uploader adds this computer's Claude Code and Codex chats to it, as notes only you see, for recall. It reads them as your Machine does: secrets and pasted text left out, side tasks, scripted runs and the folders your Machine leaves out skipped. Needs Python 3.

1. `python3 <plugin folder>/uploader/upload.py sign-in` (on Windows `py`). Approve it in the browser: it can only add coding chats, not read anything.
2. In The Machine, **Settings**, **Apps**, **Change** on "Coding chat upload", turn on **Upload coding chats**.
3. For Codex too: `python3 <plugin folder>/uploader/upload.py codex`, then `/hooks` in Codex to trust it.

`upload.py status` shows what it holds; `upload.py sign-out` stops it. [How it works](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md#getting-there-from-other-computers)

[Privacy](https://themachine.computer/privacy) · [Help](https://themachine.computer/help/get-support) · [Source](https://github.com/Salesflare/TheMachine)

The skill texts are MIT-0; the rest is AGPL-3.0-only ([LICENSE](LICENSE)).
