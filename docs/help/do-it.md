---
title: Do it, and what gets sent
area: cards
summary: Do it prepares the work. Nothing is sent, paid or changed until you approve that step.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
---
## What Do it does

**Do it** asks your Machine to prepare the to-do: draft the reply, look things up, fill in a form. It uses your own accounts and its own browser, as you would.

On a buying to-do, **Do it** can [find products with Shop](shop.md). You choose an item, then review and pay at checkout.

The button says what it writes: **Write reply** for a reply to an email or chat message, **Write email** or **Write message** for a new one, and **Write it** for a doc. Anything else, like a booking, a payment or a form, says **Do it**. Each only prepares: you check it before anything is sent.

Work in the browser goes quickly: a fast model searches, clicks, reads pages and fills in forms, and your Machine checks what comes back. That model never types a password or code and stops before a click that sends, pays or deletes.

To add something while it works, write it in the to-do's chat: it takes it along (see [To-do chat](card-chat.md#add-something-while-it-works)).

While it works in its browser, the to-do and its chat show that page live, also between steps, until it’s done there. Click the picture to open the browser. In the to-do it opens larger, with **Stop**: one press ends that run at once.

In that browser, you and your Machine take turns: while you click or type, it waits, and it goes on about 10 seconds after you stop, or when you close the view. If it asks you to click where you want to type, do that first.

Before a follow-up or handoff, it checks for newer replies, also from a teammate. If it's already handled, the to-do says so. When it changed a document or page, the to-do links to it.

When a hard task works out on a site or in a workflow, your Machine keeps the steps as a skill, without anyone's details. Later to-dos on that site get them as a guide, never as permission: sending or paying still waits for you. They show in **Learning > Skills** as **Learned from a task**.

When such a skill's steps stop working on three to-dos in a row, your Machine turns it off, until a later to-do shows what works now or you turn it on again.

## Nothing goes out before your yes

- A reply comes back as a draft. **Review and send** opens it ready to edit; it only goes out when you press **Send now** (or Ctrl+Enter, ⌘Enter on a Mac).
- The button says **Sending…** while it saves any edits and starts the send. If the save fails, the button comes back and the window tells you why.
- Two emails or more on one to-do: in its chat, one button reviews them all. Each shows in turn with **Next**, and the last step sends them all. Each one shows as sent only once it went out.
- An email shows as it will look, with its bold, lists and links. A Slack or chat message is plain text.
- **Ask for changes** in the same window: say what to change and your Machine redoes the draft.
- A reply answers the newest email of its thread, and the to-do's source opens that email.
- A step that commits something, like submit, pay or book, waits for your confirm, or for you to ask for it in the chat. Confirming one step leaves the others waiting: the to-do closes only when every step is done. When the message also asked for something else, or they wait to hear from you, it stays with that reply ready to send.
- The to-do and its chat show what such a step sends before you tap it. A calendar invitation shows its title, time, guests and whether a meeting link is added.
- **Already done** above a step links to another to-do that already did the same: paid the same invoice number, booked the same reservation, or added the same event, issue, comment or doc. **Tried …, outcome unknown** means an earlier try there wasn't confirmed: your Machine checks before it goes again. A matching amount, payee or wording alone never shows it, and a recurring to-do never does. You can still confirm.
- Connected calendars count when it looks for a time: it reads your meetings for those days before it offers times. When a message names a day, like "Friday at 11" or "next week", it starts out knowing what is in your calendar then.
- In a to-do's chat, a draft is never sent in the same message that wrote it.
- Until you approve, the to-do waits under **For you** as **Prepared**, and the list says once that nothing goes out until you approve it. **Prepared** means a draft or result is ready to approve. When the work ends without one because it needs you (a decision, a missing fact, a sign-in or a choice), the to-do says **Needs you** instead, with a line saying what it needs. So does one where it only answered or explained ("Answered. Nothing done yet."), with **Do it** first. The same goes for its notification and the morning digest. It says a draft went out only once it did.
- A draft that can't be used yet, like a proposal without its price, says **Needs you** too: the question is its line and **Answer** leads. The draft stays on it, with its **Send** under **⋯** or **Copy draft** above the buttons. Put in what is missing yourself and it is **Prepared** again.
- A holding reply, one that only promises the work ("I'll get back to you with the quote"), says **Needs you**: "Holding reply ready. Still to do: send the quote." **Send** is still first, and the to-do stays open after it.
- A draft that can go as it is stays **Prepared**. If one point could still be better, its line says so: "The draft is ready. One question: …".
- A long draft shows its first 3 lines. **Show more**, or a tap on the text, opens the rest; **Review and send** always shows all of it.

When two approaches both fit, **Other approach** under the draft lets you read the second one. **Use this draft** replaces the first draft. You can then review, edit or send it as usual. Most drafts have just one approach.

**Ask for changes** sometimes suggests a few edits under the box. Tap one to request it right away, just like typing it and saving. To ask for something else, type your own instruction. Neither step sends the message.

It can send an email, a Slack direct message, or a WhatsApp, Telegram, LinkedIn or X message, depending on the source. Each connection's article says what it can send.

## Editing an email

- Use the buttons above the text, or `Ctrl B` for bold, `Ctrl I` for italic and `Ctrl K` for a link (`⌘` on a Mac). There are buttons for a bulleted and a numbered list too.
- A link needs an address that starts with https://. Pasted text comes in plain, without its colors or pictures.
- Formatting an email can't carry is taken out first, and the message shows how it will go. Press **Send now** again to send it.
- The email goes out exactly as shown, with a plain-text copy for mail apps that don't show formatting.

## When it can't

- "This can’t be sent from here." means you copy the draft with **Copy draft** and send it yourself.
- A draft for a web page, like a form or a post, has **Do it** instead: your Machine fills in the page in its browser and submits it after your tap.
- **Needs you** with nothing on it that can go, open or be read yet leads with **Answer**: say what it needs and it carries on. A step only you can do yourself, like a payment in your bank, leads with **Mark done**.
- **Needs your help** means it has a question: **Answer** it. **Stuck** means it stopped without one; the to-do says why.
- Asked more than one thing? Each question has its own choices or a short field, sometimes filled in with last time's answer. **Answer** sends them all together.
- Someone asked you for information or files? It drafts the answer with what it found and asks you only for the rest.
- Missing something only you have? It asks you for it and drafts only what can go without it, like a reply confirming a date. It doesn't draft a reply that only says it's coming.
- **Try again** runs it once more. **Ask for changes** asks for something else. On a stuck to-do, **Try again** leads, and **Details** shows what it tried.
- **This is taking longer than usual. Trying once more.** means the first try ran out of time. The second goes on from what the first found. If that doesn't finish either, the to-do says so and waits for you.
- Stuck because the run itself failed? After your Machine updates, it tries that to-do once more by itself.
- It retries a failed run at most twice by itself. After that it waits for something new, like a new message or your words in its chat, or for **Try again**.
- If the AI service is overloaded or briefly stops responding, the to-do says so and carries on with a working fallback you configured. Without one, it tries again within seconds, then at longer intervals for up to six hours without using its usual retries. If it still can't carry on, use **Try again**.
- While it prepares, the to-do says what your Machine is doing in a plain line, like "Reading the mail", "Reading the PDF", "Thinking" or "Writing the draft". The robot beside it does the same: he reads, types or thinks. When it needs something from you, he stands beside the question with an exclamation mark, and when it didn't work, he looks sorry beside the reason. He stands still if your device asks for less motion. The detailed steps stay in the to-do's chat.
- When it writes a message, you see the draft grow, on the to-do and in its chat. The buttons to send it come once it's checked and saved. The final text can differ a little from what you saw.
- A to-do marked **Preparing…** starts within seconds. When it has to wait, it says why and roughly when, like "Starts after the current one".
- Your Machine keeps the top eligible to-dos in **For you** ready when usage allows. When you open the dashboard, it drafts more in list order. Drafts wait while you use **Do it** or ask for something in a to-do chat. Nothing goes out before your yes.
- **Do it** starts ahead of background drafts. If your AI plan's usage limit is reached, **Do it** says so and starts once the limit resets, or as soon as another AI can take over. Press **Do it** on a to-do, or write in its chat, and The Machine tries again right away, once a minute at most.
- A site wants you to sign in: press **Sign in**, or **Open the browser** and sign in there. It then carries on by itself. If it doesn't, press **Continue**: your Machine looks at its browser again first, and if the site still shows its sign-in there, it says so instead of starting over.
- A code sent to your phone, or a missing permission, stops it. The to-do says what it needs, then **Continue** or **Try again**. A source that isn't connected, like Slack: **Connect Slack** leads on the to-do, and it carries on by itself once Slack is connected.
