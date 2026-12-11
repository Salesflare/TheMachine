---
title: Salesflare CRM
area: connections
summary: Accounts, contacts and deals, so it knows who matters. It reads with your API key.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
---
## What it reads

Your accounts, contacts and deals in Salesflare, and each account's feed: colleagues' emails you weren't on, and meetings with notes.

In the [Inbox](inbox.md), a Salesflare email conversation is listed under the customer's name and shows the subject, as Gmail does. Open the conversation to read what was sent. If the latest email led to a to-do that was marked done or not needed, its row keeps that link. To-dos that close as **Looks done** stay out of the Inbox row.

Emails keep their paragraph spacing and single line breaks, with a blank line between the signature and the quoted message below it. Older emails regain their spacing when they come through a regular sync.

## What it can change

Nothing. (On your own computer, the `join_pipelines` setting can make it add you to accounts in chosen pipelines. It's off by default.)

## Connect it

1. In Salesflare, open [Settings, API keys](https://app.salesflare.com/#/settings/apikeys) and create a key.
2. On a hosted Machine: open your setup page at app.themachine.computer/setup, go to **More sources**, open Salesflare CRM, paste the key and press **Connect**.
3. In the dashboard: **Connections**, **Customers**, Salesflare CRM, paste the key and press **Connect**. Its card then shows how far it is.

## Sync details

Under **Connections**, **Customers**, Salesflare shows how far it is: accounts checked this round, any skipped because Salesflare was too slow, and any your API key can't open (**without access**). A round that runs for hours says it may be stuck.

Its tiles count the accounts it read this week and the emails and meetings it brought in.

A few accounts without access are nothing to fix: the rest comes in as usual. If your API key opens no account at all, the card says **Needs your help**: use the key of a user who can see them. A new key starts afresh and reads the last week again. If Salesflare keeps timing out but each retry gets through, it says Salesflare is **slow at times**.

If Salesflare hasn't switched on feed access for API keys for your team, the card says so: no emails or meetings come in until Salesflare support switches it on. It checks again every 10 minutes on the first day, then about every hour, and goes on by itself once it works.

- **Stop**: nothing new comes in until you press **Start**. It goes on where it was.
- **Restart sync**: starts over and reads the last week again. Nothing it brought in is lost.
- **API keys**: opens Salesflare's API keys page, to make a new key.

## Remove it

- In the dashboard: **Connections**, open Salesflare, **Details**, then **Disconnect**. What it already brought in stays.
- On a hosted Machine you can also press **Remove** next to it on your setup page.

## Revoke it in Salesflare

Delete the API key in Salesflare, under Settings, API keys.
