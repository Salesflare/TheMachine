---
title: Admin
area: graph
summary: What you ordered, what can still be returned, your subscriptions and contracts and every purchase, from your email.
covers: tab:admin
code: machine/admin/whose.py, machine/admin/pace.py, machine/admin/cost.py, machine/admin/currencies.py, machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/payments.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
---
**Admin** is in the sidebar once a mailbox is connected. It stays private: nothing in it is shared with a team or a Fleet.

Your Machine finds the orders, invoices, receipts, parcels and warranties in your email and puts what belongs together on one line. There is nothing to fill in.

One order is one line, whoever writes: the marketplace, the shop that sells there, the payment service and the parcel company. The line names the marketplace first, then the shop.

A parcel company often names only the shop. Such a parcel goes with the order whose number stands next to the parcel's in one of your emails, or with the only order from that shop it can be. When it could be from two orders, it stays apart. Once it has arrived, or nobody has written about it for a while, you find it only by its number or parcel company.

## What is on the page

Each kind has its own tab, and a tab with nothing in it isn't there. The search on top looks in all your purchases.

- **On its way**: parcels that aren't there yet, what to pick up on top, with the day the shop gave and a link to follow the parcel where the carrier has one. What should have come already stands apart, under **Should be here by now**.
- **Returns**: what arrived and can still go back, and until which day, the first to end on top. What you sent back or got money back for isn't there. When an email only says "30 days from delivery", the day is worked out, and the line says so.
  A warranty that an email names is in the opened purchase.
- **Subscriptions**: what you pay for again and again, with the next charge and the price. What needs you soonest is on top: a trial that ends, a last day to cancel, a price going up.
- **Vouchers**: also inspections and certificates. Gift cards and store credit with what they are worth, the next car or boiler check, permits and certificates, the first to end on top. Press **I used it** once a voucher is spent. Codes from ads aren’t in it.
- **All**: every purchase, the newest first. Search by thing, shop, order number or serial number.

Press a line to see what is known about it and which email says it. Its files open from there too.

When an update teaches it something new, like vouchers and inspections, it looks once more at the mail it already read, for that only, while you aren't using it.

At first your Machine reads the past year a little at a time, the last two months first. It starts after your first to-dos. On Included AI or your own ChatGPT plan it takes a day or two, on a Claude plan or an API key up to two weeks. The page says how far it came and when the rest is there.

It reads only while no more than half of your month of Included AI is used. Past that, only new email is read, and the rest follows when the next month starts.

On an API key of your own it reads with a small, cheap model, for about a dollar in all. Where your provider has none that is good enough, nothing is read until you press **Start reading**. The page says first what it costs, for the past year and for new email after that. With another main model it asks again.

What your own customers order from you isn't there. Neither are the invoices of clients whose books you keep: an invoice to a company you don't know counts as yours only while there are few of such companies.

## When a parcel arrived

Your Machine marks a parcel as arrived when the shop or the parcel company says so, or when you start to send it back. Many never say it, so press the check on the line: **It arrived**. It counts from the day it was expected, and a return or warranty term that starts at the delivery starts then. **Mark all arrived** does it for everything that should be here by now.

A week after its day, when no one wrote about trouble, a parcel moves to **Probably arrived**, lower on the same tab, for a month. Press the check if it did, or **Still on its way** if it didn't: then it goes back up for another month. A new email about it brings it back too. A parcel that was damaged, lost or went back to the shop stays until another is sent or you get your money back, for four months at most.

## What you add yourself

**Add a purchase**, next to the search, is for what no email tells: a shop on the corner, a paper receipt. Type it, or pick a photo or PDF of the receipt: your Machine reads it and fills in the form. Check it, then save. The receipt stays with the purchase.

Open something you bought to add what no email says:

- **Add warranty or serial number**: the last day of the warranty, the serial number, and the warranty or receipt itself as a PDF or a photo. The file stays with the purchase.
- **Add to a purchase**: a parcel or warranty that stands on its own goes with what you bought around that time.
- **Separate**: an email that is about something else gets its own line.
- **Same order?**: when a marketplace and a shop may have written about one order and nothing says it for sure, the line asks. Open it to see the other one, and say yes or no.

**Undo** takes each of them back.

## Manuals

Open something you bought and press **Find the manual**. Your Machine searches the web once, with only the name of the thing, and links the manual when it finds it on the maker's own site. The link stays with the purchase. When it isn't sure, it says so. It never looks for manuals by itself, and only offers it for things with a model name in the email.

## Subscriptions

The list has what your Machine read in your email and what the **Subscriptions and trials** routine found, each one once, under the name people use for it. A line needs proof that it repeats: the email says so, or the payments come at a regular pace. A loose invoice is under **Other bills**, a top-up or a data pack for a trip under **All**.

What nobody can cancel is under **Other bills** too: a tax, social security, the contribution to a health fund that the law asks. So is what a payment service keeps of your customers' payments, and a yearly invoice that names only the company. A payout to you is no cost and isn't on the page.

One product that writes under two names, the brand and the company behind it, is one line. So is one whose payment service sends receipts next to its own; what you press or change on it counts for both. Something you pay through an app store has its own name, without the store's.

After an update that sorts everything again, the page says **Sorting your subscriptions again**. The totals may change until that is gone.

A payment counts only for the company the email names, not for the portal or accountant that sent it. One that is far more than a line usually costs isn't added to it: it is under **All** as **Not sure**.

When the amount stands only in an attached PDF, it follows once the PDF is read. **Amount not found** means that nothing readable says it: open the email to see it. An invoice of 0.00 is known, and stays off the lists until one costs something.

A line without a payment in the past 13 months stays only while it has a day ahead, like the end of a trial or a renewal, while a contract runs, or while the company goes on sending invoices. Without any of those it is under **All**, and comes back by itself with its next payment. One you pressed **Keep** on, or changed, stays.

Email in Spam or Trash, and email whose sender can't be the company it names, is left out. Energy, water, internet and phone contracts are on it too, with what you used when the yearly bill says so.

When an email gives only the terms, like "12 months, two months' notice", the end and the last day to cancel are worked out, and the line says so. For insurance and other contracts that renew by themselves, the days move on to the next term.

Open a subscription and press **Keep**, **Cancel it** or **Already canceled**. It is one decision with the to-do of the routine: what you keep here isn't asked about there, until its price changes.

**Cancel it** gives their cancel page or a draft asking them to cancel, which goes only when you send it. Press **Already canceled** once it is done.

**Already canceled** takes away the next charge and leaves the line out of the totals from then on. It stays under Subscriptions until the day you paid for, as "Ends Jan 4", then it is under **All**. **Undo** in the line brings it back. An open to-do about it closes.

If they charge you after that, the line is back on top: **Charged after you canceled**, with the payment. The last bill for the time you still used isn't one.

With a company of your own, or several, the list is split by who pays: each company and **Personal**, by the name on the invoice, else by the mailbox it came to. Open a line and pick another one under **Paid by** to move it. That supplier stays there from then on.

Each group says about what it costs a month and a year, in the currency you buy most in. With a graph, that is what was paid: the average of the finished months since the first payment, and the total of the past year.

Bills that change each time count by their average. A company that sends several a month shows what they come to together in the last finished month; with two customer numbers it is two lines. **Was** says what a line cost before the price went up, in color when that was by 5% or more.

Other currencies are converted with the European Central Bank's daily rates. A line whose period, price or currency isn't known is left out of the total. Invoices you send to customers aren't on the list. One from a company of yours to another is a cost of that other one.

**Paid each month** shows what each of the last twelve months cost, an invoice and its receipt once. A bill paid weeks later counts in the month of the bill, not in the month of the payment. Press a bar for its amount. The month that isn't over has a dashed bar. A group with payments in fewer than six months has none.

One that ended leaves the list by itself, and so does one that hasn't charged for one and a half periods.

## Other bills

What a company bills you without it being a subscription: an accountant, taxes, social security, a freelancer, a school. There is one line per company, by who pays, with what its bills came to in the past year, how many there were and the day of the last one. Press a line for the bills. The bills of a company that is under Subscriptions are in its opened line there.

With a company of your own, pick another one under **Paid by** in an opened line to move that company with all its bills. Later ones follow.

The total of a group has only the amounts your Machine knows, in your own currency, and says how many bills aren't counted. What you bought on one occasion, like a hotel stay, a taxi ride or something from a shop, is under **All**. A payout to you, a payment that failed or a statement isn't a bill. There is nothing to keep up here: your Machine doesn't see your bank, so it doesn't say what is still to be paid.

## When something isn't right

When a name, amount, day or Work or Personal is wrong, open the line and press **…**, then **Edit**. What you fill in stays, also when more email comes in.

Press ✕ on a line, or open the line and press **…**, then **Remove**. In the other tabs that takes it off that list only. Under **All** it takes off the whole purchase. It stays away, also when more email comes in. **Undo** brings it back.

**Not sure** shows where you can settle it yourself. Open the line:

- No email says it arrived: fill in the last day to return it.
- Only an invoice, from a sender who never sent you anything else: press **This is mine**, or **…**, then **Remove**.
- A payment that is much more than usual for that company: the same.

An amount without a clear currency keeps the sign from the email, like $24.00, and counts as US dollars, unless the shop's other orders say which dollar it is, or the shop is in your own country.

Money of another country counts only when the email says so with that amount. An amount with no currency at all is shown as a number and left out of totals, unless the shop's address, the bank account to pay to or its other emails say it.

## Late parcels

When a parcel is three days or more past the day the shop gave, and the shop hasn't written since, you get one to-do to ask where it is. It closes by itself when the parcel arrives or the shop writes.

An invoice is never shown as paid without a receipt or another proof. When you delete an email, what came from it goes too.

Ask answers from it too, like "where did I buy my phone and what did it cost?" So do Claude, ChatGPT and other AIs you connected with **Messages** on: see [Connect other AIs](ai-connections.md).
