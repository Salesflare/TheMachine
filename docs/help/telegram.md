---
title: Telegram
area: connections
summary: Get your to-dos on Telegram, with the same buttons as the dashboard, and ask The Machine anything there. Optional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Use a bot of your own, Add my bot, Add more any time, Disconnect Telegram
---
## What it does

Get your to-dos in Telegram, within your [work hours](work-hours.md). Each comes with the dashboard's buttons: **Do it**, **Snooze**, **Ask for changes**, **Mark done**, **Not needed**, and **Send** for a prepared message. To have The Machine read your Telegram chats instead, see [Telegram chats](telegram-chats.md).

It's optional: the phone app sends the same to-dos as notifications.

## What it can send

Only messages to you. A message to anyone else still needs your approval on the to-do.

## Connect it

There's nothing to make or copy: The Machine has a bot for everybody.

1. In Settings, **Notifications**, press **Connect** next to Telegram. Telegram opens on The Machine's bot.
2. Press **Start** there within 10 minutes.
3. Check the name in Settings. If it isn't yours, press **Undo**.

On a hosted Machine, your setup page has **Connect** too. On your own computer, first [pair your Machine with an account](friends.md#a-machine-on-your-own-computer). No **Connect** there? Your Machine may still need an update. A bot of your own works either way.

One Telegram account goes with one Machine. Connect it to another Machine and the one before stops sending there.

The Machine's bot passes your messages on through our servers. What you send is encrypted for your own Machine and deleted once your Machine has it, after 24 hours at most. What your Machine sends you is passed on and not kept. If your Machine is off, the bot says that your message waits. With a bot of your own, messages go straight from your Machine to Telegram. Telegram can read messages to and from any bot.

## Move over from a bot of your own

A bot you made keeps working, and nothing changes until you choose to. To move, press **Use The Machine’s bot** next to Telegram in Settings, **Notifications**, then **Start**. If Telegram has a **Connect** button there, press that.

New to-dos then come from The Machine's bot. The latest messages in your old bot get a link to the dashboard in place of their buttons. **Undo**, in the first 10 minutes, goes back to your old bot. After that, **Disconnect** turns The Machine's bot off, and you add your own again with its token.

## Use a bot of your own instead

On a hosted Machine:

1. In Telegram, message @BotFather and send /newbot. Copy the token it gives you.
2. On your setup page, under **Add more any time**, open Telegram and **Use a bot of your own**. Paste the token and press **Add my bot**.

Add it whenever you like.

On your own computer, the installer asks for it, or run `assistant telegram on` with your Telegram user ID.

## What it changes in your OpenClaw

Only on your own computer, and only while your to-dos come through OpenClaw's bot. The installer sets two things in OpenClaw, once, where you had set nothing, and says so:

- Link previews off (`channels.telegram.linkPreview`). Otherwise Telegram opens the first link in a message by itself, before you tap it.
- A note of which message got a reply (`logging.audit.messages`), if you connected [Machine health](gateway-log.md). It stays on your computer, without the text of the messages. That's how you hear about a message that never got an answer.

Change them back whenever you like: The Machine won't set them again. With a bot that only The Machine uses (below), it needs neither and sets neither.

## Give your to-dos a bot of their own

Once Telegram is on through OpenClaw's bot, The Machine can have a bot that only it uses. Its buttons then always work, and you can answer **Ask for changes** with a voice message too.

1. In Telegram, message @BotFather and send /newbot. Copy the token it gives you.
2. In Settings, **Notifications**, next to Telegram, press **Set up** or **Use a bot of your own**, paste the token and press **Connect**.
3. Press **Open Telegram**, then Start in the new bot. Only you can do this: your bot answers nobody else.

New to-dos, reminders and questions come there from then on. The latest messages in the old bot get a link to the dashboard in place of their buttons. You don't have to change anything else in @BotFather.

## Ask it anything

In The Machine's bot or your own, write or say what you want to know: "What did I promise Sam?" It looks in your messages, meetings, people and to-dos.

- Work becomes a to-do and starts at once: "Write Sam that Friday is fine." The result comes back in Telegram. Nothing is sent without your OK.
- Photos and files: send one with your question, or forward a message and say what to do with it.
- Stickers: send a heart, as a sticker or just the emoji, and you get a sticker back from its own robot pack. Or ask for one: "Send me a party sticker." One it has no match for, or one you send while it waits for an answer, goes to the chat. A 👍 you type can be your yes there; a sticker never is.
- Reactions, open to some people while it's tried: react to an answer and it shows in the app too. On a question, your reaction is your answer. What you add in the app doesn't show in Telegram. See [React with an emoji](main-chat.md#react-with-an-emoji).
- If your Machine is restarting or Telegram is down, the answer comes once they are back. If an answer was cut off on its way, your Machine says that it may not have reached you.
- To go on, just write. It's the same conversation as [Chat](main-chat.md) in the app, kept there until you delete it. Send /new to start over.

What you can ask, with examples: [Ask The Machine in Slack and Telegram](ask-in-chat.md).

**Disconnect**, in the same place, goes back to the old bot and removes the token from your Machine.

## Remove it

- The Machine's bot: press **Disconnect** next to Telegram in Settings, **Notifications**, or send /disconnect to the bot.
- Your own bot, on a hosted Machine: press **Disconnect Telegram** on your setup page. Your bot and its token are removed from your Machine.
- Your own bot, on your own computer: `assistant telegram off`. Add `--remove-bot` to also forget the bot.

## Delete your own bot in Telegram

Message @BotFather, send /deletebot and pick your bot.
