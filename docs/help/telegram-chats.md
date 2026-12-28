---
title: Telegram chats
area: connections
summary: Your Telegram chats and small groups, read as a device of your own account. Replies only after you approve.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, machine/chat_stores/telegram_store.py, next_actions.py
---
## What it reads

Your private chats and groups of up to 50 people, as a logged-in device of your own Telegram account, like Telegram Desktop. When you connect it reads the last 7 days, then what comes in, also what came in while your Machine was off. A new message reaches your Machine within about 15 seconds.

In the [Inbox](inbox.md), one check means Telegram has the message. Two mean someone read it. In a group, that can be any other member. Telegram doesn't show a separate delivery check.

It never reads channels, bots, Saved Messages or Telegram's own service messages. Muted and archived chats are skipped too.

It leaves your read and online status alone: nothing is marked read, and your phone still shows new messages as new.

This is separate from [Telegram](telegram.md), where your own bot sends you your to-dos.

## What it can send

A text into a chat that already exists, only after you approve it on the to-do. Sends go out one at a time, with a pause in between.

If a to-do came in by email but you talk to that person on Telegram, say so in the to-do's chat. The Machine finds your existing chat with them and switches the draft to Telegram, for you to review and send. It never starts a new chat.

Hover over a message or press and hold it to react from your linked Telegram account. Choose your emoji again to remove it, or choose another to replace it. The chat can limit which emoji it accepts.

## Connect it

1. In the dashboard, open **Connections**, then **Chat**, and pick Telegram chats.
2. Choose **Scan a QR code with Telegram on another device**.
3. On your phone, in Telegram, open Settings, Devices, **Link Desktop Device**, and scan the code.
4. If your account has a cloud password, type it when asked. It goes to Telegram and is never stored.

On a phone, the form leads with **Get a code for your phone number**, since a QR code can't be scanned from the same screen. It says where Telegram sent the code: your Telegram app on another device, an SMS or your login email. No code? Press **Send the code again**.

On your own computer you also need a Telegram app ID of your own. Create one at [my.telegram.org](https://my.telegram.org), under API development tools, and fill in its App ID (api_id) and App hash (api_hash) in the form.

Or run `assistant connect telegram` in a terminal and scan the code it shows there.

## When it stops

- **Logged out of Telegram**: Telegram ended this device's login, or you logged it out on your phone. Press **Reconnect** in **Connections**.
- **Telegram stopped accepting the app ID**: Telegram no longer accepts the app ID this Machine uses. Nothing is read or sent until you press **Reconnect** and add an app ID of your own.

Telegram may limit or end logins from apps like The Machine.

## Pictures

The Machine asks Telegram for the profile pictures of people in your Graph who have none, at most 50 a day, through the same login that reads your chats, and only for people in chats it reads. Nothing is sent to them. Someone who hides their picture from you stays without one.

## Remove it

**Connections**, open Telegram chats, **Details**, then **Disconnect**. Your Machine logs itself out at Telegram and deletes what it kept for Telegram.

Or end it on your phone: in Telegram, open Settings, Devices, tap The Machine and end the session.
