---
title: To-do chat
area: cards
summary: Ask about a to-do or change its draft, in a chat that belongs to that to-do.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
---
## Open it

Press **Chat** on the to-do, or pick it in the sidebar's list. A tap or click on the title edits the title.

A to-do with a choice per item, like **Keep** or **Cancel it** per subscription, shows those choices in its chat too.

## Emails in the chat

Each email shows only what is new in it. The earlier messages it quotes are folded under **Earlier messages**. **Read the thread** opens the emails in full.

## What it did

While it works, typing dots show in the chat, and **Stop** shows beside Send, or in its place until you type. If the reply takes a while, how long it has been shows beside the dots, and why it waits when the AI is busy. When it uses the browser, a small picture of the page shows too.

What each run does shows as one quiet line that counts along, like "Checked 12 things". Open it to see each kind of step once, with how many times: "Used the browser on example.com · 7". It names the site, never the address, a command or a file.

With Claude Code, the steps don't reach the chat while it works. Its latest step shows beside the typing dots instead, like "Reading the mail".

When it stopped to ask you something, the question shows as a quiet line too, like "Asked: Send it today or Monday?", and your message under it shows only your answer.

Snoozes in a row from Todoist, TickTick, Microsoft To Do or Google Tasks share one line in the chat. Open the line to see the time and source of each.

## What to ask

Before you write, the chat may offer up to three taps made from this to-do, like "Offer Tuesday 10:00 instead". Tapping one puts it in the message box, to send or change. When nothing specific fits, there are none.

- About the thread, the people or the background: "What did they ask last time?"
- To change the draft: "Make it shorter" or "Mention the new date".

A question gets an answer and leaves the draft alone. You get it in the language you write in, also when your dashboard is in another one. After only a few words, it can be in the dashboard's language.

Snoozing the to-do, renaming it or making it a routine leaves the draft alone too. It stays until you send it, say you don't want it, or the to-do is done. With two drafts ready, changing one keeps the other, unless you ask to skip it.

Sending stays on the to-do's buttons: the chat never sends a draft in the same reply that wrote it. A change you ask for that reaches nobody else, like a cleanup in a doc, happens right away, with no extra Confirm. Anything beyond what you asked waits for your OK. A to-do with more than one step stays open until every step is done.

If your Machine already sent a reply to the same email from the same account to the same people, including Cc and Bcc, **Already replied** shows when. Open the link to check the earlier to-do. You can still send a follow-up. A matching subject alone never triggers the note.

Choose **Cancel** beside **Waiting to send** to stop an approved message. It stays on the to-do as a draft. Choose **Edit** to open it again. Once the message shows **Sending…**, it’s too late to cancel here.

When you reply and snooze an Outlook thread, the to-do shows **Sending…** and **Checking it went out…** while Outlook confirms the reply. The reply can’t be edited during the check. If Outlook can’t confirm it, the thread isn’t snoozed. Check Outlook before sending again.

On a computer, Enter or Ctrl+Enter (Cmd+Enter on a Mac) sends and Shift+Enter starts a new line. On a phone, use the send button.

## When something is wrong

Say so in the chat, like "They're not the CEO" or "They left the company". The Machine fixes it at the source: a role, a company, a title, a project's stage, the to-do's project, or a rule it learned. The chat shows what changed, like "Fixed: Sam's role is Head of Sales, from their email signature", with **Undo**. Undo puts back the old value, unless it changed since.

Your other drafts built on the wrong value are drafted again, one at a time. Their chat says **Redoing the draft after a fix**. Drafts you edited or approved, and ones going out, stay as they are. The reply says how many of each.

On a GBrain page, only The Machine's own section changes. What you wrote there stays. When it can't tell where something came from, it learns from your note instead.

## Model and thinking

Under the message box, the chat shows its model and thinking level, like "GPT-6.2 Sol" and "Low thinking". Tap either to pick another for this chat only. New chats use what you set in **Settings**, **Model** (see [Model](model.md)).

**Fast**, at the end of the model menu, makes to-do chats answer quicker, at about twice the cost (or twice as much of your plan). It covers the messages you send and Do it, in all your to-do chats, never background work. It's off by default, and grayed out for a model without it.

## Stop a reply

While a reply is being written, **Stop** is beside the send button, or in its place until you type. Stop ends it at once and keeps what it wrote so far, marked **Stopped**. A message it hadn't read yet stays, and goes along with the next one. Write a new message to carry on, or tap **Try again**.

If the AI service is overloaded or briefly stops responding, the chat says why and carries on by itself. You can still press **Stop** if you no longer want it to continue.

## Add something while it works

Thought of something while your Machine is on the to-do? Write it in the chat and send it, like "Only people who can start before March". With GPT-6.1 Terra and GPT-6.2 Sol it doesn't start over: it reads your message before its next step and carries on with what it has.

Until then, your message waits at the bottom of the chat with **Not read yet** under it. You can send several: it reads them in order. If it was just finishing, it carries on by itself with your message.

With any other AI, like Claude or GPT-6 Luna, or while OpenClaw does the work, your message stops the work and it begins again at once, with your message and what it had already found.

A message is never a yes to sending. A draft that changes because of it waits for your OK again. If something had already gone out, the chat says so.

## Add files

On a computer, click the paperclip, paste a screenshot, or drop files on the chat. On a phone or tablet, tap **+** next to the message box:

- **Camera** shows the camera inside the app. Take one or more photos, then tap the check mark. If the camera can't show there, your phone's own camera opens.
- **Photos** opens your pictures.
- **Files** opens any file.

Each file shows above the message box, and × takes it back. Nothing goes out until you send. A message can be only files.

- Images (PNG, JPEG, GIF, WebP) up to 5 MB go to the model as images.
- PDFs, text, spreadsheets (CSV) and Office files up to 10 MB: The Machine reads them and can attach them to a draft.
- Up to 5 files per message.

Files stay on your Machine, encrypted like your messages. Files you add but never send are removed after a day. A new to-do can carry files too, from **New to-do** (see [Make one yourself](cards.md#make-one-yourself)).
