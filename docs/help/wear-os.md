---
title: Wear OS watch app
area: getting-started
summary: Talk to The Machine, handle your top to-dos, and record meeting notes from a Wear OS watch.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
---
The Wear OS companion app ships with [The Machine for Android](mobile-app.md) on Google Play (Wear OS 4 and up). It works through your paired Android phone's existing sign-in, with no separate pairing or login on the watch.

The watch never holds your Machine's address, cookies or credentials. Every request goes from the watch to the phone app over Google's Wearable Data Layer, and the phone talks to your Machine.

## Set it up

1. Install The Machine on your Android phone from Google Play and sign in.
2. Open Google Play on your Wear OS watch and install The Machine under Apps on your phone.
3. Open The Machine on the watch once. Its to-dos arrive from your phone by themselves.
4. Optional: add the **Talk** tile, the **To-dos** tile, and the **To-dos** watch face complication.

## One press to talk

Press **Talk** on the main screen or the **Talk** tile and speak. The watch turns your speech into text and sends it to your phone, and your Machine decides by meaning whether it is a question or a new to-do.

Questions get a short Chat answer right on the watch. Tasks become a new to-do in **For you**.

## To-dos on your wrist

Add the **To-dos** complication to your watch face to see how many to-dos wait in **For you**. The **To-dos** tile shows the top 3 titles.

Tap any to-do to read its title and one-line summary, then tap **Mark done** or **Snooze**. Sending drafts and **Do it** stay on your phone or computer so nothing goes out without reading it first.

To save battery, the watch never polls on a timer. The phone pushes fresh to-dos when notifications arrive, after an action, and at most every 15 minutes while a watch is paired.

## Record meeting notes

Tap **Record meeting** on the watch (or on the **Talk** tile). The screen shows a reminder to tell the people in the meeting that recording is on. Recording starts only when you press **Start recording**.

While recording, the watch shows a live timer, a **Stop** button, and an ongoing indicator on the watch face, up to 2 hours. Audio streams to your phone in 30-second clips, your Machine transcribes it with its configured provider, matches it to the calendar meeting happening at that time, and writes meeting notes and follow-up to-dos.

Audio is deleted from both the watch and the phone as soon as your Machine confirms it received each clip. Nothing goes to third parties outside your Machine's own configured AI provider.

## When your phone is away

Without your phone nearby, the watch shows **Phone not connected**. Actions like **Mark done**, **Snooze**, spoken messages and recorded meeting clips stay queued privately on the watch and send automatically once your phone reconnects.
