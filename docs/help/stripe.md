---
title: Stripe
area: connections
summary: Failed payments, disputes, cancellations and big new subscriptions. It only reads.
covers: connector:stripe
code: connectors/stripe.py, machine/fleet/shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
---
## What it reads

Events on your Stripe account that may need you: failed payments, disputes, cancellations and big new subscriptions, with the customer they belong to. A customer's email links the event to that person and their organization in the [Graph](graph.md).

A failed payment says what it was for (a first payment, a renewal) and when Stripe tries again. It doesn't say why the card was declined: Stripe's event leaves that out, so open it in Stripe for the reason.

In a Stripe account you connected yourself, a failed payment becomes a to-do when Stripe won't try again, and a dispute when it needs an answer. Several small ones can come as one to-do. While Stripe still retries, or when a teammate already has it in hand, there should be none. A failed payment or a dispute never marks a to-do as done. In an account a teammate shares with you, it is theirs to act on.

Your Machine reads new events every 15 minutes. To read them right away, press **Check now** on **To-dos**.

## What it can do

Nothing in Stripe. It never refunds, retries or changes anything. It asks for read access only, and Stripe shows that before you install it.

## Connect it

Sign in with Stripe, the easy way:

1. In the dashboard: **Connections**, **Customers**, Stripe. Or on a hosted Machine's setup page at app.themachine.computer/setup: **More sources**, Stripe. On your own computer, pair it with your account first.
2. Press **Sign in with Stripe**. Stripe asks which account, and shows what The Machine may read.
3. Press **Install**. You're back where you started, and Stripe is connected.

On your own computer, you can paste a restricted key instead:

1. In Stripe, create a restricted key with Read on Events, Customers and Account, and None on everything else. Add Read on Charges to see which customer a dispute is from.
2. Find your account ID (acct_...) under Settings, Business details.
3. Open Stripe as above (or run `assistant connect stripe`), open **Or paste a restricted key**, paste the account ID and the key, then press **Connect**.

On your own computer, when Sign in with Stripe isn't available yet, Connections says so and opens this form straight away.

## Connect it once for your team

In a Work Fleet, an owner or admin connects Stripe once and shares it with the team:

1. Connect Stripe on your own Machine (above). The Fleet tab's **Shared connections** box also has **Connect Stripe**.
2. On the Fleet tab, open **Share Stripe**. Everyone is ticked; untick who shouldn't get it. Press **Share**.

Teammates' Machines can then read it too. Connections shows who shared it, and only the Fleet's admins can change or stop it. Your Machine renews their access every hour, so while it is off, their Stripe pauses. Nobody gets your sign-in itself. Signing in with Stripe again keeps it shared. Details: [Fleets](fleet.md).

Shared a pasted key? Teammates may still hold it, so signing in with Stripe adds the sign-in next to it and the key stays shared. To switch, **Stop sharing**, revoke the key in Stripe, then share the sign-in.

A teammate who also connects the same Stripe account themselves reads it once: the shared one rests.

Stripe connected through a service whose one key opens other apps too can't be shared. Connect Stripe directly for the team instead.

## Remove it

- In the dashboard: **Connections**, open Stripe, **Details**, then **Disconnect**. What it already brought in stays.
  Connect the same account again and it goes on where it was: nothing comes in twice.
- On a hosted Machine you can also press **Remove** next to it on your setup page.
- Shared with a Fleet: **Stop sharing** on the Fleet tab first.

## Revoke it in Stripe

- Signed in with Stripe: in Stripe, open Settings, Installed apps, and uninstall The Machine. Its access ends right away. On a hosted Machine, Stripe then disconnects by itself, usually within a few minutes. On your own computer, or when you share it with a Fleet, it stays listed and asks you to sign in again until you disconnect it.
- Restricted key: in Stripe, open Developers, API keys, and delete or roll the key.
