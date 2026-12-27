---
title: Problems on your computer
area: troubleshooting
summary: Your Machine reads its computer's own logs and tells you about real problems, with the cause and a fix. A fix runs only when you tap Do it.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
---
## What it reads

On Linux with systemd, your Machine reads the log of your own user session: your own services and the crash reports of your own programs. On Omarchy it also checks Hyprland and the bar. It never reads the whole system's log and never asks for more access.

It reads which service stopped, how it ended and which program crashed. Never what a log line says, so no log text is kept or leaves your computer.

## What counts as a problem

A service that keeps restarting, one that failed several times in a day or stays down, one that ran out of memory, and a program that crashed. On Omarchy also a Hyprland or bar crash, and errors in your Hyprland settings.

A single restart or a single failed run is normal and stays quiet. So does a service that failed a few times or ran out of memory and then ran fine again, like one that dropped with your network and came back, and a failed service nothing asks to run: one that isn't enabled and that no other service or timer starts.

A job started only by a timer isn't down while it waits for its next scheduled run. A to-do appears if it fails twice in a row or three times in a day. A later successful run closes that to-do even if the job is inactive between runs.

Browsers that tests and agents drive (headless, Playwright, Puppeteer, CI) stay quiet, and so does a program that stops while its service is being stopped or restarted. So do developer runs: what a coding agent runs, tests, and programs run from a temporary or cache folder. A program that crashes again and again makes one to-do that says how often and when.

A script is named by its own name, like machine/backup/core.py, not by python3 or node. A service your Machine runs for one of your connections is named after it, like Signal.

## What you get

A to-do that says what happened in plain words, why it matters and what you can do. The commands that show why are under Show more, except for a service that keeps restarting: its chat looks into that for you. Ask in its chat and The Machine looks into it. Anything it changes waits for your OK, as with Do it.

When there is a safe fix, the to-do has Do it. For a service of yours that stays down it starts it again, and on Omarchy it brings the bar back. Do it runs only that command, and the result shows in the to-do's chat. It never touches The Machine's own services or an OpenClaw Gateway, if you have one.

Say why with Not needed and it holds for the next one: "no to-do when I can't do anything about it" keeps that kind of problem quiet, for this service or for all of them, as your words mean it. One that stays broken still comes up, unless you say you don't want that either. Learning shows what was kept, and forgetting it there brings those to-dos back.

The same problem brings at most one to-do every two weeks, and never while its to-do is still open. At most two new ones a day. A to-do about a service that is down closes on the next Machine health check once the service runs again or is cleared.

For a service that keeps running, a to-do about past failures, restarts or memory closes once it has run fine for at least 30 minutes. A to-do about past failures stays open while its chat is in use.

## In a terminal

`assistant doctor` lists the same problems from the last day.

## Other computers

On macOS, Windows and computers without systemd it reads nothing and says so in `assistant doctor`.

On a hosted Machine the server is ours to keep running: its problems go to The Machine team, not to you as to-dos.

## Turn it off

Set `"computer_logs": false` in config.json and restart the service.
