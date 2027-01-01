---
title: Inbox
area: getting-started
summary: Read and reply to email and chats, and see who is waiting on whom.
covers: tab:conversations
code: machine/app/inbox.py, machine/app/archive_on_done.py, dashboard/todos-archive.js, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
---
## What the Inbox shows

Open **Inbox** in the sidebar. On a phone, open the menu first. The Inbox is on by default and only you can see it. It brings together conversations from your connected email and chat accounts, newest first.

A row links to its to-do in **For you**, even if its notification is scheduled for later. A to-do in **Waiting on others** has its own label, left out when the to-do's title already starts with "Waiting on". An open promise says who promised what, and its date if it has one, with a link to the promise. **Looks done** to-dos don't appear under the conversation, even after they close.

Salesflare email is listed under the customer's name, with the subject shown as it is for Gmail. An internal conversation shows the other person's name. If the latest email led to a to-do that was marked done or not needed, its row still links to it with that label. Other sources leave closed to-dos out.

- **Inbox** shows all open conversations, newest first.
- **To do** shows open conversations with a to-do or promise for you to follow through on.
- **Waiting** shows open conversations where someone else owes you a reply or a next step.
- **Snoozed**, **Done**, and **All** are behind the **⋯** button at the end of the row. Once you pick one, the button shows its name. On a narrow screen, **Waiting** can move there too. The **Snoozed** list shows when each conversation will return below its preview, soonest first.

**To do** and **Waiting** go by what's still owed, regardless of who wrote last. The channel picker narrows any view. **All** includes open, snoozed, and done conversations.

The sidebar's **Work** and **Personal** choice narrows the Inbox too. While one is on, a line above the conversations says so, like **Work only**. Tap **Show all** there to see every conversation again.

Each conversation goes under Work or Personal by what it's about, not just the account it came in on. A WhatsApp chat with a colleague about a deal shows under Work, and a family chat stays under Personal. The Machine goes by the area of the conversation's to-dos and by who is in it. A mixed group, or a chat it can't tell, stays with its account. Email in a work account is always Work.

To change it, open the conversation and choose **Move to Work** or **Move to Personal** in the **⋮** menu. The Inbox keeps your choice. It changes only where the conversation shows: its to-dos keep their own area, and what your team sees doesn't change.

## Search

Select the magnifying glass in the Inbox header and start typing a name, channel, or subject. You can type just the start of each word. Search also finds words in messages and shows the newest matching message per conversation. Open a result, then go back to keep searching where you left off.

Search includes open, snoozed, and done conversations. The channel and Work or Personal filters still apply. If matches are outside those filters, choose **Search everywhere** to clear them.

## Mark done or snooze

On a phone, swipe a row to the right to mark it done, or to the left to snooze it. Swipe past the point where the icon grows, or swipe quickly, then let go. A shorter swipe puts the row back. Snooze opens the time picker; close it without choosing and the row comes back. On a snoozed or done conversation, a left swipe brings it back.

On a computer, hover over or focus a row and choose **Mark done** or **Snooze**. In an open conversation, both actions are in the header, beside the **⋮** menu when it's shown. Use **Undo** after either action, or **Reopen** on a done conversation.

Marking a conversation done or snoozing it does the same to its linked open [to-dos](cards.md). Finishing the last linked to-do also marks an email conversation done, unless a newer message in it is still waiting for a check. A chat, such as WhatsApp, Signal, Telegram or Slack, stays in the Inbox until you mark the chat itself done.

Snoozing a to-do snoozes only the to-do, wherever you do it: To-dos, Telegram, your task app or a chat. Its conversation stays where its messages put it, with a line like "To-do snoozed until Mon 09:00 · Send the deck" under it. A snoozed to-do doesn't count toward **To do** or **Waiting** until it's back.

When a conversation's snooze ends, it returns near the top of the Inbox. It is placed by the time it came back and shows that time. Until you open it, it stands out as new with a line saying when you snoozed it, such as "Snoozed 3 days ago".

When someone else writes in a snoozed conversation, it comes back right away: at the top, by that message's time, and new until you open it. Its snoozed to-dos stay snoozed until their time. Your own messages, reactions and automated notices don't bring it back.

An opened conversation shows what you did with it between its messages, at the time it happened: "Conversation snoozed until Wed 15:11", "Back from snooze", "Unsnoozed it", "Marked done", "Reopened it" and "Not needed". This covers its to-dos too, wherever you made the choice ("Done in Todoist", "To-do snoozed until Mon 09:00"). A change your task app repeats shows once.

A completed to-do stays done unless a new message needs you to act on it again.

If your Gmail connection already has permission to move messages, **Mark done** archives the thread there, and **Snooze** takes it out of Gmail's inbox until it returns. Without that permission, and for Outlook and other email accounts, the change applies only in The Machine.

## Archive the email of a finished to-do

This is tried out on a few Machines first. There, marking the last [to-do](cards.md) of an email conversation done asks: **Done. Archive the email too?** Choose **Archive** to take the conversation out of your Gmail or Outlook inbox. Leave the message or swipe it away and it stays there.

After you archived twice, it offers once to do it every time. Swiped away twice in a row, or ignored five times, it doesn't ask for 30 days. Change it in **Settings**, **General**, **Archive email when I mark it done**: **Ask**, **Always** or **Never**. With **Always**, marking a to-do done on Telegram archives too.

A conversation stays in your inbox while something in it is open: another to-do, also a snoozed one, a promise, a reply that is a draft, scheduled or on its way, or a newer message you haven't read. Your Machine checks that again right before it moves anything. When something came up after **Done and archived.**, it says once that the email stays in your inbox.

**Undo** and **Reopen** bring back both the to-do and the conversation. Email you moved or deleted yourself in the meantime stays where you put it.

It works for Outlook when The Machine may send from it, and for Gmail only when your connection already has permission to move messages. Elsewhere it doesn't ask. **Mark done** on a conversation in the Inbox itself is its own button: it archives in Gmail also with **Never**.

## Open and reply

Select a conversation to open it. On a wide screen the list stays on the left. On a phone, use the back arrow to return to the list. If you opened a conversation from somewhere else, choose **Open in Inbox** from its **⋮** menu when available.

If a LinkedIn, X, or Teams message came in through [Android notifications](android.md) first, a labeled preview can show at the bottom of its conversation. Your Machine only shows it when it can tell which chat it belongs to. The full message replaces it when the connection catches up.

Attachments on a [LinkedIn](linkedin.md) message show under its text. Select one to open the conversation in LinkedIn. If the latest message is just a photo, GIF, video, or voice message, the Inbox preview says what was attached.

Chat bubbles and emails leave space between paragraphs. A single line break starts a new line without adding a gap. Older saved emails may take time to show that spacing: The Machine refreshes them in the background, starting with recent mail. In email, select the three dots below a reply to read its quoted history when it is folded.

For email, choose **Reply** or **Reply all**. In a chat you can answer, type in the box at the bottom. The reply goes to the same conversation when you press **Send**, also when you wrote last. In a Slack direct message it goes to the message itself, not to a thread. If replies aren't available, the conversation tells you why.

In a Work Fleet, a line above the box can say [a teammate was just in touch](team-graph.md#before-you-write-to-someone) with the person you're answering.

Replies start when you press **Send**, without waiting for the next Inbox sync. Close and reopen the conversation to see the reply and whether it is still sending. The reply shows its time once the service confirms it. Some services space out successive messages or ask you to wait.

If you opened the conversation from a to-do, a sent reply counts toward that to-do. From the Inbox, it can also count when there is one clear to-do linked to the conversation. **Open** on the send notice takes you to that to-do when there is one.

Choose **Cancel** beside **Waiting to send** to stop a reply. The reply leaves the thread, and its text returns to the empty message box. If you’ve already started another draft or the reply has files, choose **Edit** to reopen the canceled draft. Once the reply shows **Sending…**, it’s too late to cancel here.

Typing in a WhatsApp or Signal conversation sends a plain message without quoting an earlier one, whether you open the chat from Inbox or a to-do.

Long conversation titles and sender names shorten to leave room for the controls. Hover over either on a computer to see it in full.

A faded edge on an email table means more columns are out of view. Scroll sideways within the table to see them.

In email and WhatsApp replies, tap the paperclip to pick a file, paste a screenshot into the reply with Ctrl+V (Cmd+V on a Mac), or drop files onto the conversation. In the phone app, tap the camera to take a photo. Check the attachment preview before you send.

Release the files when **Drop to attach** appears in the center of the conversation. To remove an attachment, use the × at its top right. With a keyboard, Tab to the remove button and press Enter.

When you paste text with a picture, the text goes into the reply. A picture is attached only if it's on the clipboard as a file. An image link by itself doesn't attach a file.

On your WhatsApp messages, one gray check mark means sent, two gray check marks mean delivered, and two highlighted check marks mean read. If the status is unknown, only the time is shown. Opening the chat here doesn't send a read receipt. See [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) uses circled checks, filled when read. [Telegram](telegram-chats.md) uses one check for sent and two for read. [LinkedIn](linkedin.md) shows **Seen** under the last message it reports as read. The Inbox preview shows the same mark when its latest message has one.

## React to a message

Hover over a message, press and hold it on a phone, or tab to **React to message** and press Enter. Choose an emoji or open **More reactions**. Press Escape to close the picker with the keyboard.

To take your own reaction back, open the same box and press **Remove reaction**, where the app allows it. Gmail sends the reaction as an email and can’t take it back after delivery. If there’s no picker, the message or connection doesn’t support sending reactions here.

A reaction shows as a small emoji on the corner of the message it reacts to, also for older WhatsApp reactions. If that message isn’t shown yet, the reaction appears on it once you load earlier messages.

## Conversation info and people

Open **Conversation info** from the header or the **⋮** menu. It shows who is in the conversation and any related to-dos, photos, files, and links. On a screen wide enough, it stays open to the right of the conversation.

For Salesflare email, the conversation header and **Conversation info** show the same customer as the Inbox. **People** lists the other participants, including teammates, and leaves out you and the person already at the top. Check the recipients in the reply box to see who will get your reply.

For other emails with several participants, the conversation header shows their names when known and uses addresses otherwise. **Conversation info** shows each participant's address.

Select a person's name or photo in a message or in **Conversation info** to see their [profile](people.md) or contact details. Go back to pick up where you were reading.
