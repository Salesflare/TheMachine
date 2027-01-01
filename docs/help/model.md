---
title: Model
area: settings
summary: Which AI model answers for you, how hard it thinks, and how much of your plan's limits it has used.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
---
**Settings**, **Model** shows which AI models do your work and how you're signed in, like with ChatGPT. Each model's line says what it's used for: **Reading and to-dos**, **Drafts**, or **Reading, to-dos and drafts** when one model does it all. If your ChatGPT or Claude plan doesn't have the chosen model, the next smaller one of your plan does the work, and the line says which one.

Claude Opus 5.6 needs Anthropic to keep your data for [at least 30 days](https://support.claude.com/en/articles/15425695). If your organization doesn’t allow that, Claude Opus 5.5 does the work.

The AIs you chat with, like Claude or ChatGPT connected to your Machine, are separate: adding, switching or removing one changes nothing here. See [Switch or add an AI](ai-connections.md#switch-or-add-an-ai).

## Pick your AI

On a hosted Machine you choose your AI in one window. **Pick your AI**, **Change your AI** and **Connect your own model** all open it.

- **Included AI**: smaller models, no sign-in needed. Press **Use it**.
- **ChatGPT** or **Claude**: press **Sign in** and follow the steps. Signed in already? Press **Use it**.
- **Use an API key**: pick the service, paste the key and press **Connect**.

Your Machine asks the new AI a short question first. Your present AI keeps working until the new one answers. No answer? Then nothing changes, and the window says why. You can close it meanwhile: the change goes on by itself.

## Included AI or your own

Where your hosted account offers it, **AI** lets you pick **Included** or **Your own**, and switch back any time. Included needs no sign-in and uses smaller models, fine for everyday use: drafts use GPT-6.1 Terra, everything else GPT-6 Luna. Your own uses your plan's stronger models. **AI** says which one is doing the work. While Included runs, a bar shows how much of this month's use is gone and when it resets.

The bar shows full once what's left of the month is too little for the next request.

On Included, fewer to-dos come drafted ahead, paced so they never use up the month.

**Your own** uses your ChatGPT, Claude or other AI sign-in. **Connect your own model** lets you sign in right there, or paste an API key. Until something of your own is connected, **AI** says so and Included keeps working. When the month's included use is gone and you have no AI of your own yet, **Connect your own model** shows there too.

Switching to Included after your own plan's limit is reached lets work go on right away: your plan's limits don't hold Included.

Your own takes over only once it answers a test message. If it doesn't, Included keeps running and **AI** says why, like "Your AI didn't answer in time." or "Your AI is at its usage limit." **Try again** asks for your own once more.

A hosted Machine with no working AI, like after a ChatGPT or Claude sign-in that didn't finish, says so at the top of **To-dos**: **Sign in again** signs you in right there, and **Use Included AI** gets work going in one press.

On a hosted Machine with a ChatGPT sign-in, the main model is GPT-6.2 Sol: faster answers than GPT-6.1 Sol at the same price.

If your ChatGPT sign-in ends, **Needs you** says so. If you used Included AI on this Machine before, it does the work until you sign in again.

During work hours, your Machine also tells you once by phone notification, Telegram, and email, according to your settings. Still signed out three days later? You get one more email, with how many messages are waiting. **Sign in again** opens the dashboard with the sign-in ready, and gets background work going again. The same notice applies to other model sign-ins.

Where The Machine keeps your ChatGPT sign-in renewed itself, the line says **Kept signed in by The Machine**. It renews early, at a quiet moment, never while something runs. If the line says it isn't running or keeps failing, your sign-in still works and the team hears of it.

On a hosted Machine, a Claude sign-in lasts about a year. With `claude auth login`, it ends about four weeks after you signed in. Three days ahead, **Needs you** says so and one email tells you. Once it ended, you get one notification, and that email if it didn't go yet. Until you sign in again, background work waits.

**Sign in again** has one step at a time: **Open Claude**, then paste the code it shows. Your Machine asks Claude a short question and says whether it works. If you stop halfway or the code is turned down, your earlier sign-in stays as it was.

A personal ChatGPT or Claude plan may train on your chats by default: **Turn off training with your data** opens that setting at the provider, and **Done** hides the line.

## When OpenClaw does some of the work

This is being tried out on some Machines people run themselves, so yours may not do it yet. With OpenClaw on, The Machine does its own work and OpenClaw helps out. When one kind of work, like routines or reading new messages, fails twice in a row, OpenClaw does it for a day. **Settings**, **Model** then says which work, and when The Machine tries again itself: after a day, or with its next update.

A usage limit, an ended sign-in, no internet or your own **Stop** doesn't count as failing. If you turned `own_loop` on or off yourself in `config.json`, that stays as you set it. See [Work without OpenClaw](without-openclaw.md).

## Straight to ChatGPT

With a ChatGPT plan you can sign in for The Machine itself, under **Settings**, **Model**. What you ask then goes straight to ChatGPT, so answers come sooner: replies, questions in Search and Help, changes to a draft. It counts toward your ChatGPT plan, as before. Only with ChatGPT Go, Plus, Pro or Business, not with a free plan.

If your Machine already works on your ChatGPT plan, a card on **To-dos** can ask you to sign in once more. Until you do, everything works as it does now. **Later** hides it for a week, a few times; the button stays in **Settings**, **Model**.

After you sign in, your Machine switches over by itself. If your plan doesn't have a model you picked, or your family asks your Machine questions, it stays as it was, and **Settings**, **Model** says why.

If ChatGPT ever ends the sign-in, your Machine goes back to how it worked before and asks you to sign in again.

Your question and the messages needed to answer it go to OpenAI, and what it reads for reviews, briefs and drafts when **Also for work it does by itself** is on. A question someone in your Family asks never uses this sign-in.

Signing in happens on ChatGPT's own page. In The Machine's app, on your phone or computer, and on the computer your Machine runs on, you come back signed in by itself.

In another browser, press **Open in The Machine’s app** and sign in there. Without the app you sign in right there: after you say yes, a page shows that doesn't open. Copy its address and paste it in the window that waits for it, within 30 minutes. Later than that, sign in once more for a new link. If the app doesn't open, the window shows these steps by itself.

Closed it? **Show**, under **Settings**, **Model**, opens it again.

The sign-in is kept on the computer or server your Machine runs on, and nowhere else. Once you're signed in, you see it and can sign out from any device.

A ChatGPT Business plan needs one setting first: a global admin opens [this page](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) and sets **Use ChatGPT plan** to **Allowed**. Until then ChatGPT says your organization restricts access. Not the admin? **Copy a note for them** has the text to send. Then sign in again.

Once you're signed in, **Also for work it does by itself** is a second choice, off until you turn it on: reviews, briefs and drafts it prepares. The messages for these go to OpenAI too.

**Manage usage** opens ChatGPT's settings, where you see what your apps used and can set a limit for each. When it says **Usage limit reached**, those answers wait until ChatGPT has room again.

**Sign out** ends it there and on your computer. Your other ChatGPT sign-in stays as it is.

## Model and thinking for chats

Under **Chats**, pick the model and thinking level for your to-do chats and Help. You only see the models and levels your sign-in offers.

When a newer version of a model already in your list comes out, your Machine can add it to the picker. It checks daily and after an update or sign-in. Your current model stays selected, and a model you remove stays removed. Included AI keeps its own models.

More thinking answers hard questions better, but is slower and uses more of your plan. **Ultra thinking** brings in helpers for the hardest questions, and uses the most. A new Machine starts at **Low thinking**: good results for much less of your plan. A change applies from the next message.

To change it for one chat only, tap the model or thinking level under its message box. Pick the Settings choice again to follow Settings.

Checks, your profile and drafts prepared ahead keep their own model.

## Limits

If your plan has usage limits, like a ChatGPT or Claude plan's 5-hour and weekly limits, it shows how much is used and when each resets. Looking never uses your plan.

## Room for your own chats

Background work leaves room for your own chats. It pauses at about 65% of the 5-hour limit. Checks of new messages go on until about 90% of the weekly limit; other work takes about a seventh of the week a day. A sign-in without limits, like an API key, never pauses.

If GPT Astra is your main model, background work uses the newest eligible Sol in your list from the same provider. If the list has no Sol, your Machine adds one when it finds an eligible model. Until then, or if you remove the only Sol, background work keeps using your main model. Astra isn't used as a background fallback. Your chats keep the model you picked.

With a ChatGPT sign-in and OpenClaw older than 2026.11.10, background work uses GPT-6.1 Sol in place of GPT-6.2 Sol when allowed. On that version, GPT-6.2 Sol doesn't reuse its cached instructions, so it uses more of your plan.

Before a check, a small model (GPT-6 Luna with ChatGPT, Haiku with Claude) sets aside newsletters, promotions and app notices that clearly need nothing, so checks use less of your plan. They stay searchable. A person writing, a bill, a security alert or a sign-in code always gets checked.

## Before a limit is reached

If your ChatGPT plan has resets left, To-dos shows a short line once background work slows down: at about 65% of the 5-hour limit or 90% of the weekly limit. It says how much is used and how many resets are left. **Use a reset** starts the limits over, after you confirm. × hides the line until that limit resets. Without resets, nothing new shows.

On a hosted Machine, your Machine sees and uses resets once Codex on your Machine is signed in to the same ChatGPT account. Until then, To-dos and Settings show **Turn on resets**. It signs you in to Codex with a code, like your ChatGPT sign-in.

## When a limit is reached

The top of the dashboard says which limit was reached and when it resets. Work waits, then picks up where it left off. Nothing is lost. If your ChatGPT plan has resets, **Use a reset** starts the limits over. On a hosted Machine without Codex signed in, **Turn on resets** signs you in to Codex first. Otherwise **See resets in ChatGPT** opens ChatGPT's page.

If the limit is reached before your first look, To-dos says so, and the first look starts by itself once the limit resets. If an API key's account is out of credits, add credits with your provider; the first look then starts by itself within minutes. An API key with no usage limits to read, such as a free Gemini key, counts as limited when the provider keeps refusing it: work then waits half an hour between tries.

A free-tier key's limits are too low for your Machine, and waiting doesn't fix that. When a free-tier key, or a Gemini key that can't take one short test, hits its limit, **Needs you** says "Your AI key keeps hitting its limits, as free-tier keys do." Use a key with billing turned on. On a hosted Machine, **Pick your AI** lets you choose another one, and **Use Included AI** switches over in one press.

If your AI doesn't answer its short test in time, or is still starting, To-dos says "Your AI didn’t answer yet. It tries again in a few minutes." There is nothing to do: the test runs again by itself.

If your AI provider refuses your API key or its billing before your first look, for example because the key was deleted, the first look waits. **Needs you** says "Your API key stopped working. Check its credits, add a new key or use another AI."

If your key works but can't use the main model, The Machine first tries another model your key can use, and the first look starts with that one. If there is none, **Needs you** says which model to allow, like "Your OpenAI key can't use GPT-6.1 Sol. Allow it in your OpenAI project, or use another AI."

On a hosted Machine, **Pick your AI** lets you paste a new key, and **Use Included AI** switches over in one press. Once the new key answers a short test, the first look starts by itself.

For other limits, a hosted Machine that offers Included AI asks once the limit is reached: "Your ChatGPT limit is reached. Continue on Included AI until it resets?" **Use Included AI** lets your work go on right away. Under **AI** you also read "Your sign-in works. The limit resets at 16:30." You don't need to sign in again for a limit.

After you signed in to ChatGPT or Claude again, **AI** tests it with one short question. When it works, the window closes by itself and a short line says what does the work now. When it doesn't, the window stays and says what's wrong. After a ChatGPT sign-in your Machine first starts up again, which takes about a minute.

Your own model stays your main one: Included AI only stands in while the limit lasts, and the dashboard says "Using Included AI until your ChatGPT limit resets at 18:30." After the reset, your own model takes over again by itself. Once the month's included use is gone, the limit waits as before.

When Included AI is used up for the month and you're also signed in to ChatGPT or Claude, that one does the work until the new month. The top of the dashboard says so, like "Included AI is used up until Jan 1. Your ChatGPT is doing the work until then." Then Included AI is back by itself. An API key takes over only if it ran your main model before.

**Stop using ChatGPT** ends that, and stays that way in later months. Turn it on again under Settings, **Model**.

With no AI of your own, or when yours is at its limit too, work waits. The top of the dashboard says so, like "Included AI usage limit reached. Resets Jan 1." The line can come a minute or two late.

ChatGPT doesn't tell your Machine when your plan has room again, so the line then has no time. What you asked for stays in place: its to-do says "Your AI is at its limit. I'll carry on when there's room." Your Machine looks again every half hour or so and goes on by itself.

Room again sooner? Press **Do it** on a to-do or write in its chat: that one is tried right away, once a minute at most, and when it works the rest goes on too.

When your ChatGPT or Claude sign-in ends, a to-do waits in the same way and says, for example, "ChatGPT is signed out. Sign in again and I'll carry on." Nothing you asked for is dropped.

## With a fallback

If your Machine has a fallback model on another plan or provider, it takes over when a limit is reached, and nothing waits. The top of the dashboard says "ChatGPT limit reached, using your fallback." If the fallback stops working, the pauses come back.

If a to-do's AI service is overloaded or briefly stops responding, the to-do carries on with a working fallback you configured, even if it already started using tools. Without a working fallback it waits and tries again for up to six hours. New to-dos still start on your usual model.

## Change the main model

The main model is what the rest of The Machine uses. On a hosted Machine, **Change your AI** under the model picks another AI; pick another model of the same AI on your setup page, under Your AI. On your own computer, see [ChatGPT](chatgpt.md), [Mistral](mistral.md) and the [models guide](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
