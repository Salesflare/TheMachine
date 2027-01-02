---
title: The mobile app
area: getting-started
summary: The Machine as an app on iPhone and Android: notifications for your to-dos, sharing to The Machine from any app, and meeting notes recorded on Android.
covers: mobile-app
code: machine/notify.py, assistant.py, machine/file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
---
The mobile app opens your own dashboard, signed in as on the web. Get it on the [App Store](https://apps.apple.com/app/id6829875215) for iPhone and iPad, or on [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) for Android.

The **Get more out of The Machine** to-do at the top of To-dos suggests it. In a phone's browser, **Get it** opens the store. On a phone set to show desktop sites, it shows both store links. On a computer it shows a QR code to scan with your phone, and links to both stores.

On any phone, [themachine.computer/app](https://themachine.computer/app) opens the right store. **Settings**, **Apps** has both stores at the top, or just your phone's store on a phone. On a computer, it also has the desktop app for Windows, Mac and Linux: see [The desktop app](desktop-app.md).

## Connect it

On a hosted Machine the app signs in with your account. On a self-hosted one, open **Settings**, **Apps** on a computer: under the stores, **Not on the Network?** shows a code. Install the app, then scan it with the phone's camera, or type the address shown under it into the app. The app asks before it connects, and your Machine's own sign-in still applies.

On Android, **Sign out** in **Settings**, **Account** returns you to the app's sign-in screen.

**Sign in with** a service under **Connections** (Shortcut, Notion, Slack, Zoom and the others) opens your phone's sign-in sheet. When you're done there, you're back in the app, and the new connection shows in **Connections** by itself.

When the app can't reach your Machine, it says so and tries again by itself. On a Mac, the app also opens the page again by itself when its window comes back blank after sleep, and a chat message you were typing comes back with it. On a Mac or an iPad with a keyboard, Cmd+R loads the page again.

## Links open the app

On a hosted Machine, a link to your dashboard opens in the app when it's on your phone, like **Open in The Machine** or **Chat** on a task in Todoist, Microsoft To Do or Google Tasks. It opens that to-do or its chat.

The **Open in The Machine** link in the body of a TickTick copy also opens that to-do in the app.

Other links to your dashboard, links to someone else's Machine, and any link without the app open in the browser as before. A self-hosted Machine's links keep opening in the browser: an app can only claim addresses it was built with.

## Notifications

The app asks to allow notifications when it first opens. Tap one to open what it is about: a to-do shows in your list, highlighted, the morning opens today in the **Calendar**, the team brief opens To-dos, and a Fleet question opens its to-do. No text of a to-do passes through Apple, Google or The Machine's service: they only carry a fixed line, like "A to-do needs you".

The app then asks your own Machine for the to-do's title and next step, like "Reply to Sam" with "Send to Sam: Tuesday 10:00 works". The morning gets what waits and your first meeting's time, the team brief its first items, a Fleet update what happened. When it can't reach your Machine, the fixed line stays. On Android it says how many wait, like "2 to-dos need you".

A notification has **Snooze** (2 hours, or until tomorrow on a reminder) and **Mark done**, and **Do it** for a to-do not started yet. They work after you unlock the phone, without opening the app. Sending and final steps always open the app. One notification per to-do: "Preparing" turns into "Ready", and it goes away once the to-do is done or snoozed, here or anywhere.

When a step you confirmed goes through, its notification says **Done** and what happened, until you tap **Got it** on To-dos. On iPhone that can wait until you next open the app.

With **Text in notifications** off in **Settings**, **Security**, it keeps the fixed line. So does a lock screen that hides notification content. When there's nothing it may show, it says "Tap to open." If your phone can't reach your Machine when one comes in, it shows the details once it's back online.

They follow the same rules as push on the web: what you picked per kind in [Notifications](notifications.md), your [work hours](work-hours.md), and nothing while you are using a dashboard.

Each phone with the app shows in **Settings**, **Notifications** as a **Phone with the app**. **Remove** stops its notifications. A self-hosted Machine needs The Machine Network for them; the app works without them.

On the phone, tap **Send a test** under **This device**. If the test says notifications are off and **Turn on** appears, tap it to set up this phone again.

## Siri

On iPhone and iPad, Siri works with The Machine without any setup. Say the app's name in the request, like "Add a to-do in The Machine". The same shortcuts are in the Shortcuts app.

- "Add a to-do", in your own words.
- "What's open with someone": your open to-dos and promises with a person or company.
- "What did I promise": your open promises, soonest due first.
- "Snooze a to-do" (until tomorrow) or "Mark a to-do done".
- "Send a draft", by email, chat or in a doc: Siri shows and reads who it goes to, the subject, the whole draft and its attachments, then asks you to confirm. It goes after 10 seconds, so you can still **Undo** in the to-do's chat. If the draft changed in the meantime, Siri reads the new one and asks again. Activity says it was approved with Siri.

Siri only works with the phone unlocked. It needs a Machine on the latest version.

## Your phone's notifications (Android)

The Android app can also bring your phone's notifications to your Machine, so messages from any app reach your to-dos. It explains this first, then opens Android's settings to allow notification access. See [Android notifications](android.md).

## Your Machine on the home screen (Android)

Touch and hold an empty spot on your home screen, tap "Widgets" and pick The Machine. It shows your Machine with the number of open to-dos: tap your Machine for Chat, or the number for To-dos. Made wide, it also says when it works on something. It never shows a title or a name.

The number follows within seconds of what you do in the app, and otherwise about every 15 minutes, less often when Android saves battery. Asleep without a number means it got no answer for two hours: open the app.

## Talk from any app (Android)

On Android 10 and up, The Machine can be your phone's digital assistant app: your assistant gesture then opens [Talk](talk-live.md), from any app.

1. In the app, open **Settings**, **General**, **This device** and tap **Choose** next to **Talk from any app**. Android's settings open.
2. Tap "Digital assistant app" or "Default digital assistant app" and pick The Machine. Android warns that an assistant can read what's on your screen. It says so for every assistant app; The Machine doesn't.

Then swipe in from a bottom corner of the screen, or hold the power button. Which of them works depends on your phone: the power button may need "Digital assistant" picked in the phone's settings for that button. With three buttons at the bottom, hold the middle one.

- On a locked phone, unlock it first, then Talk starts.
- Back ends Talk and returns to the app you were in.
- If Talk isn't ready on your Machine, New to-do opens and listens.
- Signed out, the app opens at its sign-in.

It takes the place of the assistant you had, like Gemini, for that gesture. Pick that one again in the same list to go back.

Without the gesture, touch and hold The Machine's icon and tap **Talk**.

## Record meeting notes (Android)

In the Android app, tap **+** at the top and choose **Record meeting**. The screen reminds you to tell the people in the meeting that you're recording. Recording starts only when you tap **Start recording**.

To open it from outside the app, touch and hold The Machine's icon and tap **Record meeting**, or add the **Record meeting** tile to Quick Settings or the widget to your home screen.

It keeps recording with the screen off or in another app. The notification shows the time, **Pause** or **Resume**, and **Stop**. A call pauses it, and it goes on when the call ends. Up to 2 hours of audio.

Your Machine turns it into meeting notes and follow-up to-dos, the same as a recording from the [watch](wear-os.md#record-meeting-notes). It names the notes after the calendar meeting at that time, when exactly one overlaps. Each 30-second clip is deleted from the phone once your Machine has it.

At the start of an in-person meeting on your calendar, with someone else in it and no video link, the phone asks **Record <meeting>?**. Tap it to open **Record meeting** with that meeting named, then **Start recording**. Its notes go to that meeting. Turn **Offer to record in-person meetings** off on the same screen.

Without a connection, the recording waits on the phone and goes when you're back online. **Record meeting** lists it with **Send now** and **Discard**. **Discard** removes the waiting recording from the phone and the list. If it couldn't be removed, it stays in the list so you can try again.

If the app is closed while recording, what it recorded so far is kept and sent.

## Wear OS watch

The Android app ships with a companion app for Wear OS 4 and up, with no separate sign-in: full [Talk live](talk-live.md#on-your-watch) from your wrist, a complication, tile and list for your to-dos (**Talk**, **Mark done**, and **Snooze**), and meeting note recording. See [Wear OS watch app](wear-os.md).

## Share to The Machine

In any app, tap Share and pick The Machine. A **New to-do** opens with the text, link or files you shared in it. Check it, add a date if you like, and add it. Nothing is added until you do.

On an iPhone or iPad, share a few things in a row and open the app after: they are all there, in the order you shared them. What doesn't fit in one to-do (5 files) opens the next time you open the app.

A file alone is enough, like an invoice or a letter. Your Machine reads a PDF's text and fills in the to-do: what it is, the next step and its date. The file goes straight to your Machine and stays there.

The dashboard installed as an app on Android takes shares too: pick it in the share sheet the same way.

Plans and billing aren't shown in the app. **Open account** in **Settings** stays, to delete your account.
