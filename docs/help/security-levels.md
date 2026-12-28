---
title: Security levels
area: security
summary: One switch, Standard or Careful, sets your security and privacy settings. A Work Fleet's admin picks one for the Fleet.
covers: settings:security
code: machine/security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
---
## Two levels

Open **Settings**, then **Security**.

- **Standard**: today's defaults. Nothing changes.
- **Careful**: stricter, for when you want less on your phone and less shared.

A level is a starting point. Change any setting after, and the level shows **Custom**. Pick a level again to reset them. Standard never turns learnings or Help topics for The Machine team back on: only you do, with **Help improve The Machine**.

## What Careful changes for you

- **Text in notifications** off: a notification says "New to-do" or "Ready", not what the to-do says.
- **Offer to save sign-ins** off. Signed-in sites you saved stay until you tap **Forget all saved sign-ins**.
- **Look up work contacts** off, and no learnings or Help topics to The Machine team.
- **Check which of my contacts have a Machine** and **Let people who have my email find me** off.
- **What other Machines may ask mine** set to **Off**: no scheduling with other Machines. See [Friends and the Network](friends.md#scheduling-with-other-machines).
- In a Family, free/busy times ask you first. With Friends, meeting context is declined.

Careful keeps your history as Standard does: how your Machine did its work stays until you delete what it's about, protected on disk the same way.

## A Work Fleet's level

The Fleet's owner or an admin picks it under Fleet settings: in **Settings** › **Account**, press **Fleet**. Everyone in the Fleet sees it. When it's Careful:

- Answers to teammates wait for your OK, without names, and only about people from your work accounts.
- Intros and handoffs wait for you too.
- The team Graph shares client emails without their attachments.
- Notifications for work to-dos show no text.
- Work contacts aren't looked up.
- Your Machine doesn't check your contacts on the Network or make you findable by email, unless you turned that on yourself.
- Everyone signs in again every 7 days.
- An invite link only works for the email it was sent to.

Members can be stricter than the Fleet, not looser. Their own choices are kept, and come back if the Fleet goes back to Standard.

## The same in both

Nothing goes out without your approval. Do it and coding agents work the same. Sign-in always needs an authenticator code or a passkey.
