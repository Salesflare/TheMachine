---
title: Machine health
area: connections
summary: Your Machine's own log, so it spots its own trouble. It only reads.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
---
## What it reads

Your Machine's own log: failed runs, refused handoffs, Telegram messages that didn't go out, and The Machine's own errors. A to-do tells you when something needs fixing.

A to-do can appear when local records confirm that your message in the private Telegram bot chat went unanswered. The Machine may have stopped before sending a reply, or Telegram may have failed to deliver it. The to-do gives the date and time you wrote. Open that chat and reply to your original message. The request text stays out of the review.

While a reply can still be retried or its delivery is uncertain, the alert stays in Machine health. If a reply is later confirmed, the to-do closes by itself.

On your own computer, Machine health can also bring you **Finish installing the last update**: one part of an update needs a short restart at night, and a few nights could not do it. Ask in its chat and The Machine finishes it. It closes by itself once that part is in.

When the nightly update fails, or your Machine hasn't been up to date for over a week (the computer is off or asleep every night, something runs every night, or the update is switched off), you get one to-do, **The update needs a look**, with the reason. It closes by itself once the update is in.

Most failed updates need nothing from you: the next night tries again. When there is something you can do, like updating Node.js or restarting the computer, the to-do says so. You can also ask in its chat, and The Machine looks into it.

## Fixes an update set aside

When The Machine updates and one of its own fixes no longer fits the new version, the update sets that fix aside and goes on, so your Machine never stays on an old version. A to-do, **Redo a fix the update set aside**, names the fix.

**Redo it** has your Machine make it again on the new version, as with any fix of its own: you see the change and tap **Merge fix**. Once it is merged, the old copy is dropped. Or close the to-do.

## Your own files an update kept

When a new version brings a file with the same name as one you added yourself, the update renames yours instead of overwriting it and goes on. A to-do says how many it kept and lists each old and new name. Close it once you've checked them.

## What it can do

It checks local records. It does not resend messages.

## Connect it

- On a hosted Machine it is on your setup page, under **More sources**, as Machine health. One per Machine.
- On your own computer: **Connections**, **Other**, Machine health. Or run `assistant connect gateway`.

## Remove it

- In the dashboard: **Connections**, open it, **Details**, then **Disconnect**.
- On a hosted Machine you can also press **Remove** next to it on your setup page.

There is nothing to uninstall anywhere else.
