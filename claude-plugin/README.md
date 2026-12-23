# The Machine for Claude

The Machine is an open source personal assistant. It finds what needs doing in your email, chats and calendar, and gets the next step ready. You decide what goes out.

With this plugin you use it from Claude:

- **Go through your to-dos**, one at a time, with the reply ready. The list fills itself.
- **Keep your promises:** what you promised, what others owe you and who waits for your reply, without what is already settled.
- **Know who you're meeting:** a short brief from your own history together.
- **Catch up after time away:** what still needs you and what changed.
- **Turn a meeting's notes into next steps:** what was decided and who does what, with your part as to-dos.
- **Look up customers and contacts** in a CRM nobody has to fill in.
- **Let a repeated request run by itself**, after a try on your past messages.
- **Teach it once:** your rules and how you write are kept in The Machine, so your other AIs know them too. You can read and change them there.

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
- "Draft a reply the way I'd write it." Nothing goes out without your OK.

## What's in it

- **The connection** (`.mcp.json`): how Claude reaches The Machine, an MCP server at `https://mcp.themachine.computer/mcp`.
- **The skills** (`skills/`): plain instructions, no scripts. They load when a request fits them.
- **The coding chat uploader** (`uploader/`, `hooks/`): off until you sign it in. See below.

## Connect it

1. Install the plugin. In Claude Code: `/plugin install the-machine --marketplace Salesflare/TheMachine`
2. Sign in when Claude asks. You choose on The Machine's own page what Claude may see: Work, Personal or both, read only or read and edit, for how long, and whether it may read messages.
3. Ask one of the questions above.

You need The Machine itself: run it on your own computer, or have it hosted for you. [How connecting works](https://themachine.computer/help/ai-connections).

## What it sends and what it can't do

- Claude calls your Machine's server with what a request needs (a name to look up, a to-do's text). Your Machine answers with what you allowed this connection to see. Unless you sign in the uploader, the plugin runs nothing on your computer and sends nothing anywhere else.
- Nothing goes out without your OK. Claude can't send an email unless you turn on **Send when I say so** for it in The Machine, under **Settings**, **Apps**. Then it sends one only after you've read the whole draft and said "send it".
- It can add people to a LinkedIn sequence only if you allowed that on the sequence. The Machine sends them the messages you approved.
- It can't pay or book.
- Every change shows in The Machine under Activity, most with Undo. You can narrow or end the connection there at any time.

## Coding chats from this computer (optional)

If your Machine reads your coding chats, the uploader adds this computer's Claude Code and Codex chats to it, as notes only you see, for recall. It reads them as your Machine does: secrets and pasted text left out, side tasks, scripted runs and the folders your Machine leaves out skipped. Needs Python 3.

1. `python3 <plugin folder>/uploader/upload.py sign-in` (on Windows `py`). Approve it in the browser: it can only add coding chats, not read anything.
2. In The Machine, **Settings**, **Apps**, **Change** on "Coding chat upload", turn on **Upload coding chats**.
3. For Codex too: `python3 <plugin folder>/uploader/upload.py codex`, then `/hooks` in Codex to trust it.

`upload.py status` shows what it holds; `upload.py sign-out` stops it. [How it works](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md#getting-there-from-other-computers)

[Privacy](https://themachine.computer/privacy) · [Help](https://themachine.computer/help/get-support) · [Source](https://github.com/Salesflare/TheMachine)

The skill texts are MIT-0; the rest is AGPL-3.0-only ([LICENSE](LICENSE)).
