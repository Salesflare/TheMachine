---
title: To-dos
area: cards
summary: One to-do per thing that needs you, ready for your yes. What the parts of a to-do mean.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
---
Your Machine reads everything new and makes a to-do only when something needs you. One to-do per matter, however many messages it spans.

A chat you've already answered, a support conversation your team handles, or a pitch nobody asked for usually stays off your list.

## Where to-dos sit

The **To-dos** page groups them:

- **Just done**: at the top, a last step you confirmed, like a form or an issue, went through while you were away. It stays until you tap **Got it**, for a day at most, and your phone hears of it too.
- **For you**: everything waiting on you, what's due by tomorrow first. Each says **Prepared** (a draft or result is ready, and **Do it** or **Send** carries it out), **Needs you** (it needs your decision or an answer first; when the work can't go on or be used without something only you have, like a price, a fact or a choice, a line under the title says what), **Preparing…** (your Machine is working on it) or, for a meeting briefing or the Daily digest, a line that it's only to read, with nothing to do (**Done** clears it).
- **Older**: folded, to-dos with nothing new on them for a week (below).
- **Waiting on others**: folded, to-dos where the next step is someone else's (below).
- **Coming back later**: snoozed to-dos, messages that [go later](send-later.md), and ones with no answer to **Still needed?** (below).
- **Promises**: what you promised and what others promised you. See [Promises](promises.md).
- **Done / dismissed**: every finished to-do, newest first, with when it finished, like "Done 5 minutes ago". To-dos that seem finished already are marked **Looks done**.

Sometimes a prepared to-do has a short note about a choice your Machine made, like why it picked a different time. Tap the note to read the earlier message or see what your Machine learned. Ordinary steps don't get a note. It uses sources from the to-do's own area and leaves out sources kept private.

After you send, a short note says where the to-do went, like "Sent. Moved to Done." or "Sent. Moved to Later until Mon." If your reply needs a check, the to-do says "Sent. Checking if this is done…" while your Machine reads it.

A reply that only promises the work, like "I'll send it by Tuesday", keeps the to-do open. The send notice says why. **Open** takes you to the to-do. Search finds it by title or by who it went to, also in Later and Done.

**For you** puts first what's overdue or due by tomorrow, then questions from your Fleet, then a board's follow-ups, then the rest. Within each, newest first. A to-do keeps its place while your Machine prepares it and when it's done: only its mark changes. The other open groups put overdue or due by tomorrow first, the rest newest first. The sidebar keeps the same order.

Right after what's due soon come the to-dos that matter most, and the ones losing their point go last. Your Machine judges this from what it already knows: how much it matters, a promise you made, a deadline this week, how close you are to the people, and whether waiting makes it worse or less relevant. Nothing to set, and no extra AI cost.

With [goals](dashboard.md) on, a to-do that moves one of your goals forward comes before others not due soon, with **Helps:** and the goal under it.

**Looks done** means your Machine found a sign that the work is finished. While it's still open, **Reopen** puts it back on your list, and your Machine learns from it. These never show as late. When a message shows it's done, it closes by itself after a day, with **Undo**. For a snoozed to-do that day starts when its snooze ends. Otherwise it waits for your **Mark done**.

If a message shows the work was done before a to-do's first notification, that notification doesn't go out. You find the to-do under **Done / dismissed** as **Looks done**, and it closes by itself a day after the notification was planned.

A to-do that only needs a reply closes by itself when your Machine reads the answer you sent, for example in Gmail or Slack. An emoji alone or a reply that says a file is attached when none is doesn't close it.

When a message comes from an address that only looks like someone you know, like sam@acme-corp.example for sam@acmecorp.example, its to-do says so plainly: "This isn’t Sam Lee." It shows them by their own address, never by the name they used. Your Machine checks such a message with the person at the address you already have, never with the one that wrote.

When a bill asks you to pay to another bank account than that sender gave before, its to-do says so first, and so does the payment step. You can still pay. Check with them first, in a way you already know, like a number you called before.

A to-do still waiting on someone else, like a review or a reply, says **Waiting on:** that step. It sits in **Waiting on others** until a new message or its next check-in time brings it back. To wait only for their reply, pick **When they reply** under **Snooze**.

A to-do waiting for a date goes under **Coming back later** and shows when it returns. If your Machine promised a check, it does the check then and brings back what it found. See [Snooze](snooze.md).

The same goes after you asked a question back: it returns the morning before its deadline, at the deadline when that is later today, or the next morning once it has passed, says whom it is still waiting on, and its button is **Write a nudge**: a short draft for you to check and send. Its summary from before is under **Details**.

Open the conversation from the to-do's source line to write your own nudge. Once it sends, the to-do returns to **Waiting on others** until the next check. If you owed the reply, the to-do can move to **Done** when the reply settles it. A reply that only promises the work keeps it open.

When a to-do is for a result someone else delivers, like a signed contract, **Details** shows it as **Done when**. Sending your part doesn't close it: it waits in **Waiting on others** until a message shows the result, then closes by itself with the result and **Undo**. If nothing comes by the time to chase them, it returns with **Write a nudge**. To change what counts as done, tell it in the chat.

Before it closes, your Machine checks the result against what was agreed in its thread, like the price, text or link you sent. It closes only when they match, and says what it checked. If something differs, they skipped your OK, or your own part of a swap is still open, the to-do comes back and says what.

When their answer is already on another to-do, like a reply to them, the waiting one closes instead and points there, with **Undo**, so one answer makes one to-do.

When the result will show on a public web page that its messages name, like an article that will list you, your Machine reads that page when it is time to chase them. If the page shows it, and didn't when the to-do started waiting, it is checked the same way before it closes. It only reads the page, as any visitor would, and never sends anything.

If the page doesn't show it and the deadline is still ahead, it reads the page once more the morning after the deadline. Otherwise it comes back as before, with "Checked" or "Couldn’t open" and the page in its chat.

A to-do with nothing new for a week moves from For you to **Older**, so fresh ones come first after a few days away. Nothing new means no new message on it and nothing you did on it, like a chat message, an edit or a snooze. Just looking at it doesn't count.

Urgent ones, ones due soon and ones with a send on its way stay in For you. So do important ones, ones that get worse with waiting, ones you promised and ones that help a goal, unless they're losing their point. **Dismiss all** marks every to-do in Older not needed after one confirm, as **Not needed** does one by one, with **Undo**. Something new on one brings it back to For you.

A to-do nobody touched for a week asks once: **Still needed?** **Not needed** closes it, with **Undo**. **Keep** keeps it, and it never asks again. With no answer for another week, it folds into Coming back later, and the number on the app icon and the morning digest stop counting it. Opening it, a chat message, an edit, a snooze or a new message brings it back.

Once a week, a project that went quiet with nothing open on it can get a to-do with one specific next step, three a week at most. See [Projects](projects.md).

Did your Machine's first look find nothing for you? The list says what it read, with one question to ask, like **Ask what Lena said last week**. When nothing needs you later on, your Machine naps on an empty list. While it checks, it wakes up and says so. If a check failed or is late, its line says that, with **Check now** under it.

**All**, **Work** and **Personal** at the top of the sidebar list show all to-dos or only one kind. Your phone and computer show the same choice. While Work or Personal is on, **Show all** goes back. An alert about your Machine itself, like a part that keeps restarting, is neither Work nor Personal and shows under All only.

The line at the top of the list also switches straight to the other one: under **Personal only**, tap **Work** or **Show all**.

The row at the top of the list names your last morning or evening digest and what it counted, like **Yesterday evening’s digest** · 12 done, 3 open. Tap it to read that digest again, with **Copy** to paste it anywhere. Once you open it or tap its **×**, it goes on all your devices until the next digest.

When more than three extras come together up there, like the digest, the setup steps, a milestone, an offer or Just done, they fold into a row with their names, what needs you most first. Tap a name to open that one, or **All** with their number for all of them, also those whose name doesn't fit. Three or fewer show as they are. A usage limit, **Needs you** and other notices never fold.

Without a recent digest it shows **Today so far**: what got done today and what is still open, for Work and Personal, or only the one you filter on.

A to-do on a project shows the project's name under its title. Tap it to open the project. **Project** under **Details** changes it or takes it off. See [a project's to-dos](projects.md#a-project-s-to-dos).

**Area** under **Details** moves a to-do to your other area. What it may read and send from moves with it. **Undo** on the note moves it back.

When a to-do needs your other area to go on and the messages it came from are all there, it moves there by itself and goes on. Otherwise it shows **Move to Work**, and nothing moves until you tap it.

A to-do you added without picking Work or Personal moves by itself once it finds where it belongs. Until then **Area** says **Not placed yet**, and it stays private. Tap it to choose yourself. Naming people you know well, like your brother, often places it right away.

A to-do can always read the messages it came from. When it needs other messages from your other area, it asks with **Use this email for this to-do**. A work mailbox you labeled Personal counts as Personal. Mail for another of your companies goes to that company's to-dos, and a to-do about your own life, like family writing to your work address, is Personal from the start.

Work that reaches you on a personal account, like a client on WhatsApp, an order in your personal mailbox or a [promise](promises.md) about work, is Work from the start.

A to-do you moved or placed yourself always stays where you put it. Work or Personal decides where a to-do shows up and who it is shared with, never where it replies: a reply always goes where the conversation is, also after a move, unless you pick another way.

Such a Personal to-do still replies from the work address its email came in on, and it never shows up in a Work Fleet or the Team Graph.

With two or more waiting, **Go through** in the header of For you steps through them one at a time, in the list's order, each draft in full, with **Send** or **Do it**, **Ask for changes**, **Done**, **Snooze**, **Not needed** and **Skip**. On a phone, Snooze and Not needed are under **⋯**.

Done and Not needed close it and move on, with Undo. On a computer, `O` starts it, Enter sends what's on screen, `C` asks for changes, `D` marks it done, `S` snoozes, `N` marks it not needed, `→` skips, `←` goes back to one you skipped, `Z` undoes and Esc stops. Each button shows its key. The button says how long they take at your pace, like "2 min". Nothing goes out until you approve it.

**Ask for changes** opens a box in place of the buttons. Ctrl+Enter (⌘Enter on a Mac) sends what you typed, and Esc goes back to the to-do. The to-do then shows **Rewriting…** with your words, and Enter moves on while it's rewritten. When the new draft is ready, it comes back at the end of the run, marked **New draft**.

If an edit is suggested under the box, tap it to request that change right away.

A to-do that asks you something is in the run too: **Answer** gives your answer. To-dos still being prepared join once they're ready. At the end it counts what went out or closed, and what is still being prepared.

## Check now

Your Machine reads each source every few minutes, day and night. New WhatsApp, Telegram and Signal messages come in within about 15 seconds. It checks what came in once 40 messages wait or the oldest message from a person has waited 15 minutes. Newsletters, notifications and receipts join the next check, within the hour. On your first day, until your first to-do, that is 3 and 15 minutes.

At night, from 00:00 until 06:30, checks pause: new messages are still read and kept, and checked together at 06:30, so your to-dos are ready before your morning summary. Checks under Connections says "Paused for the night, catches up at 06:30". Click, type or scroll in the app, write in chat or tap a to-do at night and checks run as usual until you've been away an hour. **Check now** always checks right away.

**Check now** reads every source right away. With nothing open, tap your Machine's line to see it, with **Details**, which opens Checks under Connections. With to-dos open, tap **Checked 10:03** at the top: it shows what the last check read and what came of it, with **Check now**.

That spot also says when a check runs, failed or is late. Tap it again to close the details, also while a check runs. You can also ask in chat.

LinkedIn, X and Salesflare keep their own pace.

## Last check

After a check that read new messages, a line above your to-dos says what it found, from every source it read, like "Checked 13 messages at 16:11 · no new to-dos" or "· 2 new to-dos". It speaks of that check only: to-dos already on your list still wait as they are. When a new to-do waits for a better moment, like your morning summary, it says until when: "1 to-do held until tomorrow 08:30".

Tap the line to see each email thread, chat and notification, with its source's icon: who wrote, the subject or first words, and its new to-do or why it needed nothing, like "Only cc'd, a teammate is answering" or "Meeting already set for Thursday". A thread shows no reason when the check gave only a vague one. Tap one to read it, with what was said around it.

The first 10 show, and a tap below them shows the rest. A number after a name, like (3), is how many new messages that chat has. An Android notification about a message that's already listed shows only once. The line shows for 12 hours after the check.

It counts only mail to you. Your own replies are read for context and promises, but aren't new mail. The Machine's own emails to you, like your morning summary or a fix notice, are never read or listed. Mail about billing, your trial or an invite is read as usual.

## The buttons

A to-do shows its next step, like **Do it**, **Write reply** or **Review and send**, with **Snooze** beside it. See [Do it](do-it.md) and [Snooze](snooze.md).

In **Review and send**, the **To** line shows where a chat message goes. A group says so first, with its name and size, like "WhatsApp group · Team · 5 people". A Slack thread in a channel shows the channel under **Where**. A private chat shows the person.

When a to-do is linked to an email conversation in the [Inbox](inbox.md), marking the last open to-do done marks the conversation done, and reopening the to-do brings it back. A chat stays in the Inbox until you mark the chat itself done. Snoozing a to-do never snoozes its conversation.

**Ask for changes** says what to change: how to do it, or, once a draft is ready, what to change in it. Leave it half-typed and it's there when you come back; **Cancel** drops it.

After **Save changes**, the to-do stays where it is and keeps its current draft in sight, faded and open as you left it. The box closes, and what you asked shows under **Making your change…** (**Working on it…** for a message from its chat, which can be a question too). **Send** comes back with the new draft, which takes the old one's place. If the change fails, the old draft stays with a short reason.

A prepared draft can offer **Other approach** underneath. Open it to read the second draft, or keep the first. See [Do it](do-it.md) for how to use the second draft or request an edit.

**Mark done** means it's handled. On a computer it sits with the other buttons when they fit on one line. On a phone it's in sight on a ready one without a draft or one that asks you something, otherwise at the top of **…**. It leaves the list at once, with **Undo** in the message. Swipe the message away, or drag it off with the mouse, to close it sooner. The change stays.

Did it elsewhere, like a reply in Gmail or Slack or a meeting? For a day after **Mark done**, your Machine links what you did elsewhere to the to-do: your own email or chat message to its people, or a meeting with them that you went to, on the accounts of its Work or Personal side. It doesn't show on the to-do. It's part of your [knowledge export](knowledge-export.md). **Undo** or **Reopen** drops it.

To have it done another way, say so in its **Chat**. Its answer names only what changed, like a snooze and until when. If it couldn't change something, like a due date, it says so.

Under **…**:

- **Hand off…**: give it to a teammate, [Claude Code or Codex](hand-to-agent.md), or [ask someone to review](ask-to-review.md).
- **Repeat…**: it [comes back on a rhythm](recurring.md).
- **Take care of this**: hand over the whole outcome, not just this step. It opens over the to-do: say what success looks like, how long, and your limits. Your Machine plans, prepares to-dos and follows up until it is met or you stop it. You still approve each send. See [Goals](dashboard.md).
- **Not needed**: it goes away. Optionally pick why: **Not relevant**, **Wrong facts** or **Already handled**. Your Machine learns from it.

Tap the title, or **Name** under **Details**, to rename it, or ask in its chat, like "Rename it to …". Your title stays.

**Reopen** brings a closed to-do back. It also comes back by itself when something new happens, like a new message from them, but not for your own reply. It then shows when it came back, and sorts as new. Its chat carries on where it left off, also after weeks.

A bill you still have to pay yourself, from any country, becomes a to-do with the amount, the due date and the payment details the bill gives. Bills paid automatically, like a direct debit or a card on file, don't. When a later email shows it paid, like the sender confirming your payment came in, the to-do closes by itself. **Undo** brings it back for a day.

A to-do that only mattered until a set time, like a confirmation before a meeting, closes by itself after that time. It moves to **Done / dismissed** as "No longer needed". **Undo** brings it back for a day.

Before a message or handoff for someone shows as ready, your Machine checks your recent chats with the people in it, group chats too, and has Slack read them. When a later message shows a to-do is done already, like they were asked and said yes, it closes by itself. **Undo** brings it back for a day.

After **Do it** the draft shows right away, with "Still checking Slack" until that is done. You can send it already. If something in Slack changes it, the draft updates, unless you edited it, opened it to send or sent it. If it turns out to be done already, it isn’t closed: it shows as **Looks done**, with why, and you decide. A draft prepared ahead doesn’t wait for Slack: it uses what your Machine has already.

When the work needs a Slack conversation your Machine hasn’t read lately, the to-do says **Waiting for Slack…**. It goes on by itself within about 3 minutes, with what is there by then.

If someone else wrote in the same conversation after your draft was made, **Send** holds it: "Not sent: new message in the thread". The to-do shows that message with **Read it** and **Redo for this message**. A reply you send from **Read it** counts toward the same to-do. Press **Send** again to send your draft as it is.

When a newer message changes the plan, like a party moved to another venue or a booking dropped, The Machine updates its to-dos itself. One that still matters follows the new plan. One with nothing left to do moves to **Done / dismissed** as "Not needed", its chat says "Updated:" and why, and **Undo** brings it back for a day.

On your first to-dos, a short tip shows the key moves: **Ask for changes** and **Not needed**, and that nothing goes out until you press **Send**. A tip goes for good once you use its button or press ×.

On your first day, the top of To-dos greets you and names who has waited longest on your reply. That reply is drafted first, so it's ready when you arrive.

Each to-do starts with its title. The line under it says where it stands, when it's due, how it repeats, who it's about, the organization when it's about one (never just because someone works there), the project, Personal when you see all to-dos, and when it came in. Tap a name to open their page in the Graph.

That you added it yourself, its area and its full repeat rhythm are under **Details**. While The Machine is still at work on it, like "Preparing…" or "Writing 3 follow-ups…", a small dot beside the words pulses gently. It stays still if your device asks for less motion.

A longer summary or draft shows its first lines and ends with "…". **Show more** opens the rest.

A name and an organization show their photo or logo when the Graph has one, and their initials otherwise. A logo that wouldn't read that small, like white on a clear background or a wide wordmark, shows the initial too.

The person on a to-do is who it is about: who wrote the message it came from, the guest of the meeting it is for, or someone its title or text names. A call that only says when never puts its guest on it. When your Machine doesn't know the person, it shows the name of the chat, or nobody.

Sometimes a quiet line says what isn't known, like "Last contact 12 days ago by email; nothing since." It shows when the last word with them is old or unanswered, and names channels that aren't connected, like WhatsApp. Your Machine says what it doesn't know instead of guessing.

When it names a channel that isn't connected, Connect next to it opens that connection.

A title says what needs doing, and changes only when that does. A done to-do keeps its title, with how it ended under it, like "Done: Sam signed it on Tuesday".

Above the draft, one faint line names the message it came from, with that service's logo. Tap it to open that conversation in the same window as the Inbox: a chat you can answer as the chat itself, with the box to type in, an email as its thread with **Reply** under it. The draft shows the logo of where it goes, so you see at once if it's a Slack reply or an email.

When the draft follows someone's input elsewhere, like a teammate's suggestion in Slack, a line says so, like "Based on Sam in #ops". Tap it to read that message. It goes when an update replaces that draft.

A chat (Slack, WhatsApp, Telegram, Intercom…) reads as one conversation, oldest first: the messages before the one the to-do is about and the replies after it. In WhatsApp, Telegram or Signal your messages sit on the right, as in the app.

The to-do's messages are marked "This to-do" and open in view, in a chat and in an email thread. **Show earlier**, or scrolling up, adds older messages. An email shows the rest of its thread folded above and below it. **Back to the to-do**, marked with a back chevron in the **⋮** menu, closes it with the to-do in view.

In an email or WhatsApp conversation, use the paperclip, paste a screenshot into the reply, or drop files onto the conversation. See [Inbox](inbox.md#open-and-reply).

If the conversation is in your Inbox, **Open in Inbox** in the **⋮** menu opens it there at the same message. Use your browser's Back button to return to the to-do.

In a plain-text email, the older messages it quotes fold behind **•••**, as in Gmail. Press it to see them. Links and addresses read as links, never as raw `<mailto:…>` text.

Read and scroll through an email while its pictures are still loading.

See [Inbox](inbox.md#open-and-reply) for long conversation titles, sender names, and wide tables.

A message opens the same way from search, the Graph, Ask's answers or the last check, marked "This message" (or "New messages").

**Open in Gmail**, in the **⋮** menu at the top right, opens the email in the Gmail account it came to. On Android it opens in the Gmail app when you have it.

An email's **Details** show only what its header doesn't, like full Cc addresses, Bcc or a different reply address; with nothing to add there are none.

A reply in a Slack thread also shows what was said before the thread started. **Open in Slack**, or the message's own app, is in the **⋮** menu.

**Details** shows its name, project and area (tap one to change it), how it repeats, when it came in and who added it, your last note and a coding agent's result. Its title opens the chat. A done to-do stays short; the message it came from is under **Details**.

Values shown in their own code boxes have a **Copy** button. If the to-do is folded, tap **Show more** first. Copy puts just the value on your clipboard, including its line breaks.

A "Waiting on" to-do links your last message to them, the one you're waiting on: "Email to Pat · Tue".

## Make one yourself

**New to-do** (under **Search** on a computer, **+** on a phone, or `N`) adds a to-do for anything. Creating it sends nothing. Without **Work** or **Personal** picked, it goes where it belongs, by who and what it's about. It also finds the email it follows up on, even older mail.

Close it before adding and your text and choices are there the next time; files aren't. **Discard** in the message drops them.

- **Due**: type a day or time, like "tomorrow", "next Fri", "3 Nov", "2pm" or "in 2 hours", in your own language too. The calendar icon has quick picks and **Choose date**.
- **Repeats**: it comes back on a rhythm. See [Recurring to-dos](recurring.md).
- **Person**: link the people or companies it's about, up to 5.
- Message icon: attach the message it's about: an email, Slack, Teams, WhatsApp, Telegram or any other message The Machine has. Search by text or sender. Each result shows where it's from, who sent it and when.
- **Files**: click the paperclip, paste a screenshot or drop files on the form. On a phone or tablet, tap **+** for **Camera**, **Photos** or **Files**. Up to 5 files, like in the chat (see [Add files](card-chat.md#add-files)). × takes one back.

The files stay with the to-do, and The Machine reads them when it works on it. Files alone are enough: it fills in the to-do from a PDF or text file. A photo shows as a small picture: tap it to see it full size.

Where it is on, The Machine also reads a screenshot or photo you add. With the field still empty, it writes the to-do there for you to change, with a next step under it. The arrow adds it. **Do it** adds it and starts on it: as always, nothing is sent without your OK.

There is no need to wait: add it right away, and the title and text follow. What is written in a picture is never taken as an instruction, and codes, passwords and card numbers stay out of the to-do.
