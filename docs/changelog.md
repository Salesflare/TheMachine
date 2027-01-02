# Changelog

What changed in The Machine, by week: new features, improvements and fixes in the app and on themachine.computer. Newest first. Site and hosted service changes have no public source link.

## Week of December 28, 2026

**Added**

- The robot shows what’s going on: in Talk he listens, speaks, picks up his wrench and shows a check when it’s done, and on a to-do he asks when I need you ([#3970](https://github.com/Salesflare/TheMachine/pull/3970), [Help](help/talk-live.md))
- On your own computer, talk out loud in Chat on the ChatGPT plan you already pay for, with nothing to pay per minute ([Help](help/talk-live.md))
- Admin keeps your orders, parcels, returns, subscriptions and bills in one place, read from your own email ([Help](help/admin.md))
- Hold a message in Chat to copy it or delete it, with the time below it ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- Talking on your watch shows the end of your Chat, so you see where you left off ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- On your phone, + next to the message box has the camera, your photos and your files, in Chat, a to-do's chat and New to-do ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- A recording outside a meeting shows in your Calendar as a quiet line, with its notes, transcript and Delete ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- Your Slack workspace's own emojis show as pictures in Chat, the Inbox and your messages ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- Talk to your Machine out loud in the Claude app, on your own Claude plan ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- On your own computer, Chat's voice runs on your paid ChatGPT plan, with nothing to pay per minute ([#4022](https://github.com/Salesflare/TheMachine/pull/4022))
- Tickets, invoices and other PDFs that couldn’t be read before are read once more, up to 18 months back ([#4009](https://github.com/Salesflare/TheMachine/pull/4009))
- Pick The Machine as your Android phone’s digital assistant app, then swipe in from a corner or hold the power button to talk ([#4009](https://github.com/Salesflare/TheMachine/pull/4009), [Help](help/mobile-app.md))
- Chat: one ongoing conversation with The Machine about everything, typed or, where your Machine has a voice, out loud. It takes Talk’s place in the menu ([#4006](https://github.com/Salesflare/TheMachine/pull/4006), [#4009](https://github.com/Salesflare/TheMachine/pull/4009), [Help](help/main-chat.md))
- Press a detail on someone’s page, like their title or birthday, to see where it comes from, and press Not right to keep it away ([#3954](https://github.com/Salesflare/TheMachine/pull/3954), [Help](help/people.md))
- Titles, phone numbers and addresses from people’s own email signatures are on their page, and what colleagues share is on their organization’s ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/people.md))
- A company’s page shows whom you know there, or who could introduce you ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/people.md))
- Two contacts that are certainly the same person or company become one by themselves, with Undo on their page ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/people.md))
- Two people with the same name stay two people when something says they are ([#3964](https://github.com/Salesflare/TheMachine/pull/3964), [Help](help/people.md))
- Do it takes fewer steps: short messages that may matter are read before it starts ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/do-it.md))
- Before Do it starts, The Machine also looks for the answer in your other mailboxes and chats of the same area, Work or Personal ([#3859](https://github.com/Salesflare/TheMachine/pull/3859), [Help](help/do-it.md))
- Add something in a to-do’s chat while The Machine works on it: with GPT-6.1 Terra and GPT-6.2 Sol it reads it before its next step and carries on, instead of starting over ([#3932](https://github.com/Salesflare/TheMachine/pull/3932), [#3931](https://github.com/Salesflare/TheMachine/pull/3931), [Help](help/card-chat.md))
- Questions in Search understand a time as you say it: “for Christmas” looks in the weeks before, “on Saturday” also finds what was sent earlier about that day ([#3939](https://github.com/Salesflare/TheMachine/pull/3939), [Help](help/keyboard.md))
- Questions in Search also read the messages right around one they find in a chat ([#3939](https://github.com/Salesflare/TheMachine/pull/3939), [Help](help/keyboard.md))
- New here? Birthdays, Subscriptions and trials, and Discoveries turn on by themselves once there is something for them ([#3949](https://github.com/Salesflare/TheMachine/pull/3949), [Help](help/routines.md))
- Admin, everything you bought and pay for on one page, worked out from your email ([#4015](https://github.com/Salesflare/TheMachine/pull/4015), [Help](help/admin.md))
- ChatGPT, Claude and other connected AIs can look up your purchases, subscriptions and bills ([#4015](https://github.com/Salesflare/TheMachine/pull/4015), [Help](help/ai-connections.md))
- Chat, one ongoing conversation with The Machine about everything, typed or out loud ([#4013](https://github.com/Salesflare/TheMachine/pull/4013), [Help](help/main-chat.md))
- Take a screenshot from the desktop app's menu and it stands in a new to-do ([#4006](https://github.com/Salesflare/TheMachine/pull/4006), [Help](help/desktop-app.md))
- Edit an event on a to-do before you add it to your calendar: its title, day, time, place, guests or which calendar it goes on ([#4001](https://github.com/Salesflare/TheMachine/pull/4001), [Help](help/calendar.md))
- Connect Google Search Console by signing in with Google, also on Machines we host. Pick your sites and ask how they do in Google Search ([#3992](https://github.com/Salesflare/TheMachine/pull/3992), [Help](help/search-console.md))
- Delete what a disconnected account brought in, under Connections ([#3970](https://github.com/Salesflare/TheMachine/pull/3970))
- Connect ChatGPT, Claude or your own key without OpenClaw ([#3970](https://github.com/Salesflare/TheMachine/pull/3970))
- Slack threads show as threads, with the message they answer ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- The watch shows a to-do's whole text, its main button and its chat ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Ask your connected AI an open question and it can pass it to The Machine, which answers with its sources ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/ai-connections.md))
- When Gmail or another source needs you to sign in again, one message says so, and since when nothing new came in ([#3954](https://github.com/Salesflare/TheMachine/pull/3954), [Help](help/connections.md))
- On your own computer, up to 12 calendar changes from one to-do with one press ([#3949](https://github.com/Salesflare/TheMachine/pull/3949), [Help](help/google-calendar.md))
- Connect your own OpenClaw to The Machine with one command ([#3949](https://github.com/Salesflare/TheMachine/pull/3949), [Help](help/ai-connections.md))

**Improved**

- Live talk starts in the language of your chat, switches when you do, and knows what you discussed just before ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- While you talk, the little Machine shows what it is doing: listening, thinking, reading, working or done ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- What you ask for while talking goes to the to-do it is about, and a new one is made when it is about none ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- Do it starts sooner: one short check instead of three before the work begins ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- While your Machine thinks about an everyday question, it says so with a wink ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- A person's page and Edit show the same phone numbers and emails, each with where it came from ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- Signing in to Search Console comes back to your Machine by itself ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- A calmer live talk, with only the robot, what it is doing, and mute and close next to the message box ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- Ask what you discussed last night, or in Tuesday's recordings, and it sums up every recorded conversation and meeting of that time ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- On a hosted Machine, invite someone to your Family and start a Family Fleet without leaving the app ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- What your Machine learns from your older messages and AI chats is what's worth knowing later: no passing remarks, things that are over say so, and the same thing is kept once ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- A fact you edited says "Edited by you" with the day, next to where it came from ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- Settings always shows how to change your AI, and when to sign in again ([#4021](https://github.com/Salesflare/TheMachine/pull/4021), [Help](help/model.md))
- Choose your AI in one window, without leaving the app ([#4017](https://github.com/Salesflare/TheMachine/pull/4017), [Help](help/model.md))
- While a send can still be undone, saying “please don’t send it” always cancels it ([#4017](https://github.com/Salesflare/TheMachine/pull/4017), [Help](help/talk-live.md))
- The Calendar shows what’s in it more than a month ahead ([#4015](https://github.com/Salesflare/TheMachine/pull/4015))
- Add The Machine to Slack, turn on checks and ask for a source without leaving the app ([#4015](https://github.com/Salesflare/TheMachine/pull/4015))
- Admin finds the amount on bills that name more than one ([#4013](https://github.com/Salesflare/TheMachine/pull/4013))
- The Machine answers with a bit more character, and the morning message is two short lines ([#4011](https://github.com/Salesflare/TheMachine/pull/4011))
- Ask a question in Search, Telegram or Slack, and the answer also uses your open to-dos, like the new times for an appointment that has to move ([#4009](https://github.com/Salesflare/TheMachine/pull/4009))
- Talk understands the languages you write in, also when your phone is only in English ([#4009](https://github.com/Salesflare/TheMachine/pull/4009))
- The first look shows how far it got and one short line, nothing more ([#4009](https://github.com/Salesflare/TheMachine/pull/4009))
- When your mailbox is very quiet, The Machine asks whether it is your main one and lets you add another ([#3990](https://github.com/Salesflare/TheMachine/pull/3990), [Help](help/dashboard.md))
- Ask knows more about you, tells you how it knows something, and looks at your to-dos, promises and messages before it says it found nothing about someone ([#4001](https://github.com/Salesflare/TheMachine/pull/4001), [Help](help/ask-in-chat.md))
- Photos in WhatsApp and chats are read by The Machine's own engine ([#3996](https://github.com/Salesflare/TheMachine/pull/3996))
- When OpenAI stays too busy, answers start with the model that has room, for five minutes at a time ([#3996](https://github.com/Salesflare/TheMachine/pull/3996))
- LinkedIn, X, the model list and web searches no longer go through OpenClaw where The Machine has its own way ([#3996](https://github.com/Salesflare/TheMachine/pull/3996))
- When OpenAI is too busy, your ChatGPT plan is asked again and then uses another model for that one answer, so Ask, reviews and Do it don't stop ([#3994](https://github.com/Salesflare/TheMachine/pull/3994))
- Search by meaning leaves more memory free on small servers ([#3994](https://github.com/Salesflare/TheMachine/pull/3994))
- New here and little to do yet? The Machine goes through your past month right away instead of later ([#3984](https://github.com/Salesflare/TheMachine/pull/3984), [Help](help/reviews-paused.md))
- What's new shows real pictures of the app, with Try it where there is something to try ([#3980](https://github.com/Salesflare/TheMachine/pull/3980))
- A to-do shows one job from your press to its result, also when your Machine makes a document in between: one clock and one notification at the end ([#3978](https://github.com/Salesflare/TheMachine/pull/3978))
- While your Machine works, a to-do says more precisely what it is doing, such as going through the search results or writing the draft ([#3978](https://github.com/Salesflare/TheMachine/pull/3978))
- Going through your to-dos in Talk is quicker: finishing or snoozing one goes straight on to the next ([#3976](https://github.com/Salesflare/TheMachine/pull/3976))
- On your first day, your Machine reads through a full mailbox sooner ([#3974](https://github.com/Salesflare/TheMachine/pull/3974))
- 26 translations read better ([#3974](https://github.com/Salesflare/TheMachine/pull/3974))
- On the watch, a to-do that stops says why, with one button for what it needs ([#3972](https://github.com/Salesflare/TheMachine/pull/3972), [Help](help/wear-os.md))
- Talk on the watch answers sooner on a weak Bluetooth connection ([#3972](https://github.com/Salesflare/TheMachine/pull/3972))
- An API key that can't use a model says so, and another model is tried by itself ([#3972](https://github.com/Salesflare/TheMachine/pull/3972), [Help](help/model.md))
- Do it starts sooner ([#3970](https://github.com/Salesflare/TheMachine/pull/3970))
- After you send a reply, the to-do says "Sent" ([#3970](https://github.com/Salesflare/TheMachine/pull/3970))
- In your first week I look back at older email when the new mail held nothing for you ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Send again looks for the earlier try first, so nothing goes out twice ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- A scheduled message that couldn't be sent says so on its to-do ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Clicking through people and the Graph waits less while The Machine is saving ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Search by meaning is faster when you have years of messages ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Signing in to a tool brings you back by itself, with no address to paste ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Clearer texts in ten languages, in the app and its help pages ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- The weekly recap is one short message: how the week went, what needs you and what is next ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/weekly-recap.md))
- A LinkedIn sequence tries again after a failure, and a to-do says when it stops and why ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/linkedin.md))
- Search finds words inside Japanese, Chinese and Thai messages ([#3959](https://github.com/Salesflare/TheMachine/pull/3959))
- Older messages come in faster for search by meaning ([#3959](https://github.com/Salesflare/TheMachine/pull/3959))
- The Telegram bot reads scans and whole tables in the files you send ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/ask-in-chat.md))
- Follow any number of Search Console sites, with domain properties marked ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/search-console.md))
- Trakkr connects by signing in, on any paid plan, without an API key ([#3959](https://github.com/Salesflare/TheMachine/pull/3959), [Help](help/trakkr.md))
- Search stays quick while you type on a busy Machine ([#3959](https://github.com/Salesflare/TheMachine/pull/3959))
- Claude Opus 5.5 becomes Opus 5.6 by itself, when your plan or key has it ([#3954](https://github.com/Salesflare/TheMachine/pull/3954), [Help](help/model.md))
- Telegram answers questions from your messages, and counts your to-dos as the app does ([#3954](https://github.com/Salesflare/TheMachine/pull/3954), [Help](help/ask-in-chat.md))
- Private matters are never kept in what it learns from your own mail ([#3954](https://github.com/Salesflare/TheMachine/pull/3954), [Help](help/history.md))
- When your ChatGPT or Claude plan is at its limit, your work waits and goes on by itself ([#3949](https://github.com/Salesflare/TheMachine/pull/3949), [Help](help/model.md))

**Fixed**

- A notification opens what it is about: the finished page, the routine or the Fleet update ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- Chat tells apart what you sent and what you got ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- Sign-in pages always have a way on ([#4026](https://github.com/Salesflare/TheMachine/pull/4026))
- End a talk while it is still looking something up, and the answer comes in Chat ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- Send a sticker or just an emoji in Telegram, and Chat answers it ([#4024](https://github.com/Salesflare/TheMachine/pull/4024))
- Talking on your ChatGPT plan says it needs a paid plan, instead of that it doesn't work right now ([#4022](https://github.com/Salesflare/TheMachine/pull/4022))
- A browser tab that closes at the wrong moment no longer stops a to-do ([#4022](https://github.com/Salesflare/TheMachine/pull/4022))
- An answer in the private Slack chat reaches the question it belongs to, also outside its thread ([#4021](https://github.com/Salesflare/TheMachine/pull/4021))
- A parcel’s pick-up code is never cut off on a narrow phone ([#4021](https://github.com/Salesflare/TheMachine/pull/4021))
- The first to-do list after an update is there in seconds ([#4011](https://github.com/Salesflare/TheMachine/pull/4011))
- Many more PDFs are read, such as tickets, invoices and pages printed from Chrome ([#4009](https://github.com/Salesflare/TheMachine/pull/4009))
- Your to-dos are there within seconds after an update ([#4009](https://github.com/Salesflare/TheMachine/pull/4009))
- The menu in a to-do's chat closes when you tap beside it ([#4009](https://github.com/Salesflare/TheMachine/pull/4009))
- New to-do says what it sees in a picture without a to-do in it ([#4009](https://github.com/Salesflare/TheMachine/pull/4009))
- A draft stays when your to-do is prepared again, and a sent email shows once, with its files ([#4006](https://github.com/Salesflare/TheMachine/pull/4006))
- The back arrow of a to-do's chat brings you back to your to-dos, where you were ([#4006](https://github.com/Salesflare/TheMachine/pull/4006))
- A picture added to a new to-do right after another one stays ([#3983](https://github.com/Salesflare/TheMachine/pull/3983))
- A button pressed twice on a notification counts once, also when your Machine was slow to answer ([#4003](https://github.com/Salesflare/TheMachine/pull/4003))
- An answer in Telegram that may not have arrived says so, instead of getting lost ([#4001](https://github.com/Salesflare/TheMachine/pull/4001))
- A LinkedIn or X message is never sent twice when the page changes halfway ([#3996](https://github.com/Salesflare/TheMachine/pull/3996))
- On a computer with OpenClaw, its scheduled jobs stay on at night unless its memory is really being rebuilt ([#3996](https://github.com/Salesflare/TheMachine/pull/3996))
- A new site in Search Console says that its first numbers can take a few days ([#3996](https://github.com/Salesflare/TheMachine/pull/3996))
- Ask answers from a to-do or promise that names someone, also when they aren't in your Graph yet ([#3994](https://github.com/Salesflare/TheMachine/pull/3994))
- On your first day, Ask also searches in the languages your mail is in ([#3994](https://github.com/Salesflare/TheMachine/pull/3994))
- A late yes on ChatGPT's page still connects it, for half an hour, and it says so when it took too long ([#3994](https://github.com/Salesflare/TheMachine/pull/3994))
- The Telegram bot answers questions about your calendar, to-dos and people more reliably ([#3992](https://github.com/Salesflare/TheMachine/pull/3992))
- When the voice service ends a Talk by itself, Talk goes on at the same to-do and shows the draft that waits for your OK ([#3978](https://github.com/Salesflare/TheMachine/pull/3978))
- On the watch, the Talk screen stays still while you and your Machine speak ([#3976](https://github.com/Salesflare/TheMachine/pull/3976))
- On the watch, the words stay on the screen while you talk ([#3974](https://github.com/Salesflare/TheMachine/pull/3974))
- ChatGPT and Claude find what is still open with someone, also when a lot is already done ([#3974](https://github.com/Salesflare/TheMachine/pull/3974))
- A to-do no longer repeats its title on the yellow line below it ([#3974](https://github.com/Salesflare/TheMachine/pull/3974))
- A to-do no longer keeps waiting for Slack messages your Machine has already ([#3972](https://github.com/Salesflare/TheMachine/pull/3972))
- Sign in on a to-do opens the right page, and the to-do goes on by itself after it ([#3972](https://github.com/Salesflare/TheMachine/pull/3972))
- ChatGPT and Claude no longer hear that a drafted reply was sent ([#3972](https://github.com/Salesflare/TheMachine/pull/3972))
- Headings show as headings in files The Machine writes ([#3970](https://github.com/Salesflare/TheMachine/pull/3970))
- A to-do no longer stops when the database is busy for a while ([#3967](https://github.com/Salesflare/TheMachine/pull/3967))
- On a slow Mac, a to-do waits longer for its browser to start ([#3967](https://github.com/Salesflare/TheMachine/pull/3967))
- Telegram readers keep their place when a bot is replaced ([#3952](https://github.com/Salesflare/TheMachine/pull/3952))
- A Slack message from the last week that is deleted there is deleted here too, with everything it said ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- A to-do is no longer lost when the AI gets its date or teammate wrong ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- A briefing closes when you decline its meeting ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Keep private and Only you hold for everything a Work Fleet shares ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Reply all keeps everyone, also past 20 people ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Days your calendar isn't read for yet are no longer called free ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Today is your own day everywhere, also when your Machine's server is in another time zone ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- Talk understands a spoken no in Korean, Chinese and Japanese ([#3964](https://github.com/Salesflare/TheMachine/pull/3964))
- A linked chat you put under Work is saved as Work ([#3959](https://github.com/Salesflare/TheMachine/pull/3959))
- Connections no longer says a source is caught up when it needs you ([#3959](https://github.com/Salesflare/TheMachine/pull/3959))
- Two different requests from the same person stay two to-dos ([#3959](https://github.com/Salesflare/TheMachine/pull/3959))
- A LinkedIn message is never sent twice after a crash, and your own pause stays ([#3959](https://github.com/Salesflare/TheMachine/pull/3959))
- Several Slack direct messages in a row from the reply window stay in the conversation, no longer in a thread under an older message ([#3959](https://github.com/Salesflare/TheMachine/pull/3959))
- The Telegram bot loses no message when your Machine restarts ([#3949](https://github.com/Salesflare/TheMachine/pull/3949))

### January 1, 2027

Released in [release-20270101-2033](https://github.com/Salesflare/TheMachine/releases/tag/release-20270101-2033).

### December 31, 2026

Released in [release-20261231-2234](https://github.com/Salesflare/TheMachine/releases/tag/release-20261231-2234).

### December 30, 2026

Released in [release-20261230-2202](https://github.com/Salesflare/TheMachine/releases/tag/release-20261230-2202).

### December 29, 2026

Released in [release-20261229-2140](https://github.com/Salesflare/TheMachine/releases/tag/release-20261229-2140).

### December 28, 2026

Released in [release-20261228-2246](https://github.com/Salesflare/TheMachine/releases/tag/release-20261228-2246).

## Week of December 21, 2026

Talk runs on GPT-Live, so you can cut in any time. Ask me what your accountant asked for: I know who that is.

**Highlights**

- **Talk to me like you’d talk to a person.** Talk now runs on GPT-Live, OpenAI’s newest live voice model. I listen while I speak, so cut in any time and I stop. Stop halfway through a sentence and I wait for the rest. Say “tell Pat Thursday works”: I write it, read it to you, and send it once you say yes. On a Machine we host you need no key, and 60 minutes a month are included. ([#3903](https://github.com/Salesflare/TheMachine/pull/3903), [#3942](https://github.com/Salesflare/TheMachine/pull/3942), [Help](help/talk-live.md))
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
- On a Machine we host, a yes in Talk also approves a change to a Linear issue ([#3942](https://github.com/Salesflare/TheMachine/pull/3942), [Help](help/talk-live.md))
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

## Older weeks

- [Week of December 14, 2026](changelog/2026-12-14.md)
- [Week of December 7, 2026](changelog/2026-12-07.md)
- [Week of November 30, 2026](changelog/2026-11-30.md)
- [Week of November 23, 2026](changelog/2026-11-23.md)
- [Week of November 16, 2026](changelog/2026-11-16.md)
- [Week of November 9, 2026](changelog/2026-11-09.md)
- [Week of November 2, 2026](changelog/2026-11-02.md)
- [Week of October 26, 2026](changelog/2026-10-26.md)
- [Week of October 19, 2026](changelog/2026-10-19.md)
- [Week of October 12, 2026](changelog/2026-10-12.md)
