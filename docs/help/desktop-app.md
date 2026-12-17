---
title: The desktop app
area: getting-started
summary: The Machine on Windows, Mac and Linux: your dashboard in a window of its own, and a robot in a corner of the screen.
code: desktop/README.md, desktop/src/record.rs, desktop/src/record/mac.rs, desktop/src/record/mac_start.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
---
The desktop app opens your dashboard in a window of its own. A small robot stands in a corner of the screen: click it to add a to-do, ask about your messages, or see what is for you. It is a prototype.

## Download it

Each link always has the newest version:

- Windows 10 or 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac with macOS 14 or newer: the [Mac App Store](https://apps.apple.com/app/id6829875215). For macOS 13, or without the store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: the [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), the [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) for Ubuntu and Debian, or the [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) for Arch and Omarchy

Your dashboard has them too. On a computer, **Settings**, **Apps** lists all three, with **This computer** on yours; the Mac's opens the Mac App Store. The **Get more out of The Machine** to-do has **Get the desktop app**, which gets the one for your computer, or opens the Linux steps below. It goes once the app is signed in to your Machine. Neither shows on a phone or inside the desktop app.

## Windows

Open the installer. It installs for you alone, without an administrator, and is signed by Salesflare. On a computer where nothing used WebView2 before, it takes a few seconds more to get that ready, so the app starts at once after it. The app updates itself (see Updates below).

## Mac

Get it from the Mac App Store, on macOS 14 or newer with Apple silicon or Intel. The store keeps it up to date.

The zip is the same app for macOS 13 or newer. Unpack it, move The Machine to Applications and open it there. macOS asks once whether to open an app from the internet: choose Open. It is signed and notarized, and updates itself.

## Linux

- Any distribution: make the AppImage executable with `chmod +x` and start it. If it says FUSE is missing, install `fuse3`.
- Ubuntu 22.04, Debian 12 or newer: `sudo apt install ./the-machine-desktop-amd64.deb`. It brings WebKitGTK and gtk-layer-shell with it.
- Arch and Omarchy: put the PKGBUILD in an empty folder and run `makepkg -si` there. It downloads that version, checks it against the checksum in the file, and installs it. On Hyprland, as Omarchy has it, the robot stays above other windows without a window of its own.

The AppImage updates itself when it is in a folder of yours, such as ~/Applications. The .deb and the Arch package stay with apt and pacman: Settings says when a newer version is out, with Download for its .deb or PKGBUILD. An AppImage unpacked into a folder doesn't update itself; use the AppImage as it is.

## Updates

On Windows, on a Mac outside the store, and as an AppImage, the app looks for a new version every few hours and downloads it. It installs it when that interrupts nothing: when you quit the app, right after it starts, or once none of its windows has been open for half an hour. It never installs while a window of it is open.

To install it right away, use the app's icon by the clock, or its Settings. After an update, its Settings say so.

## Check a download

Every file has GitHub's build provenance, which shows it was built from The Machine's code by its own workflow. With the [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Sign in

The first time, its window opens to sign in. For a hosted Machine or one on The Machine Network, it opens your account in your browser and comes back. A self-hosted Machine takes its own address, from a computer on your Tailscale network. On the computer your Machine itself runs on (Linux or macOS), the app signs in by itself, without Tailscale.

A page of your Machine can bring the app to the front with its own link, `computer.themachine.desktop://open`. The link only opens the app, or one of your to-dos in it.

When **Open in The Machine** or **Chat** on a task in Todoist, Microsoft To Do or Google Tasks opens in your browser, on a computer where you use the desktop app, the page asks **Open this to-do in the desktop app?** **Open** opens it there. The browser page keeps working too.

The **Open in The Machine** link in the body of a TickTick copy works the same way.

To have the dashboard as an app of Chrome or Edge instead, see [Install the app](phone-app.md).

## The robot

The robot goes away while the app's window is in front, and comes back when another window is, or when you minimize or close it. With more than one monitor it stands on the one the app's window is on, until you drag it elsewhere (on Hyprland, Sway and KDE on the main one). To turn it off or on: Settings (Ctrl+comma, or Command-comma on a Mac), Show the robot.

Its box says when your Machine is restarting, or doesn't answer three tries in a row. The line goes as soon as it answers.

## Record a meeting

On Mac and Linux, the app can record a call without a bot joining. On Mac, recording works on Apple silicon and Intel. The signed download on macOS 14.4 or later can record your microphone and the sound your Mac plays. The Mac App Store app and older macOS versions record just the microphone; the app says so before it starts. On Linux the app records both when computer sound is available.

On Mac, choose **Record a meeting** in the robot’s menu or the menu bar. macOS can ask for microphone and system audio access after you choose Record. If microphone access is off, the app can open Microphone Settings. If computer sound can’t be checked, play a sound and choose Check Again, open System Audio Settings, or choose Record Microphone Only. Meeting recording doesn't capture the screen.

When a Zoom, Meet or Teams meeting on your calendar is going on, the robot asks whether to record it (without the robot, a notification does). It never records until you say Record. Meetings whose notes already come from Zoom, Meet or Teams aren't offered; Record a meeting in the robot's menu records any call.

While it records, the robot shows a red dot and the time. Click it to pause or stop. It stops after 2 hours, or when the app can tell the call ended. If it can’t tell, use **Stop**. Tell the people in the meeting you're recording. When computer sound is included, mute other apps you don't want to record.

Your Machine gets the sound in 30-second clips, keeps only the text, and makes the notes and to-dos as for a recording from your [watch](wear-os.md). Without a connection the clips wait on your computer, readable only by you, and go later. A recording only ever goes to the Machine you were signed in to when you made it.

The app's notifications follow the **Desktop** column in **Settings**, **Notifications** of the dashboard. See [Notifications](notifications.md).
