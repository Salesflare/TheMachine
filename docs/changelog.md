# Changelog

What changed in The Machine, by week: new features, improvements and fixes in the app and on themachine.computer. Newest first. Site and hosted service changes have no public source link.

## Week of December 21, 2026

Talk runs on GPT-Live, so you can cut in any time. Ask me what your accountant asked for: I know who that is.

**Highlights**

- **Talk to me like you’d talk to a person.** Talk now runs on GPT-Live, OpenAI’s newest live voice model. I listen while I speak, so cut in any time and I stop. Stop halfway through a sentence and I wait for the rest. Say “tell Pat Thursday works”: I write it, read it to you, and send it once you say yes. A clear yes also puts a meeting in your calendar. On a Machine we host you need no key, and 60 minutes a month are included. ([#3903](https://github.com/Salesflare/TheMachine/pull/3903), [#3942](https://github.com/Salesflare/TheMachine/pull/3942), [Help](help/talk-live.md))
- **Ask me the way you’d ask a colleague.** “What did my accountant ask for?” I know who that is. Or describe the people you’re after, like “customers in London I haven’t spoken to since summer”. Big mailboxes got much faster: in our test with a million messages, a whole question went from 4 seconds to 0.4. ([#3844](https://github.com/Salesflare/TheMachine/pull/3844), [#3542](https://github.com/Salesflare/TheMachine/pull/3542), [#3944](https://github.com/Salesflare/TheMachine/pull/3944), [#3796](https://github.com/Salesflare/TheMachine/pull/3796), [#3685](https://github.com/Salesflare/TheMachine/pull/3685), [#3665](https://github.com/Salesflare/TheMachine/pull/3665), [Help](help/keyboard.md))
- **Watch me work.** Press Do it and I sit next to your to-do, reading, thinking and typing, with a line that says what I’m on, like “Reading the PDF”. I also start sooner and look several things up at once. ([#3903](https://github.com/Salesflare/TheMachine/pull/3903), [#3893](https://github.com/Salesflare/TheMachine/pull/3893), [#3924](https://github.com/Salesflare/TheMachine/pull/3924), [#3917](https://github.com/Salesflare/TheMachine/pull/3917), [#3915](https://github.com/Salesflare/TheMachine/pull/3915), [Help](help/do-it.md))
- **I live on your wrist now.** The Machine for Wear OS is on Google Play, with a watch face of its own. I wave when you raise your wrist, get busy while I prepare your to-dos and cheer when they’re all done. Your next to-dos, Talk and meeting notes are a tap away. ([#3341](https://github.com/Salesflare/TheMachine/pull/3341), [Help](help/wear-os.md))
- **Say it once, and I keep doing it.** Type “every Wednesday, send me a list of open invoices” in the chat and it becomes a routine. Waiting for someone? Snooze a to-do until they reply. And if a bill suddenly has another bank account, I warn you before you pay. ([#3844](https://github.com/Salesflare/TheMachine/pull/3844), [#3946](https://github.com/Salesflare/TheMachine/pull/3946), [Help](help/routines.md))
- **Chat with me on Telegram.** Give me a bot of my own there and ask me anything, by text, voice or photo. Your to-dos come with the same buttons. ([#3905](https://github.com/Salesflare/TheMachine/pull/3905), [Help](help/telegram.md))

**Also new.** A person’s page lists the documents between you, Projects and Team open about four times faster, and WhatsApp voice notes can show as text. Rankshift and Trakkr connect, and The Machine is in the Microsoft 365 Copilot store.

**Added**

- On a Machine we host, Talk runs on GPT-Live, OpenAI’s live voice model: it listens while it speaks, waits when you pause, and needs no key of your own ([#3903](https://github.com/Salesflare/TheMachine/pull/3903), [Help](help/talk-live.md))
- See the robot at work beside a to-do being prepared, reading, thinking or typing ([#3903](https://github.com/Salesflare/TheMachine/pull/3903), [#3893](https://github.com/Salesflare/TheMachine/pull/3893), [Help](help/do-it.md))
- Snooze a to-do until they reply, and it comes back when their message arrives ([#3946](https://github.com/Salesflare/TheMachine/pull/3946), [Help](help/snooze.md))
- Repeating tasks requested in chat can become routines ([#3844](https://github.com/Salesflare/TheMachine/pull/3844))
- Find people in the Graph by describing them, like “customers in London I haven’t spoken to since summer” ([#3542](https://github.com/Salesflare/TheMachine/pull/3542), [Help](help/graph.md))
- The Machine for Wear OS is on Google Play, with a watch face of its own, Talk, your to-dos and meeting notes ([#3341](https://github.com/Salesflare/TheMachine/pull/3341), [Help](help/wear-os.md))
- Give The Machine a Telegram bot of its own and ask it anything there, also with a photo or a voice message ([#3905](https://github.com/Salesflare/TheMachine/pull/3905), [Help](help/telegram.md))
- People, organizations, and projects can include related files, links, and documents ([#3874](https://github.com/Salesflare/TheMachine/pull/3874))
- A bill that names another bank account than before says so before you pay ([#3946](https://github.com/Salesflare/TheMachine/pull/3946), [Help](help/cards.md))
- On a Machine we host, a yes in Talk also approves a calendar event or a change to a Linear issue ([#3942](https://github.com/Salesflare/TheMachine/pull/3942), [Help](help/talk-live.md))
- Sort and move Inbox conversations by Work or Personal, with the active filter shown ([#3422](https://github.com/Salesflare/TheMachine/pull/3422), [#3415](https://github.com/Salesflare/TheMachine/pull/3415))
- File, move or rename things in Google Drive from a to-do, after your OK ([#3901](https://github.com/Salesflare/TheMachine/pull/3901), [Help](help/google-drive.md))
- Turn on Read photos and voice notes for WhatsApp, and the Inbox shows what a voice note or photo says ([#3665](https://github.com/Salesflare/TheMachine/pull/3665), [#3674](https://github.com/Salesflare/TheMachine/pull/3674), [Help](help/whatsapp.md))
- Chat replies show the message they quote above the reply ([#3434](https://github.com/Salesflare/TheMachine/pull/3434))
- On Included AI too, WhatsApp voice notes can be written out: turn it on under Connections ([#3872](https://github.com/Salesflare/TheMachine/pull/3872), [Help](help/whatsapp.md))
- Connect Rankshift or Trakkr to see how often AI answers name your brand; Search Console works on your own computer ([#3891](https://github.com/Salesflare/TheMachine/pull/3891), [Help](help/rankshift.md))
- Ask in Search about the numbers of your Rankshift or Trakkr connection ([#3891](https://github.com/Salesflare/TheMachine/pull/3891))
- The Machine is in the Microsoft 365 Copilot agent store, so you can ask Copilot about your to-dos ([#3220](https://github.com/Salesflare/TheMachine/pull/3220), [Help](help/ai-connections.md))
- Messenger and Instagram messages your Android phone shows are matched to the person who wrote them ([#3844](https://github.com/Salesflare/TheMachine/pull/3844), [Help](help/android.md))
- In a Work Fleet, a line says when a teammate just emailed or met the client you’re writing to ([#3542](https://github.com/Salesflare/TheMachine/pull/3542), [Help](help/team-graph.md))
- On your own computer, invite guests to a calendar event from a to-do, and see each one before you approve ([#3942](https://github.com/Salesflare/TheMachine/pull/3942), [Help](help/google-calendar.md))
- On your own computer, The Machine can read your Google Docs with the Google sign-in you already have ([#3935](https://github.com/Salesflare/TheMachine/pull/3935), [Help](help/docs.md))
- On your own computer, sign in with your paid ChatGPT plan for The Machine itself, so answers come sooner ([#3903](https://github.com/Salesflare/TheMachine/pull/3903), [Help](help/model.md))
- On your own computer, a to-do can also change events in your other Google calendars, after your OK ([#3901](https://github.com/Salesflare/TheMachine/pull/3901))
- On your own computer, The Machine can work without OpenClaw: one command brings your AI along ([#3895](https://github.com/Salesflare/TheMachine/pull/3895), [Help](help/without-openclaw.md))
- The Linux desktop app also offers to record a Zoom meeting that someone else hosts ([#3440](https://github.com/Salesflare/TheMachine/pull/3440), [Help](help/desktop-app.md))

**Improved**

- Ask Search “what did my accountant ask for?”: it knows who someone is to you ([#3844](https://github.com/Salesflare/TheMachine/pull/3844), [Help](help/people.md))
- Search and large mailboxes work faster with lots of data ([#3844](https://github.com/Salesflare/TheMachine/pull/3844), [#3796](https://github.com/Salesflare/TheMachine/pull/3796), [#3685](https://github.com/Salesflare/TheMachine/pull/3685), [#3665](https://github.com/Salesflare/TheMachine/pull/3665))
- Search shows word matches right away, and a whole question finds messages much faster ([#3944](https://github.com/Salesflare/TheMachine/pull/3944))
- Do it starts faster and has looked most things up before it begins, so it needs fewer rounds ([#3924](https://github.com/Salesflare/TheMachine/pull/3924), [#3917](https://github.com/Salesflare/TheMachine/pull/3917), [Help](help/do-it.md))
- To-do lists load faster, even with large mailboxes ([#3884](https://github.com/Salesflare/TheMachine/pull/3884), [#3882](https://github.com/Salesflare/TheMachine/pull/3882))
- People, Projects, and Team pages open faster with lots of information ([#3877](https://github.com/Salesflare/TheMachine/pull/3877), [#3874](https://github.com/Salesflare/TheMachine/pull/3874), [#3872](https://github.com/Salesflare/TheMachine/pull/3872), [#3862](https://github.com/Salesflare/TheMachine/pull/3862))
- When ChatGPT or Claude needs you to sign in again, you do it right in the app ([#3935](https://github.com/Salesflare/TheMachine/pull/3935), [Help](help/model.md))
- To-dos are easier to scan on phones and computers ([#3922](https://github.com/Salesflare/TheMachine/pull/3922))
- Do it checks your calendar for dates mentioned in messages ([#3699](https://github.com/Salesflare/TheMachine/pull/3699))
- Completed-looking to-dos stay reopenable for a day before closing automatically ([#3885](https://github.com/Salesflare/TheMachine/pull/3885))
- Results use your language, even with smaller AI models or messages in another language ([#3901](https://github.com/Salesflare/TheMachine/pull/3901))
- Meeting briefings get priority so they can arrive before the meeting ([#3924](https://github.com/Salesflare/TheMachine/pull/3924))
- WhatsApp HD photos and videos appear at full quality, with replies and captions in place ([#3933](https://github.com/Salesflare/TheMachine/pull/3933))
- Reviews catch more missing or changed details in to-dos ([#3884](https://github.com/Salesflare/TheMachine/pull/3884))
- Google sign-in reconnects automatically across your computer, phone, and desktop app ([#3895](https://github.com/Salesflare/TheMachine/pull/3895))
- Routines start sooner, run on time during reviews, and respond to failed GitHub checks ([#3905](https://github.com/Salesflare/TheMachine/pull/3905), [#3903](https://github.com/Salesflare/TheMachine/pull/3903))
- Unnamed chats show who’s in them, and WhatsApp polls show what was voted for ([#3935](https://github.com/Salesflare/TheMachine/pull/3935))
- Your draft shows right away, while Slack is still being checked ([#3574](https://github.com/Salesflare/TheMachine/pull/3574))
- Ask answers questions about a person faster ([#3945](https://github.com/Salesflare/TheMachine/pull/3945))
- A to-do’s chat opens faster ([#3933](https://github.com/Salesflare/TheMachine/pull/3933))
- Ask gives shorter plans and never leaves an answer blank ([#3946](https://github.com/Salesflare/TheMachine/pull/3946))
- Shared documents appear before personal notes in meaning-based results ([#3945](https://github.com/Salesflare/TheMachine/pull/3945))
- Browser history searches rank results from the pages you visited ([#3944](https://github.com/Salesflare/TheMachine/pull/3944))
- Talk understands “tomorrow” as the next day and accepts approval only for the question asked ([#3935](https://github.com/Salesflare/TheMachine/pull/3935))
- Splitting or rejoining a project shows the change right away ([#3933](https://github.com/Salesflare/TheMachine/pull/3933))
- Running to-dos receive every new message in order, with its reply and files ([#3928](https://github.com/Salesflare/TheMachine/pull/3928))
- Meeting briefings keep their content when messages arrive and leave personal to-dos out ([#3925](https://github.com/Salesflare/TheMachine/pull/3925), [#3928](https://github.com/Salesflare/TheMachine/pull/3928))
- Answers follow the language used in writing notes, even when the dashboard uses another language ([#3922](https://github.com/Salesflare/TheMachine/pull/3922))
- Do it takes fewer turns, and a finished run closes at once ([#3915](https://github.com/Salesflare/TheMachine/pull/3915), [Help](help/do-it.md))
- AI settings make sign-in and usage limits clearer, and keep selected tabs visible ([#3913](https://github.com/Salesflare/TheMachine/pull/3913), [#3911](https://github.com/Salesflare/TheMachine/pull/3911), [#3909](https://github.com/Salesflare/TheMachine/pull/3909))
- To-do status answers and conversation reviews get answers faster ([#3911](https://github.com/Salesflare/TheMachine/pull/3911), [#3909](https://github.com/Salesflare/TheMachine/pull/3909), [#3893](https://github.com/Salesflare/TheMachine/pull/3893))
- Google access recovery gives one clear reconnect request and retries automatically ([#3901](https://github.com/Salesflare/TheMachine/pull/3901))
- The Team view loads faster ([#3893](https://github.com/Salesflare/TheMachine/pull/3893))
- Deleting or excluding messages and permanently deleted mail no longer slows the app ([#3895](https://github.com/Salesflare/TheMachine/pull/3895), [#3893](https://github.com/Salesflare/TheMachine/pull/3893))
- New messages are sorted by who acts next, with one look back at what nobody answered ([#3879](https://github.com/Salesflare/TheMachine/pull/3879), [#3717](https://github.com/Salesflare/TheMachine/pull/3717))
- Support conversations, cards and stories assigned to you become to-dos more often ([#3870](https://github.com/Salesflare/TheMachine/pull/3870), [#3867](https://github.com/Salesflare/TheMachine/pull/3867))
- Shared email threads load faster when new messages arrive ([#3888](https://github.com/Salesflare/TheMachine/pull/3888))
- Chats, actions, and reviews wait for an AI switch instead of failing ([#3888](https://github.com/Salesflare/TheMachine/pull/3888))
- Long to-do lists stay responsive as they grow ([#3699](https://github.com/Salesflare/TheMachine/pull/3699), [#3685](https://github.com/Salesflare/TheMachine/pull/3685))
- Do it can find private calendar events even without their titles ([#3796](https://github.com/Salesflare/TheMachine/pull/3796))
- The app says when your own AI takes over from Included AI ([#3844](https://github.com/Salesflare/TheMachine/pull/3844))
- The Linux app saves its offline copy again ([#3717](https://github.com/Salesflare/TheMachine/pull/3717))
- Do it can search and read websites faster, and starts with the newest message in long threads ([#3614](https://github.com/Salesflare/TheMachine/pull/3614), [#3542](https://github.com/Salesflare/TheMachine/pull/3542))
- The search in email files no longer holds up the start of Do it ([#3614](https://github.com/Salesflare/TheMachine/pull/3614))
- Hosted setup makes the next step clearer when AI or mail is missing ([#3464](https://github.com/Salesflare/TheMachine/pull/3464))
- To-do navigation keeps your place, with larger, easier-to-tap buttons ([#3514](https://github.com/Salesflare/TheMachine/pull/3514))
- Pages and settings use a more consistent layout ([#3514](https://github.com/Salesflare/TheMachine/pull/3514))
- Mails with very long words or wide gaps are read faster ([#3602](https://github.com/Salesflare/TheMachine/pull/3602), [#3614](https://github.com/Salesflare/TheMachine/pull/3614))
- Calendar meeting rows open meeting details, while their to-do pills open the to-do ([#3433](https://github.com/Salesflare/TheMachine/pull/3433))
- Chat sends recover from refusals, unblock other chats, and explain when the Mac was offline ([#3449](https://github.com/Salesflare/TheMachine/pull/3449))
- Dashboard actions respond faster after updates on larger Machines ([#3441](https://github.com/Salesflare/TheMachine/pull/3441))
- ChatGPT, Claude, and Le Chat use their official marks in settings ([#3446](https://github.com/Salesflare/TheMachine/pull/3446))
- Chat conversations have clearer spacing and message times that fit neatly in bubbles ([#3431](https://github.com/Salesflare/TheMachine/pull/3431))

**Fixed**

- Clicks no longer get lost while the to-do list refreshes ([#3911](https://github.com/Salesflare/TheMachine/pull/3911))
- To-dos no longer close too early when a message only appears handled ([#3901](https://github.com/Salesflare/TheMachine/pull/3901))
- To-dos stay open until all work is done, and unrelated updates no longer close them ([#3854](https://github.com/Salesflare/TheMachine/pull/3854))
- Ready drafts stay intact when a to-do changes, including when several are ready ([#3922](https://github.com/Salesflare/TheMachine/pull/3922))
- WhatsApp messages received late no longer go missing from the Inbox ([#3429](https://github.com/Salesflare/TheMachine/pull/3429))
- Slack forwards, app posts, and shared files now include their message content ([#3474](https://github.com/Salesflare/TheMachine/pull/3474))
- Teams, IMAP, and Intercom no longer skip older messages when catching up ([#3481](https://github.com/Salesflare/TheMachine/pull/3481))
- To-dos paused by an Included AI limit resume automatically when access returns ([#3913](https://github.com/Salesflare/TheMachine/pull/3913))
- Deleted calendar events stay deleted when older answers arrive ([#3685](https://github.com/Salesflare/TheMachine/pull/3685))
- On iPhone, sharing a few things in a row to The Machine keeps all of them ([#3451](https://github.com/Salesflare/TheMachine/pull/3451))
- New event has its Notes box again, and Done on several Inbox conversations in a row all count ([#3466](https://github.com/Salesflare/TheMachine/pull/3466))
- Talk replies stay in order and Talk remains available after restarts ([#3915](https://github.com/Salesflare/TheMachine/pull/3915), [#3909](https://github.com/Salesflare/TheMachine/pull/3909))
- Text you typed in one chat no longer turns up in another one ([#3472](https://github.com/Salesflare/TheMachine/pull/3472))
- A recording from the watch is written down only once ([#3913](https://github.com/Salesflare/TheMachine/pull/3913))
- Calls no longer appear twice after reinstalling the phone app ([#3935](https://github.com/Salesflare/TheMachine/pull/3935))
- Ask holds back bank account numbers from messages that say they changed ([#3939](https://github.com/Salesflare/TheMachine/pull/3939))
- Clicks inside embedded forms no longer repeat after a delay ([#3931](https://github.com/Salesflare/TheMachine/pull/3931))
- A preference for one to-do no longer becomes a rule for every to-do ([#3922](https://github.com/Salesflare/TheMachine/pull/3922))
- Planned steps no longer appear completed ([#3917](https://github.com/Salesflare/TheMachine/pull/3917))
- Briefing labels in French and Chinese no longer appear fully bold ([#3925](https://github.com/Salesflare/TheMachine/pull/3925))
- A to-do marked done while still open is returned to the open list ([#3891](https://github.com/Salesflare/TheMachine/pull/3891))
- Settings no longer show a ChatGPT sign-in or plan when Included AI is in use ([#3890](https://github.com/Salesflare/TheMachine/pull/3890))
- A promise is only marked kept by a later message ([#3882](https://github.com/Salesflare/TheMachine/pull/3882))
- Removing a connection opens the correct account details ([#3882](https://github.com/Salesflare/TheMachine/pull/3882))
- Reconnecting an account no longer imports recent messages a second time ([#3867](https://github.com/Salesflare/TheMachine/pull/3867))
- Text entered on a page stays there while the rest of the task loads ([#3874](https://github.com/Salesflare/TheMachine/pull/3874))
- The Machine for Edge says Edge, not Chrome, in its button and settings ([#3838](https://github.com/Salesflare/TheMachine/pull/3838))
- Usage-limit messages are given only once ([#3854](https://github.com/Salesflare/TheMachine/pull/3854))
- An answer that was cut off no longer leaves the page stuck loading ([#3717](https://github.com/Salesflare/TheMachine/pull/3717))
- The desktop app no longer updates itself while recording a meeting ([#3486](https://github.com/Salesflare/TheMachine/pull/3486))
- Sending a recording again no longer duplicates its transcript or notes ([#3485](https://github.com/Salesflare/TheMachine/pull/3485))
- Unchanged calendar events no longer appear as new ([#3482](https://github.com/Salesflare/TheMachine/pull/3482))
- Intercom replies promising follow-up no longer close the to-do ([#3475](https://github.com/Salesflare/TheMachine/pull/3475))
- Organizations with names in different writing systems are recognized separately ([#3473](https://github.com/Salesflare/TheMachine/pull/3473))
- A person's page no longer closes the field you're editing, and an update never cuts off Talk or a recording ([#3467](https://github.com/Salesflare/TheMachine/pull/3467))
- On your own computer, a system upgrade to a newer Python no longer stops The Machine ([#3461](https://github.com/Salesflare/TheMachine/pull/3461))
- Email sending handles large Outlook attachments and stops safely when a recipient is refused ([#3450](https://github.com/Salesflare/TheMachine/pull/3450))
- Voice input settings no longer stay stuck on Loading ([#3447](https://github.com/Salesflare/TheMachine/pull/3447))
- Recordings match the right meeting even when your calendar has a personal block at the same time ([#3442](https://github.com/Salesflare/TheMachine/pull/3442))
- Reopened to-dos notify you when their run gets stuck ([#3438](https://github.com/Salesflare/TheMachine/pull/3438))
- Sending a follow-up no longer errors if its review closes while sending ([#3436](https://github.com/Salesflare/TheMachine/pull/3436))
- Done and Snooze work for IMAP and Outlook mail without endless retries ([#3419](https://github.com/Salesflare/TheMachine/pull/3419))
- AI setup distinguishes key problems from checks that need to retry ([#3413](https://github.com/Salesflare/TheMachine/pull/3413))
- Recurring suggestions focus on tasks the owner actually does ([#3407](https://github.com/Salesflare/TheMachine/pull/3407))
- To-do check details can be closed while a check is running ([#3406](https://github.com/Salesflare/TheMachine/pull/3406))
- Leaving a Work Fleet no longer removes another company's accounts or messages ([#3460](https://github.com/Salesflare/TheMachine/pull/3460))
- Work Fleets only share their own company's connections and information ([#3457](https://github.com/Salesflare/TheMachine/pull/3457))
- Renaming a project to a name already in use no longer combines or deletes projects ([#3452](https://github.com/Salesflare/TheMachine/pull/3452))
- Private threads stay private during sharing, even without a matching Graph record ([#3884](https://github.com/Salesflare/TheMachine/pull/3884), [#3874](https://github.com/Salesflare/TheMachine/pull/3874))
- Telegram sends only the draft shown with the message ([#3736](https://github.com/Salesflare/TheMachine/pull/3736))
- Sensitive browser actions only happen on pages the to-do has just checked ([#3917](https://github.com/Salesflare/TheMachine/pull/3917))
- Approved final steps are no longer repeated after an interrupted run ([#3939](https://github.com/Salesflare/TheMachine/pull/3939))
- Digests are retried after delivery fails, without being sent twice ([#3465](https://github.com/Salesflare/TheMachine/pull/3465))
- Pages can still be created when the AI returns a slightly malformed block ([#3398](https://github.com/Salesflare/TheMachine/pull/3398))
- Canceling a Pages block edit restores the original list ([#3402](https://github.com/Salesflare/TheMachine/pull/3402))
- Mail history imports no longer stall on deeply nested messages ([#3421](https://github.com/Salesflare/TheMachine/pull/3421))
- Do it no longer saves links to files that were never created ([#3736](https://github.com/Salesflare/TheMachine/pull/3736))
- A broken custom connector no longer prevents the dashboard from opening ([#3699](https://github.com/Salesflare/TheMachine/pull/3699))
- Stopped runs no longer show pages they opened as unresponsive ([#3931](https://github.com/Salesflare/TheMachine/pull/3931))
- The Machine's own Telegram notices no longer appear as to-do evidence ([#3423](https://github.com/Salesflare/TheMachine/pull/3423))

### December 27, 2026

Released in [release-20261227-2039](https://github.com/Salesflare/TheMachine/releases/tag/release-20261227-2039).

### December 26, 2026

Released in [release-20261226-1957](https://github.com/Salesflare/TheMachine/releases/tag/release-20261226-1957).

### December 25, 2026

Released in [release-20261226-0518](https://github.com/Salesflare/TheMachine/releases/tag/release-20261226-0518).

### December 24, 2026

Released in [release-20261224-2218](https://github.com/Salesflare/TheMachine/releases/tag/release-20261224-2218).

### December 23, 2026

Released in [release-20261223-2319](https://github.com/Salesflare/TheMachine/releases/tag/release-20261223-2319).

### December 22, 2026

Released in [release-20261222-2251](https://github.com/Salesflare/TheMachine/releases/tag/release-20261222-2251).

### December 21, 2026

Released in [release-20261222-0545](https://github.com/Salesflare/TheMachine/releases/tag/release-20261222-0545).

## Week of December 14, 2026

Your to-dos show up inside ChatGPT and Claude. A holiday look brings snow and a Santa hat until January 4.

**Highlights**

- **Find me inside ChatGPT and Claude.** Ask either one what needs you today, and your to-dos show up right in the chat. Press Do it, mark one done or have a draft rewritten there. In ChatGPT you can press Send too, with Undo. ([#3206](https://github.com/Salesflare/TheMachine/pull/3206), [#3133](https://github.com/Salesflare/TheMachine/pull/3133), [#3139](https://github.com/Salesflare/TheMachine/pull/3139), [Help](help/ai-connections.md))
- **I dressed up for the holidays.** Until January 4, snow falls on the dashboard and I wear a Santa hat. Not in the mood? Turn it off in Settings, This device. ([#3299](https://github.com/Salesflare/TheMachine/pull/3299), [Help](help/dashboard.md))
- **Tell me what you’re working toward.** Give me a goal, or confirm one I found, and to-dos that help you get there show up sooner. ([#3208](https://github.com/Salesflare/TheMachine/pull/3208))
- **I write my own meeting notes.** After a meeting with notes or a transcript I add notes of my own, with names corrected and facts checked against the files you shared. ([#3051](https://github.com/Salesflare/TheMachine/pull/3051), [Help](help/calendar.md))
- **Take my skills with you.** Eight ready-made skills, like Never miss a follow-up, come with me in ChatGPT and Claude, and are on ClawHub for OpenClaw.

**Also new.** A still wash of color sits behind the app, WhatsApp group replies can mention people, and LinkedIn invites and follow-ups go out as a sequence you approve first. The Machine is in Microsoft’s store for Edge add-ons too.

**Added**

- Your to-dos show as cards in Claude and ChatGPT, with Do it, done and undo right in the chat ([#3206](https://github.com/Salesflare/TheMachine/pull/3206), [Help](help/ai-connections.md))
- A holiday look appears on the dashboard each year from December 14 through January 4 ([#3299](https://github.com/Salesflare/TheMachine/pull/3299))
- Tell The Machine your goals, or confirm one it found, and to-dos that help show up sooner ([#3208](https://github.com/Salesflare/TheMachine/pull/3208))
- The Machine adds meeting notes with corrected names and facts checked against shared files ([#3051](https://github.com/Salesflare/TheMachine/pull/3051))
- In ChatGPT, a to-do card can send a ready email draft when you press Send, with Undo ([#3133](https://github.com/Salesflare/TheMachine/pull/3133))
- In Claude and ChatGPT, a to-do card can rewrite a ready email draft without sending it ([#3139](https://github.com/Salesflare/TheMachine/pull/3139))
- WhatsApp group replies let you mention members, and sending the message tags them ([#3304](https://github.com/Salesflare/TheMachine/pull/3304))
- Set up LinkedIn invites and follow-ups as a sequence; nothing goes out before you approve it ([#3223](https://github.com/Salesflare/TheMachine/pull/3223), [Help](help/linkedin.md))
- React to LinkedIn messages with an emoji, right from The Machine ([#3208](https://github.com/Salesflare/TheMachine/pull/3208), [Help](help/linkedin.md))
- Some to-dos offer a second draft or suggested edits when they fit ([#2972](https://github.com/Salesflare/TheMachine/pull/2972))
- Say “read me my brief” to your connected AI to hear your morning summary ([#3208](https://github.com/Salesflare/TheMachine/pull/3208), [Help](help/ai-connections.md))
- Ask your connected AI what’s on your calendar and who you’re meeting ([#3208](https://github.com/Salesflare/TheMachine/pull/3208), [Help](help/ai-connections.md))
- Eight ready-made skills, like Never miss a follow-up, come with The Machine in ChatGPT and are on ClawHub for OpenClaw
- Try next: one feature that fits how you work, at most every three days, at the top of To-dos; off in Settings, General ([#3350](https://github.com/Salesflare/TheMachine/pull/3350))
- Replies in Intercom can carry files, such as a PDF a customer asked for ([#3121](https://github.com/Salesflare/TheMachine/pull/3121))
- Fireflies meeting notes and transcripts appear alongside other notes in Calendar ([#3052](https://github.com/Salesflare/TheMachine/pull/3052))
- IMessage on a Mac can appear in your Inbox and to-dos, with replies after approval ([#3048](https://github.com/Salesflare/TheMachine/pull/3048))
- Add The Machine to Le Chat from Settings, Apps ([#3372](https://github.com/Salesflare/TheMachine/pull/3372), [Help](help/mistral.md))
- Save a screenshot or file as private background for a to-do ([#3321](https://github.com/Salesflare/TheMachine/pull/3321), [Help](help/ai-connections.md))
- Go through adds Not needed, and keyboard controls work throughout ([#3142](https://github.com/Salesflare/TheMachine/pull/3142))
- Delegate an outcome from a goal with “Take care of this” ([#3339](https://github.com/Salesflare/TheMachine/pull/3339))
- Connected AIs can answer to-do questions and continue work on that same to-do ([#3316](https://github.com/Salesflare/TheMachine/pull/3316))
- On a Machine we host, your plan and billing are in Settings, Account ([#3269](https://github.com/Salesflare/TheMachine/pull/3269))
- On a Machine we host, export everything and manage how you sign in from Settings ([#3268](https://github.com/Salesflare/TheMachine/pull/3268))
- On a Machine we host, see what a Fleet costs, start one or leave one in the Fleet tab ([#3267](https://github.com/Salesflare/TheMachine/pull/3267), [Help](help/fleet.md))
- The Machine’s skills are in Claude’s directory as one plugin, for the Claude apps and Claude Code
- The Machine for Edge is in Microsoft’s store for Edge add-ons ([Help](help/browser.md))
- The Machine is in the integration directories of Notion and Shortcut
- New models from your AI plan show up in the model picker by themselves ([#3247](https://github.com/Salesflare/TheMachine/pull/3247))
- Ask your connected AI what’s connected, or for a link to add a source ([#3208](https://github.com/Salesflare/TheMachine/pull/3208), [Help](help/ai-connections.md))
- Connected AIs can read your meeting notes with Messages on, add people and companies, and match how you write to someone ([#3135](https://github.com/Salesflare/TheMachine/pull/3135))
- To-do cards in connected AI chats load reliably and keep their buttons working during updates ([#3206](https://github.com/Salesflare/TheMachine/pull/3206), [#3173](https://github.com/Salesflare/TheMachine/pull/3173))
- A self-hosted Machine tells you when someone else gets a certificate for its address for AIs ([#3152](https://github.com/Salesflare/TheMachine/pull/3152))
- The desktop app signs in automatically on the computer running your own Machine ([#3143](https://github.com/Salesflare/TheMachine/pull/3143))
- A first install on your own computer opens your dashboard in the browser ([#3138](https://github.com/Salesflare/TheMachine/pull/3138))
- An AI can approve access to a self-hosted Machine with a passkey, from any browser ([#3150](https://github.com/Salesflare/TheMachine/pull/3150))
- The installer can use the Claude Code you're already signed in to set up your Machine ([#3097](https://github.com/Salesflare/TheMachine/pull/3097))
- Pair a Machine on your own computer with your account from the terminal ([#3081](https://github.com/Salesflare/TheMachine/pull/3081))
- A connected AI can see how far your Machine's first look has progressed and when to-dos should arrive ([#3066](https://github.com/Salesflare/TheMachine/pull/3066))
- Machines can now be unpaired from the terminal ([#3104](https://github.com/Salesflare/TheMachine/pull/3104))
- Some to-dos explain a choice and link to an earlier message or learned rule ([#2970](https://github.com/Salesflare/TheMachine/pull/2970))
- To-dos show completion counts and leave the list more smoothly ([#2977](https://github.com/Salesflare/TheMachine/pull/2977))

**Improved**

- The dashboard has a still, colorful wash behind its pages, with clearer card edges and a stronger wash on phones ([#3285](https://github.com/Salesflare/TheMachine/pull/3285), [#3296](https://github.com/Salesflare/TheMachine/pull/3296))
- The to-do list has fewer already answered chats, team requests, and unsolicited pitches ([#2985](https://github.com/Salesflare/TheMachine/pull/2985))
- A payment, booking or event already done from another to-do shows Already done before you confirm it again ([#3337](https://github.com/Salesflare/TheMachine/pull/3337), [Help](help/do-it.md))
- See when you already replied to the same email before you send another reply ([#3317](https://github.com/Salesflare/TheMachine/pull/3317), [Help](help/card-chat.md))
- To-dos show what you act on and when they came in; the area is under Details, work in progress pulses gently, and long text ends in "…" instead of fading ([#3283](https://github.com/Salesflare/TheMachine/pull/3283), [Help](help/cards.md))
- The dashboard refreshes faster, and to-dos prepare sooner when meaning search is slow ([#2973](https://github.com/Salesflare/TheMachine/pull/2973))
- Your Machine prepares your highest-ranked to-dos first and gives work you ask for priority ([#2975](https://github.com/Salesflare/TheMachine/pull/2975))
- LinkedIn and X replies from to-dos send faster ([#3038](https://github.com/Salesflare/TheMachine/pull/3038))
- Take care of this follows a goal across enabled channels on the same side ([#3374](https://github.com/Salesflare/TheMachine/pull/3374), [#3378](https://github.com/Salesflare/TheMachine/pull/3378))
- The top of To-dos is calmer, with each fact once and sections that line up ([#3095](https://github.com/Salesflare/TheMachine/pull/3095))
- Project boards show booked calls, offer to merge duplicate projects, and keep tiles inside their lanes ([#3236](https://github.com/Salesflare/TheMachine/pull/3236))
- Phone pages have consistent space below the top bar ([#3295](https://github.com/Salesflare/TheMachine/pull/3295))
- To-do chat shows one clear progress indicator while a reply is running ([#3382](https://github.com/Salesflare/TheMachine/pull/3382))
- Calendar, chat, and Talk headers now have a lighter, translucent look ([#3365](https://github.com/Salesflare/TheMachine/pull/3365))
- Catch the Zzz has a night sky, glowing Z's and a result card, and fills a phone's screen ([#3306](https://github.com/Salesflare/TheMachine/pull/3306))
- Robot mood illustrations have cleaner, sharper edges ([#3353](https://github.com/Salesflare/TheMachine/pull/3353))
- The desktop box is more see-through over the system blur ([#3335](https://github.com/Salesflare/TheMachine/pull/3335), [#3293](https://github.com/Salesflare/TheMachine/pull/3293))
- Learned skills have clearer names and more useful descriptions of when to use them ([#3338](https://github.com/Salesflare/TheMachine/pull/3338))
- Connected AIs can decline suggestions, undo promise changes, and run prepared to-dos ([#3313](https://github.com/Salesflare/TheMachine/pull/3313))
- Connected AIs keep the requested message in view and can page through long conversations ([#3318](https://github.com/Salesflare/TheMachine/pull/3318))
- Routines notify you once about repeated setup failures and pause until setup returns ([#3322](https://github.com/Salesflare/TheMachine/pull/3322))
- To-do chats show ended runs and their steps even when the Gateway is unavailable ([#3314](https://github.com/Salesflare/TheMachine/pull/3314))
- Page-specific help opens in the Help panel, and the dashboard footer is gone ([#3308](https://github.com/Salesflare/TheMachine/pull/3308))
- Skills moved from Settings to Learning ([#3300](https://github.com/Salesflare/TheMachine/pull/3300), [Help](help/skills.md))
- Connected AI message search shows exact matches first and filters by account, participant and dates ([#3229](https://github.com/Salesflare/TheMachine/pull/3229), [Help](help/ai-connections.md))
- Hosted Fleet settings now include security controls, recently removed members, and activity ([#3266](https://github.com/Salesflare/TheMachine/pull/3266))
- WhatsApp and Signal group mentions show names instead of IDs ([#3298](https://github.com/Salesflare/TheMachine/pull/3298))
- Linux desktop users can see when updates are ready, and .deb downloads are signed ([#3273](https://github.com/Salesflare/TheMachine/pull/3273))
- Conversations can show messages from Android notifications while the full messages are still coming in ([#3178](https://github.com/Salesflare/TheMachine/pull/3178))
- The Inbox's Snoozed, Done and All views moved into a ⋯ menu, so the view row fits on every screen ([#3136](https://github.com/Salesflare/TheMachine/pull/3136))
- Finished reads from connectors your Machine built wait for their usual interval ([#3177](https://github.com/Salesflare/TheMachine/pull/3177))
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
- To-do cards keep their place, size, and draft while a change is being made ([#3128](https://github.com/Salesflare/TheMachine/pull/3128))
- Open to-do groups no longer show an extra line or inset their cards ([#3132](https://github.com/Salesflare/TheMachine/pull/3132))
- The top of To-dos uses a consistent text size and alignment ([#3054](https://github.com/Salesflare/TheMachine/pull/3054))
- A connected AI's access choice carries over from the free trial without another confirmation ([#3064](https://github.com/Salesflare/TheMachine/pull/3064))
- Slack and Zoom connect directly; Stripe offers updated options, and existing connections keep working ([#3033](https://github.com/Salesflare/TheMachine/pull/3033))
- Self-hosted Machines update overnight on Macs and alert owners when updates fail or fall behind ([#2982](https://github.com/Salesflare/TheMachine/pull/2982))
- Your Machine can find and build on conclusions from earlier AI work ([#2979](https://github.com/Salesflare/TheMachine/pull/2979))
- Hosted setup offers included AI first, with personal plans available now or later ([#2995](https://github.com/Salesflare/TheMachine/pull/2995))
- Hosted sign-up offers phone passkeys first and shows other options after cancellation ([#2994](https://github.com/Salesflare/TheMachine/pull/2994))
- Daily to-do celebrations are easier to see, with distinct still pictures for reduced motion ([#3013](https://github.com/Salesflare/TheMachine/pull/3013))
- The Machine for Chrome always blocks pages on your computer or home network ([#3030](https://github.com/Salesflare/TheMachine/pull/3030))
- What's new highlights fewer needless to-dos and a clearer conversation history ([#3010](https://github.com/Salesflare/TheMachine/pull/3010))
- To-do counters and activity details align more evenly at the top of the list ([#3012](https://github.com/Salesflare/TheMachine/pull/3012))

**Fixed**

- Sending a reply starts right away, even when the database is busy ([#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- To-dos that wait for a date come back on that date, and The Machine does the check it promised ([#3246](https://github.com/Salesflare/TheMachine/pull/3246))
- Old emails you archive or move no longer turn into new to-dos ([#3275](https://github.com/Salesflare/TheMachine/pull/3275))
- Replies stay visible when you reopen a conversation. The to-do shows that your reply was sent, then updates as soon as it knows whether anything is left to do ([#3241](https://github.com/Salesflare/TheMachine/pull/3241))
- The first tap on Chat opens a to-do chat on phones ([#3303](https://github.com/Salesflare/TheMachine/pull/3303))
- Chats stay in the Inbox when their last to-do is done ([#3189](https://github.com/Salesflare/TheMachine/pull/3189))
- To-dos carry on when their AI provider is overloaded ([#3240](https://github.com/Salesflare/TheMachine/pull/3240))
- Prepared web forms can be completed directly, with fewer unnecessary questions ([#3311](https://github.com/Salesflare/TheMachine/pull/3311))
- Notes to-dos show the full summary and open the complete notes ([#3391](https://github.com/Salesflare/TheMachine/pull/3391))
- Search works while an Inbox conversation is open, and a snoozed to-do's line says which to-do it is ([#3188](https://github.com/Salesflare/TheMachine/pull/3188), [#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- To-do actions no longer fail during email imports or other background work ([#3371](https://github.com/Salesflare/TheMachine/pull/3371), [#3373](https://github.com/Salesflare/TheMachine/pull/3373), [#3375](https://github.com/Salesflare/TheMachine/pull/3375))
- The Network view stays available while message history is importing ([#3366](https://github.com/Salesflare/TheMachine/pull/3366))
- Holiday snow now falls below folded and scrollable lists ([#3359](https://github.com/Salesflare/TheMachine/pull/3359))
- Tapping Chat near the edge of a to-do button now opens the chat on phones ([#3346](https://github.com/Salesflare/TheMachine/pull/3346))
- Handed-back to-dos have Snooze and the usual action menu again ([#3345](https://github.com/Salesflare/TheMachine/pull/3345))
- Connected AIs show recognizable product names instead of confusing connection labels ([#3333](https://github.com/Salesflare/TheMachine/pull/3333))
- To-dos that look done no longer offer the option to add private files ([#3330](https://github.com/Salesflare/TheMachine/pull/3330))
- People lists no longer show a chat service as someone's name ([#3309](https://github.com/Salesflare/TheMachine/pull/3309))
- To-dos made from old emails you archived or moved close by themselves ([#3289](https://github.com/Salesflare/TheMachine/pull/3289))
- Connected AI email can be undone until it starts and stops if you take away access ([#3239](https://github.com/Salesflare/TheMachine/pull/3239))
- Back buttons stay easy to tap beside long titles on phones ([#3301](https://github.com/Salesflare/TheMachine/pull/3301), [#3307](https://github.com/Salesflare/TheMachine/pull/3307))
- LinkedIn sequences wait and retry after a Gateway or browser restart instead of pausing ([#3284](https://github.com/Salesflare/TheMachine/pull/3284))
- Connected AIs report when each draft was sent, keep the sender’s sign-off, and update stale to-do descriptions when rewriting drafts ([#3231](https://github.com/Salesflare/TheMachine/pull/3231))
- LinkedIn messages show attached files and open the conversation in LinkedIn ([#3235](https://github.com/Salesflare/TheMachine/pull/3235))
- LinkedIn sequences show when each person's message will really go out ([#3243](https://github.com/Salesflare/TheMachine/pull/3243))
- LinkedIn sequences no longer leave later messages waiting behind people whose messages cannot yet be sent ([#3216](https://github.com/Salesflare/TheMachine/pull/3216))
- A new mailbox that carries your company's name is marked Work, not Personal ([#3244](https://github.com/Salesflare/TheMachine/pull/3244))
- Filtered delivery reports still count as bounces, so follow-ups can use the working address and its email thread ([#3227](https://github.com/Salesflare/TheMachine/pull/3227))
- The change box on a to-do closes once you press Save changes ([#3221](https://github.com/Salesflare/TheMachine/pull/3221))
- To-dos in connected chats recover Send Undo and report only confirmed delivery outcomes, and to-do results show code without Markdown marks and offer Copy ([#3219](https://github.com/Salesflare/TheMachine/pull/3219))
- A phone notification split over two lines no longer stays below the message it belongs to ([#3233](https://github.com/Salesflare/TheMachine/pull/3233))
- LinkedIn sequences send the message after someone accepts ([#3201](https://github.com/Salesflare/TheMachine/pull/3201))
- Replies sent from a to-do's conversation now count toward that to-do ([#3180](https://github.com/Salesflare/TheMachine/pull/3180), [#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- Repeating tasks ticked off in TickTick close their to-do, within a minute or two ([#3202](https://github.com/Salesflare/TheMachine/pull/3202))
- TickTick syncs tasks both ways, even when its Inbox is empty ([#3194](https://github.com/Salesflare/TheMachine/pull/3194), [#3198](https://github.com/Salesflare/TheMachine/pull/3198))
- Connected AI to-do lists show For you before Waiting on others ([#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- To-do sections fold smoothly without shifting the page or showing false checkmarks ([#3209](https://github.com/Salesflare/TheMachine/pull/3209), [#3181](https://github.com/Salesflare/TheMachine/pull/3181), [#3176](https://github.com/Salesflare/TheMachine/pull/3176))
- A new Machine's To-dos page shows only its first look until that is done ([#3184](https://github.com/Salesflare/TheMachine/pull/3184), [#3172](https://github.com/Salesflare/TheMachine/pull/3172))
- The first look shows startup progress and estimates when the first to-dos will be ready ([#3156](https://github.com/Salesflare/TheMachine/pull/3156))
- Buttons pressed while the to-do list moves no longer miss clicks on busy computers ([#3154](https://github.com/Salesflare/TheMachine/pull/3154), [#3147](https://github.com/Salesflare/TheMachine/pull/3147))
- Editing a reply keeps its promised follow-up date when the sent message still promises it ([#3149](https://github.com/Salesflare/TheMachine/pull/3149))
- To-dos no longer show code marks or dates like 2027-02-01 in their text ([#3091](https://github.com/Salesflare/TheMachine/pull/3091))
- A to-do from your promise no longer names the same person twice ([#3090](https://github.com/Salesflare/TheMachine/pull/3090))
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
- A mail connection that timed out can no longer damage the Machine's database ([#3204](https://github.com/Salesflare/TheMachine/pull/3204))
- Notes about your own life no longer appear as facts about people you message ([#3061](https://github.com/Salesflare/TheMachine/pull/3061))
- Disconnect and Withdraw reach older Machines even if they cannot remove an excluded site’s history ([#3159](https://github.com/Salesflare/TheMachine/pull/3159))
- Canceled jobs stop running and stay canceled, even when canceled just after they start ([#3356](https://github.com/Salesflare/TheMachine/pull/3356))
- Confetti uses brighter colors in light mode ([#3009](https://github.com/Salesflare/TheMachine/pull/3009))
- Running the Windows install command again keeps The Machine on signed releases ([#3076](https://github.com/Salesflare/TheMachine/pull/3076))
- Updates on slower Machines no longer fail while the app is starting ([#3205](https://github.com/Salesflare/TheMachine/pull/3205))
- Links in a to-do's text no longer show as raw markup, and the offline notice lines up with the headings ([#3274](https://github.com/Salesflare/TheMachine/pull/3274))

### December 20, 2026

Released in [release-20261220-2310](https://github.com/Salesflare/TheMachine/releases/tag/release-20261220-2310).

### December 19, 2026

Released in [release-20261220-0927](https://github.com/Salesflare/TheMachine/releases/tag/release-20261220-0927).

### December 18, 2026

Released in [release-20261219-0343](https://github.com/Salesflare/TheMachine/releases/tag/release-20261219-0343).

### December 17, 2026

Released in [release-20261218-0444](https://github.com/Salesflare/TheMachine/releases/tag/release-20261218-0444).

### December 16, 2026

Released in [release-20261216-2237](https://github.com/Salesflare/TheMachine/releases/tag/release-20261216-2237).

### December 15, 2026

Released in [release-20261216-0020](https://github.com/Salesflare/TheMachine/releases/tag/release-20261216-0020).

### December 14, 2026

Released in [release-20261214-2350](https://github.com/Salesflare/TheMachine/releases/tag/release-20261214-2350).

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
