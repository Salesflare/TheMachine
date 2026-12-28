---
title: Admin
area: graph
summary: What you ordered, what can still be returned, what is under warranty, your subscriptions and contracts and every purchase, from your email.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/near.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
---
**Admin** is an experiment. When it's on for your Machine, it shows in the sidebar. It stays private: nothing in it is shared with a team or a Fleet.

Your Machine finds the orders, invoices, receipts, parcels and warranties in your email and puts what belongs together on one line. There is nothing to fill in.

One order is one line, whoever writes: the marketplace, the shop that sells there, the payment service and the parcel company. The line names the marketplace first, then the shop.

## What is on the page

- **On its way**: parcels that aren't there yet, what to pick up on top, with the day the shop gave and a link to follow the parcel where the carrier has one. A parcel nobody wrote about for a month leaves this list.
- **Can be returned**: until which day a purchase can be returned, the first to end on top. When an email only says "30 days from delivery", the day is worked out, and the line says so.
- **Under warranty**: until when, with the warranty and the invoice one press away.
- **Subscriptions and contracts**: what you pay for again and again, with the next charge, the price and what it all costs a year. What needs you soonest is on top: a trial that ends, a last day to cancel, a price going up.
- **Vouchers, inspections and certificates**: gift cards and store credit with what they are worth, the next car or boiler check, permits and certificates, the first to end on top. Press **I used it** once a voucher is spent. Discount codes from ads aren't in it.
- **All purchases**: the newest first. Search by thing, shop, order number or serial number.

Press a line to see what is known about it and which email says it. Its files open from there too.

When an update teaches it something new, like vouchers and inspections, it looks once more at the mail it already read, for that only, while you aren't using it.

At first your Machine reads the past year a little at a time, the last two months first. On your own ChatGPT plan that takes a day or two, on Included AI a few weeks. The page says how far it came and when the rest is there.

## What you add yourself

**Add a purchase**, next to **All purchases**, is for what no email tells: a shop on the corner, a paper receipt. Type it, or pick a photo or PDF of the receipt: your Machine reads it and fills in the form. Check it, then save. The receipt stays with the purchase.

Open something you bought to add what no email says:

- **Add warranty or serial number**: the last day of the warranty, the serial number, and the warranty or receipt itself as a PDF or a photo. The file stays with the purchase.
- **It arrived**: for a parcel no email says arrived. A return or warranty term that starts at the delivery starts then.
- **Put with a purchase**: a parcel or warranty that stands on its own goes with what you bought around that time.
- **Separate**: an email that is about something else gets its own line.
- **Same order?**: when a marketplace and a shop may have written about one order and nothing says it for sure, the line asks. Open it to see the other one, and say yes or no.

**Undo** takes each of them back.

## Manuals

Open something you bought and press **Find the manual**. Your Machine searches the web once, with only the name of the thing, and links the manual when it finds it on the maker's own site. The link stays with the purchase. When it isn't sure, it says so. It never looks for manuals by itself, and only offers it for things with a model name in the email.

## Subscriptions

The list has what your Machine read in your email and what the **Subscriptions and trials** routine found, each one once. Energy, water, internet and phone contracts are on it too, with what you used when the yearly bill says so.

When an email gives only the terms, like "12 months, two months' notice", the end and the last day to cancel are worked out, and the line says so. For insurance and other contracts that renew by themselves, the days move on to the next term.

Open a subscription and press **Keep** or **Cancel it**. It is one decision with the to-do of the routine: what you keep here isn't asked about there, until its price changes. **Cancel it** gives their cancel page or a draft asking them to cancel, which goes only when you send it.

One that ended, or that stopped charging, leaves the list by itself.

## What comes near

Above your to-dos, one quiet line says what ends soon: the last day to return something (three days before), a voucher or a last day to cancel (two weeks), an inspection (a month). The end of a warranty shows only while a to-do about that thing is open. There are two lines a day at most, each one once. They are no to-dos and never send a notification. Press one to open it here, or ✕ to close it.

## When something isn't right

When a name, amount, day or Work or Personal is wrong, open the line and press **Correct**. What you fill in stays, also when more email comes in.

Press ✕ on a line, or open the line and press **Not right**. In the lists above **All purchases** that takes it off that list only. Under **All purchases** it takes off the whole purchase. It stays away, also when more email comes in. **Undo** brings it back.

**Not sure** shows where you can settle it yourself. Open the line:

- No email says it arrived: fill in the last day to return it.
- Only an invoice, from a sender who never sent you anything else: press **This is mine**, or **Not right**.

An amount without a clear currency keeps the sign from the email, like $24.00, unless the shop's other orders or its country say which dollar it is.

## Late parcels

When a parcel is three days or more past the day the shop gave, and the shop hasn't written since, you get one to-do to ask where it is. It closes by itself when the parcel arrives or the shop writes.

An invoice is never shown as paid without a receipt or another proof. When you delete an email, what came from it goes too.

Ask answers from it too, like "where did I buy my phone and what did it cost?"
