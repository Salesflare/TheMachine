# Changelog

What changed in The Machine, by week: new features, improvements and fixes in the app and on themachine.computer. Newest first. Site and hosted service changes have no public source link.

## Week of December 21, 2026

Ask me to repeat it lets you turn a request in any chat into a routine. Work chats under Work sorts Inbox conversations by what they’re about.

**Highlights**

- **Ask me to repeat it.** Say “do this every Wednesday” or “keep an eye on it” in any chat and I make it a routine. ([#3844](https://github.com/Salesflare/TheMachine/pull/3844), [Help](help/routines.md))
- **Work chats under Work.** The Inbox now sorts each conversation by what it’s about, so a work chat on WhatsApp shows under Work. ([#3422](https://github.com/Salesflare/TheMachine/pull/3422), [#3415](https://github.com/Salesflare/TheMachine/pull/3415), [Help](help/inbox.md))
- **The documents between you.** A person, organization or project now lists the files and links in your messages with them, from Google Docs to PDFs. ([#3874](https://github.com/Salesflare/TheMachine/pull/3874), [Help](help/graph.md))
- **Drafts that know your calendar.** When a message asks about Friday at 11 or next week, I look at your calendar before I start writing. ([#3699](https://github.com/Salesflare/TheMachine/pull/3699), [#3685](https://github.com/Salesflare/TheMachine/pull/3685), [Help](help/do-it.md))

### December 27, 2026

Released in [release-20261227-2039](https://github.com/Salesflare/TheMachine/releases/tag/release-20261227-2039).

**Added**

- Talk can approve a step by voice ([#3942](https://github.com/Salesflare/TheMachine/pull/3942))
- Self-hosted users can invite guests to calendar events from a to-do ([#3942](https://github.com/Salesflare/TheMachine/pull/3942))
- Documents can find their project by meaning (off by default) ([#3942](https://github.com/Salesflare/TheMachine/pull/3942))
- ChatGPT and Claude chat history can be saved (off by default, per-site switch) ([#3942](https://github.com/Salesflare/TheMachine/pull/3942))
- Google Docs can be read through Connections with an existing Google sign-in ([#3935](https://github.com/Salesflare/TheMachine/pull/3935))
- Ask can find messages by speaker, time, and nearby chat context (off by default) ([#3939](https://github.com/Salesflare/TheMachine/pull/3939))

**Improved**

- Ask gives shorter plans and never leaves an answer blank ([#3946](https://github.com/Salesflare/TheMachine/pull/3946))
- Ask answers questions about a person faster ([#3945](https://github.com/Salesflare/TheMachine/pull/3945))
- Shared documents appear before personal notes in meaning-based results ([#3945](https://github.com/Salesflare/TheMachine/pull/3945))
- Search shows word matches right away and handles full questions faster ([#3944](https://github.com/Salesflare/TheMachine/pull/3944))
- Browser history searches rank results from the pages you visited ([#3944](https://github.com/Salesflare/TheMachine/pull/3944))
- Signing in to an AI service happens inside the app ([#3935](https://github.com/Salesflare/TheMachine/pull/3935))
- Talk understands “tomorrow” as the next day and accepts approval only for the question asked ([#3935](https://github.com/Salesflare/TheMachine/pull/3935))
- Coding chats are read in full, even when they’re long ([#3935](https://github.com/Salesflare/TheMachine/pull/3935))
- Unnamed chats show who’s in them, and WhatsApp polls show what was voted for ([#3935](https://github.com/Salesflare/TheMachine/pull/3935))
- WhatsApp HD photos and videos appear at full quality, with replies and captions in place ([#3933](https://github.com/Salesflare/TheMachine/pull/3933))
- Splitting or rejoining a project shows the change right away ([#3933](https://github.com/Salesflare/TheMachine/pull/3933))
- To-do chats open faster and still work when OpenClaw is off ([#3933](https://github.com/Salesflare/TheMachine/pull/3933))

**Fixed**

- Calls no longer appear twice after reinstalling the phone app ([#3935](https://github.com/Salesflare/TheMachine/pull/3935))
- Ask holds back bank account numbers from messages that say they changed ([#3939](https://github.com/Salesflare/TheMachine/pull/3939))
- Approved final steps are no longer repeated after an interrupted run ([#3939](https://github.com/Salesflare/TheMachine/pull/3939))

### December 26, 2026

Released in [release-20261226-1957](https://github.com/Salesflare/TheMachine/releases/tag/release-20261226-1957).

**Added**

- Adding instructions to running to-dos is available on the page, but off by default ([#3932](https://github.com/Salesflare/TheMachine/pull/3932), [#3931](https://github.com/Salesflare/TheMachine/pull/3931), [#3928](https://github.com/Salesflare/TheMachine/pull/3928))

**Improved**

- Running to-dos receive every new message in order, with its reply and files ([#3928](https://github.com/Salesflare/TheMachine/pull/3928))
- Meeting briefings keep their content when messages arrive and leave personal to-dos out ([#3925](https://github.com/Salesflare/TheMachine/pull/3925), [#3928](https://github.com/Salesflare/TheMachine/pull/3928))
- Meeting briefings get priority so they can arrive before the meeting ([#3924](https://github.com/Salesflare/TheMachine/pull/3924))
- Do it starts faster, and drafts appear as they are written ([#3924](https://github.com/Salesflare/TheMachine/pull/3924), [#3917](https://github.com/Salesflare/TheMachine/pull/3917))
- Answers follow the language used in writing notes, even when the dashboard uses another language ([#3922](https://github.com/Salesflare/TheMachine/pull/3922))
- To-do cards are easier to scan on phones and computers ([#3922](https://github.com/Salesflare/TheMachine/pull/3922))

**Fixed**

- Clicks inside embedded forms no longer repeat after a delay ([#3931](https://github.com/Salesflare/TheMachine/pull/3931))
- Stopped runs no longer show pages they opened as unresponsive ([#3931](https://github.com/Salesflare/TheMachine/pull/3931))
- Ready drafts stay intact when a to-do changes, including when several are ready ([#3922](https://github.com/Salesflare/TheMachine/pull/3922))
- A preference for one to-do no longer becomes a rule for every to-do ([#3922](https://github.com/Salesflare/TheMachine/pull/3922))
- Planned steps no longer appear completed ([#3917](https://github.com/Salesflare/TheMachine/pull/3917))
- Sensitive browser actions only happen on pages the to-do has just checked ([#3917](https://github.com/Salesflare/TheMachine/pull/3917))
- Briefing labels in French and Chinese no longer appear fully bold ([#3925](https://github.com/Salesflare/TheMachine/pull/3925))

### December 25, 2026

Released in [release-20261226-0518](https://github.com/Salesflare/TheMachine/releases/tag/release-20261226-0518).

**Added**

- Connect a Telegram bot to ask questions, create approved to-dos, and send photos or voice messages ([#3905](https://github.com/Salesflare/TheMachine/pull/3905))
- Sign in to ChatGPT for The Machine on your own computer with a paid plan ([#3903](https://github.com/Salesflare/TheMachine/pull/3903))
- Move, rename, or share Drive files and manage calendar events with one approval ([#3901](https://github.com/Salesflare/TheMachine/pull/3901))
- Without OpenClaw, voice messages can use your speech model, Included AI, or this computer ([#3909](https://github.com/Salesflare/TheMachine/pull/3909))

**Improved**

- Do it runs faster ([#3915](https://github.com/Salesflare/TheMachine/pull/3915))
- AI settings make sign-in and usage limits clearer, and keep selected tabs visible ([#3913](https://github.com/Salesflare/TheMachine/pull/3913), [#3911](https://github.com/Salesflare/TheMachine/pull/3911), [#3909](https://github.com/Salesflare/TheMachine/pull/3909))
- To-do status answers and conversation reviews get answers faster ([#3911](https://github.com/Salesflare/TheMachine/pull/3911), [#3909](https://github.com/Salesflare/TheMachine/pull/3909), [#3893](https://github.com/Salesflare/TheMachine/pull/3893))
- Routines start sooner, run on time during reviews, and respond to failed GitHub checks ([#3905](https://github.com/Salesflare/TheMachine/pull/3905), [#3903](https://github.com/Salesflare/TheMachine/pull/3903))
- Google sign-in reconnects automatically across your computer, phone, and desktop app ([#3895](https://github.com/Salesflare/TheMachine/pull/3895))
- Google access recovery gives one clear reconnect request and retries automatically ([#3901](https://github.com/Salesflare/TheMachine/pull/3901))
- Results use your language, even with smaller AI models or messages in another language ([#3901](https://github.com/Salesflare/TheMachine/pull/3901))
- The Team view loads faster ([#3893](https://github.com/Salesflare/TheMachine/pull/3893))
- Deleting or excluding messages and permanently deleted mail no longer slows the app ([#3895](https://github.com/Salesflare/TheMachine/pull/3895), [#3893](https://github.com/Salesflare/TheMachine/pull/3893))

**Fixed**

- Talk replies stay in order and Talk remains available after restarts ([#3915](https://github.com/Salesflare/TheMachine/pull/3915), [#3909](https://github.com/Salesflare/TheMachine/pull/3909))
- Clicks no longer get lost while the to-do list refreshes ([#3911](https://github.com/Salesflare/TheMachine/pull/3911))
- To-dos paused by an Included AI limit resume automatically when access returns ([#3913](https://github.com/Salesflare/TheMachine/pull/3913))
- To-dos no longer close too early when a message only appears handled ([#3901](https://github.com/Salesflare/TheMachine/pull/3901))
- Watch audio is transcribed once; phone upload fix is coming in a future version ([#3913](https://github.com/Salesflare/TheMachine/pull/3913))

### December 24, 2026

Released in [release-20261224-2218](https://github.com/Salesflare/TheMachine/releases/tag/release-20261224-2218).

**Added**

- Machines can run without OpenClaw when that option is enabled ([#3891](https://github.com/Salesflare/TheMachine/pull/3891))
- Analytics connections include Rankshift and Trakkr for everyone, plus Search Console on personal computers ([#3891](https://github.com/Salesflare/TheMachine/pull/3891))
- Search can answer questions about connected analytics data ([#3891](https://github.com/Salesflare/TheMachine/pull/3891))
- People, organizations, and projects can include related files, links, and documents ([#3874](https://github.com/Salesflare/TheMachine/pull/3874), [Help](help/graph.md))
- Assigned support and project work is more likely to become a to-do ([#3870](https://github.com/Salesflare/TheMachine/pull/3870), [#3867](https://github.com/Salesflare/TheMachine/pull/3867))
- Reviews show who is expected to act next on each conversation ([#3879](https://github.com/Salesflare/TheMachine/pull/3879))
- Search can find matching text in email attachments and other languages, but these options are off by default ([#3870](https://github.com/Salesflare/TheMachine/pull/3870))
- Voice notes are transcribed with Included AI for everyone ([#3872](https://github.com/Salesflare/TheMachine/pull/3872))

**Improved**

- People, Projects, and Team pages open faster with lots of information ([#3877](https://github.com/Salesflare/TheMachine/pull/3877), [#3874](https://github.com/Salesflare/TheMachine/pull/3874), [#3872](https://github.com/Salesflare/TheMachine/pull/3872), [#3862](https://github.com/Salesflare/TheMachine/pull/3862))
- To-do lists load faster, even with large mailboxes ([#3884](https://github.com/Salesflare/TheMachine/pull/3884), [#3882](https://github.com/Salesflare/TheMachine/pull/3882))
- Reviews catch more missing or changed details in to-dos ([#3884](https://github.com/Salesflare/TheMachine/pull/3884))
- Completed-looking to-dos stay reopenable for a day before closing automatically ([#3885](https://github.com/Salesflare/TheMachine/pull/3885))
- Shared email threads load faster when new messages arrive ([#3888](https://github.com/Salesflare/TheMachine/pull/3888))
- Chats, actions, and reviews wait for an AI switch instead of failing ([#3888](https://github.com/Salesflare/TheMachine/pull/3888))

**Fixed**

- A to-do marked done while still open is returned to the open list ([#3891](https://github.com/Salesflare/TheMachine/pull/3891))
- Settings no longer show a ChatGPT sign-in or plan when Included AI is in use ([#3890](https://github.com/Salesflare/TheMachine/pull/3890))
- A promise is only marked kept by a later message ([#3882](https://github.com/Salesflare/TheMachine/pull/3882))
- Private threads stay private during sharing, even without a matching Graph record ([#3884](https://github.com/Salesflare/TheMachine/pull/3884), [#3874](https://github.com/Salesflare/TheMachine/pull/3874))
- Removing a connection opens the correct account details ([#3882](https://github.com/Salesflare/TheMachine/pull/3882))
- Reconnecting an account no longer imports recent messages a second time ([#3867](https://github.com/Salesflare/TheMachine/pull/3867))
- Text entered on a page stays there while the rest of the task loads ([#3874](https://github.com/Salesflare/TheMachine/pull/3874))

### December 23, 2026

Released in [release-20261223-2319](https://github.com/Salesflare/TheMachine/releases/tag/release-20261223-2319).

**Added**

- Repeating tasks requested in chat can become routines ([#3844](https://github.com/Salesflare/TheMachine/pull/3844), [Help](help/routines.md))
- The Machine's own AI engine can handle prepared work, reviews, routines, and browser tasks (off by default) ([#3854](https://github.com/Salesflare/TheMachine/pull/3854))
- ChatGPT sign-in works on phones, desktop apps, and browsers (off by default) ([#3736](https://github.com/Salesflare/TheMachine/pull/3736), [#3717](https://github.com/Salesflare/TheMachine/pull/3717))
- WhatsApp voice notes and photos can show their words in the Inbox (off by default) ([#3665](https://github.com/Salesflare/TheMachine/pull/3665), [#3674](https://github.com/Salesflare/TheMachine/pull/3674))

**Improved**

- Search and large mailboxes work faster with lots of data ([#3844](https://github.com/Salesflare/TheMachine/pull/3844), [#3796](https://github.com/Salesflare/TheMachine/pull/3796), [#3685](https://github.com/Salesflare/TheMachine/pull/3685), [#3665](https://github.com/Salesflare/TheMachine/pull/3665))
- Long to-do lists stay responsive as they grow ([#3699](https://github.com/Salesflare/TheMachine/pull/3699), [#3685](https://github.com/Salesflare/TheMachine/pull/3685), [Help](help/do-it.md))
- To-dos and search can identify who someone is to you ([#3844](https://github.com/Salesflare/TheMachine/pull/3844))
- Do it checks your calendar for dates mentioned in messages ([#3699](https://github.com/Salesflare/TheMachine/pull/3699))
- Do it can find private calendar events even without their titles ([#3796](https://github.com/Salesflare/TheMachine/pull/3796))
- Quick replies answer calendar questions in one turn ([#3796](https://github.com/Salesflare/TheMachine/pull/3796))
- The app says when your own AI takes over from Included AI ([#3844](https://github.com/Salesflare/TheMachine/pull/3844))
- The watch face uses less memory and no longer gets stuck showing an empty face ([#3755](https://github.com/Salesflare/TheMachine/pull/3755), [#3736](https://github.com/Salesflare/TheMachine/pull/3736))
- Reviews look back once for messages left unanswered (off by default) ([#3717](https://github.com/Salesflare/TheMachine/pull/3717))
- The Linux app saves its offline copy again ([#3717](https://github.com/Salesflare/TheMachine/pull/3717))

**Fixed**

- The Machine for Edge says Edge, not Chrome, in its button and settings ([#3838](https://github.com/Salesflare/TheMachine/pull/3838))
- To-dos stay open until all work is done, and unrelated updates no longer close them ([#3854](https://github.com/Salesflare/TheMachine/pull/3854))
- Usage-limit messages are given only once ([#3854](https://github.com/Salesflare/TheMachine/pull/3854))
- Talk handles confirmations correctly and recovers after reloads (off by default) ([#3756](https://github.com/Salesflare/TheMachine/pull/3756), [#3736](https://github.com/Salesflare/TheMachine/pull/3736))
- An answer that was cut off no longer leaves the page stuck loading ([#3717](https://github.com/Salesflare/TheMachine/pull/3717))
- Do it no longer saves links to files that were never created ([#3736](https://github.com/Salesflare/TheMachine/pull/3736))
- Telegram sends only the draft shown with the message ([#3736](https://github.com/Salesflare/TheMachine/pull/3736))
- Deleted calendar events stay deleted when older answers arrive ([#3685](https://github.com/Salesflare/TheMachine/pull/3685))
- A broken custom connector no longer prevents the dashboard from opening ([#3699](https://github.com/Salesflare/TheMachine/pull/3699))

### December 22, 2026

Released in [release-20261222-2251](https://github.com/Salesflare/TheMachine/releases/tag/release-20261222-2251).

**Added**

- To-do drafts can be prepared when opened (off by default) ([#3614](https://github.com/Salesflare/TheMachine/pull/3614), [#3574](https://github.com/Salesflare/TheMachine/pull/3574), [#3553](https://github.com/Salesflare/TheMachine/pull/3553))
- Talk with GPT-Live is available as an optional feature (off by default) ([#3574](https://github.com/Salesflare/TheMachine/pull/3574))
- ChatGPT sign-in is available on self-hosted Machines (off by default) ([#3574](https://github.com/Salesflare/TheMachine/pull/3574))
- Pages can be shaped by voice or by hand, with live numbers ([#3542](https://github.com/Salesflare/TheMachine/pull/3542))
- Optional goal experiments can suggest actions and show their results (off by default) ([#3514](https://github.com/Salesflare/TheMachine/pull/3514))
- An optional Machine watch face is available in the Wear app ([#3341](https://github.com/Salesflare/TheMachine/pull/3341))

**Improved**

- Do it can search and read websites faster, and starts with the newest message in long threads ([#3614](https://github.com/Salesflare/TheMachine/pull/3614), [#3542](https://github.com/Salesflare/TheMachine/pull/3542))
- Do it can handle a nudge in one turn, and email file searches no longer slow down a run ([#3614](https://github.com/Salesflare/TheMachine/pull/3614))
- One-turn replies can handle to-dos with more steps behind them (off by default) ([#3542](https://github.com/Salesflare/TheMachine/pull/3542))
- AI replies can go straight to your chosen AI for one-turn requests (off by default) ([#3553](https://github.com/Salesflare/TheMachine/pull/3553))
- Finished drafts appear while Slack is still being checked ([#3574](https://github.com/Salesflare/TheMachine/pull/3574))
- Hosted setup makes the next step clearer when AI or mail is missing ([#3464](https://github.com/Salesflare/TheMachine/pull/3464))
- To-do navigation keeps your place, with larger, easier-to-tap buttons ([#3514](https://github.com/Salesflare/TheMachine/pull/3514))
- Pages and settings use a more consistent layout ([#3514](https://github.com/Salesflare/TheMachine/pull/3514))
- Mails with very long words or wide gaps are read faster ([#3602](https://github.com/Salesflare/TheMachine/pull/3602), [#3614](https://github.com/Salesflare/TheMachine/pull/3614))

**Fixed**

- A cut-off watch recording now becomes notes from the clips it saved ([#3487](https://github.com/Salesflare/TheMachine/pull/3487))
- The desktop app no longer updates itself while recording a meeting ([#3486](https://github.com/Salesflare/TheMachine/pull/3486))
- Sending a recording again no longer duplicates its transcript or notes ([#3485](https://github.com/Salesflare/TheMachine/pull/3485))
- Unchanged calendar events no longer appear as new ([#3482](https://github.com/Salesflare/TheMachine/pull/3482))
- Teams, IMAP, and Intercom no longer skip older messages when catching up ([#3481](https://github.com/Salesflare/TheMachine/pull/3481))
- Intercom replies promising follow-up no longer close the to-do ([#3475](https://github.com/Salesflare/TheMachine/pull/3475))
- Slack forwards, app posts, and shared files now include their message content ([#3474](https://github.com/Salesflare/TheMachine/pull/3474))
- Organizations with names in different writing systems are recognized separately ([#3473](https://github.com/Salesflare/TheMachine/pull/3473))
- Text you typed in one chat no longer turns up in another one ([#3472](https://github.com/Salesflare/TheMachine/pull/3472))
- A person's page no longer closes the field you're editing, and an update never cuts off Talk or a recording ([#3467](https://github.com/Salesflare/TheMachine/pull/3467))
- Digests are retried after delivery fails, without being sent twice ([#3465](https://github.com/Salesflare/TheMachine/pull/3465))
- Leaving a Work Fleet no longer removes another company's accounts or messages ([#3460](https://github.com/Salesflare/TheMachine/pull/3460))
- Work Fleets only share their own company's connections and information ([#3457](https://github.com/Salesflare/TheMachine/pull/3457))

### December 21, 2026

Released in [release-20261222-0545](https://github.com/Salesflare/TheMachine/releases/tag/release-20261222-0545).

**Added**

- Chat replies show the message they quote above the reply ([#3434](https://github.com/Salesflare/TheMachine/pull/3434))
- Desktop recording offers to record Zoom meetings hosted by someone else ([#3440](https://github.com/Salesflare/TheMachine/pull/3440))
- Sort and move Inbox conversations by Work or Personal, with the active filter shown ([#3422](https://github.com/Salesflare/TheMachine/pull/3422), [#3415](https://github.com/Salesflare/TheMachine/pull/3415), [Help](help/inbox.md))
- Rankshift data can appear in Pages and chat; AI visibility is off by default ([#3404](https://github.com/Salesflare/TheMachine/pull/3404))
- Trakkr visibility scores can appear in Pages and chat; AI visibility is off by default ([#3410](https://github.com/Salesflare/TheMachine/pull/3410))
- Owner-only Listen all day experiment uses meeting transcripts; off by default ([#3405](https://github.com/Salesflare/TheMachine/pull/3405))
- Owner-only Listen all day experiment labels speakers; off by default ([#3432](https://github.com/Salesflare/TheMachine/pull/3432))
- Owner-only Listen all day experiment adds topic titles to conversation notes; off by default ([#3408](https://github.com/Salesflare/TheMachine/pull/3408))
- What's new now includes a reminder about the Already replied warning before another email reply ([#3414](https://github.com/Salesflare/TheMachine/pull/3414))

**Improved**

- Calendar meeting rows open meeting details, while their to-do pills open the to-do ([#3433](https://github.com/Salesflare/TheMachine/pull/3433))
- Chat sends recover from refusals, unblock other chats, and explain when the Mac was offline ([#3449](https://github.com/Salesflare/TheMachine/pull/3449))
- Dashboard actions respond faster after updates on larger Machines ([#3441](https://github.com/Salesflare/TheMachine/pull/3441))
- ChatGPT, Claude, and Le Chat use their official marks in settings ([#3446](https://github.com/Salesflare/TheMachine/pull/3446))
- Chat conversations have clearer spacing and message times that fit neatly in bubbles ([#3431](https://github.com/Salesflare/TheMachine/pull/3431))

**Fixed**

- New event has its Notes box again, and Done on several Inbox conversations in a row all count ([#3466](https://github.com/Salesflare/TheMachine/pull/3466))
- On your own computer, a system upgrade to a newer Python no longer stops The Machine ([#3461](https://github.com/Salesflare/TheMachine/pull/3461))
- On iPhone, sharing a few things in a row to The Machine keeps all of them ([#3451](https://github.com/Salesflare/TheMachine/pull/3451))
- Email sending handles large Outlook attachments and stops safely when a recipient is refused ([#3450](https://github.com/Salesflare/TheMachine/pull/3450))
- Renaming a project to a name already in use no longer combines or deletes projects ([#3452](https://github.com/Salesflare/TheMachine/pull/3452))
- Voice input settings no longer stay stuck on Loading ([#3447](https://github.com/Salesflare/TheMachine/pull/3447))
- Recordings match the right meeting even when your calendar has a personal block at the same time ([#3442](https://github.com/Salesflare/TheMachine/pull/3442))
- Reopened to-dos notify you when their run gets stuck ([#3438](https://github.com/Salesflare/TheMachine/pull/3438))
- Sending a follow-up no longer errors if its review closes while sending ([#3436](https://github.com/Salesflare/TheMachine/pull/3436))
- WhatsApp messages received late no longer go missing from the Inbox ([#3429](https://github.com/Salesflare/TheMachine/pull/3429))
- The Machine's own Telegram notices no longer appear as to-do evidence ([#3423](https://github.com/Salesflare/TheMachine/pull/3423))
- Mail history imports no longer stall on deeply nested messages ([#3421](https://github.com/Salesflare/TheMachine/pull/3421))
- Done and Snooze work for IMAP and Outlook mail without endless retries ([#3419](https://github.com/Salesflare/TheMachine/pull/3419))
- AI setup distinguishes key problems from checks that need to retry ([#3413](https://github.com/Salesflare/TheMachine/pull/3413))
- Recurring suggestions focus on tasks the owner actually does ([#3407](https://github.com/Salesflare/TheMachine/pull/3407))
- To-do check details can be closed while a check is running ([#3406](https://github.com/Salesflare/TheMachine/pull/3406))
- Canceling a Pages block edit restores the original list ([#3402](https://github.com/Salesflare/TheMachine/pull/3402))
- Pages can still be created when the AI returns a slightly malformed block ([#3398](https://github.com/Salesflare/TheMachine/pull/3398))

## Week of December 14, 2026

A holiday look brings snow to the dashboard through early January. A softer look adds a still wash of color behind the app.

**Highlights**

- **A holiday look.** Until early January, snow falls on the dashboard and the robot wears a Santa hat. ([#3299](https://github.com/Salesflare/TheMachine/pull/3299), [Help](help/dashboard.md))
- **A softer look.** A still wash of color now sits behind the app, with your to-dos on top. ([#3285](https://github.com/Salesflare/TheMachine/pull/3285), [#3296](https://github.com/Salesflare/TheMachine/pull/3296), [Help](help/dashboard.md))
- **Meeting notes, checked.** Every meeting with notes or a transcript gets The Machine’s own notes too. ([#3051](https://github.com/Salesflare/TheMachine/pull/3051), [Help](help/calendar.md))
- **iMessage from your Mac.** Your iMessage and SMS chats can come in from Messages on your Mac, with replies sent after your OK. ([#3048](https://github.com/Salesflare/TheMachine/pull/3048), [Help](help/imessage.md))

### December 20, 2026

Released in [release-20261220-2310](https://github.com/Salesflare/TheMachine/releases/tag/release-20261220-2310).

**Added**

- Private pages stay updated from messages (off by default) ([#3357](https://github.com/Salesflare/TheMachine/pull/3357))
- Le Chat setup is available in Settings, Apps, but not in its marketplace yet ([#3372](https://github.com/Salesflare/TheMachine/pull/3372))

**Improved**

- Listen all day on Wear saves battery and filters background noise (owner-only experiment) ([#3396](https://github.com/Salesflare/TheMachine/pull/3396), [#3394](https://github.com/Salesflare/TheMachine/pull/3394), [#3387](https://github.com/Salesflare/TheMachine/pull/3387))
- Listen all day remembers its status after restarts (owner-only experiment) ([#3383](https://github.com/Salesflare/TheMachine/pull/3383))
- Listen all day no longer creates a separate notes to-do for each conversation (owner-only experiment) ([#3388](https://github.com/Salesflare/TheMachine/pull/3388))
- Listen all day action items require clear owner commitment (owner-only experiment) ([#3390](https://github.com/Salesflare/TheMachine/pull/3390))
- What changed? now tracks updates across mail and chat, separately for Work and Personal ([#3376](https://github.com/Salesflare/TheMachine/pull/3376), [#3378](https://github.com/Salesflare/TheMachine/pull/3378))
- Take care of this follows a goal across enabled channels on the same side ([#3374](https://github.com/Salesflare/TheMachine/pull/3374), [#3378](https://github.com/Salesflare/TheMachine/pull/3378))
- To-do chat shows one clear progress indicator while a reply is running ([#3382](https://github.com/Salesflare/TheMachine/pull/3382))
- Calendar, chat, and Talk headers now have a lighter, translucent look ([#3365](https://github.com/Salesflare/TheMachine/pull/3365))

**Fixed**

- Notes to-dos show the full summary and open the complete notes ([#3391](https://github.com/Salesflare/TheMachine/pull/3391))
- To-do actions no longer fail during email imports or other background work ([#3371](https://github.com/Salesflare/TheMachine/pull/3371), [#3373](https://github.com/Salesflare/TheMachine/pull/3373), [#3375](https://github.com/Salesflare/TheMachine/pull/3375))
- The Network view stays available while message history is importing ([#3366](https://github.com/Salesflare/TheMachine/pull/3366))

### December 19, 2026

Released in [release-20261220-0927](https://github.com/Salesflare/TheMachine/releases/tag/release-20261220-0927).

**Added**

- WhatsApp group replies let you mention members, and sending the message tags them ([#3304](https://github.com/Salesflare/TheMachine/pull/3304))
- Delegate an outcome from a goal with “Take care of this” ([#3339](https://github.com/Salesflare/TheMachine/pull/3339))
- Routines can revisit opportunities and decisions when new email changes the picture ([#3342](https://github.com/Salesflare/TheMachine/pull/3342))
- Connected AIs can answer to-do questions and continue work on that same to-do ([#3316](https://github.com/Salesflare/TheMachine/pull/3316))
- The watch answers common list and meeting questions instantly and can add to-dos by voice ([#3336](https://github.com/Salesflare/TheMachine/pull/3336))
- Save a screenshot or file as private background for a to-do ([#3321](https://github.com/Salesflare/TheMachine/pull/3321), [Help](help/ai-connections.md))
- Try next: one feature that fits how you work, at most every three days, at the top of To-dos; off in Settings, General ([#3350](https://github.com/Salesflare/TheMachine/pull/3350))
- Coding chat uploads from other computers are not yet available ([#3334](https://github.com/Salesflare/TheMachine/pull/3334))
- An owner-only, off-by-default experiment lets the watch listen all day ([#3343](https://github.com/Salesflare/TheMachine/pull/3343))

**Improved**

- Improved: a payment, booking, form or calendar, Linear or doc change already done from another to-do shows Already done before you confirm it again ([#3337](https://github.com/Salesflare/TheMachine/pull/3337), [Help](help/do-it.md))
- Improved: see when you already replied to the same email before sending another reply ([#3317](https://github.com/Salesflare/TheMachine/pull/3317), [Help](help/card-chat.md))
- Catch the Zzz has a night sky, glowing Z's and a result card, and fills a phone's screen ([#3306](https://github.com/Salesflare/TheMachine/pull/3306))
- Robot mood illustrations have cleaner, sharper edges ([#3353](https://github.com/Salesflare/TheMachine/pull/3353))
- The desktop box is more see-through over the system blur ([#3335](https://github.com/Salesflare/TheMachine/pull/3335), [#3293](https://github.com/Salesflare/TheMachine/pull/3293))
- Learned skills have clearer names and more useful descriptions of when to use them ([#3338](https://github.com/Salesflare/TheMachine/pull/3338))
- Connected AIs can decline suggestions, undo promise changes, and run prepared to-dos ([#3313](https://github.com/Salesflare/TheMachine/pull/3313))
- Connected AIs keep the requested message in view and can page through long conversations ([#3318](https://github.com/Salesflare/TheMachine/pull/3318))
- Routines notify you once about repeated setup failures and pause until setup returns ([#3322](https://github.com/Salesflare/TheMachine/pull/3322))
- To-do chats show ended runs and their steps even when the Gateway is unavailable ([#3314](https://github.com/Salesflare/TheMachine/pull/3314))
- Page-specific help opens in the Help panel, and the dashboard footer is gone ([#3308](https://github.com/Salesflare/TheMachine/pull/3308))

**Fixed**

- Canceled jobs stop running and stay canceled, even when canceled just after they start ([#3356](https://github.com/Salesflare/TheMachine/pull/3356))
- Holiday snow now falls below folded and scrollable lists ([#3359](https://github.com/Salesflare/TheMachine/pull/3359))
- Tapping Chat near the edge of a to-do button now opens the chat on phones ([#3346](https://github.com/Salesflare/TheMachine/pull/3346))
- Handed-back to-dos have Snooze and the usual action menu again ([#3345](https://github.com/Salesflare/TheMachine/pull/3345))
- Long Claude Code sessions, also ones used through Remote Control, are read as coding chats again ([#3332](https://github.com/Salesflare/TheMachine/pull/3332))
- Connected AIs show recognizable product names instead of confusing connection labels ([#3333](https://github.com/Salesflare/TheMachine/pull/3333))
- To-dos that look done no longer offer the option to add private files ([#3330](https://github.com/Salesflare/TheMachine/pull/3330))
- Prepared web forms can be completed directly, with fewer unnecessary questions ([#3311](https://github.com/Salesflare/TheMachine/pull/3311))
- People lists no longer show a chat service as someone's name ([#3309](https://github.com/Salesflare/TheMachine/pull/3309))

### December 18, 2026

Released in [release-20261219-0343](https://github.com/Salesflare/TheMachine/releases/tag/release-20261219-0343).

**Added**

- A holiday look appears on the dashboard each year from December 14 through January 4 ([#3299](https://github.com/Salesflare/TheMachine/pull/3299))
- Billing controls are coming to Settings on hosted Machines ([#3269](https://github.com/Salesflare/TheMachine/pull/3269))
- Data export and sign-in management are coming to Settings on hosted Machines ([#3268](https://github.com/Salesflare/TheMachine/pull/3268))
- Fleet costs, starting a Fleet, and leaving a Fleet are coming to the Fleet tab on hosted Machines ([#3267](https://github.com/Salesflare/TheMachine/pull/3267), [Help](help/fleet.md))
- Eligible hosted Work Fleets can add The Machine to Slack from Connections; currently enabled for testers ([#3264](https://github.com/Salesflare/TheMachine/pull/3264))

**Improved**

- The Machine in Slack answers from your real to-dos and calendar, and replies to hello and thanks right away ([#3272](https://github.com/Salesflare/TheMachine/pull/3272), [Help](help/slack.md))
- Skills moved from Settings to Learning ([#3300](https://github.com/Salesflare/TheMachine/pull/3300), [Help](help/skills.md))
- To-dos show what you act on and when they came in; the area is under Details, work in progress pulses gently, and long text ends in "…" instead of fading ([#3283](https://github.com/Salesflare/TheMachine/pull/3283), [Help](help/cards.md))
- The dashboard has a still, colorful wash behind its pages, with clearer card edges and a stronger wash on phones ([#3285](https://github.com/Salesflare/TheMachine/pull/3285), [#3296](https://github.com/Salesflare/TheMachine/pull/3296))
- Connected AI message search shows exact matches first and filters by account, participant and dates ([#3229](https://github.com/Salesflare/TheMachine/pull/3229), [Help](help/ai-connections.md))
- Hosted Fleet settings now include security controls, recently removed members, and activity ([#3266](https://github.com/Salesflare/TheMachine/pull/3266))
- Phone pages have consistent space below the top bar ([#3295](https://github.com/Salesflare/TheMachine/pull/3295))
- Coding chats include conversations stored in additional Claude configuration folders ([#3310](https://github.com/Salesflare/TheMachine/pull/3310))
- WhatsApp and Signal group mentions show names instead of IDs ([#3298](https://github.com/Salesflare/TheMachine/pull/3298))
- Linux desktop users can see when updates are ready, and .deb downloads are signed ([#3273](https://github.com/Salesflare/TheMachine/pull/3273))

**Fixed**

- Old emails you archive or move no longer turn into new to-dos ([#3275](https://github.com/Salesflare/TheMachine/pull/3275))
- To-dos made from old emails you archived or moved close by themselves ([#3289](https://github.com/Salesflare/TheMachine/pull/3289))
- A draft is sent from Slack only after Slack showed it to you ([#3276](https://github.com/Salesflare/TheMachine/pull/3276))
- Connected AI email can be undone until it starts and stops if you take away access ([#3239](https://github.com/Salesflare/TheMachine/pull/3239))
- The first tap on Chat opens a to-do chat on phones ([#3303](https://github.com/Salesflare/TheMachine/pull/3303))
- Back buttons stay easy to tap beside long titles on phones ([#3301](https://github.com/Salesflare/TheMachine/pull/3301), [#3307](https://github.com/Salesflare/TheMachine/pull/3307))
- Links in a to-do's text no longer show as raw markup, and the offline notice lines up with the headings ([#3274](https://github.com/Salesflare/TheMachine/pull/3274))
- LinkedIn sequences wait and retry after a Gateway or browser restart instead of pausing ([#3284](https://github.com/Salesflare/TheMachine/pull/3284))

### December 17, 2026

Released in [release-20261218-0444](https://github.com/Salesflare/TheMachine/releases/tag/release-20261218-0444).

**Added**

- New models from your AI plan show up in the model picker by themselves ([#3247](https://github.com/Salesflare/TheMachine/pull/3247))
- LinkedIn sequences, including welcome messages, are on by default; new messages still need approval ([#3223](https://github.com/Salesflare/TheMachine/pull/3223))

**Improved**

- Project boards show booked calls, offer to merge duplicate projects, and keep tiles inside their lanes ([#3236](https://github.com/Salesflare/TheMachine/pull/3236))

**Fixed**

- To-dos that wait for a date come back on that date, and The Machine does the check it promised ([#3246](https://github.com/Salesflare/TheMachine/pull/3246))
- To-dos carry on when their AI provider is overloaded ([#3240](https://github.com/Salesflare/TheMachine/pull/3240))
- Replies stay visible when you reopen a conversation. The to-do shows that your reply was sent, then updates as soon as it knows whether anything is left to do ([#3241](https://github.com/Salesflare/TheMachine/pull/3241))
- Connected AIs report when each draft was sent, keep the sender’s sign-off, and update stale to-do descriptions when rewriting drafts ([#3231](https://github.com/Salesflare/TheMachine/pull/3231))
- LinkedIn messages show attached files and open the conversation in LinkedIn ([#3235](https://github.com/Salesflare/TheMachine/pull/3235))
- LinkedIn sequences show when each person's message will really go out ([#3243](https://github.com/Salesflare/TheMachine/pull/3243))
- LinkedIn sequences no longer leave later messages waiting behind people whose messages cannot yet be sent ([#3216](https://github.com/Salesflare/TheMachine/pull/3216))
- A new mailbox that carries your company's name is marked Work, not Personal ([#3244](https://github.com/Salesflare/TheMachine/pull/3244))
- Filtered delivery reports still count as bounces, so follow-ups can use the working address and its email thread ([#3227](https://github.com/Salesflare/TheMachine/pull/3227))
- The change box on a to-do closes once you press Save changes ([#3221](https://github.com/Salesflare/TheMachine/pull/3221))
- To-dos in connected chats recover Send Undo and report only confirmed delivery outcomes, and to-do results show code without Markdown marks and offer Copy ([#3219](https://github.com/Salesflare/TheMachine/pull/3219))
- A phone notification split over two lines no longer stays below the message it belongs to ([#3233](https://github.com/Salesflare/TheMachine/pull/3233))
- Disconnect and Withdraw reach older Machines even if they cannot remove an excluded site’s history ([#3159](https://github.com/Salesflare/TheMachine/pull/3159))

### December 16, 2026

Released in [release-20261216-2237](https://github.com/Salesflare/TheMachine/releases/tag/release-20261216-2237).

**Added**

- Goals, setup through a connected AI, skills over MCP, the calendar and spoken brief for connected AIs, and LinkedIn reactions are on by default ([#3208](https://github.com/Salesflare/TheMachine/pull/3208))
- Connected AIs can read your meeting notes with Messages on, add people and companies, and match how you write to someone ([#3135](https://github.com/Salesflare/TheMachine/pull/3135))
- To-do cards in connected AI chats load reliably and keep their buttons working during updates ([#3206](https://github.com/Salesflare/TheMachine/pull/3206), [#3173](https://github.com/Salesflare/TheMachine/pull/3173))
- A self-hosted Machine tells you when someone else gets a certificate for its address for AIs ([#3152](https://github.com/Salesflare/TheMachine/pull/3152))

**Improved**

- Conversations can show messages from Android notifications while the full messages are still coming in ([#3178](https://github.com/Salesflare/TheMachine/pull/3178))
- The Inbox's Snoozed, Done and All views moved into a ⋯ menu, so the view row fits on every screen ([#3136](https://github.com/Salesflare/TheMachine/pull/3136))
- Finished reads from connectors your Machine built wait for their usual interval ([#3177](https://github.com/Salesflare/TheMachine/pull/3177))

**Fixed**

- A mail connection that timed out can no longer damage the Machine's database ([#3204](https://github.com/Salesflare/TheMachine/pull/3204))
- LinkedIn sequences send the message after someone accepts ([#3201](https://github.com/Salesflare/TheMachine/pull/3201))
- Replies sent from a to-do's conversation now count toward that to-do ([#3180](https://github.com/Salesflare/TheMachine/pull/3180), [#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- Repeating tasks ticked off in TickTick close their to-do, within a minute or two ([#3202](https://github.com/Salesflare/TheMachine/pull/3202))
- Chats stay in the Inbox when their last to-do is done ([#3189](https://github.com/Salesflare/TheMachine/pull/3189))
- Search works while an Inbox conversation is open, and a snoozed to-do's line says which to-do it is ([#3188](https://github.com/Salesflare/TheMachine/pull/3188), [#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- TickTick syncs tasks both ways, even when its Inbox is empty ([#3194](https://github.com/Salesflare/TheMachine/pull/3194), [#3198](https://github.com/Salesflare/TheMachine/pull/3198))
- Sending a reply starts right away, even when the database is busy ([#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- Connected AI to-do lists show For you before Waiting on others ([#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- To-do sections fold smoothly without shifting the page or showing false checkmarks ([#3209](https://github.com/Salesflare/TheMachine/pull/3209), [#3181](https://github.com/Salesflare/TheMachine/pull/3181), [#3176](https://github.com/Salesflare/TheMachine/pull/3176))
- A new Machine's To-dos page shows only its first look until that is done ([#3184](https://github.com/Salesflare/TheMachine/pull/3184), [#3172](https://github.com/Salesflare/TheMachine/pull/3172))
- Updates on slower Machines no longer fail while the app is starting ([#3205](https://github.com/Salesflare/TheMachine/pull/3205))

### December 15, 2026

Released in [release-20261216-0020](https://github.com/Salesflare/TheMachine/releases/tag/release-20261216-0020).

**Added**

- The desktop app signs in automatically on the computer running your own Machine ([#3143](https://github.com/Salesflare/TheMachine/pull/3143))
- A first install on your own computer opens your dashboard in the browser ([#3138](https://github.com/Salesflare/TheMachine/pull/3138))
- In ChatGPT, a to-do card can send a ready email draft when you press Send, with Undo ([#3133](https://github.com/Salesflare/TheMachine/pull/3133))
- In Claude and ChatGPT, a to-do card can rewrite a ready email draft without sending it ([#3139](https://github.com/Salesflare/TheMachine/pull/3139))
- Replies in Intercom can carry files, such as a PDF a customer asked for ([#3121](https://github.com/Salesflare/TheMachine/pull/3121))
- IMessage on a Mac can appear in your Inbox and to-dos, with replies after approval ([#3048](https://github.com/Salesflare/TheMachine/pull/3048))
- An AI can approve access to a self-hosted Machine with a passkey, from any browser ([#3150](https://github.com/Salesflare/TheMachine/pull/3150))
- Go through adds Not needed, and keyboard controls work throughout ([#3142](https://github.com/Salesflare/TheMachine/pull/3142))
- The installer can use the Claude Code you're already signed in to set up your Machine ([#3097](https://github.com/Salesflare/TheMachine/pull/3097))
- Pair a Machine on your own computer with your account from the terminal ([#3081](https://github.com/Salesflare/TheMachine/pull/3081))
- A connected AI can see how far your Machine's first look has progressed and when to-dos should arrive ([#3066](https://github.com/Salesflare/TheMachine/pull/3066))
- Machines can now be unpaired from the terminal ([#3104](https://github.com/Salesflare/TheMachine/pull/3104))

**Improved**

- LinkedIn sequences can create their own key, offer a message or invite step, and explain skipped steps ([#3131](https://github.com/Salesflare/TheMachine/pull/3131))
- More than three extras over the to-dos fold into one row of names, with the rest under All ([#3140](https://github.com/Salesflare/TheMachine/pull/3140))
- Dates next to snoozed conversations and to-dos read fully in your language ([#3141](https://github.com/Salesflare/TheMachine/pull/3141))
- Without mail or a calendar, the top of To-dos and your connected AI say what to connect ([#3114](https://github.com/Salesflare/TheMachine/pull/3114))
- A link to connect something opens that source's form, including on a Machine you run yourself ([#3083](https://github.com/Salesflare/TheMachine/pull/3083))
- A connected AI's brief says who made each promise, you or the other person ([#3085](https://github.com/Salesflare/TheMachine/pull/3085))
- A connected AI can see settled promises, plus the facts and summary on a person's page ([#3077](https://github.com/Salesflare/TheMachine/pull/3077))
- Connected AIs go through your to-dos one by one, with each draft shown in full ([#3108](https://github.com/Salesflare/TheMachine/pull/3108))
- Fast browser steps wait for pages to finish loading after a click, so slow pages take fewer steps ([#3071](https://github.com/Salesflare/TheMachine/pull/3071))
- Fast browser steps can see options, buttons, and links whose names contain a colon ([#3106](https://github.com/Salesflare/TheMachine/pull/3106))
- Fast browser steps no longer wait 8 seconds when a page redraws a control ([#3110](https://github.com/Salesflare/TheMachine/pull/3110))
- LinkedIn sequences accept short first names like Alex for Alexander, and let you restart someone stopped for another name ([#3134](https://github.com/Salesflare/TheMachine/pull/3134))
- LinkedIn sequence setup shows errors beside the fields that need attention and keeps its controls together ([#3096](https://github.com/Salesflare/TheMachine/pull/3096))
- The top of To-dos is calmer, with each fact once and sections that line up ([#3095](https://github.com/Salesflare/TheMachine/pull/3095))
- To-do cards keep their place, size, and draft while a change is being made ([#3128](https://github.com/Salesflare/TheMachine/pull/3128))
- Open to-do groups no longer show an extra line or inset their cards ([#3132](https://github.com/Salesflare/TheMachine/pull/3132))
- The top of To-dos uses a consistent text size and alignment ([#3054](https://github.com/Salesflare/TheMachine/pull/3054))
- A connected AI's access choice carries over from the free trial without another confirmation ([#3064](https://github.com/Salesflare/TheMachine/pull/3064))

**Fixed**

- The first look shows startup progress and estimates when the first to-dos will be ready ([#3156](https://github.com/Salesflare/TheMachine/pull/3156))
- Buttons pressed while the to-do list moves no longer miss clicks on busy computers ([#3154](https://github.com/Salesflare/TheMachine/pull/3154), [#3147](https://github.com/Salesflare/TheMachine/pull/3147))
- Editing a reply keeps its promised follow-up date when the sent message still promises it ([#3149](https://github.com/Salesflare/TheMachine/pull/3149))
- To-dos no longer show code marks or dates like 2027-02-01 in their text ([#3091](https://github.com/Salesflare/TheMachine/pull/3091))
- A to-do from your promise no longer names the same person twice ([#3090](https://github.com/Salesflare/TheMachine/pull/3090))
- Notes about your own life no longer appear as facts about people you message ([#3061](https://github.com/Salesflare/TheMachine/pull/3061))
- Running the Windows install command again keeps The Machine on signed releases ([#3076](https://github.com/Salesflare/TheMachine/pull/3076))

### December 14, 2026

Released in [release-20261214-2350](https://github.com/Salesflare/TheMachine/releases/tag/release-20261214-2350).

**Added**

- The Machine adds meeting notes with corrected names and facts checked against shared files ([#3051](https://github.com/Salesflare/TheMachine/pull/3051))
- Fireflies meeting notes and transcripts appear alongside other notes in Calendar ([#3052](https://github.com/Salesflare/TheMachine/pull/3052))
- Some to-dos offer a second draft or suggested edits when they fit ([#2972](https://github.com/Salesflare/TheMachine/pull/2972))
- Some to-dos explain a choice and link to an earlier message or learned rule ([#2970](https://github.com/Salesflare/TheMachine/pull/2970))
- To-dos show completion counts and leave the list more smoothly ([#2977](https://github.com/Salesflare/TheMachine/pull/2977))

**Improved**

- Your Machine prepares your highest-ranked to-dos first and gives work you ask for priority ([#2975](https://github.com/Salesflare/TheMachine/pull/2975))
- The dashboard refreshes faster, and to-dos prepare sooner when meaning search is slow ([#2973](https://github.com/Salesflare/TheMachine/pull/2973))
- Slack and Zoom connect directly; Stripe offers updated options, and existing connections keep working ([#3033](https://github.com/Salesflare/TheMachine/pull/3033))
- Self-hosted Machines update overnight on Macs and alert owners when updates fail or fall behind ([#2982](https://github.com/Salesflare/TheMachine/pull/2982))
- Your Machine can find and build on conclusions from earlier AI work ([#2979](https://github.com/Salesflare/TheMachine/pull/2979))
- LinkedIn and X replies from to-dos send faster ([#3038](https://github.com/Salesflare/TheMachine/pull/3038))
- The to-do list has fewer already answered chats, team requests, and unsolicited pitches ([#2985](https://github.com/Salesflare/TheMachine/pull/2985))
- Hosted setup offers included AI first, with personal plans available now or later ([#2995](https://github.com/Salesflare/TheMachine/pull/2995))
- Hosted sign-up offers phone passkeys first and shows other options after cancellation ([#2994](https://github.com/Salesflare/TheMachine/pull/2994))
- Daily to-do celebrations are easier to see, with distinct still pictures for reduced motion ([#3013](https://github.com/Salesflare/TheMachine/pull/3013))
- The Machine for Chrome always blocks pages on your computer or home network ([#3030](https://github.com/Salesflare/TheMachine/pull/3030))
- What's new highlights fewer needless to-dos and a clearer conversation history ([#3010](https://github.com/Salesflare/TheMachine/pull/3010))
- To-do counters and activity details align more evenly at the top of the list ([#3012](https://github.com/Salesflare/TheMachine/pull/3012))

**Fixed**

- The Machine's meeting notes and transcripts include names and numbers checked against shared files ([#3051](https://github.com/Salesflare/TheMachine/pull/3051))
- The recipient line clearly identifies group chats before a message is sent ([#3039](https://github.com/Salesflare/TheMachine/pull/3039))
- Paired Machines guide Google setup, keep saved documents after sign-in failures, and offer pairing again ([#3028](https://github.com/Salesflare/TheMachine/pull/3028))
- Dashboard recovers from stalled phone connections, and queued changes keep moving ([#3002](https://github.com/Salesflare/TheMachine/pull/3002), [#3005](https://github.com/Salesflare/TheMachine/pull/3005))
- Task app date updates no longer repeat snoozes, which now share one chat line ([#2974](https://github.com/Salesflare/TheMachine/pull/2974))
- Graph Timeline shows each message once and identifies who shared it ([#3022](https://github.com/Salesflare/TheMachine/pull/3022))
- Phone notifications can be set up again when their registration is lost ([#3026](https://github.com/Salesflare/TheMachine/pull/3026))
- Sign-in explains when another app's browser won't work and offers a link to copy ([#3000](https://github.com/Salesflare/TheMachine/pull/3000))
- Toasts stay above the footer and bottom bars ([#3049](https://github.com/Salesflare/TheMachine/pull/3049))
- To-dos waiting for the AI stop when their deadline passes ([#3044](https://github.com/Salesflare/TheMachine/pull/3044))
- Inbox Back keeps conversation history after opening a profile ([#3023](https://github.com/Salesflare/TheMachine/pull/3023))
- Confetti uses brighter colors in light mode ([#3009](https://github.com/Salesflare/TheMachine/pull/3009))

## Older weeks

- [Week of December 7, 2026](changelog/2026-12-07.md)
- [Week of November 30, 2026](changelog/2026-11-30.md)
- [Week of November 23, 2026](changelog/2026-11-23.md)
- [Week of November 16, 2026](changelog/2026-11-16.md)
- [Week of November 9, 2026](changelog/2026-11-09.md)
- [Week of November 2, 2026](changelog/2026-11-02.md)
- [Week of October 26, 2026](changelog/2026-10-26.md)
- [Week of October 19, 2026](changelog/2026-10-19.md)
- [Week of October 12, 2026](changelog/2026-10-12.md)
