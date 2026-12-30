---
title: Wear OS watch app
area: getting-started
summary: Add to-dos by voice, get instant answers, talk to The Machine, record meeting notes, and listen all day (an experiment) from a Wear OS watch.
covers: wear-os
code: machine/app/wear.py, machine/voice/voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
---
The Wear OS companion app ships with [The Machine for Android](mobile-app.md) on Google Play (Wear OS 4 and up). It works through your paired Android phone's existing sign-in, with no separate pairing or login on the watch.

The watch never holds your Machine's address, cookies or credentials. Every request goes from the watch to the phone app over Google's Wearable Data Layer, and the phone talks to your Machine.

## Set it up

1. Install The Machine on your Android phone from Google Play and sign in.
2. Open Google Play on your Wear OS watch and install The Machine under Apps on your phone.
3. Your to-dos arrive from your phone by themselves, without opening the phone app. Until the first ones come, the watch says **Updating…**.
4. Optional: add the **Add a to-do** tile, the **Talk** tile, the **To-dos** tile, the **To-dos** watch face complication, and **The Machine** tile (the little Machine, below).

## The main screen

The watch opens on your to-dos. At the top is the little Machine with how many wait for you, **+** to add a to-do on its left and **Talk** on its right. Below them are your first five to-dos. Tap one to open it, or **All to-dos** for the rest.

Further down are **Record meeting**, **Listen all day** if you turned it on, and **Use The Machine watch face** while your watch has another face.

A recording or listening that's on has its own row at the very top, with a stop button. While you talk, **Talk** has a row there too: tap it to go back.

## Add a to-do by voice

**+** is at the top of the watch's main screen, and **Add a to-do** has its own tile. Press it and say what needs doing: the watch listens at once, and when you stop talking your Machine adds it as a to-do, as **New to-do** does in the app. **Added** shows its title. For a few minutes, **Undo** removes it as if never added. To type instead, press **Keyboard**. The first time, the watch asks for the microphone.

Without your phone nearby, the watch keeps it and it goes to your Machine when your phone is back.

## Instant answers

Set The Machine as your watch's long-press digital assistant app, long-press, and ask. A few common asks get an answer in about a second, from the to-dos and meetings already on your watch, without an AI call:

- "What's on my list?": how many to-dos wait in **For you**, and the first three.
- "What's next?": the top to-do in **For you**.
- "Anything urgent?": to-dos due today or overdue.
- "What's my next meeting?": the next meeting in the coming 24 hours, and when.
- "Add … to my list" or "Remind me to …": adds a to-do, as **Add a to-do** does.

The watch matches these in its own language. Tap a to-do in the answer to open it, or **Talk** to go on. Anything else you ask starts **Talk** right away, so ask it again there. The same asks said into **Add a to-do** get their answer instead of becoming a to-do.

## Talk live on your wrist

Tap **Talk** on the main screen or the **Talk** tile, or ask the long-press assistant something else, to start the full sidebar Talk. It goes through **For you** one by one, reads and changes drafts, snoozes, marks done, adds to-dos, looks up people, projects, meetings and promises, remembers earlier talks, and supports "do it" and "report a bug". See [Talk live](talk-live.md#on-your-watch).

When another app opens The Machine, Talk waits for your tap on **Talk**.

Open any to-do on the watch and tap **Talk** to talk about that to-do alone (up to 10 minutes; sidebar Talk lasts up to 30 minutes, with a last-minute countdown).

Audio uses the watch mic and speaker, or connected Bluetooth earbuds when present, streaming through your paired Android phone. Talk over it to interrupt. The watch mic is on only during Talk and while unmuted, and audio is never stored. An ongoing activity keeps Talk going with the screen off, and saying goodbye ends it.

Talk looks like a chat: what you said on the right, what The Machine said on the left, and a line for what it did, such as **Snoozed until Mon 9:00 AM** or **Draft to Sam is waiting**. Turn the crown or swipe to read back. **End** with the time is at the top, and the microphone at the bottom right mutes you. Swiping back to the main screen keeps Talk going.

Can't speak? Press the keyboard at the bottom left and type. The Machine answers aloud. A typed "yes" never sends anything: while it asks whether to send, the watch says **Say yes aloud to send it.**

The screen stays on while you talk. If it goes to always-on, the words stay there, dimmed. They're hidden when the watch is locked or off your wrist, and gone when you close Talk. The watch never saves them.

If the link to your phone drops for a moment, or the voice service ends the call, the watch shows **Reconnecting…** and picks the same Talk back up. If a draft was waiting for your OK when the call ended, it opens on the watch with its **Send** button. If Talk is already open on your computer, the watch offers **End it and start here**.

Sending by voice uses your Machine's same rules: the whole draft is read aloud (recipients, Cc, Bcc, subject, files and text), only a clear yes sends, **Undo** counts down on the watch screen and by voice, and too-long drafts wait for your phone or computer screen.

Talk does not show the draft itself: when one is read out, the watch only says **Read you the draft**. To read it, open the to-do on your watch, phone or computer.

## To-dos on your wrist

Add the **To-dos** complication to your watch face to see how many to-dos wait in **For you**: the same number **For you** shows in the app. Tap it to open the watch app. The **To-dos** tile shows the top 3 titles, and **All to-dos** in the watch app lists all of **For you** in the app's order. Asks from your Fleet, and any to-dos past the first 100, stay on your phone; the list ends with how many.

Tap a to-do to open it. Its first button is the one your phone shows, in the same words: **Do it**, **Write reply**, **Review and send** or **Answer**. **Talk** comes second. Below them are **Chat**, **Mark done**, **Snooze** with the usual times, **Not needed** and **Open on phone**.

After **Do it**, the little Machine works on it and says which step he's on. **Add something** tells him more meanwhile. When the draft is ready, press **Review and send** to read all of it: who it goes to, the subject, the text and the files. **Send** is at the end and works once you've scrolled through the whole draft. You then have 10 seconds to **Undo**.

When it can't go on, the to-do and its chat say why and what it needs. If a site wants you to sign in, **Sign in on phone** opens that sign-in on your phone. When The Machine sees you're in, it carries on by itself. If it doesn't, press **Continue** on your phone.

When something you started on the watch ends, the watch buzzes shortly and says how it went. Your phone keeps its own notification off the watch then.

A draft that's too long for a watch, or a step that needs a choice or a form, opens on your phone.

Tap **More** or **Chat** to read everything about the to-do: why it's there, the message it came from, what was done and what was said. Answer with the microphone or the keyboard in that same chat, and the reply comes back as text. The words are hidden when the watch is locked or off your wrist, and gone when you close the to-do.

This needs your phone nearby. Without it you can still mark done and snooze: the watch passes that on later.

To save battery, the watch only asks for news by itself while a to-do is open on its screen. The phone pushes fresh to-dos when your Machine sends an update, after an action, and every 15 minutes while a watch is paired, even when the phone app is closed. Opening the watch app, the tile or the complication on to-dos older than that asks your phone for fresh ones.

## The little Machine

Add **The Machine** tile to see your Machine's robot on your wrist. Its LED face shows how things are: calm with a count of what needs you, now and then thinking while it works on a **Do it**, happy when all is done, asleep while your phone is signed out or hasn't answered yet. Tap it to open the watch app.

If it falls asleep because your phone didn't answer, it asks again by itself and wakes up once your phone does. You don't need to open the app.

Open a to-do your Machine is working on, and the robot stands big above its title. He reads, types or thinks, with the step under him. While that to-do is open, the watch asks your phone for the next step every few seconds.

On other watch faces, our complication is **To-dos**: the count of what needs you, which works on any face.

### The Machine watch face

On Wear OS 6 the watch app brings its own watch face. It shows up in your watch face list when the app installs, but your face never changes unless you choose it. To use it, press **Use The Machine watch face** at the bottom of the watch app's main screen, or touch and hold your watch face and pick **The Machine**. Wear OS asks once whether the app may change your face; if you said no, pick it from the list instead.

The button only shows while the face isn't yours yet.

The face shows the time and date, the little Machine in the middle with a badge for what needs you, and your battery along the bottom. The Machine is part of the face, not a complication you can swap; tap it to open the watch app. It cheers when all is done, then rests to save battery.

While something needs you, it has one pose at a time and moves a little when you look at your watch: waving, reading, stretching, having coffee or listening to music. Every three minutes it takes another pose. Late in the evening it yawns and keeps to the calm ones, and at the weekend a butterfly comes by.

While your Machine works on a **Do it**, it's at work now and then: typing, thinking or reading the paper. The count stays. It stops when the work is done, or after 10 minutes if a run takes longer than that.

The two rings on the sides are yours to choose: they start with weather (or steps when there is no weather) and heart rate. Touch and hold the face and press **Customize** to change them. Tap a ring to open its app; the heart rate ring opens your watch's heart rate app.

On an always-on screen the face turns gray and dim: no glow, no color and no movement. The little Machine keeps the pose and mood it's in: calm with its count, cheering or asleep. The time, battery, rings and your to-do count keep updating.

## Record meeting notes

Tap **Record meeting** on the watch (or on the **Talk** tile). The screen shows a reminder to tell the people in the meeting that recording is on. Recording starts only when you press **Start recording**.

While recording, the watch shows a live timer, **Pause** and **Stop** buttons, and an ongoing indicator on the watch face, up to 2 hours of recording. **Pause** turns the mic off and stops the timer. **Resume** goes on in the same recording.

Talk doesn't start while you record: stop the recording first. A recording you start during Talk shows at the top of Talk, with its time and a stop button.

Did the watch run out of battery, restart or update in the middle? The notes come from what was recorded until then (up to the last half minute), once the watch is on again and near your phone. Open The Machine on the watch to send it right away.

Audio streams to your phone in 30-second clips, your Machine transcribes it the way [voice input](voice-input.md) does, matches it to the calendar meeting it overlaps, and writes meeting notes and follow-up to-dos. When several overlap, a meeting with other people goes before one you have alone, and one with a Zoom, Meet or Teams link before one without. Without one clear meeting, the notes are saved as your own.

When the notes are ready, your phone and watch say **Notes ready**, and a to-do **Notes from your 14:02 recording** (or **Notes from** the meeting's name) has their whole summary, and **Read notes** opens them. A next step nobody else took on is yours. When your AI's usage limit is reached, the notes come once it is over, within 3 days.

Audio is deleted from both the watch and the phone as soon as your Machine confirms it received each clip. Nothing goes to third parties outside your Machine's own configured AI provider.

## Listen all day

An experiment, off unless you turn it on yourself with `"wear_listen_all_day": true` in your Machine's `config.json`. It isn't offered anywhere else. Then the watch's main screen shows **Listen all day**.

While it listens, **Listening** has a row at the top of the main screen, with a red dot and since when it's on, and the watch face shows its ongoing icon. One tap pauses it and turns the mic off, and the row says **Paused**. The stop button beside it ends it, as does **Stop listening** further down. During **Talk** it shows at the top too.

The watch keeps only voice: sound with the pitch of someone talking, a pitch that moves as a voice's does. Each piece of talk, ending after a minute of quiet or at 10 minutes, goes to your Machine. A piece during a calendar meeting joins that meeting's notes.

The rest is kept quietly as conversations: pieces a few minutes apart or less join one conversation, with one transcript and one set of notes. They feed search, your Graph and memory like your other sources, but don't make a "Notes from your recording" to-do. Only a real follow-up becomes a to-do, such as something you promised or someone asked of you, with the conversation as its source.

Quiet, noise like rustling, steps or traffic, a steady hum like a fan or a fridge, and short sounds never leave the watch. Neither does a piece with only a little voice in it, nor music that hardly pauses, like a lot of pop. Talk on a TV, or with music playing softly behind it, is kept; talk over music almost as loud may not be. Each piece's audio is deleted from the watch and the phone once your Machine has it.

After an app update, a restart of the watch, or the watch stopping it to save memory, Android doesn't let an app turn the mic back on by itself. The watch then shows **Listening stopped after an update** (or after a restart) on the watch face and in notifications. One tap starts listening again. If you paused or stopped it, it stays that way and nothing is shown.

An open mic costs battery, so while it's quiet the watch only samples: half a second of listening every 5 seconds, with the mic off and the watch asleep in between. As soon as it hears something that could be a voice, the mic stays on until that piece of talk ends. So the first 2 or 3 seconds of a conversation are usually missed, now and then up to about 5. Short remarks were never kept anyway.

The mic also turns off by itself when the watch is off your wrist, in bedtime mode or in theater mode. The main screen then shows **Off the wrist: mic off** or **Bedtime: mic off**, and listening goes on by itself once the watch is back on your wrist. Not every watch tells apps when it is taken off.

To spend less on sending, the watch compresses the audio to about a tenth of its size (with an up-to-date phone app) and sends it in batches every few minutes rather than every 30 seconds, at once while it charges. So notes come a few minutes later.

A second experiment on top, `"listen_richer_notes": true`, makes the notes richer. A piece joins only a meeting you're going to: never one you declined, a colleague's on a shared calendar you aren't in, or a focus block. When that meeting has its own transcript, from Google Meet, Zoom or another meeting app, its notes are written from that one, once the meeting is over.

With it on, a conversation outside a meeting gets a short title that says what it was about, in place of "Conversation".

A third experiment, `"listen_voice_labels": true`, says who said what. Your Machine tells the speakers apart itself: your turns show as "You", the others as "Speaker 2", "Speaker 3" and so on, and the notes give each promise to the person who made it. Where the meeting's guests or a name said out loud make it clear, the notes use the name.

It learns how you sound only from your own voice input: use it for about a minute in total first. What it learned stays on your Machine, and **Settings**, **General**, **Your voice**, **Delete** forgets it. Other speakers are kept only while a piece is processed, never saved, and no audio leaves your Machine for this. Labels can be wrong now and then, mostly on short remarks.

Under **Stop listening** the watch shows the drain per hour once 15 minutes have passed, then the battery level when listening started and now. Time on the charger doesn't count: the reading starts over when the watch comes off it. After you stop, it keeps that last reading. Tell the people around you when it is on.

## When your phone is away

Without your phone nearby, the watch shows **Phone not connected**. Live **Talk** requires the phone and will not start until it reconnects. Actions like **Add a to-do**, **Mark done**, **Snooze**, and recorded meeting clips stay queued privately on the watch and send automatically once your phone reconnects. If your Machine can't be reached, they stay queued and try again.

A recording waiting to send is never deleted by itself. **Record meeting** lists it with **Send now** and **Discard**.

Everything waiting belongs to the Machine your phone was signed in to when you made it. If your phone is now signed in to another Machine, the watch drops it and says so, instead of sending it there.
