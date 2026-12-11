---
title: Inbox
area: getting-started
summary: Read and reply to email and chats, and see who is waiting on whom.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, threads, delivery status, read receipts
---
## What the Inbox shows

Open **Inbox** in the sidebar. On a phone, open the menu first. The Inbox is on by default and only you can see it. It brings together conversations from your connected email and chat accounts, newest first. If a conversation led to a to-do, its row links to it.

Salesflare email is listed under the customer's name, with the subject shown as it is for Gmail. An internal conversation shows the other person's name.

- **Inbox** shows all open conversations, newest first.
- **To do** shows open conversations with a to-do or promise for you to follow through on.
- **Waiting** shows open conversations where someone else owes you a reply or a next step.
- Open **…** for **Snoozed**, **Done**, and **All**. The **Snoozed** list shows when each conversation will return below its preview, soonest first.

**To do** and **Waiting** go by what's still owed, regardless of who wrote last. The channel picker narrows any view. **All** includes open, snoozed, and done conversations.

## Mark done or snooze

Hover over or focus a row on a computer. On a phone, swipe left or press and hold. Choose **Mark done** or **Snooze**. Both actions are also in the open conversation's header. Use **Undo** after either action, or **Reopen** on a done conversation.

Marking a conversation done or snoozing it does the same to its linked open [to-dos](cards.md). A to-do's **Snooze** also snoozes its conversation. **Mark done** closes the conversation once no linked to-do is left open. Reopening or unsnoozing the to-do brings the conversation back.

When a snooze ends, the conversation and its snoozed to-do return near the top of their lists. A new incoming message brings the conversation and any linked snoozed to-dos back without waiting for a review. A completed to-do stays done unless the new message needs you to act on it again.

If your Gmail connection already has permission to move messages, **Mark done** archives the thread there, and **Snooze** takes it out of Gmail's inbox until it returns. Without that permission, the change applies only in The Machine.

## Open and reply

Select a conversation to open it. On a wide screen the list stays on the left. On a phone, use the back arrow to return to the list. If you opened a conversation from somewhere else, choose **Open in Inbox** from its **⋮** menu when available.

Email keeps the spacing between paragraphs. Older saved emails may take time to show that spacing: The Machine refreshes them in the background, starting with recent mail. Select the three dots below a reply to read its quoted history when it is folded.

For email, choose **Reply** or **Reply all**. In a chat you can answer, type in the box at the bottom. The reply goes to the same conversation when you press **Send**. If replies aren't available, the conversation tells you why.

Replies start when you press **Send**, without waiting for the next Inbox sync. The reply shows its time once the service confirms it. Some services space out successive messages or ask you to wait.

Choose **Cancel** beside **Waiting to send** to stop a reply. The reply leaves the thread, and its text returns to the empty message box. If you’ve already started another draft or the reply has files, choose **Edit** to reopen the canceled draft. Once the reply shows **Sending…**, it’s too late to cancel here.

Typing in a WhatsApp or Signal conversation sends a plain message without quoting an earlier one, whether you open the chat from Inbox or a to-do.

In email and WhatsApp replies, tap the paperclip to pick a file, paste a screenshot into the reply with Ctrl+V (Cmd+V on a Mac), or drop files onto the conversation. In the phone app, tap the camera to take a photo. Check the attachment preview before you send.

When you paste text with a picture, the text goes into the reply. A picture is attached only if it's on the clipboard as a file. An image link by itself doesn't attach a file.

On your WhatsApp messages, one gray check mark means sent, two gray check marks mean delivered, and two highlighted check marks mean read. If the status is unknown, only the time is shown. Opening the chat here doesn't send a read receipt. See [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) uses circled checks, filled when read. [Telegram](telegram-chats.md) uses one check for sent and two for read. [LinkedIn](linkedin.md) shows **Seen** under the last message it reports as read. The Inbox preview shows the same mark when its latest message has one.

## Conversation info and people

Open **Conversation info** from the header or the **⋮** menu. It shows who is in the conversation and any related to-dos, photos, files, and links. On a screen wide enough, it stays open to the right of the conversation.

For Salesflare email, the conversation header and **Conversation info** show the same customer as the Inbox. **People** lists the other participants, including teammates, and leaves out you and the person already at the top. Check the recipients in the reply box to see who will get your reply.

Select a person's name or photo in a message or in **Conversation info** to see their [profile](people.md) or contact details. Go back to pick up where you were reading.
