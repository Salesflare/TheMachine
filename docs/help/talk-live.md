---
title: Talk live
area: cards
summary: A spoken conversation with The Machine about a to-do, with OpenAI's voice. It works in the to-do's chat, and sends a draft only after you say yes to it.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, machine/voice/codex_voice.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
---
## Start a conversation

In a to-do's chat, tap the wave next to the mic and allow the microphone if asked. When the microphone and **×** stand next to the message box, talk as on a call. The Machine answers out loud. Talk over it to interrupt.

It knows this to-do: its messages, draft and chat, and it can look up your other to-dos. Say "mark this as done", "snooze it until tomorrow at 9" or "not needed" and it does it. Say "no, not that" right after to take it back. "Tomorrow" is tomorrow, on a weekend too, and it says the day the to-do comes back. Times follow your [Work hours](work-hours.md) time zone.

It listens in the app's language, the languages your browser lists and the ones you write your messages in, three at most. On a hosted Machine with the newer voice, it speaks one language, the one set for Voice input or else the app's. Ask for another and it switches. Coughs, noise and other languages get no answer and stay out of the transcript.

While it looks something up, a small pill under the robot shows what it is doing, like "Searching your messages". It goes when the answer comes. The same pill says when it's connecting, when it waits for your yes and when the time is nearly up.

The robot shows it too. He listens while you speak, speaks when The Machine answers, and reads or thinks while it looks something up. He gives a thumbs up when it has heard your yes, holds a wrench while it works on a to-do you asked for, and holds up a check when that's done. He stands still if your device asks for less motion.

Next to the message box, the microphone mutes and **×** ends the talk. If you end while it is still looking something up with your ChatGPT plan, the answer comes in the chat in writing. Say goodbye and it ends by itself. A conversation lasts up to 10 minutes, with a countdown in the last minute. Start again to go on.

## Talk through all your to-dos

Open [Chat](main-chat.md#talk-with-it) in the menu and tap the wave in the message box. The Machine says how many to-dos wait and takes the ones in **For you** one by one, in the order your list shows. It tells you when one marked **Preparing…** is ready.

What you both say appears in Chat and stays there. The to-do it's on shows as a card, with its draft.

Ask it to read a draft, change it, snooze it, mark it done or go to the next one. The to-do's own chat only says that you talked about it. It mentions new to-dos at a pause. Say "add a to-do to..." to add one without losing your place.

On a spam or newsletter cleanup, it names each email in a few words and asks what to do. Answer as you would to a person: "all spam", "keep the second one", or "skip" to leave it. It reads your picks back and saves them only after a clear yes, like **Save picks**. Nothing on the to-do changes before that.

A step it can't do by voice, like Keep or Cancel on subscriptions, a sign-in, or a draft to copy, it says is one for the screen and moves on. Mark done and snooze still work.

Ask about a person, organization, project, meeting or promise, and it looks it up and shows it. It can read what came just before and after a message, or list messages by who sent them and when. It can also dismiss, rename or reopen to-dos, also ones in **Done / dismissed**. For anything else, it hands the question to a new to-do's chat and tells you the answer.

When the answer is about one of your to-dos, that to-do opens. You can switch language at any time with a full sentence.

It remembers your earlier talks with it. Ask "what did I decide about the offsite?" and it tells you, and when you said it. Only Talk in Chat does this.

Other pages are fine meanwhile: the bar stays at the bottom, and **Chat** brings you back. This conversation lasts up to 30 minutes. It keeps going in the background on computers and Android. On iPhone, it stops when the app leaves the screen.

Reloading or closing the page ends Talk. If it's still open on another device, choose **End it and start here**.

## On your watch

On a paired Wear OS watch, **Talk** on the main screen, the **Talk** tile, or the watch's long-press assistant button (after its [instant answers](wear-os.md#instant-answers)) starts the same conversation: it goes through **For you** one by one, handles drafts, lookups, earlier talks, "do it", and "report a bug". Opening any to-do on the watch also offers **Talk** for that to-do alone.

Audio uses the watch mic and watch speaker, or connected Bluetooth earbuds when present. The live session runs on the paired phone app; if the phone is not connected, the watch says **Phone not connected** and does not start.

Talk on the watch does not count as viewing a draft on screen. To read one yourself, open it on your phone or computer.

Sending follows the exact same rules: drafts are read out in full with every Cc, Bcc, subject, file and text, a clear yes is required, **Undo** counts down on the watch screen and by voice, and too-long drafts wait for the screen. The watch shows **Live**, the current to-do, **Mute**, **End**, and the last-minute countdown, keeps going with the screen off, and ends on goodbye. See [Wear OS watch app](wear-os.md).

## Ask for things, and send with a yes

Ask for something, like "write a reply saying Thursday works", and The Machine passes it to the to-do's chat as if you typed it. The chat follows its usual rules.

The chat can also look things up, like a store's opening hours. It shows that it's working and you can keep talking. When the answer is ready, The Machine tells you, and where it found it.

To send a draft, say so. The Machine reads it out (who it goes to, with every Cc and Bcc, the subject, any files and the text) and asks, like "Send this reply to Sam by email?". It works with your phone in your pocket. Say a clear yes, like "yes, send it", and that draft goes.

- It sends exactly the draft it read. If it left out a person, a Cc or Bcc, a file, an amount, a "not" or where a link goes, nothing goes and it says what it missed. Missed twice, the draft waits for you on the screen. If the draft changes, it reads and asks again.
- A draft too long to read aloud (over 4,000 characters, or over 20 people) waits for you on the screen. A question you don't answer within 3 minutes expires.
- Anything but a clear yes sends nothing. The yes has to answer the question about sending, or about the event or issue: a yes to "Want me to read it again?" does nothing.
- A draft you already saw or heard isn't read again. It only asks, like "Send it to Pat?".
- The same works for a to-do's other steps: adding events, inviting people, changing a Linear issue. Talk says what will happen, and one yes can cover several.
- "What did I send?" reads out the message that went out.
- These need the screen: the last step on a site (submitting a form, booking, paying, accepting terms), a sign-in or handing off to a teammate. Talk says so, and the button is on its card. Ask why, and it tells you.
- Inviting people with a longer note, or adding more than six events at once, needs a look at your screen first. Then a yes is enough.
- Events and issues go by voice with the newest voice. An event somewhere with its own time zone waits on the screen. Any other is said in your time.
- For an event or an issue, it asks one short question: what, when and who. Say yes as soon as you know what it's about, in your own words. If something wasn't said yet, like a second guest, it asks only about that. "Yes, but until one" changes it first. If a yes doesn't come through twice, it says which button to press and opens it there.
- Say "send all the ready ones" and it names everyone in one question. One yes sends them all.
- After a yes, Talk shows **Undo** with a countdown. Tap it, or say "undo", "wait" or "please don't send it". In doubt, it cancels. It says "Canceled" once that is certain, or that it was too late.
- If the call ends before Talk knows whether something went out, it says so. The to-do shows it.
- Once sent, Talk says "Sent." and the to-do shows **Sent to** that person with the time. If it failed, Talk says why. Ask "is it sent?" any time: it checks, never guesses.

Tapping **Approve** works too.

Say "do it" to start The Machine on the to-do, like **Do it**. Say "report a bug" to send a bug report, like **Report a bug** in Help.

## Pick a voice

In **Settings**, **General**, under **Voice input**, pick a **Voice** and tap play to hear it. **Cedar** is the default. ChatGPT's own voices, such as Cove, are only there when you [talk on your ChatGPT plan](talk-live.md#talk-on-your-chatgpt-plan).

## A record in the chat

Everything said goes into the to-do's chat, under a **Talked live** line, to read back later.

## What you need

On a Machine we host, Talk live works with any AI, and 60 minutes a month are included.

- The first time, it asks if your voice may go to Microsoft Azure.
- **Settings**, **General**, **Voice input** shows the minutes left, and Talk tells you when 10 are left.
- New ones come on the 1st. Until then you can still use the microphone in a chat.
- With an OpenAI API key of your own, Talk goes on with your key once they are used up: OpenAI charges it per minute, and the bar says so.

On your own computer, your Machine needs one of these:

- A ChatGPT sign-in: included in plans that offer it.
- An OpenAI API key: OpenAI charges it per minute, and the bar says so. With both, your Machine uses the key.

**Settings**, **General**, **Voice input** shows whether Talk live is ready. Without OpenAI, the wave doesn't show. After a restart or a new sign-in it can take a minute or two to come back. Your audio goes from your browser straight to OpenAI, or to Microsoft Azure for the included minutes.

## Talk on your ChatGPT plan

On your own computer, the voice in [Chat](main-chat.md#talk-with-it) can run on your paid ChatGPT plan, through OpenAI's Codex, with nothing to pay per minute.

1. Tap the wave. The first time, press **Download** (about 100 MB).
2. Press **Start talking**, or **Open ChatGPT** if Codex isn't signed in there yet.

It speaks with the voice you picked in ChatGPT, such as Cove. To change it, open ChatGPT and go to its settings, under Voice; the next talk uses it. An answer takes a few seconds longer than with an OpenAI key. When the plan has nothing left for talking, it says so, and typing keeps working.

## Talk in the Claude app

Only have Claude? Talk in the Claude app with The Machine connected: see [Talk to it in the Claude app](ai-connections.md#talk-to-it-in-the-claude-app).

## When it doesn't work

- **The microphone is blocked**: allow the microphone for this site in your browser's settings.
- **The microphone is off for The Machine**: in the desktop app, turn it on in your computer's settings. On a Mac: System Settings, Privacy & Security, Microphone.
- **The microphone couldn’t start**: another app may be using it. Close that app and try again.
- **Talk live couldn’t start**: check your ChatGPT sign-in or OpenAI key and try again.
- **Talk took too long to start**, or the AI on your Machine **isn’t answering**: try again in a minute.
- **Talk ended by itself**: the voice service ended the call, which it sometimes does at harmless words. Usually Talk goes on after a moment at the same to-do, and a draft it was reading waits on your screen to send. When it can’t go on, you hear two short notes, and Talk says whether anything still goes out. Start again to go on.
- **Talking needs a paid ChatGPT plan**: OpenAI doesn't offer this voice on the free plan. Typing keeps working.
- **Talking through Codex doesn’t work right now**: OpenAI may have changed something. Typing keeps working, and an update of The Machine can bring it back.
- **Talk live lost its connection**: start again. What was said stays in the chat.
- It says it can't make out your words: check your microphone, or type in the chat.
