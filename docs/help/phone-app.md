---
title: Install the app and turn on notifications
area: getting-started
summary: Install The Machine on your phone or computer and get a notification for each to-do. Telegram is optional.
covers: phone-app
code: manifest.webmanifest, sw.js, dashboard.html
order: 3
---
Install The Machine as an app on your phone or computer to get a notification for each to-do, result and reminder, within your [work hours](work-hours.md). Pick what it sends in [Notifications](notifications.md).

The **Get more out of The Machine** to-do at the top of To-dos has a row for each: **Get the phone app** (see [The mobile app](mobile-app.md)), **Get the desktop app** (see [The desktop app](desktop-app.md)), **Turn on notifications**, and **Install on this computer**. Only what that device doesn't have yet shows. The × on a row closes it. The same controls stay in **Settings**, **General**, **This device**.

**Install on this computer** shows only on a computer without the desktop app, like a Chromebook.

In the phone app, **Get a ping when something needs you.** shows while notifications are off. **Turn on** asks the phone, or opens its settings. **×** hides it for 7 days.

The phone app never asks the phone by itself. Once your first to-dos are there, a short **Never miss what needs you** note offers **Turn on** and **Not now**. After **Not now** it shows again after 1 day, then 3 days, then a week, 5 times at most. If the phone said no once, the app only offers **Open settings**.

## On a computer (Chrome or Edge)

1. Open your dashboard and click **Install app** in Settings, **General**, **This device**, or **Install** on its row in that to-do on a Chromebook.
2. The Machine opens in its own window. Pin it to your taskbar or dock.
3. Click **Turn on** on its row and allow notifications. A test notification shows up right away.

## On a Mac (Safari)

1. In Safari's menu bar, choose File, then Add to Dock.
2. Open The Machine from the Dock and click **Turn on**.

## In Firefox

Firefox can't install it as an app. Notifications work in the tab: click **Turn on** on its row, or the bell next to **Notifications** in Settings.

## On an iPhone or iPad

1. Open your dashboard in Safari. iOS 16.4 or newer is needed.
2. Tap Share, then Add to Home Screen.
3. Open The Machine from your Home Screen and tap **Turn on**.

Notifications only work from the Home Screen app, not in a Safari tab.

## On Android

1. Open your dashboard in Chrome, open the menu and tap Install app.
2. Open it from your home screen and tap **Turn on**.

## Check or change it

In **Settings**, **General**, **This device**, the bell next to **Notifications** turns them on or off for that device only, and **Send a test** sends one to it.

Blocked? On a computer, click the icon left of the address and allow Notifications. On an iPhone, open the Settings app, Notifications, The Machine.

## Opening fast

The app opens with your last to-dos right away, then updates them. That copy stays on the device, encrypted, for at most 7 days, and goes when you sign out.

## Offline and spotty wifi

On a plane or a train the dashboard keeps working. A bar at the top says **Offline** and when what you see was last updated. Your to-dos, their chats, the Calendar and the Graph lists open from the device.

- **Snooze**, **Not needed**, **Mark done**, **Reopen** and chat messages to The Machine wait on the device, with **Cancel**. They go through by themselves once you're back online.
- Messages to other people never wait: send again when you're back.
- What you type in a chat stays on the device until you send it, also through a reload.
- The app keeps trying by itself. **Try now** tries at once.
- A Machine of your own is reached through Tailscale, and a phone can turn Tailscale off in the background. When your Machine can't be reached that way, the bar says **Tailscale may be off on this device**. On a phone, **Open Tailscale** opens it (or its store page) so you can turn it back on.
- A busy Machine can take a while to answer. The app then says **Your Machine is slow to answer** and keeps what you see. That is not offline.

## More devices

Sign in on each device the same way. On a hosted Machine, a passkey per device makes signing in quicker: in **Settings** › **Account**, press **Manage** next to Sign-in. There you also rename or remove a passkey, sign out of the app on a device, and remove a phone that gets notifications.

To read your Android phone's notifications as a source, see [Android notifications](android.md).
