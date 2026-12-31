---
title: Ask The Machine in Slack and Telegram
area: connections
summary: Ask about your messages, meetings and people, or hand over work, from a chat in Slack or in Telegram.
code: machine/bot/run.py, machine/owner_tools.py, machine/app/telegram_chat.py
---
## What you can ask

Write as you would to an assistant who knows your messages, meetings, notes and people:

- "What's on my list?" gives how many to-dos are in **For you**, and the five that matter most.
- "What did my sister ask me last?" or "Who is Kim?" is answered from your own messages.
- "Make a to-do of this", "snooze it until Friday" or "mark the second one as done" is done at once.
- "Write Sam that Friday is fine" becomes a to-do, and The Machine starts on it. The draft comes back in the chat.

It remembers the last few messages, so you can just go on: "and when is that?" Ask "how do you know?" and it says what its answer rested on, such as an email in December or what you once told ChatGPT.

## Where to write

In Slack, write to The Machine directly, or mention it in a channel. While only the two of you write in a thread, you don't have to mention it again. It is open to some teams while it's tried: [Slack](slack.md#the-machine-in-slack) says how to add it.

In Telegram, write to [The Machine's bot, or your own](telegram.md#ask-it-anything). It answers from your Machine only, and only to you.

## Who reads the answer

In a Slack channel, the answer comes where you asked, from everything you can access, and everyone there can read it. Add "tell me privately" to get it in a direct message.

Each person gets answers from their own Machine only. Your company's Slack admins may be able to export direct messages.

## What it does without asking

It answers, and it changes your to-dos when you say so. Nothing is sent to anyone without your OK: it shows you the whole draft first, and you say yes to that one.

## Stop it

Press **Stop** under **On it** in Slack, or open the to-do in the app and stop it there. In Telegram, send /new to start over.

To take the bot out of a Slack workspace, the owner or an admin of the Fleet removes it in the Fleet's settings on your account page. For Telegram, see [Remove it](telegram.md#remove-it).

## Good to know

- An answer that takes long says that it's still looking. If your Machine restarts, the answer comes afterwards.
- Add a picture, PDF, scan, Office or text file to your message and it reads that too. In a long table it looks through every row and adds up for you. In Slack this works only if your workspace lets the bot read files. If not, it offers a to-do with a link to your message when your own Slack is connected.
- A long result shows its first part, with a link to the to-do for the rest.
