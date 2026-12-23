---
title: LeadDelta
area: connections
summary: Emails, phones and jobs of your LinkedIn connections, put on people you already know. It only reads.
covers: connector:leaddelta
code: connectors/leaddelta.py, machine/people/leaddelta.py, onboarding.py
site: Connect, More sources, Remove
---
## What it reads

Your LinkedIn connections as LeadDelta keeps them: name, email addresses, phone, title, company and location. It reads the whole list about once a day.

It adds to people already in your [Graph](graph.md) and never adds new ones. A connection matches by email address first, or by name when only one person in your Graph and one connection have it. A match gets the title, company, location and phone, and its email addresses, so a later email from one of them is that person from the first message.

When someone's title or company changes, their page says so once, the same line LinkedIn's connections write. It brings in no messages and makes no to-dos.

## What it can do

Nothing in LeadDelta. It only reads, and never changes, tags or deletes a contact.

## What it asks for

An API key from LeadDelta, on its paid plans. LeadDelta has no sign-in for apps, only this key. The key could change your LeadDelta data too, so The Machine only ever asks for your contact list.

## Connect it

1. In LeadDelta: **Integrations**, **API Key**, **Generate API Key**. Copy it.
2. In the dashboard: **Connections**, **Customers**, LeadDelta. Or on a hosted Machine's setup page at app.themachine.computer/setup: **More sources**, LeadDelta. On your own computer, `assistant connect leaddelta` asks for it too.
3. Paste the key and press **Connect**.

It checks the key right away. If LeadDelta later refuses it, LeadDelta in **Connections** asks for a new key.

## Remove it

- In the dashboard: **Connections**, open LeadDelta, **Details**, then **Disconnect**. What it already added stays.
- On a hosted Machine you can also press **Remove** next to it on your setup page.
- **Delete permanently** on a person also removes what LeadDelta had on them, and they aren't brought back on the next read.

## Revoke it in LeadDelta

In LeadDelta: **Integrations**, **API Key**, then make a new key or remove it.
