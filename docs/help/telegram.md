---
title: Telegram
area: connections
summary: Get your to-dos on Telegram, with the same buttons as the dashboard, and ask The Machine anything there, through a bot of your own. Optional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
---
## What it does

Get your to-dos in Telegram, from a bot of your own, within your [work hours](work-hours.md). Each comes with the dashboard's buttons: **Do it**, **Snooze**, **Ask for changes**, **Mark done**, **Not needed**, and **Send** for a prepared message. To have The Machine read your Telegram chats instead, see [Telegram chats](telegram-chats.md).

It's optional: the phone app sends the same to-dos as notifications.

## What it can send

Only messages to you, from your own bot. A message to anyone else still needs your approval on the to-do.

## Connect it

On a hosted Machine:

1. In Telegram, message @BotFather and send /newbot. Copy the token it gives you.
2. On your setup page, under **Add more any time**, open Telegram, paste the token and press **Add my bot**.

Add it whenever you like.

On your own computer, the installer asks for it, or run `assistant telegram on` with your Telegram user ID.

## What it changes in your OpenClaw

Only on your own computer, and only while your to-dos come through OpenClaw's bot. The installer sets two things in OpenClaw, once, where you had set nothing, and says so:

- Link previews off (`channels.telegram.linkPreview`). Otherwise Telegram opens the first link in a message by itself, before you tap it.
- A note of which message got a reply (`logging.audit.messages`), if you connected [Machine health](gateway-log.md). It stays on your computer, without the text of the messages. That's how you hear about a message that never got an answer.

Change them back whenever you like: The Machine won't set them again. With a bot that only The Machine uses (below), it needs neither and sets neither.

## Give your to-dos a bot of their own

Once Telegram is on, The Machine can have a bot that only it uses. Its buttons then always work, and you can answer **Ask for changes** with a voice message too.

1. In Telegram, message @BotFather and send /newbot. Copy the token it gives you.
2. In Settings, **Notifications**, next to Telegram, press **Set up**, paste the token and press **Connect**.
3. Press **Open Telegram**, then Start in the new bot. Only you can do this: the bot answers nobody else.

New to-dos, reminders and questions come there from then on. The latest messages in the old bot get a link to the dashboard in place of their buttons. You don't have to change anything else in @BotFather.

## Ask it anything

In that bot, write or say what you want to know: "What did I promise Sam?" It looks in your messages, meetings, people and to-dos.

- Work becomes a to-do and starts at once: "Write Sam that Friday is fine." The result comes back in Telegram. Nothing is sent without your OK.
- Photos and files: send one with your question, or forward a message and say what to do with it.
- If your Machine is restarting or Telegram is down, the answer comes once they are back.
- To go on, just write. It remembers the last messages for a week. Send /new to start over.

What you can ask, with examples: [Ask The Machine in Slack and Telegram](ask-in-chat.md).

**Disconnect**, in the same place, goes back to the old bot and removes the token from your Machine.

## Remove it

- On a hosted Machine: press **Disconnect Telegram** on your setup page. Your bot and its token are removed from your Machine.
- On your own computer: `assistant telegram off`. Add `--remove-bot` to also forget the bot.

## Delete the bot in Telegram

Message @BotFather, send /deletebot and pick your bot.
