---
title: Google Search Console
area: connections
summary: How your sites do in Google Search, from Google Search Console. It only reads.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
---
## What it reads

For each site you follow: clicks, impressions, click rate and average position per day. The last 30 days when you connect, then each new day. Google needs two or three days to settle a day, so the newest numbers are a few days old.

Each new day also refreshes an overview of the last 28 days: how they compare to the 28 before, your top searches and pages, and the ones that clearly gained or lost clicks. Google leaves out rare searches, so the searches add up to less than your total.

Ask about these numbers in chat, or find them in Search. They never make to-dos.

## What it can do

Nothing in Search Console. It only reads, and never changes your sites, sitemaps or users.

## What it asks for

Permission to view Search Console data, on the Google account you pick. This is a sign-in of its own: what that account already does here, like mail and calendar, stays as it is.

It works on a Machine on your own computer, once Gmail or Google Calendar is connected there with your own Google app. Machines we host don't offer it yet.

## Connect it

1. In the dashboard: **Connections**, **Analytics**, Google Search Console. On your own computer, `assistant connect search_console` does the same.
2. Keep **Work** (or pick **Personal**) and press **Connect**.
3. Pick the Google account you open Search Console with, press **Open Google** and allow access there.
4. Pick your sites. When Search Console has a whole domain, its separate addresses are part of it and aren't listed.

In The Machine's phone and desktop apps, and in a browser on the Machine's own computer, it goes on by itself once you've allowed access. In a browser on your phone or another computer, it ends on a page that doesn't open. That's right: copy that page's address, go back to the dashboard and press **Paste**. Closed Google's page, or came back late? The setup is still open: press **Open Google again**.

If it says the Search Console API is off in your Google Cloud project, press **Open Google Cloud** there. Sign in with the account that made your Google app, press **Enable**, wait a minute, then press **Try again**. If Google ends the sign-in later, Search Console in **Connections** asks you to sign in again.

To follow other sites, open Search Console in **Connections**, **Details**, and press **Reconnect**.

## Remove it

In the dashboard: **Connections**, open Search Console, **Details**, then **Disconnect**. Its sign-in goes from your Machine. What it already brought in stays.
