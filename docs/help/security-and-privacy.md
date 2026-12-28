---
title: Security and privacy
area: security
summary: Your own private Machine, mail stored encrypted, and nothing sent without your OK. The short version, with links.
covers:
code: machine/message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
---
## In short

- Your own Machine: a hosted one runs in the EU cloud, just for you, never shared. Or run it on your own computer.
- We don't read your email: messages are stored encrypted, and our support tools can't open them.
- Nothing is sent without your OK: it reads and drafts; you decide what goes out. See [Do it](do-it.md).
- Not used to train AI: we don't train AI models. Your provider works under your account and their terms. If you choose Included AI, it runs on Microsoft Azure OpenAI. Requests can also be processed outside the EU.
- Learnings for the team, unless you turn them off: now and then a few general tips and votes on tips. Names, addresses, numbers and dates are taken out first, as well as it can. See [Share learnings](share-learnings.md).
- Error reports, unless you turn them off: when something breaks, the type of error and where in the code. Never your messages, names or addresses. See [Error reports](error-reports.md).
- Usage counts on a hosted Machine: daily counts of what you did (like to-dos opened or emails sent), never their content, the hour you last used The Machine and last handled a to-do, how fast your dashboard opens (load times only, by phone or computer, app or browser), and how fast your Machine's own work goes (a few numbers a day: how often and how long, and only roughly whether it holds few or many messages). It also sends the names of settings that differ from the default, never what you typed or picked. For an on/off switch, the name shows which way it is. We keep only the latest list.
- Take it with you, or delete it: export everything from **Settings** › **General**, or delete your Machine and its backups with one button. See [Cancel or delete](cancel-and-delete.md).
- Our access is logged: every time our team reads your hosted Machine's report or its logs. Fleet owners and admins see it under **Activity**. See [Fleets](fleet.md).

## Backups

A hosted Machine backs up your data every night. The backup is encrypted on your Machine before it leaves, and stored in Microsoft Azure in the Netherlands (EU). The last 7 daily, 4 weekly and 3 monthly ones are kept, so about 3 months. They go when your Machine is deleted.

Can we open them? Yes, to restore a failed Machine: we hold the key, apart from the backups. The messages in a backup are encrypted once more, with a second key that we also hold, sealed, and that is never in the backup.

To hold a key of your own too, use **Make a recovery key** under **Backup** in **Settings** › **General** › **Export**. It is made on your Machine and shown once, so we never see it. From that night on it opens your backup and its messages without us.

A restore of a hosted Machine also keeps gone what you deleted or turned off after the backup. Your Machine keeps a short record of it, without content, next to the backups, and the restore applies it before your Machine starts.

That record doesn't cover the last 30 minutes before a server was lost, a restricted restore (support's choice when the record can't be fully used), or connections removed after a change of key.

They are a safety net, so keep your own copy of what you can't lose: **Everything**, in **Settings** › **General** › **Export**. See [Move to another computer](moving.md).

On your own computer, turn on **Backup** in **Settings** › **General** › **Export**. Every night an encrypted copy goes to another disk or a server you pick, and we have no copy. You see a recovery key once: print it or save it away from this computer. Without it the backup can't be opened.

A night that fails, because the disk is unplugged for example, is tried again a few hours later. After three days without a backup you get one to-do, **Your backup needs a look**, with the reason.

New recovery keys have 14 groups of four. Existing keys with nine groups still work.

A restore never brings back what you deleted or turned off after the backup. When it can't tell what changed after the backup, it stops, says why and changes nothing. If it fails or is stopped half way, it takes back all it put in place. After a crash or power cut, the restore says so: move the data folder aside, then restore again.

To restore anyway, add `--restricted`. What it can still trust is applied, but some of what you deleted since may come back, so connected AIs are off, follow-ups wait for you, and a Fleet's **Always** asks you first (brief facts go to **Never**).

What shares for you is off too: Team Graph sharing, the Network, Work in the second brain, what other Machines may ask, looking up work contacts and all that **Help improve The Machine** covers. Nothing is deleted, and Do it stays as you set it. What it kept or turned off is listed under **Backup**, by name: **Keep** or **Put back** each one.

An export of **Everything** with a passphrase also works: keep it on another disk, and import it to restore. See [Getting started](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Security levels

**Standard** keeps today's defaults. **Careful** shows no text in notifications, saves no sign-ins and shares less. It keeps all your history, like Standard. A Work Fleet's admin can make the Fleet Careful. See [Security levels](security-levels.md).

## Sign-in

A hosted dashboard needs a passkey, or Google or Microsoft sign-in plus an authenticator code.

New device, passkey on your phone? Press **Use your passkey**, choose your phone in the window that opens and scan the code. Afterwards you can add a passkey for the new device.

No phone with you? Open **No phone with you? Get an email link** and press **Email me a link**. Open the link on the new device to add a passkey there. It works once, for 15 minutes, and only after your Google or Microsoft sign-in on that device. You get at most 3 an hour, and an email each time a passkey is added this way.

Lost your authenticator app? Sign in with Google or Microsoft. On the page that asks for your code, open **Lost your authenticator app?** and press **Email me a link**. It works the same way. Your old authenticator app keeps working until you press **Remove authenticator app** on your account page, under **Security**.

## Connections

Each connection's article says what it reads and what it can send. Disconnect any of them any time: see [Connections](connections.md).

## Help

Help runs on your own Machine and can't see your data. Only the topic of each question goes to The Machine team, never your words. See [Ask Help](help-chat.md#what-the-team-sees).

## More

- [Security](/security): how it's built, what our staff can and can't see, and how we scan for issues.
- [Privacy notice](/privacy) and [data processing terms](/dpa).
- Found a security issue? See the [security policy](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
