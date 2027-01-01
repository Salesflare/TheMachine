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

That is **Sign in with Google**, on Machines we host and on your own computer once it's [paired with your account](friends.md#a-machine-on-your-own-computer). You come back by yourself. A computer that isn't paired uses your own Google app.

## Connect it

1. In the dashboard: **Connections**, **Analytics**, Google Search Console.
2. Press **Sign in with Google**, pick the Google account you open Search Console with, and allow access.
3. Tick the sites to follow, as many as you like, and press **Follow**. The ones with clicks in the last 28 days are ticked already. An only site is followed at once.

A **Domain property** is a whole domain with all its addresses. A **URL prefix** is only what starts with that exact address. An address inside a domain in your list stands below it, unticked: the domain's numbers count its visits already. Tick it too to also see it by itself. Each keeps its own numbers, so don't add them up.

The list of sites opens by itself once you've signed in. Closed it? Search Console in **Connections** has **Choose sites**, and nothing comes in until you've chosen.

Connected with your own Google app before? That keeps working. **Reconnect** moves it to **Sign in with Google**, with your sites and numbers as they are, when you pick the same Google account.

## With your own Google app

Only on a computer that isn't paired with an account. `assistant connect search_console` does it too. Keep **Work** (or pick **Personal**), press **Connect**, pick the Google account, press **Open Google** and allow access there.

Do this in The Machine's app, on your phone or computer: it goes on by itself once you've allowed access. So does a browser on the Machine's own computer.

In another browser, press **Open in The Machine’s app**: the setup goes on there, and the page you left follows by itself. Without the app you do it right there: allow access, then copy the address of the page that doesn't open and paste it in the dashboard. If the app doesn't open, the page shows these steps by itself.

Closed Google's page, or came back late? The setup is still open: press **Open Google again**.

If it says the Search Console API is off in your Google Cloud project, press **Open Google Cloud** there. Sign in with the account that made your Google app, press **Enable**, wait a minute, then press **Try again**. If Google ends the sign-in later, Search Console in **Connections** asks you to sign in again.

Is your site new in Search Console? Google can take a few days before it has numbers. Its card says so, and they come in by themselves.

## Change your sites

Open Search Console in **Connections**, **Details**, and press **Change** next to **Sites**. You don't sign in again. A site you untick gets nothing new, and what's here stays. **Reconnect** is only for signing in again.

## Remove it

In the dashboard: **Connections**, open Search Console, **Details**, then **Disconnect**. Its sign-in goes from your Machine. What it already brought in stays.
