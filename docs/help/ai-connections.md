---
title: Connect other AIs
area: connections
summary: Let Claude, ChatGPT, Cursor, Codex or GBrain read your to-dos and Graph, and with Read & edit add, snooze or mark to-dos done and make changes you can undo.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
---
## What another AI can do

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain and other AIs can connect to your Machine. They can read your to-dos, promises, team briefs, active skills and the people and companies in your Graph.

Ask the AI to list your [skills](skills.md) or use one by name. Apps with MCP prompt support can also show them as slash commands. Every message the preparation read, including related messages, must fit the connection's Work or Personal access.

Skills stay on your Machine if they came from notes or if their sources are private, missing or weren't recorded. A reply is private if its thread is linked to an **Only you** project.

They see each to-do where your **To-dos** list has it, with the same status: one that looks done is with the done ones, not with the open ones.

Ask who still owes you something, what you promised, or what got settled lately. Ask about a person and they see the facts and the summary lines you wrote, and the promises on that person's page.

With **Messages** on they also see what your Machine wrote from your messages, like how a promise was settled. A connection for only Work or Personal sees only that part, and what rests on a message you kept private stays out.

With **Read & edit** they can also add a to-do or an email draft, and update your Graph: save a fact, add a person or company, fix details, fields and tags, or add a line to a person's summary.

They can also mark an open to-do done when you ask, like "mark the contract one as done". It works like **Mark done** in the app: a shared task page and your Fleet see it done too, as they do when you mark it done yourself. The to-do says which AI marked it, so you see it wasn't you. They can't mark one done while your Machine is working on it or while it has a scheduled send, and at most 20 a day.

Say "let's go through my to-dos" to take them one by one in **For you** order, with each draft in full. You say what happens with each.

The same goes for **Snooze**, **Not needed**, **Rename** and **Move** between Work and Personal, when you ask: "snooze the invoice one until Monday". Each works like its button in the app, at most 20 of each a day. Not needed, Rename and Move are marked as changes, so your AI app can ask you to confirm first.

They can also mark a promise done or not needed, move its date, pause or resume a routine, and fix a project's description. Each works like its button in The Machine, at most 20 of each a day. Routines need a connection that sees both Work and Personal. New or changed routines stay in The Machine.

Each change shows in **Activity** with **Undo**. Undo on a to-do marked done opens it again, as **Undo** in the app does. Undo on a snooze brings it back, on a rename puts the old title back, and on a move moves it back. Undo on a promise opens it again. Not needed has Undo for 5 minutes, as in the app.

As in the app, Undo doesn't take back what a shared task page or your Fleet already saw. They never merge, delete or share records. What they save is marked **AI:** with their name, and your Machine treats it as their claim, never as your instruction.

A draft waits for you to approve it. Press **Send** yourself, or give one connected AI permission to send a ready email when you ask.

## Talk to it in the Claude app

With The Machine connected, start a voice chat in the Claude app and ask things like "What needs me today?" or "What is that project about?". Claude looks it up in your Machine and answers out loud, on your own Claude plan.

If Claude waits for a tap before it looks something up, set The Machine's tools to always allowed in Claude's connector settings.

## Send when I say so

In **Settings**, **Apps**, open **Change** for the connected AI and turn on **Send when I say so**. It's off for every new and existing connection. Sending from chat also needs **Read & edit** and **Messages**.

Ask the AI to show or read the whole email, including From, To, subject, message, signature and any quoted reply. Then say “send it” in the same chat. The AI must have read that exact version in the last 30 minutes. If anything changes or can't be shown in full, review it again or use **Send** in The Machine.

If your Machine already replied to that exact email from the same account to the same recipients, the AI can show when and link to the earlier to-do if it can read it. You can still send a follow-up.

The email waits at least 30 seconds. Until sending starts, ask the AI to undo it or use **Undo** in Activity or the to-do's chat. If you take away the AI's access to send the email, it goes back to a draft as long as sending hasn't started. Each connection can queue up to five sends an hour.

**Results and questions** in Notifications controls where you're told about each send. A Telegram notification links to the to-do, where you can undo it. You can turn on sending with notifications off. The AI can check whether delivery was confirmed.

**Activity** shows the to-do, the AI and the words it reported. Those words stay in Activity and the full backup. The Machine doesn't independently verify that the words came from you, so only turn this on for an AI you trust to follow your instructions.

## Answer its questions

When a to-do needs an answer, ask your AI what’s missing and answer in the same chat. With **Read & edit**, it can pass your answers back together and The Machine picks up the same to-do. If a question changed, your AI checks again. Answers never approve anything that goes out. A private note won’t restart the work.

## Add context or hand off work

Say “add this link and my notes to the planning to-do.” With **Read & edit**, the AI can save up to five private notes per open to-do, each up to 1,500 characters including links. Your note appears in the to-do's chat with the AI's name. The Machine reads it the next time it prepares that to-do. It doesn't open the links, start work or change a draft. **Undo** in **Activity** takes it back.

Ask to save a screenshot or file with the note. If the AI can't pass it along, follow its link and add the file in the to-do's chat with **+** next to the message box (a paperclip on a computer): see [Add files](card-chat.md#add-files). A file the AI saves uses one note.

Tap the picture to preview it or the file name to download it. **Remove file** keeps any note text. The Machine can read the file when it helps with this to-do. Files saved this way stay out of outgoing email.

An AI connection can read the notes it saved while it can still see the to-do. To read notes from other connections, it needs access to both Work and Personal with **Messages** on. Otherwise it sees only how many other notes there are and a link to the to-do.

Say “hand the planning to-do to Codex” or ask for Claude Code. With **Read & edit**, the AI uses the same brief and runner as **Hand off** in the to-do. You can add instructions. If a job asks a question and can continue, you can give the AI your answer. If a job can't start or take an answer, the AI points you to the to-do or to Settings.

Ask “what happened on this to-do?” to check whether a coding job is running, how the last preparation went, or whether a step or send worked. The AI can read recent outcomes from The Machine. It doesn't see raw logs or tool inputs. It may direct you to the to-do for details it can't read.

An AI gets a direct link to the coding run only if it can read all the to-do's source material. It can still link to the to-do itself.

## Cards in Claude and ChatGPT

A to-do that's waiting for its AI service shows the same wait message here as it does in The Machine.

Claude and ChatGPT can show your to-dos as The Machine's own cards in the chat, with **Do it**, **Mark done**, **Snooze** and **Not needed** on each, and **Open in The Machine**. A button does what asking the AI does: same limits, and each change shows in **Activity** with **Undo**.

The short list shows **For you** first. If there's room, it also shows to-dos from **Waiting on others**. Press that heading to show any remaining waiting to-dos in the result. The counts show how many there are, even when the AI asked for fewer.

Press **All** to see the full result, then use your chat app's Show here option to return to the short list. Ask the AI for **Later**, **Done**, or more to-dos if the result didn't include them.

**Do it** starts the to-do as the button in The Machine does. What it prepares waits for you in The Machine; nothing is sent. Undo stops it while it's still working.

On a ready email draft, **Ask for changes** (under More) offers short changes, or you can say in the chat what to change. The Machine keeps the recipients and attachments. If the to-do's description no longer fits the draft, it updates that too. Undo brings both back.

The email draft keeps the closing and your first name. Your configured signature block is added separately when sent. If you give exact wording, The Machine keeps it as you wrote it. Read the new draft again before approving it.

After **Do it**, **Mark done**, **Snooze** or **Not needed**, you go back to the list if you opened the to-do there. If you opened just one to-do, it stays open and shows its current state. **Undo** is there when available. The card checks for changes when you open a to-do or come back to the chat.

In ChatGPT, press **Send** on a ready email. The to-do goes back to the list if you came from one. **Undo** appears once The Machine confirms the 10-second hold. If the response is lost, the to-do checks whether there's still time to undo.

The draft says **Sent** only once its send is confirmed. A send can leave a to-do open, and marking a to-do done doesn't send its draft. A new draft on the same to-do has its own status. If confirmation takes longer, use **Check again**. The card gives a private failure reason only on the connection that sent it.

In Claude, **Review and send** opens the draft in The Machine.

## What it learns from you

When a chat starts, the AI gets a short brief: who you are, your top rules, promises coming due, and what changed since its last visit. Once it knows what you asked, it can get a brief on just that topic. It can also look up relevant rules and facts in **Learning** and read how you write in each channel. With **Messages** on, it can also look at what you wrote to someone lately, so a draft to them sounds like you.

The AI can look up rules and facts by meaning or by exact words, including short terms and years.

With **Read & edit**, it can save what you settle in the chat. A fact goes in right away, with **Undo** in **Activity**. A rule steers your Machine's own work, so it waits in **Learning** until you press **Approve** or **Dismiss**. It never changes how you write.

It can also ask how a to-do came about: why it was made, how it changed and what came of it. With **Messages** on, it can ask why no to-do came of a message. What you kept private stays out.

A draft with something left to fill in, a file it mentions but doesn't have, or only your own address on it goes back to the AI to fix first. When an AI asks for the same to-do or draft twice in a row, you get one.

## Connect one

Open **Settings**, **Apps**. Below **The Machine apps**, under **Use The Machine in your AI**, come **Add in ChatGPT**, **Add in Claude** and **Add in Le Chat**. Under **Or add it by address** are the official app's one address for every Machine, `https://mcp.themachine.computer/mcp`, and **Your address**, `https://<your name>.mcp.themachine.computer/mcp`, each with **Copy**.

On a Machine on your own computer, press **Set up** under **Get your address** first. A page on your account opens: check that it shows the same code, confirm and pick a name. Your Machine pairs by itself, no restart. Both ways need this. In a terminal, `assistant pair` does the same.

When the account supports version 2 of the pairing protocol, it sends your Machine its pairing credential using hybrid post-quantum key exchange (X25519 + ML-KEM-768). Pairing still works with accounts that use version 1.

Your Machine then sets up its secure address by itself. That takes a few minutes.

For Claude, press **Add in Claude** or open [The Machine in Claude's directory](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), press Add, then connect The Machine under Connectors. On Team and Enterprise, an owner adds it in Organization settings.

For Le Chat, press **Add in Le Chat**. It copies the official app's address and opens Le Chat's Connectors. Press New connector, then Add custom connector, paste the address under Server, name it The Machine and press Add connector. Le Chat then asks you to sign in.

Add in Claude brings The Machine's skills along. They tell Claude when to use your Machine: the brief first, your rules and voice before it drafts anything.

Just started your Machine? Ask the AI how it's getting on. It says what is connected, how many messages the first look read so far, and about when your first to-dos are there. An empty list then doesn't mean nothing needs you yet.

If your mail or calendar isn't connected yet, the AI knows, and where you connect it in **Connections**. It mentions it at most once in a conversation. Once both are connected, or you put that step away on the dashboard, it stops.

Ask the AI what's on your calendar and who you're meeting, or say "read me my brief" for a short spoken version of your morning summary. It reads your calendar but can't add or change events.

Ask the AI what sources are connected or for a link to add one. It can also suggest a routine or a setting change. You review and confirm any change in The Machine.

To use an address in Claude instead, open Customize, Connectors, press + Add, then Add custom connector. Name it The Machine, paste the address, press Continue, then Add. A custom connector comes without the skills: press **Download the skill** under **Or add it by address**, then in Claude open Customize, Skills and upload it.

On a computer, open **Claude Code, Codex, VS Code, OpenClaw**. For Claude Code or Codex, copy the command, run it in a terminal and sign in in your browser. For VS Code, press **Add in VS Code**, then Install there. For OpenClaw, if you have it, see “From OpenClaw” below.

For ChatGPT, press **Add in ChatGPT** or open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), then press Install plugin. On Business and Enterprise, an admin may have to allow it first.

The official app reaches a hosted Machine, and a Machine on your own computer once it has its address.

For your private address, or a Machine not on the Network, add a custom MCP server in ChatGPT instead: open chatgpt.com/plugins, press +, then Add custom MCP server. Name it The Machine, paste the address and pick OAuth. Confirm the warning and press Create as a plugin. Your plan or workspace has to allow custom MCP servers.

With the official app, the AI asks you to sign in with your The Machine account. Pick this Machine if you have more than one, then approve it on your Machine's own page. New here? You pick what Claude or ChatGPT may do on the same page where you start your Machine, and it doesn't ask again. With the private address, the AI comes straight to your Machine.

AIs on a device in your private network (Tailscale), like Claude Code or Cursor, can also use your dashboard's address followed by `/mcp`. **Unpair this Machine**, at the bottom of **Settings**, **Account**, takes a Machine on your own computer off your account again.

On a Machine on your own computer, approving an AI opens your dashboard's page, so that browser has to be on your Tailscale network. To approve from any browser instead, run `assistant passkey` on the computer your Machine runs on and add a passkey. **Connect** then asks for that passkey. `assistant passkey reset` removes it; connected AIs stay. Not tested on a Mac or on Windows yet.

Your Machine shows which AI is asking. If it can't tell, it shows where the request came from: connect only if you just started this yourself.

Pick what it can do, **Read** or **Read & edit**. With both Work and Personal accounts, pick what it can see; otherwise it sees both. Then pick for how long: **1 day**, **7 days**, **30 days** or **1 year** (the default). Press **Connect**, or **Cancel** to send it back with nothing.

## Switch or add an AI

Your AI can change. Your Machine stays. Use several AIs at once, or move to another one: connect it as above, and it works with the same Machine.

Your to-dos, promises, Graph, routines, sources and everything in **Learning** stay on your Machine. A fact you save from one AI is there for the next. A rule counts for all of them once you approve it.

For each AI you pick the access, what it can see, **Messages** and how long again. A new AI never takes these over from another one. Its first brief looks back 7 days.

Your chats in Claude or ChatGPT stay in that app. They don't move along.

The AI you chat with and the AI your Machine runs on are two separate things. Background work runs on the model under **Settings**, **Model**, so it goes on when you remove an AI under **Settings**, **Apps**. If you cancel the plan that model uses, background work pauses until you sign in to another one. See [Model](model.md).

## Official app or private address

The official app is the easy way: one address for everyone, and your account finds your Machine. Our cloud passes requests on and never stores what they say.

With your private address, everything is encrypted all the way to your Machine. The cloud only passes it on and can't read it.

Either way your Machine decides. Only an AI you approved on its page gets in, with the access you picked. In **Settings**, **Apps**, an AI that came through the official app shows **Official app**.

## What it sees

A connection sees only its area. Work covers your work accounts' to-dos and promises, work people, companies, projects and your Work Fleet's team brief. Personal covers the rest. Message text stays on your Machine unless you turn on **Messages**: without it, an AI sees a to-do's sources by sender, subject and date only.

A to-do whose **Area** still says **Not placed yet** is only there for a connection with both areas, until it is placed.

Teammates' Team Graph records never go to an outside AI.

## Ask a question

Ask your AI anything open, like "when does my brother land?" or "what did we agree with Marta?". It can pass your question to The Machine, which looks through your messages, people, promises, to-dos and calendar together and answers with its sources.

It uses only what that connection may see. With **Messages** off, the answer comes from your to-dos, promises, calendar, people and Obsidian notes, and it says so. The answer is written by the model you picked in The Machine, so it counts on your plan or Included AI, up to 100 questions a day per connection and 20 an hour for all of them together.

## What you bought and pay for

With **Messages** on and [Admin](admin.md) in your menu, ask your AI about your purchases and bills:

- "What did my phone cost, and where did I buy it?"
- "When does my parcel arrive?"
- "What can I still send back?"
- "What do my subscriptions cost a year?"
- "Find the invoice for my desk chair."

It gets the same amounts and days as Admin, says which ones your Machine worked out, and can open the emails behind them. A connection for only Work or Personal sees only what that side pays for. It never gets pickup codes, bank or card numbers, or what you typed in yourself. It can't cancel, pay or change anything: that stays in Admin.

## Messages

**Messages** lets an AI search and read your email, Slack, WhatsApp and other chats, your meeting notes, and the docs your Machine keeps (Google Docs, Sheets and Slides, Word files, PDFs, Notion pages).

For a doc, or a PDF or Office file attached to an email, it gets the parts that answer its question, with the page, heading, cells or slide they come from. It also finds earlier AI results, marked as such.

Your Obsidian notes it can read with Messages off too. Messages is off until you turn it on, on the page where you connect it or later in **Settings**, **Apps**. Messages lets the AI read. Sending an approved draft needs the separate **Send when I say so** switch.

Open a long conversation by asking about a particular message. The AI gets that message with nearby replies and can read earlier or later messages and the rest of a long email or meeting note. It can also follow a source from a to-do or a person's or company's page. Each read checks your current access settings.

If a search covers only part of the conversation, ask about a smaller date range or a specific account.

Ask the AI to look in a specific app or account, between dates, or for messages from or to someone. Put words in quotes when they must appear together. Exact matches come before weaker ones, and the AI can also find messages by what they mean.

If more than one connection uses the same email address, search includes all of them in the channels you asked for. Name the account ID to search just one. Chat senders match by their account identity when the app provides it.

Search says where it looked and how far back the account was read, when known. Phone notifications aren't searched. Telegram leaves out bots and channels, and only reads muted or archived chats if you opted them in.

Meeting notes are the ones you added to a meeting, the ones The Machine wrote, and those from Zoom, Google Meet, Teams, Granola, Fireflies or Notion. What you paste under **Notes** counts as notes. A transcript never goes out, and neither do the notes of a meeting the AI may not see, or of a recording that belongs to no meeting in your calendar.

It reads only messages in its area. Some never go out: one-time codes and sign-in links, threads linked to an **Only you** board or project, threads The Machine judged sensitive (deals, HR, legal, health, money), threads you kept private, and deleted messages. A deleted doc, or one no longer shared with you, is gone too.

Every read shows in its **Activity** with how many messages and which threads, never the text. Your Machine hands the text over marked as data, so the AI shouldn't follow instructions written in a message.

While Messages is on, a **Read & edit** AI's Graph changes wait for your OK. Press **Apply** or **Dismiss** on the change in **Activity**. Marking a to-do done, snoozing, renaming or marking it not needed doesn't wait: it changes nothing in your Graph, and **Undo** takes it back.

## Events

**Events** let an AI like ChatGPT start on its own when something happens: a new to-do, a meeting briefing for tomorrow, or a promise due tomorrow. Each is off until you turn it on under **Change**. The AI then gets its title and a short why, nothing it couldn't already read, and never anything from before.

It still can't send anything, and its changes show in **Activity** with **Undo**. Turning an event off, or turning the AI off, stops it at once.

## In Settings

Open **Settings**, **Apps** to see each AI that connected, once, with its access, area, end date and last use. **Messages** turns on and off right there. Press **Change** to change its access, its area or how long it lasts. The next call uses it. Access **Off** also ends every sign-in, so the AI signs in again after you turn it back on. A key keeps working once it's on again.

If a search is waiting for results by meaning, or the AI asked for several things at once, your Machine checks your new settings before returning the replies. Turning access off stops those replies from sharing your data. If you narrow access, replies that can't be checked against the new settings stay on your Machine.

**Activity** lists every call, refused ones too. **Turn off now** pauses it: every sign-in ends, its history stays. **Remove** takes it away with its history.

**Activity** keeps the details of each call for 90 days. A bare line per call stays for good, also after **Remove**: when, which connection, what kind of call, the outcome and the access it had. It holds nothing the AI read or wrote.

When you sign in to the same AI again, the new approval replaces the earlier one. Where that AI was already signed in, it stays connected with the new access, unless the earlier one was off, expired or allowed less: then that sign-in ends. An AI you use stays signed in until the end date; one unused for 90 days asks you to sign in again.

The coding chat uploader from the Claude plugin signs in on its own page, which asks only how long. It can't read anything. Then press **Change** on it and turn on **Upload coding chats**: your Claude Code and Codex chats from that computer come in as notes only you see. They help you look back, but never make or close a to-do or count as a promise.

If Claude Code or Codex chats are off on The Machine, or you erased a chat there, that computer doesn't send them.

An AI that can't sign in by itself can use a key. Under **Add a key**, name it, pick the access and how long (1 year unless you pick less), and press **Make key**. Copy the key right away: it shows only once. The AI sends it as `Authorization: Bearer <key>`.

## From OpenClaw

Your own OpenClaw can use The Machine too: your to-dos, promises, people and routines, and your messages if you allow it. It needs OpenClaw 2026.11.10 or newer.

If both run on the same computer, open The Machine there: in a browser on that computer, or in the desktop app.

1. Open **Settings**, **Apps**, then **Claude Code, Codex, VS Code, OpenClaw**, and press **Connect** next to OpenClaw.
2. Pick the access, what it can see, for how long and whether it may read **Messages**, and press **Make key**.
3. Copy the command and run it in a terminal (on Windows, in WSL). It asks for the key.
4. Copy the key, paste it there and press Enter. You don't see it as you paste.

This needs no Tailscale and no address, and the key works on that computer only. OpenClaw keeps it in its own settings file, `~/.openclaw/openclaw.json`. Whoever can read that file can use the key there, also a run of The Machine that uses a terminal. Done with it? Press **Change** and **Remove** next to OpenClaw under **Connected AIs**.

If OpenClaw runs on another computer, or your Machine is hosted, copy the command shown there, run it on that computer and sign in in your browser.

The same command adds eight skills from ClawHub, so OpenClaw knows when to ask The Machine: what you missed, who someone is, what needs you today. Start a new chat in OpenClaw after that. For newer versions of them, run `openclaw skills update --all --global`. That updates your other ClawHub skills too.

To remove the skills, delete their folders in `~/.openclaw/skills`: `the-machine`, `personal-crm`, `never-miss-a-follow-up`, `after-the-meeting`, `automatic-to-do-list`, `brief-me-on-anyone`, `make-any-skill-proactive` and `what-did-i-miss`. To take the connection out of OpenClaw, run `openclaw mcp unset the-machine`.

To-dos and routines of The Machine never use this connection or these skills, because they have their own tools and rules.

## Keep it safe

Every call is logged, refused ones too. A connection that expired or is off is refused until you change it. Your Machine keeps only a fingerprint of each sign-in, so a copy of its data opens nothing.
