---
title: Signal chats
area: connections
summary: Your Signal chats and groups, read as a linked device of your phone. Replies only after you approve.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
---
## What it reads

Your chats and groups, as a linked device of your phone, like Signal Desktop. Signal gives a new linked device no older messages, so it reads from the moment you link it. A new message reaches your Machine within about 15 seconds.

In the [Inbox](inbox.md), circled checks sit next to the time on messages you send. One means sent, two mean delivered, and two filled checks mean read. In a group, these receipts can come from just one member. Signal only shares read receipts when both people have them on.

Photos, voice messages and files show as what they are ("Sent a photo"), never their content. View-once media keeps no content at all. Edits and deletes follow what happened on your phone, and disappearing messages go from your Machine when their timer is up.

A chat goes by the person's or group's name. When Signal learns the name later, older messages get it too.

Someone tagged in a group shows as "@" and their name, or their number when the chat has no name for them.

Stories, calls and Note to Self are skipped. Nothing is marked read.

## What it can send

Send a text into an existing chat. When you type in the conversation, your message goes without a quote. A to-do draft quotes its original message only if someone else has written in the same chat since. Sends go out one at a time, with a pause in between.

If a to-do came in by email but you talk to that person on Signal, say so in the to-do's chat. The Machine finds your existing chat with them and switches the draft to Signal, for you to review and send. It never starts a new chat.

Reactions show on the message. Hover over it or press and hold it to react from your linked Signal account. Press **Remove reaction** there to take it back, or choose another to replace it.

## Connect it

1. In the dashboard, open **Connections**, then **Chat**, and pick Signal chats.
2. On your phone, in Signal, open Settings, **Linked devices**, **Link new device**, and scan the code.

Scanning needs a second screen: Signal links a device only by QR code. Or run `assistant connect signal` in a terminal and scan the code it shows there.

Your Machine keeps the linked device's keys on itself. They never leave it.

## When it stops

It uses signal-cli, an unofficial Signal client. Your Machine downloads a pinned release and checks its checksum before it runs. Signal can stop accepting it at any time.

- **Signal unlinked this Machine**: you removed it on your phone, or Signal ended the link. Press **Reconnect** in **Connections** and scan a new code.
- **Update The Machine for Signal**: Signal no longer accepts this Machine's Signal client. Update The Machine.

## Remove it

**Connections**, open Signal chats, **Details**, then **Disconnect**. Your Machine deletes the keys and what it kept for Signal. Then remove it on your phone too: Signal, Settings, **Linked devices**, tap The Machine and unlink it.
