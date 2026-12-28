---
title: iMessage
area: connections
summary: Your iMessage and SMS chats from Messages on your Mac. Replies only after you approve.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, machine/sending/imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
---
## What it reads

Your chats and groups in Messages on your Mac, iMessage and SMS alike. Messages keeps them on the Mac, so the Mac reads them there, read only. It starts with the week before you connect it, then reads new messages as they come in.

Each conversation shows by name: a group's own name or its members, a person's name from your Contacts, else their number or address. Groups and private chats are labeled as such.

In the [Inbox](inbox.md), checks next to the time show when a message you sent was delivered and read.

Photos, voice messages and files show as what they are ("Sent a photo"), never their content. No file leaves your Mac. Tapbacks show on the message they are on. One-time codes never come in. Nothing is marked read.

## What it can send

Send a text into an existing conversation, through Messages on your Mac. Each one waits for your OK, with the same cancel window as your other chats. It never starts a new conversation and can't send tapbacks.

The first time, macOS asks whether The Machine may control Messages. Select **OK**.

iMessage is Personal until you switch it to Work on its card. A chat about work still counts as Work once your Machine has judged what it is about.

## Connect it

In **Connections**, open **Chat**, then select **iMessage (Mac)**.

### The desktop app

For a hosted Machine, or one that runs on Linux or Windows.

1. Install [The Machine desktop app](desktop-app.md) on your Mac and sign in to your Machine.
2. Open its **Settings** and turn on **iMessage**.
3. Give it Full Disk Access, as it shows you.

The app reads new messages every 30 seconds while your Mac is on. The desktop app from the Mac App Store can't read Messages. Use the one from the website.

### A Machine on this Mac

When your Machine itself runs on your Mac, **iMessage (Mac)** there shows **This Mac**. Give the program your Machine runs as Full Disk Access, then select **Set up**. Or run `assistant connect imessage` in a terminal.

## Full Disk Access

macOS keeps Messages behind Full Disk Access. Open System Settings, **Privacy & Security**, **Full Disk Access**, and turn on The Machine (or the program your Machine runs as). Then go back to the app or select **Set up** again.

## Replaces your own connector

If you built your own iMessage connector, this one takes over from it. What your own one brought in stays, and nothing comes in twice: this one starts with the newest message.

## Your Mac isn't connected

When your Mac is asleep, off or the app is closed, the card says **Your Mac isn’t connected**. Nothing is lost: once the Mac is back, the app reads what came in meanwhile. A reply you approve while the Mac is away isn't sent. Send it again once the Mac is back.

## Remove it

**Connections**, open iMessage, **Details**, then **Disconnect**. Then turn off **iMessage** in the desktop app's **Settings**.
