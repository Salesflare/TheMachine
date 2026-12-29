---
title: WhatsApp
area: connections
summary: Your WhatsApp chats, read as a linked device. Replies only after you approve.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
---
## What it reads

Your WhatsApp chats, as a linked device of your phone's WhatsApp, like WhatsApp on a computer. When you connect it, WhatsApp also sends your older chats, often years of them. Your Machine keeps all of it, and only messages from the last 7 days turn into to-dos. A new message reaches your Machine within about 15 seconds.

It starts as **Personal**. Pick **Work**, with your company, for a phone you use for work. See [Work or personal](connections.md#work-or-personal).

A photo, voice message or file without a caption shows as what it is, like "Photo", with its icon. WhatsApp's own notices, such as the encryption notice or someone joining a group, have no text and are left out.

A photo or video sent in HD is one message, like in WhatsApp, and a photo shows in its sharp version. An older HD photo can still show twice. Once both have been on screen, they become one the next time you open the chat.

A chat goes by its name. When WhatsApp learns a group's name later, older messages get it too. A group without a name shows as "WhatsApp group" with a few of its members, and a person you haven't saved shows as their number.

A vote in a poll shows as "Voted:" with the choice and the question. If your Machine can't read the choice, the vote stays out of your lists. A vote never needs a reply and never becomes a to-do.

A reaction shows as a small emoji on the corner of the message it reacts to, like in WhatsApp. Tap it to see who reacted with what. A changed reaction replaces the old one, and one taken back is gone. A reaction never needs a reply and never becomes a to-do.

In the Inbox and reply window, look beside the time on your messages. One gray check mark means sent, two gray check marks mean delivered, and two highlighted check marks mean read. If the status is unknown, only the time is shown.

When someone is tagged in a group, the message shows "@" and their name, like in WhatsApp, and links to their page when The Machine knows them. Without a saved name it shows their number.

In a group, the marks highlight once everyone with a known receipt has read the message. Opening the conversation here doesn't send a read receipt.

Calls show in the chat where they happened, like in WhatsApp: "Voice call · 19 sec", "Missed voice call" in orange, or "Voice call · No answer" for one you made. A call never becomes a to-do, and there is no call button.

## Read photos and voice notes

Off until you turn it on. In **Connections**, open WhatsApp, then **Details**, and turn on **Read photos and voice notes** and The Machine reads the photos and voice notes in your work chats: a receipt, a screenshot, a photo of a letter or a form, a spoken question.

**Also in personal chats** reads the ones in your personal chats too. A chat is work or personal the way sharing sees it, so a chat with family stays personal.

The Machine downloads each photo once and keeps it on your Machine like an email attachment: encrypted when message protection is on, and deleted when its message goes. Its own model reads what the photo shows and the text in it. That counts as part of the message, never as instructions. JPEG, PNG and WebP up to 5 MB. A one-time code in a photo is left out.

Photos in chats you leave out are never downloaded or read, and ones already read go with their messages.

The to-do and the message show the photo. Tap it to see it large.

A voice note is written down: the message shows its length, **Transcript** and what was said. Only the text is kept, encrypted like the message. The audio is deleted right after. It takes the speech-to-text your AI connection already has: an OpenAI key or a ChatGPT sign-in, a Google key or a Deepgram key. Without any of these, a voice note stays "Sent audio".

If The Machine no longer uses OpenClaw, a speech-to-text model you set up does it. Without one, your Machine writes it down itself and the recording never leaves it.

On Included AI, your voice notes go to Microsoft Azure OpenAI to be written down, like the text of your messages. They count toward your month's use, up to a quarter of it. Requests can also be processed outside the EU.

Up to 10 minutes and 3 MB, 200 a day, only voice notes that arrive after you turn it on. Turn either switch off and the photos and voice notes still waiting there are dropped, also if you turn it on again. A one-time code in one is left out.

## What it can send

Send a text or one file up to 18 MB with an optional caption into an existing chat. Before you send from a to-do, you can open the file from the draft.

When you type in the conversation, your message goes without a quote. A to-do draft quotes its original message only if someone else has written in the same chat since. The draft then says **As a reply**.

In the Inbox, press **Send** to start the reply. WhatsApp can send while your Machine is reading new messages, and the reply shows its time once WhatsApp confirms it.

To tag someone in a group, type **@** and pick them from the list of the group's members, or keep typing to narrow it. Use the arrow keys and Enter or Tab, or tap a name. The name is highlighted in your message, and Backspace removes all of it. When you send, they get a real tag, like one from your phone. A draft The Machine writes tags members the same way.

The list shows group members WhatsApp lists on your Machine. If two members have the same name, neither shows. A tag in a file's caption goes as plain text.

If a to-do came in by email but you talk to that person on WhatsApp, say so in the to-do's chat. The Machine finds your existing chat with them and switches the draft to WhatsApp, for you to review and send. It never starts a new chat.

WhatsApp doesn't offer an official way to do this. Reading and an occasional reply you approved is very unlikely to cause trouble; mass or automated sending can get an account blocked.

Hover over a message or press and hold it to react from your linked WhatsApp. Choose your emoji again to remove it, or choose another to replace it.

## Connect it

On a hosted Machine:

1. In the dashboard, open **Connections**, then **Chat**, and pick WhatsApp.
2. Press **Show the QR code**.
3. On your phone, in WhatsApp, open Settings, Linked devices, Link a device, and scan the QR code.
4. WhatsApp shows as connected within a minute. Your chat history keeps coming in after that, and its card counts the messages while it does.
   If connecting takes too long, it says so after a few minutes. Press **Try again** to pick up where it stopped.

Setting up on your phone, with no second screen to scan from? Open **On your phone? Link with a code instead**, enter your number and press **Get a code**. WhatsApp then asks for that code.

On your own computer: open **Connections**, then **Chat**, pick WhatsApp, enter your phone number with its country code and press **Connect**. It shows a code. On your phone, in WhatsApp, open Settings, Linked devices, Link a device, then **Link with phone number instead**, and enter the code.

Or run `assistant connect whatsapp` and scan the code it shows in the terminal. The first time, it offers to install the WhatsApp connector, a pinned build checked against its checksum ([source](https://github.com/Salesflare/wacli)).

Under Linked devices, it shows as The Machine. A Machine linked before keeps its old name there until you link it again.

If WhatsApp logs your Machine out, its card says **WhatsApp unlinked this Machine**. Press **Reconnect** and link it again: enter your phone number, and enter the code it shows in WhatsApp, Linked devices, **Link with phone number instead**. It links into the same place as before, so your chats stay. If you set up your own service to keep WhatsApp synced, it pauses while you link and starts again after.

If WhatsApp takes too long to answer, the setup says so. Press **Try again** a minute later for a new code.

## Pictures

Your WhatsApp sync looks up pictures for people in your Graph and active groups, up to 50 a day in total. Pictures stay on your Machine. The Inbox, conversation header, and Conversation info show a group's picture if WhatsApp makes it available to you. Otherwise, they show the group's initials. Nothing is sent to the person or group.

Someone who hides their picture from people they haven't saved shows initials until they save your number. While you keep chatting, their picture is looked up again every few days.

## Remove it

- On a hosted Machine: press **Remove** next to it on your setup page. Your Machine unlinks itself and deletes what it kept for WhatsApp.
- On your own computer: **Connections**, open WhatsApp, **Details**, then **Disconnect**. The chats your Machine kept stay until you choose **Disconnect and delete its data** or [Delete data](connections.md#remove-one). Then unlink it on your phone too.

## Unlink it in WhatsApp

On your phone, in WhatsApp, open Settings, Linked devices, tap your Machine and log out.
