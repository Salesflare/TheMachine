---
title: Error reports
area: security
summary: When something breaks, your Machine tells The Machine team what failed and where in the code. Never your messages, names or addresses.
covers: error-reports
code: machine/error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
---
## What it is

When something in The Machine breaks, your Machine sends our team a short, anonymous note about the error, so we can fix it before anyone reports it. It's on by default and needs [The Machine Network](/network).

## What goes

Only this, per kind of error:

- the kind of error, like `KeyError`, and for an error in The Machine's own service the step that ran into it;
- for a sync or the app's page, its message with anything specific taken out: numbers, ids, quoted text, email addresses, links, file paths, keys and any word that could be a name. An error in the service itself sends no message at all;
- where in The Machine's own code it happened, never a folder on your computer;
- the app version, how often it happened, and when first and last.

For example: `IndexError.fault_event`, at `machine/faults.py:fault_event:246`, version `05b17ee6ac79`, 1 time.

## What never goes

What your messages, to-dos, drafts or chats say. Names, email addresses, phone numbers, links or passwords. Which account or person it was about.

## Where errors come from

- background work: checks of new messages, preparing to-dos, chat, connections and syncs;
- the dashboard, in your browser or the app, including errors it showed you;
- requests from the dashboard that fail or time out: which one, never what it sent;
- coding agent jobs that fail: the tool and the kind of failure only, like signed out or usage limit, in our own words;
- your AI's short test when it fails: the AI's error, with anything specific taken out;
- the nightly update on your own computer when it fails or falls behind: only its step or reason.

A check that stopped at your AI plan's usage limit is not an error and isn't sent: it waits for the reset. Neither is one that failed because your AI is signed out: **Needs you** asks you to sign in again. Nor one that failed because your provider refused your own API key, or its account is out of credits: **Needs you** says what to fix.

When Signal, WhatsApp or Telegram stops until you link it again, that's counted once when it stops, not at every sync. Its card in **Connections** asks you to link it again.

A connector you added yourself (your own file in `connectors/`) sends only its service name and its error's label, like `notes` and `notes_http: HTTP unauthorized`, so we can help fix it. Nothing else from its code. Its connection card shows the full error.

Repeats of the same error are counted, not sent again. At most one batch goes every 10 minutes. We keep them 30 days.

## Pacing

Background work waits when your AI plan's limits run low, to keep room for your own chats (see [Your AI model](model.md)).

While error reports go, your Machine also tells us once a day how often that happened: per pause, the hour, which limit, how long and how many jobs waited. Nothing about what the jobs were.

## Turn it off

In **Settings**, **Security**, turn off **Help improve The Machine**. It also stops [learnings, votes](share-learnings.md) and Help topics. Nothing more is recorded or sent, and what was waiting is deleted. Errors still show on your own Machine, which can offer a fix.

See [Security and privacy](security-and-privacy.md).
