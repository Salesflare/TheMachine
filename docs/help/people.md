---
title: People
area: graph
summary: Everyone you're in touch with: their page, summary and timeline, and how to add, edit, merge or delete someone.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/people/departures.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
---
Everyone you're in touch with, closest first, from your messages and meetings. Newsletters, receipts and other mailings don't add anyone until you write back. They are under Hidden senders, below the list: Show as a person brings one in. Fields, tags and import work the same on all three lists, and each list has its own filters: see [The Graph](graph.md).

Search a name, or describe who you're looking for, like *lawyers in London*: see [Search](graph.md#search).

A shared inbox (info@, customer service, a shop's own name) counts for its organization, not as a person, also after you write to it.

Someone is listed once their name comes through. A chat whose sender has no name yet stays in Inbox and joins People when the name arrives; a service's own name (LinkedIn, Slack) is never used as theirs.

## Someone's page

The link at the top goes back to where you opened the page: **Inbox**, **To-dos** or **Calendar**, or **People** from the People list. It is the same on a computer and a phone.

It starts with their photo, name, title, organization and place, and one line on how you're in touch ("Talk daily · last contact yesterday · next meeting Tue, Oct 27"). Recent contact reads like "just now", "3 hours ago", "yesterday" or "3 days ago", and older contact as a date; hover it for the exact date. Below that:

- **Contact**: their phones and emails. Tap one to call or write, or **Copy** it. With more than three phone numbers, **Show all** brings up the rest. Their **Birthday** shows here too, with where it came from (Google contacts, Google Calendar, Facebook, your notes, or you): see [The Graph](graph.md#birthday).
- **With you**: what they are to you, Work or Personal contact, and your Family or Fleet, with **See in Fleet**.
- **Network** (under **With you**): if no Machine is found, **Invite to The Machine** lets you draft an invite. On a phone, the invite button is below the status.
- **Documents**: the files and links you sent each other, and docs and notes that are theirs or about them, newest first. See [Docs](docs.md#on-people-and-projects).
- **Also on**: the other places you talk with them. **Slack** opens them in Slack, or your newest Slack thread with them.
- **People** and **Projects** they're part of, **Open between you** (promises both ways, with **Mark done** and **Not happening**, and open to-dos with or about them; one you snoozed says when it's back), and their **Timeline**.

Someone's addresses and chats are joined by themselves when it's clear they're one person, like a work email with their own address in CC. Or when someone you chat with books a call from the link you sent them there, and their company or surname matches.

If a page says **Couldn’t load this page.**, tap **Try again**. If it keeps saying so, open **Help**, then **Report a bug**.

## Summary

A few short lines at the top of a person's page: what was decided, asked, planned or promised, with everyone named. The Machine rewrites it when there's something new, only for people you're really in touch with, and checks each line first. Usually once a day; within a few hours when a matter with them changes, like a new deadline or a request taken back.

A vague line is left out; with nothing specific to say, there's no summary. Each line links to where it came from: messages from one day share one date with their count, and open together.

**Edit** it to say it your way. When there's news, The Machine shows a **Suggested update** with **Use it** and **Keep mine**. **Let The Machine write it** gives it back.

Meeting preps use it, only the lines from that to-do's side (Work or Personal). It stays on your Machine; your team never sees it.

## Timeline

Every person and organization page has one, newest first: email, meetings and their Zoom summaries, Intercom conversations (with **Open in Intercom**), WhatsApp, Telegram, Slack, LinkedIn and X chats, to-dos, promises and project moves. The chips on top show one source at a time. **Show more** loads older ones.

Meetings still to come sit on top under **Coming up**, soonest first; **Show all upcoming** shows the rest. A meeting shows who was on it, each person once. One with notes or a transcript says **Notes** or **Transcript**; click it to read them.

Your timelines are yours: the team's Graph shows only what your sharing rules allow. On a page, **Team** above the Timeline adds what teammates shared, each item saying who it came from; **Mine** shows only yours.

### Reply from the timeline

Click a message to read it. A chat you can answer opens as the chat itself, from the timeline, Search, the Inbox or a to-do, with the box to type in at the bottom. A chat reply goes to the same chat on LinkedIn, WhatsApp, Slack and the like.

An email you can answer opens as its thread, the newest open, **Reply**, **Reply all** and **Forward** under it. The reply goes in that thread, **To** and **Subject** filled in.

An email thread shows its subject large at the top and each message as a card, the newest at the top of the screen. Older messages fold to one line: tap one to open it. Unread ones stay open. A long thread shows its first and last messages; click **more messages** for the rest. Tap **to …** under a sender for From, To, Cc and the date. Attachments show as cards to open or download.

Tap the name, photo, or empty space in a chat or email header to open **Conversation info**. You can also find it under **More options** (⋮). On touchscreens, only the control you press shows a brief highlight.

In the Inbox on a wide screen, Conversation info opens beside the conversation. On a phone, it opens as its own screen. Scroll down to see the later sections.

Conversation info shows who the conversation is with, their number or address and the channel, **Profile** and **New to-do**. Below are its to-dos (**Show done** for finished ones), photos, files, links, people, and organizations with their domains.

Entries with a Graph profile open their own page. Back returns to the conversation and any info you opened.

A group, channel or email to several people shows its own name at the top (a Slack channel as #name). WhatsApp and Telegram groups show their own photo when available. Conversation info lists people seen writing, newest first, then the other members the service lists, by name. Each message shows its sender's photo or initials.

In the Inbox, click or tap a row, or press Enter on it, to open it the same way. On a wide screen the list stays on the left and the conversation opens beside it. Up and Down move between conversations. If you can't reply, a line at the bottom says why.

In a [Slack channel or group DM](slack.md#what-it-can-send), type in the box to post to the conversation, or choose **Reply in thread** on a message. An answer to a thread reply starts in its thread. Close the thread reply with **×** to return to the conversation. After you press **Send**, your message appears at the bottom, or in its thread.

Your WhatsApp messages show [check marks beside the time](whatsapp.md#what-it-reads) when their status is known. Other apps don't show these marks.

In the side-by-side Inbox, the email thread and reply are centered in the conversation pane. When there's enough room for three columns, **Conversation info** stays visible on the right, so you won't see it in the **⋮** menu. A conversation opened in its own window still has **Conversation info** in its menu.

If the only name comes from the part of an email address before the @, the Inbox, the conversation header and **Conversation info** show the whole address. A display name from the source or a known name in the Graph still shows as a name.

Click a sender’s name or picture above a chat message, a name in an email header or **Conversation info**, or an @mention The Machine recognizes. If there’s a profile, it opens in the Graph. Go back to keep reading where you left off.

If there’s no profile, the name opens a menu with their address or number when available. **Message** opens an existing one-to-one conversation from the same account, even if it isn’t on the current Inbox list. **New to-do** starts a to-do with their name. Pressing Enter or Space on the name focuses the first action. Press Escape to close the menu.

If your Machine is slow or restarting, the conversation's name shows at once with Loading…, and **Try again** if it can't be reached.

A chat looks like a chat app. At the top are the person's photo or initials with the app's icon, their name, and the app under it. The conversation fills the screen, newest at the bottom; scroll up for older messages. Type in the field at the bottom. Press Enter or the round send button to send, or Shift+Enter for a new line. On a phone, Enter adds a new line, and the keyboard opens only when you tap the field.

Chats stay at the newest message as photos load. If you're reading older messages when something arrives, select **New messages** to jump to the bottom.

On a phone, a message opens as its own screen. Tap the back arrow at the top left, or use your phone's Back, to return to the list where you left it.

An email reply looks like Gmail's. Press **Reply**, **Reply all** or **Forward** to write, with the cursor in your text. The icon before the names switches between the three. Pick **From** when you have more than one address. The arrow next to **To** shows Bcc and the subject. Tap a name for its address, or its × to remove it. Your signature and the quoted email, behind **•••**, go below your text.

Everyone on the email is kept, however many. One email goes to at most 500 people: with more, The Machine says so when you send, and nothing goes out.

On a computer the reply opens as a card under the last message, the thread still above it, with your photo beside it. The names show as one line: click it to change To, Cc and Bcc.

The menu at the start switches Reply, Reply all and Forward, and has **Edit subject** and **Pop out**, which opens the reply over the whole window.

Press Ctrl+Enter or ⌘Enter to send. Esc closes the card and keeps what you wrote as a draft; the trash icon discards it, with **Undo** for a few seconds.

On a phone, or after **Pop out**, the subject and the first words of the email you answer stay above your text. Tap them to read the whole email. The back arrow returns to the thread and keeps what you wrote as a draft at its end. To drop it, choose **Discard draft** under ⋮.

To send a file, press the paperclip: inside the WhatsApp or Intercom field, or at the top of an email reply. On a phone, the camera next to it takes a photo; in a chat it steps aside while you type. Files go by WhatsApp, Intercom and email; other chats send text only. Each file shows over the box with an × to remove it.

WhatsApp takes one file a message, and what you type goes under it. An email or an Intercom reply takes up to five and needs some text.

Press **Forward** under an email's thread to send it to someone else. It goes as a new email, not in the thread, with the email and its attachments under your text. Remove an attachment with its ×.

Press the sparkle (**Draft it for me**) for a draft you can change. It replaces what you typed; **Undo** brings that back. Nothing goes out until you press send. The **⋮** menu at the top right has **Conversation info**, **Open in** the app (WhatsApp, Gmail and the like) and **Send later**; a message you can't answer has **Conversation info** and **Open in** there too.

In the Inbox and in a conversation window, **Conversation info** is marked with a circled i. Outside the Inbox, the **⋮** menu also offers **Open in Inbox** if the conversation is in your Inbox. It opens the same message there. Your browser's Back button returns to the page the conversation came from.

If you open a person's profile from that conversation, Back returns to the same conversation and keeps your reading position.

The button says **Sending…** as soon as you press it. The conversation stays open and your message shows at the bottom. Choose **Cancel** beside **Waiting to send** to [stop it](inbox.md#open-and-reply). A failed send says **Not sent**: press **Retry** to try again. A sent reply stays in the conversation even before the app itself syncs it.

When you open the conversation from a [to-do](cards.md), the sent reply counts toward that to-do. A nudge sends it back to **Waiting on others**. When your Machine needs to read what the reply did, the to-do shows that the reply was sent and that it's checking what is left.

If you close the window without sending, your text is kept for next time, in an email with the people, subject and **From** you changed. If a reply couldn't be saved after you switched conversations, a notice says it wasn't sent. Open the original conversation to find your draft again.

A sent reply shows in Activity like any message you send. If **Send later** or a forward was saved but couldn't be queued, it waits in a to-do so you can send it from there.

**Reply** shows only where The Machine can send the answer. Meetings, notifications and teammates' shared messages have none.

## Work and Personal

The **Work** and **Personal** tabs list people by their Type, the one on their page. Your own pick (**Edit**) wins. Otherwise your Family and Friends, and family or friends to you (a wife, a father), are Personal, whatever address they write from. Your team never gets Personal contacts.

## Add someone

**New person** at the top of People, or **+** in the top bar on a phone. Give a name, and an email and organization if you have them. When someone like it is already in your Graph, the form shows them first, so you can open that one instead. **Add** opens the new page.

Someone you add stays, also with no messages yet. Their first message joins them.

## Edit someone

**Edit**, at the top of their page, changes their name, title, organization, location, LinkedIn, phones and emails, what they are to you, and Work or Personal. Its **Notes** field is for anything you want to remember; notes stay through merges. **Save** keeps it, **Cancel** leaves it as it was.

On a computer, a long name in the edit header ends with an ellipsis if it doesn't fit. Hover over it or look in the **Name** field to see it in full.

The edit fields use the full width of the page content. **Edit** lists every phone number their page has, each with where it comes from. Taking one away takes away only that one; adding one leaves the others as they are.

In **Contact**, the LinkedIn link shows their public handle when available. Otherwise it reads **LinkedIn profile**. Both open the saved profile.

Your edits stay, also when their details are looked up again, and through **Merge** and **Undo**. Empty a field to use the looked-up value again; where you can press a detail to see where it comes from, a found value you empty stays away. An empty name brings back the one from their messages.

To change their picture, click it: **Upload a picture**, pick one found for them, or **Remove picture**. Before it's saved, crop it: drag to move it in the circle, and zoom with the slider, your mouse wheel or a pinch, out until the whole picture fits. Big phone photos are made small for you and come out the right way up. **Save** shows the new picture everywhere at once. It stays on your Machine.

## Merge two people

When two people might be one, their page asks if they are the same person, and the top of People says how many possible doubles there are. **Review** opens them under **Same person?**. **Merge** joins them, with all their messages, notes, roles and projects. **Not the same** keeps them apart for good. Your answer shows on the pair for a moment, then the pair leaves the list. The list goes when nothing is left to ask.

Someone at an address that only looks like one you know, like acme-corp.example for acmecorp.example, is never offered as the same person, and only you can give them a role.

A name alone is never enough across two domains, since anyone can type one: two addresses at different domains are only offered when something else links them, like the same people or a small project. A first name alone ("Sam" and "Sam Lee") takes more: the same company, phone number or LinkedIn profile.

Someone using your own name at an address that isn't yours is never offered. Add your other addresses under Settings, [Your addresses](settings.md#your-addresses), instead.

When only a first name matches at different domains, like "Sam" and "Sam Lee", they are offered only with the same phone number or LinkedIn profile.

When only a first name matches a meeting made from a chat, or the address is of someone you already knew and only the person in the chat says it is theirs, you are asked. The Machine never opens a link to find out.

A shared address, like info@ or a mailing list, is never joined to the people who write through it. A work contact from outside your company and a personal chat with only a name in common are not joined by themselves: they are listed as a question.

**Merge all** merges every pair in the list at once, except the ones you marked **Not the same**. **Undo** right after splits them all again.

To join two people yourself, open one of them, then **⋯**, **Same person as…** and pick the other. A joined person's page lists why under **Joined from**, with **Undo** to split them again: each gets back the numbers, notes and details you wrote on their page before.

## Delete someone permanently

On their page, open the ⋯ menu and pick **Delete permanently…**, then **Delete**. It removes them and what your Machine knows about them: their entry, addresses, looked-up details, the messages only between the two of you, and notes about them.

To-dos that involve them stay, with their name taken out. They won't be added again, also not by an import or a Facebook birthdays to-do with their name or address. It can't be undone.

## Bounced

When an email to someone bounces, their address shows **Bounced** with the date, and another address of theirs comes first. New drafts never go to it when another address is known. If it's their only one, the send sheet warns you, and you can still send.

A bounce counts when the mail server says the address doesn't exist, or after 3 temporary failures over a week. It clears when they write from that address again, or when an email to it goes through.

If a filter hides a delivery report, the bounce still counts. The report stays out of the Inbox and doesn't make a to-do or send a notification.

When you've written to the same person at two addresses from the same mailbox and one bounces, a follow-up uses their working address and its email thread.
Even if People doesn't link those addresses, [a resend can show which address to use](follow-ups.md).

## Left an organization

When someone's automatic reply says they no longer work there, their page says so under their name: **Left Oak Ltd, last day 12 Dec**. Press it to see where it comes from and to read the reply, or to say **Not right**. When the reply names who to write to instead, that person is a link next to it.

An email you're about to send to that address shows the same line: on the to-do, above the email in the send sheet, and in a reply when they left since that message. You can still send it. A new draft goes to their newer address once they've written from it, and a conversation you already have keeps its address.

A holiday or a leave doesn't count, and it never makes a to-do. The line goes when they write from that address again.

## Job title and photo

People with a company address get a job title, photo, LinkedIn and city, looked up like [organization details](organization-data.md). On a hosted Machine the look-up gets only their name and company domain. For a photo, Gravatar gets a hash of their work address, never the address itself. Turn it off in **Settings**, under Security: **Look up work contacts**.

That switch also stops the website read and the web search before a first meeting (see [Ready for your meetings](calendar.md#ready-for-your-meetings)).

When the look-up has them, their page also shows their about text, since when they're in their current role and their two roles before it. Preparations read them too, the about text only when they have no bio of their own.

Your connections fill in more with what they already read: a title, phone and time zone from Slack, a bio and place from X, a headline and photo from LinkedIn, job titles from Google contacts and Salesflare, and a contact's picture from Salesflare when it keeps one itself. Hover over the line under their name to see where it came from.

## How do you know this?

Press a detail on someone's page: their name, title, place, birthday or address. For a phone, email or link, press the word in front of it. On a computer, a line under it shows it can be pressed. One line says where it comes from, who else says it and what it was before.

**All sources** lists each value once, with who says it. **Read** opens the message it was read in. When two sources disagree and nothing settles it, both show with their source: press the right one.

**Not right** takes a value away for good, also when another source repeats it. A new value can still come, but an older title, organization or place doesn't: press **Edit**, then **All sources**, to see those. **Undo** or typing it yourself in **Edit** brings it back. It works on an organization's page too.

The signature under someone's own emails fills in their title, phone numbers, website, LinkedIn and address. The Machine reads up to 250 signatures a month, starting with the people you know best. The newest one counts, and what you typed yourself always wins. What colleagues have in common, such as the office address and main number, shows on their organization's page.

Outlook adds the photos of colleagues at your organization and of your Outlook contacts, plus your contacts' job titles and companies ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

People's WhatsApp and Telegram pictures come through your WhatsApp sync and your Telegram chats connection: up to 50 lookups a day each, only for people already in your Graph. WhatsApp groups share that daily limit. A Facebook birthdays import adds the profile picture of someone without a photo when you save it ([Routines](routines.md)). The pictures stay on your Machine.

In a Work Fleet's [Team Graph](team-graph.md), a small copy of a work photo goes with a person's shared record. Pictures from Google contacts, WhatsApp, Telegram or Facebook, and pictures you changed or removed, never go.

## About you

Your own addresses and numbers, aliases too, are always you, never someone in your Graph. Searching for yourself, or adding a person with one of your addresses, opens **About you**, and an import skips your own row.

About you lists your addresses with where each came from; change them in **Settings**, under Account. To send your own contact to a teammate or friend, pick **Share my contact**. See [Share a contact](share-contact.md).

**Add birthday** there keeps your own birthday. On that day the little robot wears a party hat, all day. Google Calendar often knows it already: then there is nothing to add. Your phone and watch only hear that it's a day for the hat, never the date, and **Share my contact** leaves it out.

## What they are to you

Roles your Machine reads in your messages show on their page under **To you**, with only the words that show the role, like a title. Someone saying they're your accountant or customer isn't enough: that needs your side too, like your own messages or meetings with them. Nothing waits for your word. Wrong? **Edit** on their page fixes it, or **⋯** on its line in **Recent changes**. It learns from your edits.

Search and chat find people by it too: ask “what did my accountant ask for?” When nobody has it yet, Search asks who that is, and your pick is kept here. See [Ask a question](keyboard.md#ask-a-question).

## What it knows about someone

Facts about them live on their page, under **Known about**; Learning keeps the general ones. **Add** keeps one more in your own words. Each fact has a menu:

- **Edit** changes it right there.
- **Not about** them makes it a general fact again, under **Learning**, **Facts**.
- **Remove** deletes it everywhere.

What you correct stays corrected. Under a fact is where it came from: press **From your notes** to change it.

Sorting them is being tried out, so you may not see it yet. Health and food come first, and how to write to them has its own small group, **When you write to** them. When two facts can't both be true, the second one stands under the first: press **Keep the first**, **Use this one** or **Both are right**.

A bank account number is under **Contact**, as **Bank**: only its last digits show, and **Copy** gives you the whole number. A wrong one goes with **⋯**, **Remove**.

## Recent changes

**Recent changes**, folded right above the timeline of a person, organization or project, lists what your Machine changed or learned about them: a role, where they work, how two people are related, a fact, a project's move. Each line has its date and its source; tap the source to read the message.

When a line is wrong, its **⋯** fixes it right there: **Edit**, **Remove**, **Not about** them, or **Undo** to put a project back where it was. Three lines show; **Show more** has the rest.

Someone your Machine updated today has a small dot in the People list, and **Updated 4 people today** on top of the list names them. See [The Graph](graph.md).

## A to-do about someone

**New to-do** in the **⋯** menu of a person, organization or project starts a to-do about them. On a project, **Take care of this** hands the whole project over as a goal your Machine works toward (see [Goals](dashboard.md)).
