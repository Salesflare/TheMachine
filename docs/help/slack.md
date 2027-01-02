---
title: Slack
area: connections
summary: Read the Slack conversations you're in and send messages as yourself from the Inbox.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
---
## What it reads

The conversations you're a member of: channels, private channels, direct messages and group messages, the last 7 days when you connect, then everything new. It never joins a channel or opens a conversation by itself. A quiet channel is read about once a day; when a to-do needs its newest messages, The Machine reads it right away.

About a year of older messages comes in later as [history](history.md), a little at a time.

Slack doesn't say when an old message gets a new reply. The Machine keeps following the threads it knows for 30 days, and finds a first reply on messages of the last week. A later reply shows only when it was also sent to the channel.

A forwarded message comes in with who wrote it, an app's post with what it says, and a shared file by its name. The file itself isn't read.

People show by their name and apps by theirs, never by a Slack ID. Someone whose Slack account is gone shows as a former Slack user.

## What it can send

From the [Inbox](people.md#reply-from-the-timeline) or a to-do, open a Slack conversation and type in the box at the bottom. The box shows whether you write in a thread (**Reply in thread**) or to everyone there (**Message** and the name of the person or channel).

Replies in a thread show under the message they answer, along a line. In a channel you see how many there are, such as **3 replies**; select it to read them there. An older message that got a new reply is listed where that reply came in. A reply that was also sent to the channel shows once, with the thread it answers.

When you open a thread reply, your answer goes in that thread. From a to-do, an answer in a channel or group DM always starts in the thread of its message. Select **×** to write to the conversation instead.

To answer another message in its thread, hover over it and choose **Reply in thread**, or on a phone tap the message. The message you're answering is outlined, and what you typed comes along.

Nothing goes out until you press **Send**. In a channel or group DM, Enter adds a new line. Typing `@name` won't notify a person. Typing `@channel`, `@here`, or `@everyone` shows a warning before you send. If your connection can't post or you're no longer a member, the conversation is read-only.

A to-do can still draft a direct message to one person. A reply to the Slack message a to-do came from goes in that message's thread. Its draft says **In thread** and waits for your approval.

Slack reactions show on the message, as the emojis they are. With Sign in with Slack, you can add or take back your own reaction from the dashboard; it goes out only when you press it. A sign-in from before reactions were added has no react button. Its Slack card says **Reconnect to add reactions**; reconnect when you want them. Slack read through a Maton API key can’t send reactions.

Your workspace's own emojis, such as `:party-blob:`, show as their pictures in Chat, the Inbox and the messages you open, also as reactions. Connect Slack and they come along. Search and copied text always have the name.

If you connected Slack before, the first message you open with one asks **Show your workspace’s own emojis?** Press **Allow** and allow it in Slack: you come back to the message, with the pictures. It asks once for each workspace. After **No**, Slack in **Connections** still has **Allow emojis**. Without it you see their names, and everything else works the same.

## The Machine in Slack

Where your team has it, mention The Machine or write to it in Slack, and your own Machine answers. **Connections**, **Chat**, **The Machine in Slack** shows the workspaces it is in. The owner or an admin of a Work Fleet can press **Add to Slack** there, then **Allow** on Slack's page. It is open to some teams while it's tried.

If the row says it can't read files yet, press **Allow files**. If it says it can't see reactions yet, press **Allow reactions**. Everything else works without them.

Ask it what you would ask Claude or ChatGPT with The Machine connected: what's on your to-do list, what's on today, what someone wrote, or to snooze, rename or finish a to-do. It uses the same tools they do, on your Machine. Work that writes or sends something becomes a to-do, and nothing goes out without your OK. A hello, thanks or **help** is answered right away.

In your direct messages with it, it may react to what you write instead of answering, like a heart when you say thanks. That's open to some people while it's tried. If your team allows it, it also sees your reactions to its messages to you, so a 👍 can be your answer. It ignores all others. See [React with an emoji](main-chat.md#react-with-an-emoji).

Examples and how it answers in a channel: [Ask The Machine in Slack and Telegram](ask-in-chat.md).

## What it keeps

What it reads stays on your Machine, until you delete it or the Machine. A message from the last week that is deleted in Slack is deleted here too, usually within a day. The hosting service keeps no copy of your messages and no Slack sign-in, and no AI model is trained on your Slack. The Machine uses AI, which can get things wrong, so nothing goes out without your approval.

When a message arrives, Slack tells the hosting service which conversation has news. It passes on only that to your Machine and stores nothing.

## Connect it

1. **Connections**, **Chat**, **Slack**, then **Sign in with Slack**, and allow it in Slack. On your own computer, pair it with your account on themachine.computer first.
2. New messages and direct messages come in first: a conversation with a new message is read next, usually within a few minutes. Slack lets apps read about one conversation a minute, so older messages fill in over a few hours.

An existing Maton connection keeps working. Open it in **Connections**, then **Chat**, and press **Sign in with Slack**. Sign in as the same Slack user in the same workspace to keep your history and settings.

## Remove it

- In the dashboard: **Connections**, open Slack, **Details**, then **Disconnect**. What it already brought in stays.
- On a hosted Machine you can also press **Remove** next to it on your setup page.

## Uninstall it on Slack

Signed in with Slack: open your workspace's Manage apps page in Slack and remove The Machine. It stops reading at once and asks you to sign in again; what it already brought in stays. Through Maton: remove the Slack connection in Maton and delete the Maton API key you gave. A Slack admin can also remove either app from the workspace, under Manage apps.
