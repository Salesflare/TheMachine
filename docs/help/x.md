---
title: X
area: connections
summary: Your mentions, replies and direct messages on X, read in your Machine's own browser. Sends only after you approve.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
---
## What it reads

Your mentions, replies and direct messages on X, in your Machine's own browser, signed in as you. It marks nothing as seen and can't read encrypted X Chat.

A message from [Android notifications](android.md) can bring the next check forward during waking hours. If it matches a chat in [Inbox](inbox.md), a preview shows until the full message arrives.

## What it can send

A direct message when you press **Send** in [Inbox](inbox.md), or a reply or direct message you approve on a to-do. Your Machine uses the account connected to the conversation and waits if it is still switching accounts for another X request.

X is moving accounts to a new web app. If yours has it, replies can't go out through your Machine yet, so a reply you approve stops before anything is posted and says so. Direct messages still send.

This doesn't go through X's official API. Reading and an occasional reply you approved is very unlikely to cause trouble; mass or automated sending can get an account blocked.

Reactions show on the direct message they're on. Use X itself to react to a direct message. This connection can’t send reactions.

## Connect it

On a hosted Machine:

1. Open your setup page at app.themachine.computer/setup and go to **More sources**.
2. Open X, type your handle without the @, sign in to X in your Machine's browser when it asks, then press **Connect**.

On your own computer:

1. In the dashboard, open **Connections**, then **Chat**, and pick X.
2. Pick **Work** with its company, or **Personal**, type your handle without the @, and press **Connect**.
3. Press **Sign in to X** and sign in in your Machine's browser. It connects by itself once you're in.

Or run `assistant connect x` in a terminal.

If X signs your Machine out, see [Signed out of a site](signed-out.md).

## Remove it

- In the dashboard: **Connections**, open X, **Details**, then **Disconnect**. It stops reading. What it already brought in stays.
- On a hosted Machine you can also press **Remove** next to it on your setup page.

## Sign it out on X

In X, open Settings, Security and account access, Apps and sessions, Sessions, and log out the session of your Machine's browser.
