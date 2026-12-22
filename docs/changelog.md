# Changelog

What changed in The Machine, by week: new features, improvements and fixes in the app and on themachine.computer. Newest first. Site and hosted service changes have no public source link.

## Week of December 14, 2026

A holiday look brings snow to the dashboard through early January. A softer look adds a still wash of color behind the app.

**Highlights**

- **A holiday look.** Until early January, snow falls on the dashboard and the robot wears a Santa hat. ([#3299](https://github.com/Salesflare/TheMachine/pull/3299), [Help](help/dashboard.md))
- **A softer look.** A still wash of color now sits behind the app, with your to-dos on top. ([#3285](https://github.com/Salesflare/TheMachine/pull/3285), [#3296](https://github.com/Salesflare/TheMachine/pull/3296), [Help](help/dashboard.md))
- **Meeting notes, checked.** Every meeting with notes or a transcript gets The Machine’s own notes too. ([#3051](https://github.com/Salesflare/TheMachine/pull/3051), [Help](help/calendar.md))
- **iMessage from your Mac.** Your iMessage and SMS chats can come in from Messages on your Mac, with replies sent after your OK. ([#3048](https://github.com/Salesflare/TheMachine/pull/3048), [Help](help/imessage.md))

### December 20, 2026

Released in [release-20261220-2310](https://github.com/Salesflare/TheMachine/releases/tag/release-20261220-2310).

**Added**

- Private pages stay updated from messages (off by default) ([#3357](https://github.com/Salesflare/TheMachine/pull/3357))
- Le Chat setup is available in Settings, Apps, but not in its marketplace yet ([#3372](https://github.com/Salesflare/TheMachine/pull/3372))

**Improved**

- Listen all day on Wear saves battery and filters background noise (owner-only experiment) ([#3396](https://github.com/Salesflare/TheMachine/pull/3396), [#3394](https://github.com/Salesflare/TheMachine/pull/3394), [#3387](https://github.com/Salesflare/TheMachine/pull/3387))
- Listen all day remembers its status after restarts (owner-only experiment) ([#3383](https://github.com/Salesflare/TheMachine/pull/3383))
- Listen all day no longer creates a separate notes to-do for each conversation (owner-only experiment) ([#3388](https://github.com/Salesflare/TheMachine/pull/3388))
- Listen all day action items require clear owner commitment (owner-only experiment) ([#3390](https://github.com/Salesflare/TheMachine/pull/3390))
- What changed? now tracks updates across mail and chat, separately for Work and Personal ([#3376](https://github.com/Salesflare/TheMachine/pull/3376), [#3378](https://github.com/Salesflare/TheMachine/pull/3378))
- Take care of this follows a goal across enabled channels on the same side ([#3374](https://github.com/Salesflare/TheMachine/pull/3374), [#3378](https://github.com/Salesflare/TheMachine/pull/3378))
- To-do chat shows one clear progress indicator while a reply is running ([#3382](https://github.com/Salesflare/TheMachine/pull/3382))
- Calendar, chat, and Talk headers now have a lighter, translucent look ([#3365](https://github.com/Salesflare/TheMachine/pull/3365))

**Fixed**

- Notes to-dos show the full summary and open the complete notes ([#3391](https://github.com/Salesflare/TheMachine/pull/3391))
- To-do actions no longer fail during email imports or other background work ([#3371](https://github.com/Salesflare/TheMachine/pull/3371), [#3373](https://github.com/Salesflare/TheMachine/pull/3373), [#3375](https://github.com/Salesflare/TheMachine/pull/3375))
- The Network view stays available while message history is importing ([#3366](https://github.com/Salesflare/TheMachine/pull/3366))

### December 19, 2026

Released in [release-20261220-0927](https://github.com/Salesflare/TheMachine/releases/tag/release-20261220-0927).

**Added**

- WhatsApp group replies let you mention members, and sending the message tags them ([#3304](https://github.com/Salesflare/TheMachine/pull/3304))
- Delegate an outcome from a goal with “Take care of this” ([#3339](https://github.com/Salesflare/TheMachine/pull/3339))
- Practice a difficult meeting conversation from its briefing when history and an open issue are available ([#3340](https://github.com/Salesflare/TheMachine/pull/3340))
- Routines can revisit opportunities and decisions when new email changes the picture ([#3342](https://github.com/Salesflare/TheMachine/pull/3342))
- Connected AIs can answer to-do questions and continue work on that same to-do ([#3316](https://github.com/Salesflare/TheMachine/pull/3316))
- The watch answers common list and meeting questions instantly and can add to-dos by voice ([#3336](https://github.com/Salesflare/TheMachine/pull/3336))
- Save a screenshot or file as private background for a to-do ([#3321](https://github.com/Salesflare/TheMachine/pull/3321), [Help](help/ai-connections.md))
- Try next: one feature that fits how you work, at most every three days, at the top of To-dos; off in Settings, General ([#3350](https://github.com/Salesflare/TheMachine/pull/3350))
- Coding chat uploads from other computers are not yet available ([#3334](https://github.com/Salesflare/TheMachine/pull/3334))
- An owner-only, off-by-default experiment lets the watch listen all day ([#3343](https://github.com/Salesflare/TheMachine/pull/3343))

**Improved**

- Improved: a payment, booking, form or calendar, Linear or doc change already done from another to-do shows Already done before you confirm it again ([#3337](https://github.com/Salesflare/TheMachine/pull/3337), [Help](help/do-it.md))
- Improved: see when you already replied to the same email before sending another reply ([#3317](https://github.com/Salesflare/TheMachine/pull/3317), [Help](help/card-chat.md))
- Catch the Zzz has a night sky, glowing Z's and a result card, and fills a phone's screen ([#3306](https://github.com/Salesflare/TheMachine/pull/3306))
- Robot mood illustrations have cleaner, sharper edges ([#3353](https://github.com/Salesflare/TheMachine/pull/3353))
- The desktop box is more see-through over the system blur ([#3335](https://github.com/Salesflare/TheMachine/pull/3335), [#3293](https://github.com/Salesflare/TheMachine/pull/3293))
- Learned skills have clearer names and more useful descriptions of when to use them ([#3338](https://github.com/Salesflare/TheMachine/pull/3338))
- Connected AIs can decline suggestions, undo promise changes, and run prepared to-dos ([#3313](https://github.com/Salesflare/TheMachine/pull/3313))
- Connected AIs keep the requested message in view and can page through long conversations ([#3318](https://github.com/Salesflare/TheMachine/pull/3318))
- Routines notify you once about repeated setup failures and pause until setup returns ([#3322](https://github.com/Salesflare/TheMachine/pull/3322))
- To-do chats show ended runs and their steps even when the Gateway is unavailable ([#3314](https://github.com/Salesflare/TheMachine/pull/3314))
- Page-specific help opens in the Help panel, and the dashboard footer is gone ([#3308](https://github.com/Salesflare/TheMachine/pull/3308))

**Fixed**

- Canceled jobs stop running and stay canceled, even when canceled just after they start ([#3356](https://github.com/Salesflare/TheMachine/pull/3356))
- Holiday snow now falls below folded and scrollable lists ([#3359](https://github.com/Salesflare/TheMachine/pull/3359))
- Tapping Chat near the edge of a to-do button now opens the chat on phones ([#3346](https://github.com/Salesflare/TheMachine/pull/3346))
- Handed-back to-dos have Snooze and the usual action menu again ([#3345](https://github.com/Salesflare/TheMachine/pull/3345))
- Long Claude Code sessions, also ones used through Remote Control, are read as coding chats again ([#3332](https://github.com/Salesflare/TheMachine/pull/3332))
- Connected AIs show recognizable product names instead of confusing connection labels ([#3333](https://github.com/Salesflare/TheMachine/pull/3333))
- To-dos that look done no longer offer the option to add private files ([#3330](https://github.com/Salesflare/TheMachine/pull/3330))
- Prepared web forms can be completed directly, with fewer unnecessary questions ([#3311](https://github.com/Salesflare/TheMachine/pull/3311))
- People lists no longer show a chat service as someone's name ([#3309](https://github.com/Salesflare/TheMachine/pull/3309))

### December 18, 2026

Released in [release-20261219-0343](https://github.com/Salesflare/TheMachine/releases/tag/release-20261219-0343).

**Added**

- A holiday look appears on the dashboard each year from December 14 through January 4 ([#3299](https://github.com/Salesflare/TheMachine/pull/3299))
- Billing controls are coming to Settings on hosted Machines ([#3269](https://github.com/Salesflare/TheMachine/pull/3269))
- Data export and sign-in management are coming to Settings on hosted Machines ([#3268](https://github.com/Salesflare/TheMachine/pull/3268))
- Fleet costs, starting a Fleet, and leaving a Fleet are coming to the Fleet tab on hosted Machines ([#3267](https://github.com/Salesflare/TheMachine/pull/3267), [Help](help/fleet.md))
- Eligible hosted Work Fleets can add The Machine to Slack from Connections; currently enabled for testers ([#3264](https://github.com/Salesflare/TheMachine/pull/3264))

**Improved**

- The Machine in Slack answers from your real to-dos and calendar, and replies to hello and thanks right away ([#3272](https://github.com/Salesflare/TheMachine/pull/3272), [Help](help/slack.md))
- Skills moved from Settings to Learning ([#3300](https://github.com/Salesflare/TheMachine/pull/3300), [Help](help/skills.md))
- To-dos show what you act on and when they came in; the area is under Details, work in progress pulses gently, and long text ends in "…" instead of fading ([#3283](https://github.com/Salesflare/TheMachine/pull/3283), [Help](help/cards.md))
- The dashboard has a still, colorful wash behind its pages, with clearer card edges and a stronger wash on phones ([#3285](https://github.com/Salesflare/TheMachine/pull/3285), [#3296](https://github.com/Salesflare/TheMachine/pull/3296))
- Connected AI message search shows exact matches first and filters by account, participant and dates ([#3229](https://github.com/Salesflare/TheMachine/pull/3229), [Help](help/ai-connections.md))
- Hosted Fleet settings now include security controls, recently removed members, and activity ([#3266](https://github.com/Salesflare/TheMachine/pull/3266))
- Phone pages have consistent space below the top bar ([#3295](https://github.com/Salesflare/TheMachine/pull/3295))
- Coding chats include conversations stored in additional Claude configuration folders ([#3310](https://github.com/Salesflare/TheMachine/pull/3310))
- WhatsApp and Signal group mentions show names instead of IDs ([#3298](https://github.com/Salesflare/TheMachine/pull/3298))
- Linux desktop users can see when updates are ready, and .deb downloads are signed ([#3273](https://github.com/Salesflare/TheMachine/pull/3273))

**Fixed**

- Old emails you archive or move no longer turn into new to-dos ([#3275](https://github.com/Salesflare/TheMachine/pull/3275))
- To-dos made from old emails you archived or moved close by themselves ([#3289](https://github.com/Salesflare/TheMachine/pull/3289))
- A draft is sent from Slack only after Slack showed it to you ([#3276](https://github.com/Salesflare/TheMachine/pull/3276))
- Connected AI email can be undone until it starts and stops if you take away access ([#3239](https://github.com/Salesflare/TheMachine/pull/3239))
- The first tap on Chat opens a to-do chat on phones ([#3303](https://github.com/Salesflare/TheMachine/pull/3303))
- Back buttons stay easy to tap beside long titles on phones ([#3301](https://github.com/Salesflare/TheMachine/pull/3301), [#3307](https://github.com/Salesflare/TheMachine/pull/3307))
- Links in a to-do's text no longer show as raw markup, and the offline notice lines up with the headings ([#3274](https://github.com/Salesflare/TheMachine/pull/3274))
- LinkedIn sequences wait and retry after a Gateway or browser restart instead of pausing ([#3284](https://github.com/Salesflare/TheMachine/pull/3284))

### December 17, 2026

Released in [release-20261218-0444](https://github.com/Salesflare/TheMachine/releases/tag/release-20261218-0444).

**Added**

- New models from your AI plan show up in the model picker by themselves ([#3247](https://github.com/Salesflare/TheMachine/pull/3247))
- LinkedIn sequences, including welcome messages, are on by default; new messages still need approval ([#3223](https://github.com/Salesflare/TheMachine/pull/3223))

**Improved**

- Project boards show booked calls, offer to merge duplicate projects, and keep tiles inside their lanes ([#3236](https://github.com/Salesflare/TheMachine/pull/3236))

**Fixed**

- To-dos that wait for a date come back on that date, and The Machine does the check it promised ([#3246](https://github.com/Salesflare/TheMachine/pull/3246))
- To-dos carry on when their AI provider is overloaded ([#3240](https://github.com/Salesflare/TheMachine/pull/3240))
- Replies stay visible when you reopen a conversation. The to-do shows that your reply was sent, then updates as soon as it knows whether anything is left to do ([#3241](https://github.com/Salesflare/TheMachine/pull/3241))
- Connected AIs report when each draft was sent, keep the sender’s sign-off, and update stale to-do descriptions when rewriting drafts ([#3231](https://github.com/Salesflare/TheMachine/pull/3231))
- LinkedIn messages show attached files and open the conversation in LinkedIn ([#3235](https://github.com/Salesflare/TheMachine/pull/3235))
- LinkedIn sequences show when each person's message will really go out ([#3243](https://github.com/Salesflare/TheMachine/pull/3243))
- LinkedIn sequences no longer leave later messages waiting behind people whose messages cannot yet be sent ([#3216](https://github.com/Salesflare/TheMachine/pull/3216))
- A new mailbox that carries your company's name is marked Work, not Personal ([#3244](https://github.com/Salesflare/TheMachine/pull/3244))
- Filtered delivery reports still count as bounces, so follow-ups can use the working address and its email thread ([#3227](https://github.com/Salesflare/TheMachine/pull/3227))
- The change box on a to-do closes once you press Save changes ([#3221](https://github.com/Salesflare/TheMachine/pull/3221))
- To-dos in connected chats recover Send Undo and report only confirmed delivery outcomes, and to-do results show code without Markdown marks and offer Copy ([#3219](https://github.com/Salesflare/TheMachine/pull/3219))
- A phone notification split over two lines no longer stays below the message it belongs to ([#3233](https://github.com/Salesflare/TheMachine/pull/3233))
- Disconnect and Withdraw reach older Machines even if they cannot remove an excluded site’s history ([#3159](https://github.com/Salesflare/TheMachine/pull/3159))

### December 16, 2026

Released in [release-20261216-2237](https://github.com/Salesflare/TheMachine/releases/tag/release-20261216-2237).

**Added**

- Goals, setup through a connected AI, skills over MCP, the calendar and spoken brief for connected AIs, and LinkedIn reactions are on by default ([#3208](https://github.com/Salesflare/TheMachine/pull/3208))
- Connected AIs can read your meeting notes with Messages on, add people and companies, and match how you write to someone ([#3135](https://github.com/Salesflare/TheMachine/pull/3135))
- To-do cards in connected AI chats load reliably and keep their buttons working during updates ([#3206](https://github.com/Salesflare/TheMachine/pull/3206), [#3173](https://github.com/Salesflare/TheMachine/pull/3173))
- A self-hosted Machine tells you when someone else gets a certificate for its address for AIs ([#3152](https://github.com/Salesflare/TheMachine/pull/3152))

**Improved**

- Conversations can show messages from Android notifications while the full messages are still coming in ([#3178](https://github.com/Salesflare/TheMachine/pull/3178))
- The Inbox's Snoozed, Done and All views moved into a ⋯ menu, so the view row fits on every screen ([#3136](https://github.com/Salesflare/TheMachine/pull/3136))
- Finished reads from connectors your Machine built wait for their usual interval ([#3177](https://github.com/Salesflare/TheMachine/pull/3177))

**Fixed**

- A mail connection that timed out can no longer damage the Machine's database ([#3204](https://github.com/Salesflare/TheMachine/pull/3204))
- LinkedIn sequences send the message after someone accepts ([#3201](https://github.com/Salesflare/TheMachine/pull/3201))
- Replies sent from a to-do's conversation now count toward that to-do ([#3180](https://github.com/Salesflare/TheMachine/pull/3180), [#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- Repeating tasks ticked off in TickTick close their to-do, within a minute or two ([#3202](https://github.com/Salesflare/TheMachine/pull/3202))
- Chats stay in the Inbox when their last to-do is done ([#3189](https://github.com/Salesflare/TheMachine/pull/3189))
- Search works while an Inbox conversation is open, and a snoozed to-do's line says which to-do it is ([#3188](https://github.com/Salesflare/TheMachine/pull/3188), [#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- TickTick syncs tasks both ways, even when its Inbox is empty ([#3194](https://github.com/Salesflare/TheMachine/pull/3194), [#3198](https://github.com/Salesflare/TheMachine/pull/3198))
- Sending a reply starts right away, even when the database is busy ([#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- Connected AI to-do lists show For you before Waiting on others ([#3194](https://github.com/Salesflare/TheMachine/pull/3194))
- To-do sections fold smoothly without shifting the page or showing false checkmarks ([#3209](https://github.com/Salesflare/TheMachine/pull/3209), [#3181](https://github.com/Salesflare/TheMachine/pull/3181), [#3176](https://github.com/Salesflare/TheMachine/pull/3176))
- A new Machine's To-dos page shows only its first look until that is done ([#3184](https://github.com/Salesflare/TheMachine/pull/3184), [#3172](https://github.com/Salesflare/TheMachine/pull/3172))
- Updates on slower Machines no longer fail while the app is starting ([#3205](https://github.com/Salesflare/TheMachine/pull/3205))

### December 15, 2026

Released in [release-20261216-0020](https://github.com/Salesflare/TheMachine/releases/tag/release-20261216-0020).

**Added**

- The desktop app signs in automatically on the computer running your own Machine ([#3143](https://github.com/Salesflare/TheMachine/pull/3143))
- A first install on your own computer opens your dashboard in the browser ([#3138](https://github.com/Salesflare/TheMachine/pull/3138))
- In ChatGPT, a to-do card can send a ready email draft when you press Send, with Undo ([#3133](https://github.com/Salesflare/TheMachine/pull/3133))
- In Claude and ChatGPT, a to-do card can rewrite a ready email draft without sending it ([#3139](https://github.com/Salesflare/TheMachine/pull/3139))
- Replies in Intercom can carry files, such as a PDF a customer asked for ([#3121](https://github.com/Salesflare/TheMachine/pull/3121))
- IMessage on a Mac can appear in your Inbox and to-dos, with replies after approval ([#3048](https://github.com/Salesflare/TheMachine/pull/3048))
- An AI can approve access to a self-hosted Machine with a passkey, from any browser ([#3150](https://github.com/Salesflare/TheMachine/pull/3150))
- Go through adds Not needed, and keyboard controls work throughout ([#3142](https://github.com/Salesflare/TheMachine/pull/3142))
- The installer can use the Claude Code you're already signed in to set up your Machine ([#3097](https://github.com/Salesflare/TheMachine/pull/3097))
- Pair a Machine on your own computer with your account from the terminal ([#3081](https://github.com/Salesflare/TheMachine/pull/3081))
- A connected AI can see how far your Machine's first look has progressed and when to-dos should arrive ([#3066](https://github.com/Salesflare/TheMachine/pull/3066))
- Machines can now be unpaired from the terminal ([#3104](https://github.com/Salesflare/TheMachine/pull/3104))

**Improved**

- LinkedIn sequences can create their own key, offer a message or invite step, and explain skipped steps ([#3131](https://github.com/Salesflare/TheMachine/pull/3131))
- More than three extras over the to-dos fold into one row of names, with the rest under All ([#3140](https://github.com/Salesflare/TheMachine/pull/3140))
- Dates next to snoozed conversations and to-dos read fully in your language ([#3141](https://github.com/Salesflare/TheMachine/pull/3141))
- Without mail or a calendar, the top of To-dos and your connected AI say what to connect ([#3114](https://github.com/Salesflare/TheMachine/pull/3114))
- A link to connect something opens that source's form, including on a Machine you run yourself ([#3083](https://github.com/Salesflare/TheMachine/pull/3083))
- A connected AI's brief says who made each promise, you or the other person ([#3085](https://github.com/Salesflare/TheMachine/pull/3085))
- A connected AI can see settled promises, plus the facts and summary on a person's page ([#3077](https://github.com/Salesflare/TheMachine/pull/3077))
- Connected AIs go through your to-dos one by one, with each draft shown in full ([#3108](https://github.com/Salesflare/TheMachine/pull/3108))
- Fast browser steps wait for pages to finish loading after a click, so slow pages take fewer steps ([#3071](https://github.com/Salesflare/TheMachine/pull/3071))
- Fast browser steps can see options, buttons, and links whose names contain a colon ([#3106](https://github.com/Salesflare/TheMachine/pull/3106))
- Fast browser steps no longer wait 8 seconds when a page redraws a control ([#3110](https://github.com/Salesflare/TheMachine/pull/3110))
- LinkedIn sequences accept short first names like Alex for Alexander, and let you restart someone stopped for another name ([#3134](https://github.com/Salesflare/TheMachine/pull/3134))
- LinkedIn sequence setup shows errors beside the fields that need attention and keeps its controls together ([#3096](https://github.com/Salesflare/TheMachine/pull/3096))
- The top of To-dos is calmer, with each fact once and sections that line up ([#3095](https://github.com/Salesflare/TheMachine/pull/3095))
- To-do cards keep their place, size, and draft while a change is being made ([#3128](https://github.com/Salesflare/TheMachine/pull/3128))
- Open to-do groups no longer show an extra line or inset their cards ([#3132](https://github.com/Salesflare/TheMachine/pull/3132))
- The top of To-dos uses a consistent text size and alignment ([#3054](https://github.com/Salesflare/TheMachine/pull/3054))
- A connected AI's access choice carries over from the free trial without another confirmation ([#3064](https://github.com/Salesflare/TheMachine/pull/3064))

**Fixed**

- The first look shows startup progress and estimates when the first to-dos will be ready ([#3156](https://github.com/Salesflare/TheMachine/pull/3156))
- Buttons pressed while the to-do list moves no longer miss clicks on busy computers ([#3154](https://github.com/Salesflare/TheMachine/pull/3154), [#3147](https://github.com/Salesflare/TheMachine/pull/3147))
- Editing a reply keeps its promised follow-up date when the sent message still promises it ([#3149](https://github.com/Salesflare/TheMachine/pull/3149))
- To-dos no longer show code marks or dates like 2027-02-01 in their text ([#3091](https://github.com/Salesflare/TheMachine/pull/3091))
- A to-do from your promise no longer names the same person twice ([#3090](https://github.com/Salesflare/TheMachine/pull/3090))
- Notes about your own life no longer appear as facts about people you message ([#3061](https://github.com/Salesflare/TheMachine/pull/3061))
- Running the Windows install command again keeps The Machine on signed releases ([#3076](https://github.com/Salesflare/TheMachine/pull/3076))

### December 14, 2026

Released in [release-20261214-2350](https://github.com/Salesflare/TheMachine/releases/tag/release-20261214-2350).

**Added**

- The Machine adds meeting notes with corrected names and facts checked against shared files ([#3051](https://github.com/Salesflare/TheMachine/pull/3051))
- Fireflies meeting notes and transcripts appear alongside other notes in Calendar ([#3052](https://github.com/Salesflare/TheMachine/pull/3052))
- Some to-dos offer a second draft or suggested edits when they fit ([#2972](https://github.com/Salesflare/TheMachine/pull/2972))
- Some to-dos explain a choice and link to an earlier message or learned rule ([#2970](https://github.com/Salesflare/TheMachine/pull/2970))
- To-dos show completion counts and leave the list more smoothly ([#2977](https://github.com/Salesflare/TheMachine/pull/2977))

**Improved**

- Your Machine prepares your highest-ranked to-dos first and gives work you ask for priority ([#2975](https://github.com/Salesflare/TheMachine/pull/2975))
- The dashboard refreshes faster, and to-dos prepare sooner when meaning search is slow ([#2973](https://github.com/Salesflare/TheMachine/pull/2973))
- Slack and Zoom connect directly; Stripe offers updated options, and existing connections keep working ([#3033](https://github.com/Salesflare/TheMachine/pull/3033))
- Self-hosted Machines update overnight on Macs and alert owners when updates fail or fall behind ([#2982](https://github.com/Salesflare/TheMachine/pull/2982))
- Your Machine can find and build on conclusions from earlier AI work ([#2979](https://github.com/Salesflare/TheMachine/pull/2979))
- LinkedIn and X replies from to-dos send faster ([#3038](https://github.com/Salesflare/TheMachine/pull/3038))
- The to-do list has fewer already answered chats, team requests, and unsolicited pitches ([#2985](https://github.com/Salesflare/TheMachine/pull/2985))
- Hosted setup offers included AI first, with personal plans available now or later ([#2995](https://github.com/Salesflare/TheMachine/pull/2995))
- Hosted sign-up offers phone passkeys first and shows other options after cancellation ([#2994](https://github.com/Salesflare/TheMachine/pull/2994))
- Daily to-do celebrations are easier to see, with distinct still pictures for reduced motion ([#3013](https://github.com/Salesflare/TheMachine/pull/3013))
- The Machine for Chrome always blocks pages on your computer or home network ([#3030](https://github.com/Salesflare/TheMachine/pull/3030))
- What's new highlights fewer needless to-dos and a clearer conversation history ([#3010](https://github.com/Salesflare/TheMachine/pull/3010))
- To-do counters and activity details align more evenly at the top of the list ([#3012](https://github.com/Salesflare/TheMachine/pull/3012))

**Fixed**

- The Machine's meeting notes and transcripts include names and numbers checked against shared files ([#3051](https://github.com/Salesflare/TheMachine/pull/3051))
- The recipient line clearly identifies group chats before a message is sent ([#3039](https://github.com/Salesflare/TheMachine/pull/3039))
- Paired Machines guide Google setup, keep saved documents after sign-in failures, and offer pairing again ([#3028](https://github.com/Salesflare/TheMachine/pull/3028))
- Dashboard recovers from stalled phone connections, and queued changes keep moving ([#3002](https://github.com/Salesflare/TheMachine/pull/3002), [#3005](https://github.com/Salesflare/TheMachine/pull/3005))
- Task app date updates no longer repeat snoozes, which now share one chat line ([#2974](https://github.com/Salesflare/TheMachine/pull/2974))
- Graph Timeline shows each message once and identifies who shared it ([#3022](https://github.com/Salesflare/TheMachine/pull/3022))
- Phone notifications can be set up again when their registration is lost ([#3026](https://github.com/Salesflare/TheMachine/pull/3026))
- Sign-in explains when another app's browser won't work and offers a link to copy ([#3000](https://github.com/Salesflare/TheMachine/pull/3000))
- Toasts stay above the footer and bottom bars ([#3049](https://github.com/Salesflare/TheMachine/pull/3049))
- To-dos waiting for the AI stop when their deadline passes ([#3044](https://github.com/Salesflare/TheMachine/pull/3044))
- Inbox Back keeps conversation history after opening a profile ([#3023](https://github.com/Salesflare/TheMachine/pull/3023))
- Confetti uses brighter colors in light mode ([#3009](https://github.com/Salesflare/TheMachine/pull/3009))

## Week of December 7, 2026

Email and chats now share one Inbox. Routines can run when something happens, like a customer reporting a bug.

**Highlights**

- **One Inbox for email and chat.** Read and answer your email and chats in one list that shows who is waiting on whom. ([#2807](https://github.com/Salesflare/TheMachine/pull/2807), [Help](help/inbox.md))
- **Routines that run when something happens.** Tell it what to watch for, like: whenever a customer reports a bug, check GitHub and prepare a follow-up. ([#2947](https://github.com/Salesflare/TheMachine/pull/2947), [Help](help/routines.md))
- **Record meetings without a bot.** Record meeting notes from Android or Wear OS, or record calls on Linux without a bot joining. ([#2625](https://github.com/Salesflare/TheMachine/pull/2625), [#2630](https://github.com/Salesflare/TheMachine/pull/2630), [#2634](https://github.com/Salesflare/TheMachine/pull/2634), [#2629](https://github.com/Salesflare/TheMachine/pull/2629), [#2552](https://github.com/Salesflare/TheMachine/pull/2552), [Help](help/desktop-app.md))
- **Discoveries from the web.** Once a week it looks for what could change what you do, and makes a to-do only when it finds something. ([#2897](https://github.com/Salesflare/TheMachine/pull/2897), [Help](help/routines.md))
- **Add a to-do from your watch.** Press Add a to-do on your Wear OS watch and say it. ([#2545](https://github.com/Salesflare/TheMachine/pull/2545), [#2549](https://github.com/Salesflare/TheMachine/pull/2549), [#2551](https://github.com/Salesflare/TheMachine/pull/2551), [Help](help/wear-os.md))

### December 13, 2026

Released in [release-20261213-2136](https://github.com/Salesflare/TheMachine/releases/tag/release-20261213-2136).

**Added**

- With Goals on, a goal found in your messages asks on its own to-do, answered right there ([#2965](https://github.com/Salesflare/TheMachine/pull/2965))
- Routines can run when something happens, not just on a schedule ([#2947](https://github.com/Salesflare/TheMachine/pull/2947), [Help](help/routines.md))
- A weekly Discoveries routine finds web updates that could affect your work ([#2897](https://github.com/Salesflare/TheMachine/pull/2897), [Help](help/routines.md))
- Reactions on LinkedIn messages and X direct messages show on the message ([#2926](https://github.com/Salesflare/TheMachine/pull/2926))
- Google Docs and Word files are saved as searchable knowledge by default ([#2920](https://github.com/Salesflare/TheMachine/pull/2920), [#2915](https://github.com/Salesflare/TheMachine/pull/2915))
- Email attachments can provide searchable text from PDFs and Office files ([#2962](https://github.com/Salesflare/TheMachine/pull/2962))
- Learning can also learn how you work from what you write in Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn and X, and keep learning as new messages come in (off by default) ([#2881](https://github.com/Salesflare/TheMachine/pull/2881), [#2958](https://github.com/Salesflare/TheMachine/pull/2958))

**Improved**

- Do it fills in forms and goes through wizards faster, and stops before anything is sent or paid ([#2943](https://github.com/Salesflare/TheMachine/pull/2943), [#2976](https://github.com/Salesflare/TheMachine/pull/2976))
- Ask, to-do preparations, and connected AIs can find the most relevant parts of documents ([#2940](https://github.com/Salesflare/TheMachine/pull/2940), [#2955](https://github.com/Salesflare/TheMachine/pull/2955))
- Kept documents appear on related people, organizations, projects, and to-dos ([#2927](https://github.com/Salesflare/TheMachine/pull/2927))
- Important to-dos are easier to find, and important work stays out of Older ([#2922](https://github.com/Salesflare/TheMachine/pull/2922), [#2939](https://github.com/Salesflare/TheMachine/pull/2939))
- Stay in touch lets you search for and add more people ([#2934](https://github.com/Salesflare/TheMachine/pull/2934))
- Slack shows a reconnect prompt to enable message reactions ([#2925](https://github.com/Salesflare/TheMachine/pull/2925))

**Fixed**

- Contact pictures show up sooner for new chats, and Inbox rows keep the person's picture after you reply ([#2941](https://github.com/Salesflare/TheMachine/pull/2941))
- Gmail connects when sign-in and mailbox addresses differ, including alternate spellings ([#2952](https://github.com/Salesflare/TheMachine/pull/2952), [#2961](https://github.com/Salesflare/TheMachine/pull/2961), [#2968](https://github.com/Salesflare/TheMachine/pull/2968), [#2969](https://github.com/Salesflare/TheMachine/pull/2969))
- AI setup explains when a key is invalid or over its free limit and how to fix it ([#2945](https://github.com/Salesflare/TheMachine/pull/2945), [#2953](https://github.com/Salesflare/TheMachine/pull/2953))
- Included AI can complete first-pass reviews reliably ([#2980](https://github.com/Salesflare/TheMachine/pull/2980))
- Quick reviews wait until the AI is ready ([#2942](https://github.com/Salesflare/TheMachine/pull/2942))
- Routines no longer stay stuck running, and Run now starts sooner ([#2930](https://github.com/Salesflare/TheMachine/pull/2930))
- Slack DM reply boxes work after sending a reply, and to-do labels no longer repeat ([#2937](https://github.com/Salesflare/TheMachine/pull/2937))
- Snoozing a to-do no longer hides its conversation, and new messages bring snoozed conversations back ([#2933](https://github.com/Salesflare/TheMachine/pull/2933))
- Reviews no longer repeatedly retry the same unfinished batch ([#2932](https://github.com/Salesflare/TheMachine/pull/2932))
- Business OneDrive Word files open correctly ([#2919](https://github.com/Salesflare/TheMachine/pull/2919))
- Deleted or unshared Notion pages no longer appear in search ([#2906](https://github.com/Salesflare/TheMachine/pull/2906))

### December 12, 2026

Released in [release-20261213-0742](https://github.com/Salesflare/TheMachine/releases/tag/release-20261213-0742).

**Added**

- Inbox conversations show what was done between messages ([#2908](https://github.com/Salesflare/TheMachine/pull/2908))
- Mark Inbox conversations done or snooze them and move their linked to-dos with them ([#2825](https://github.com/Salesflare/TheMachine/pull/2825), [Help](help/inbox.md))
- Add Connect the dots as a weekly routine to find related to-dos across conversations ([#2894](https://github.com/Salesflare/TheMachine/pull/2894), [Help](help/routines.md))
- React to individual messages with emoji from conversations ([#2840](https://github.com/Salesflare/TheMachine/pull/2840))

**Improved**

- Snoozed conversations show when they returned and stay marked new until opened ([#2901](https://github.com/Salesflare/TheMachine/pull/2901))
- On a phone, swipe an Inbox conversation right to mark it done or left to snooze it; the buttons no longer cover the preview ([#2888](https://github.com/Salesflare/TheMachine/pull/2888))
- The Inbox keeps the list visible while changes load ([#2900](https://github.com/Salesflare/TheMachine/pull/2900))
- First-look progress updates no longer flash or reorder names ([#2883](https://github.com/Salesflare/TheMachine/pull/2883))
- Large first looks recover when an AI response takes too long ([#2880](https://github.com/Salesflare/TheMachine/pull/2880))
- Email and WhatsApp replies show where to drop files and make attachments easier to remove ([#2849](https://github.com/Salesflare/TheMachine/pull/2849))

**Fixed**

- Get a notice with a sign-in link when your ChatGPT or other model sign-in ends ([#2859](https://github.com/Salesflare/TheMachine/pull/2859))
- Task app sync no longer mistakes an older snooze date for a new change ([#2904](https://github.com/Salesflare/TheMachine/pull/2904))
- The Inbox's To do counted conversations whose to-dos were snoozed, without showing them; those conversations are now under Snoozed ([#2899](https://github.com/Salesflare/TheMachine/pull/2899))
- The Inbox view chips fit on phones, with every view reachable and counts that read as counts ([#2891](https://github.com/Salesflare/TheMachine/pull/2891), [#2893](https://github.com/Salesflare/TheMachine/pull/2893))
- An email opened from a cleanup to-do slides open once, with its title at the top ([#2874](https://github.com/Salesflare/TheMachine/pull/2874))
- Android microphone access works with custom-domain and Tailscale Machines ([#2887](https://github.com/Salesflare/TheMachine/pull/2887))
- Reviews save a to-do even when its bill details can't be read ([#2885](https://github.com/Salesflare/TheMachine/pull/2885))
- Outlook can snooze a thread after its sent reply moves out of Sent Items. If Outlook can’t confirm the reply, the to-do explains why the thread stayed put ([#2841](https://github.com/Salesflare/TheMachine/pull/2841))
- Machine health checks the Telegram conversation before making a to-do about a missed reply ([#2830](https://github.com/Salesflare/TheMachine/pull/2830))
- Graph record alignment, the mobile back link, and readable LinkedIn profile labels ([#2837](https://github.com/Salesflare/TheMachine/pull/2837))

### December 11, 2026

Released in [release-20261212-1350](https://github.com/Salesflare/TheMachine/releases/tag/release-20261212-1350).

**Added**

- The Inbox is on by default for email and chats from your connected accounts ([#2807](https://github.com/Salesflare/TheMachine/pull/2807))
- Check when outgoing Signal, Telegram and LinkedIn messages were read in the Inbox ([#2827](https://github.com/Salesflare/TheMachine/pull/2827), [#2854](https://github.com/Salesflare/TheMachine/pull/2854))
- WhatsApp messages in Inbox show when they are sent, delivered, or read ([#2798](https://github.com/Salesflare/TheMachine/pull/2798), [#2810](https://github.com/Salesflare/TheMachine/pull/2810), [#2815](https://github.com/Salesflare/TheMachine/pull/2815))
- Paste screenshots and drop files into email and WhatsApp replies ([#2823](https://github.com/Salesflare/TheMachine/pull/2823))
- Cancel a reply or to-do message while it’s still waiting to send ([#2820](https://github.com/Salesflare/TheMachine/pull/2820))
- Open a profile or see contact details from a name in a conversation ([#2800](https://github.com/Salesflare/TheMachine/pull/2800))
- Open a conversation in the Inbox from its menu and pick up at the same message ([#2788](https://github.com/Salesflare/TheMachine/pull/2788))
- Post to Slack channels and reply in threads from the Inbox ([#2777](https://github.com/Salesflare/TheMachine/pull/2777))
- Open Record meeting from the Android app's + menu ([#2834](https://github.com/Salesflare/TheMachine/pull/2834), [#2824](https://github.com/Salesflare/TheMachine/pull/2824))

**Improved**

- LinkedIn replies reuse the browser tab so they can send sooner ([#2817](https://github.com/Salesflare/TheMachine/pull/2817), [#2839](https://github.com/Salesflare/TheMachine/pull/2839), [#2844](https://github.com/Salesflare/TheMachine/pull/2844))
- Salesflare email rows show the customer and subject in the Inbox, and Conversation info lists each other participant once ([#2816](https://github.com/Salesflare/TheMachine/pull/2816))
- Inbox email stays centered, and Conversation info stays visible when there's room beside the conversation ([#2789](https://github.com/Salesflare/TheMachine/pull/2789))
- LinkedIn welcome setup has roomier fields and a working setup button on the first visit ([#2842](https://github.com/Salesflare/TheMachine/pull/2842))

**Fixed**

- To-dos finished before their first notification move to Done with Undo, and finished to-dos no longer show below Inbox conversations ([#2851](https://github.com/Salesflare/TheMachine/pull/2851))
- WhatsApp and Signal conversation replies no longer quote earlier messages automatically ([#2848](https://github.com/Salesflare/TheMachine/pull/2848))
- Inbox replies start as soon as you press Send, and WhatsApp replies can go out while the mirror is running ([#2847](https://github.com/Salesflare/TheMachine/pull/2847))
- Saved emails regain the spacing between paragraphs when their originals are still available ([#2814](https://github.com/Salesflare/TheMachine/pull/2814), [#2846](https://github.com/Salesflare/TheMachine/pull/2846))
- Outlook reads new mail while catching up on mailbox changes ([#2832](https://github.com/Salesflare/TheMachine/pull/2832))
- Read and scroll through emails while their pictures load ([#2829](https://github.com/Salesflare/TheMachine/pull/2829))
- Background Graph work is less likely to interrupt a hosted Machine ([#2828](https://github.com/Salesflare/TheMachine/pull/2828))
- Scheduled jobs no longer look down after one failed run, and recovered services clear their alerts sooner ([#2826](https://github.com/Salesflare/TheMachine/pull/2826))
- Record meeting shows the timer below the toolbar and removes discarded recordings from the waiting list right away, and Sign out returns to the app's sign-in screen ([#2824](https://github.com/Salesflare/TheMachine/pull/2824))
- Intercom conversations keep paragraph spacing, including those shared with your Fleet ([#2822](https://github.com/Salesflare/TheMachine/pull/2822))
- Sent replies appear once and show the time from the messaging app after sync ([#2818](https://github.com/Salesflare/TheMachine/pull/2818))
- Long conversation titles keep the menu and close controls visible, and wide email tables scroll on their own ([#2819](https://github.com/Salesflare/TheMachine/pull/2819))
- Email keeps blank lines between paragraphs and in sign-offs ([#2814](https://github.com/Salesflare/TheMachine/pull/2814), [#2846](https://github.com/Salesflare/TheMachine/pull/2846))
- The camera button in Android conversations opens the camera ([#2811](https://github.com/Salesflare/TheMachine/pull/2811))
- Conversation info has even space above and below each section ([#2799](https://github.com/Salesflare/TheMachine/pull/2799))

### December 10, 2026

Released in [release-20261211-0232](https://github.com/Salesflare/TheMachine/releases/tag/release-20261211-0232).

**Added**

- WhatsApp group pictures appear in the Inbox and conversations ([#2793](https://github.com/Salesflare/TheMachine/pull/2793))
- An agent for Microsoft 365 Copilot is built, and not available until Microsoft approves it ([#2782](https://github.com/Salesflare/TheMachine/pull/2782))
- Email replies appear inline on computers, with a Gmail-style thread layout ([#2772](https://github.com/Salesflare/TheMachine/pull/2772), [#2713](https://github.com/Salesflare/TheMachine/pull/2713), [#2766](https://github.com/Salesflare/TheMachine/pull/2766), [#2739](https://github.com/Salesflare/TheMachine/pull/2739))
- Pages opened from the Inbox, to-dos, or Calendar link back to their original tab ([#2779](https://github.com/Salesflare/TheMachine/pull/2779))
- Intercom can be shared with a separate read-only sign-in ([#2778](https://github.com/Salesflare/TheMachine/pull/2778))
- Connected AIs can read active skills and show them as slash commands ([#2744](https://github.com/Salesflare/TheMachine/pull/2744))
- The Machine can browse in its own Chrome tabs, and browser history is optional ([#2667](https://github.com/Salesflare/TheMachine/pull/2667))
- Chat groups show their own pictures and member lists from WhatsApp, Telegram, and Slack ([#2709](https://github.com/Salesflare/TheMachine/pull/2709))

**Improved**

- Reorder to-dos can open checkout for the same item and quantity at the store ([#2763](https://github.com/Salesflare/TheMachine/pull/2763))
- Review drafts, send, and snooze from The Machine’s status pill in task apps ([#2754](https://github.com/Salesflare/TheMachine/pull/2754))
- To-do messages open in the same window as Inbox conversations, with replies and to-do markers ([#2760](https://github.com/Salesflare/TheMachine/pull/2760))
- People and organization pictures can be cropped, and saved pictures appear everywhere at once ([#2756](https://github.com/Salesflare/TheMachine/pull/2756))
- New Network messages and one-click pairing use post-quantum key exchange when supported ([#2748](https://github.com/Salesflare/TheMachine/pull/2748))
- Desktop connections can use quantum-resistant key exchange when supported ([#2755](https://github.com/Salesflare/TheMachine/pull/2755))
- ChatGPT and Claude can find messages and learnings using different words ([#2745](https://github.com/Salesflare/TheMachine/pull/2745))
- Conversation info shows contact details, media, links, files, and working Profile and New to-do buttons ([#2712](https://github.com/Salesflare/TheMachine/pull/2712))
- The Inbox’s Waiting tabs load about as fast as All and show the same rows ([#2730](https://github.com/Salesflare/TheMachine/pull/2730))
- Go through makes it easier to ask for changes while a review continues ([#2758](https://github.com/Salesflare/TheMachine/pull/2758))

**Fixed**

- Inbox chats stay at the newest message as photos load, with a button for new messages ([#2749](https://github.com/Salesflare/TheMachine/pull/2749))
- The Inbox and conversation header show the full email address when no sender name is known ([#2790](https://github.com/Salesflare/TheMachine/pull/2790))
- Reconnect opens the source’s sign-in step instead of the Connections list ([#2787](https://github.com/Salesflare/TheMachine/pull/2787))
- Tapping a conversation header on phones no longer flashes the whole top bar ([#2791](https://github.com/Salesflare/TheMachine/pull/2791))
- Watch Talk no longer marks drafts as seen just because the phone loaded them in the background ([#2795](https://github.com/Salesflare/TheMachine/pull/2795))
- Inbox conversations open in the side pane, with a loading message while they load ([#2773](https://github.com/Salesflare/TheMachine/pull/2773), [#2743](https://github.com/Salesflare/TheMachine/pull/2743))
- Closing and quickly reopening a reply window keeps its conversation and Conversation info ([#2769](https://github.com/Salesflare/TheMachine/pull/2769))
- Received mail from a send-as alias shows its sender instead of appearing as your own ([#2747](https://github.com/Salesflare/TheMachine/pull/2747))
- Email messages no longer show raw HTML, and quoted replies can be folded away ([#2739](https://github.com/Salesflare/TheMachine/pull/2739))
- Inbox and reply window show the same person for a conversation, including older conversations ([#2746](https://github.com/Salesflare/TheMachine/pull/2746))
- New messages keep the person already linked to their conversation ([#2735](https://github.com/Salesflare/TheMachine/pull/2735), [#2736](https://github.com/Salesflare/TheMachine/pull/2736))
- Conversation heads show a group or channel’s name instead of the latest sender ([#2732](https://github.com/Salesflare/TheMachine/pull/2732))
- Conversation info stays open when the Inbox shows the conversation again ([#2717](https://github.com/Salesflare/TheMachine/pull/2717))
- Conversation info on phones no longer scrolls sideways, and Back returns to the right place ([#2726](https://github.com/Salesflare/TheMachine/pull/2726))
- A linked to-do keeps its row in Done when the list loads ([#2720](https://github.com/Salesflare/TheMachine/pull/2720))
- Telegram and Signal chat history and sign-ins transfer with backups ([#2718](https://github.com/Salesflare/TheMachine/pull/2718))
- Deleting old messages no longer stalls other Machine updates ([#2738](https://github.com/Salesflare/TheMachine/pull/2738))
- Inbox chats opened from to-dos show the correct group or channel name ([#2760](https://github.com/Salesflare/TheMachine/pull/2760))
- Included AI reviews wait appropriately when the monthly limit is reached ([#2722](https://github.com/Salesflare/TheMachine/pull/2722))
- Mail setup can find email providers when its first address lookup service fails ([#2757](https://github.com/Salesflare/TheMachine/pull/2757))

### December 9, 2026

Released in [release-20261210-0403](https://github.com/Salesflare/TheMachine/releases/tag/release-20261210-0403).

**Added**

- The Inbox shows conversations beside the list on wide screens ([#2635](https://github.com/Salesflare/TheMachine/pull/2635), [#2664](https://github.com/Salesflare/TheMachine/pull/2664))
- Conversations open in chat-style reply windows, with email compose tools and phone-friendly navigation ([#2611](https://github.com/Salesflare/TheMachine/pull/2611), [#2655](https://github.com/Salesflare/TheMachine/pull/2655))
- Reply windows support file attachments, email forwarding and easier photo sharing on phones ([#2660](https://github.com/Salesflare/TheMachine/pull/2660), [#2694](https://github.com/Salesflare/TheMachine/pull/2694))
- Android can record meeting notes from the app, a meeting prompt, Quick Settings or a home-screen widget ([#2625](https://github.com/Salesflare/TheMachine/pull/2625), [#2630](https://github.com/Salesflare/TheMachine/pull/2630), [#2634](https://github.com/Salesflare/TheMachine/pull/2634))
- Older Notion pages are added to searchable history ([#2675](https://github.com/Salesflare/TheMachine/pull/2675))
- WhatsApp calls appear in the chat where they happened ([#2665](https://github.com/Salesflare/TheMachine/pull/2665))
- Message reactions appear as badges on the messages they respond to ([#2632](https://github.com/Salesflare/TheMachine/pull/2632))
- Connected AIs can manage to-dos, promises, routines and project descriptions, with Undo ([#2670](https://github.com/Salesflare/TheMachine/pull/2670), [#2673](https://github.com/Salesflare/TheMachine/pull/2673))
- Done in Go through, with D on a computer and Undo ([#2677](https://github.com/Salesflare/TheMachine/pull/2677))
- Approve, pause or stop LinkedIn welcome sequences in Connections ([#2645](https://github.com/Salesflare/TheMachine/pull/2645))
- Detail windows on phones slide in with Back navigation ([#2657](https://github.com/Salesflare/TheMachine/pull/2657))
- Tap anywhere at the top of a conversation for its info ([#2706](https://github.com/Salesflare/TheMachine/pull/2706))
- Record meetings on Linux without adding a bot to the call ([#2629](https://github.com/Salesflare/TheMachine/pull/2629))

**Improved**

- Google Tasks and Google Sheets and Slides edits are open to everyone on hosted Machines ([#2654](https://github.com/Salesflare/TheMachine/pull/2654))
- The Inbox stays up to date and shows when channels were last checked ([#2644](https://github.com/Salesflare/TheMachine/pull/2644))
- Inbox waiting lists now reflect replies or next steps actually owed ([#2702](https://github.com/Salesflare/TheMachine/pull/2702))
- To-do runs search notes when they may contain the answer ([#2671](https://github.com/Salesflare/TheMachine/pull/2671))
- New Slack and Outlook messages are checked sooner ([#2619](https://github.com/Salesflare/TheMachine/pull/2619), [#2626](https://github.com/Salesflare/TheMachine/pull/2626))
- Wear OS meeting recordings can be paused and resumed ([#2627](https://github.com/Salesflare/TheMachine/pull/2627))
- Open in menus show the app's icon ([#2661](https://github.com/Salesflare/TheMachine/pull/2661))

**Fixed**

- Included AI shows monthly usage and reset timing, even after an unfinished model switch ([#2707](https://github.com/Salesflare/TheMachine/pull/2707), [#2705](https://github.com/Salesflare/TheMachine/pull/2705))
- Links to people, organizations and projects open directly, and Back returns to where you came from ([#2701](https://github.com/Salesflare/TheMachine/pull/2701))
- Intercom conversations show the customer even when they never sent a message ([#2696](https://github.com/Salesflare/TheMachine/pull/2696))
- The newest email stays aligned beneath the reply window header ([#2699](https://github.com/Salesflare/TheMachine/pull/2699))
- Channel icons show #, and subjectless emails show the sender in the reply header ([#2695](https://github.com/Salesflare/TheMachine/pull/2695))
- WhatsApp sync handles empty chat windows and unrelated posts without failing ([#2658](https://github.com/Salesflare/TheMachine/pull/2658), [#2652](https://github.com/Salesflare/TheMachine/pull/2652))
- Inbox opens correctly even before its parts finish loading ([#2653](https://github.com/Salesflare/TheMachine/pull/2653))
- Resizing a phone window no longer jumps the page to the wrong position ([#2648](https://github.com/Salesflare/TheMachine/pull/2648))
- Permanently deleting a person also removes their LinkedIn send details ([#2647](https://github.com/Salesflare/TheMachine/pull/2647))
- Intercom asks you to reconnect when contact access is denied ([#2700](https://github.com/Salesflare/TheMachine/pull/2700))

### December 8, 2026

Released in [release-20261209-0444](https://github.com/Salesflare/TheMachine/releases/tag/release-20261209-0444).

**Added**

- Inbox brings email and chat conversations together with their status and next action ([#2579](https://github.com/Salesflare/TheMachine/pull/2579), [Help](help/inbox.md))
- Reply to messages from the Inbox, timelines, and search in a ready-to-send window ([#2576](https://github.com/Salesflare/TheMachine/pull/2576), [#2599](https://github.com/Salesflare/TheMachine/pull/2599), [Help](help/inbox.md))
- Wear OS keeps to-dos in sync, shows more, and lets you add them by voice ([#2545](https://github.com/Salesflare/TheMachine/pull/2545), [#2549](https://github.com/Salesflare/TheMachine/pull/2549), [#2551](https://github.com/Salesflare/TheMachine/pull/2551))
- Talk can handle spam and newsletter cleanups by voice and explain screen-only steps ([#2607](https://github.com/Salesflare/TheMachine/pull/2607))
- Notion pages and meeting notes now include their text in The Machine ([#2542](https://github.com/Salesflare/TheMachine/pull/2542))
- Watch meeting recordings now create a to-do that opens the finished notes ([#2552](https://github.com/Salesflare/TheMachine/pull/2552))
- A changelog of every day's new features, improvements and fixes, linked from What's new ([#2621](https://github.com/Salesflare/TheMachine/pull/2621))

**Improved**

- New messages arrive faster from Gmail, IMAP, WhatsApp, Telegram, and Signal ([#2614](https://github.com/Salesflare/TheMachine/pull/2614), [#2612](https://github.com/Salesflare/TheMachine/pull/2612), [#2609](https://github.com/Salesflare/TheMachine/pull/2609))
- Task app copies match to-do titles, status, order, and Todoist sections ([#2595](https://github.com/Salesflare/TheMachine/pull/2595), [#2597](https://github.com/Salesflare/TheMachine/pull/2597))
- Project boards align lanes, show last contact, and avoid duplicate cards ([#2580](https://github.com/Salesflare/TheMachine/pull/2580))
- Dashboard status loads faster when the Machine is busy ([#2557](https://github.com/Salesflare/TheMachine/pull/2557), [#2588](https://github.com/Salesflare/TheMachine/pull/2588))
- Connected AI briefs focus on the current request and flag overdue promises ([#2558](https://github.com/Salesflare/TheMachine/pull/2558))
- Zoom shows the owner's meeting notes, including meetings hosted by someone else ([#2570](https://github.com/Salesflare/TheMachine/pull/2570))

**Fixed**

- Inbox shows who wrote last, offers the right reply action, and opens Slack follow-ups ([#2604](https://github.com/Salesflare/TheMachine/pull/2604), [#2615](https://github.com/Salesflare/TheMachine/pull/2615))
- Wear OS Talk audio is clearer, and lost connections reconnect without blocking the next session ([#2546](https://github.com/Salesflare/TheMachine/pull/2546), [#2559](https://github.com/Salesflare/TheMachine/pull/2559), [#2567](https://github.com/Salesflare/TheMachine/pull/2567))
- Replies no longer create duplicate to-dos or reopen an already handled wait ([#2590](https://github.com/Salesflare/TheMachine/pull/2590), [#2592](https://github.com/Salesflare/TheMachine/pull/2592))
- Search finds messages when all search words appear in the title ([#2561](https://github.com/Salesflare/TheMachine/pull/2561))
- Undo on the watch now removes a newly added to-do completely ([#2563](https://github.com/Salesflare/TheMachine/pull/2563))
- Project edits explain when a name is already in use ([#2583](https://github.com/Salesflare/TheMachine/pull/2583))
- The desktop robot no longer reports a slow Machine as unreachable ([#2553](https://github.com/Salesflare/TheMachine/pull/2553))

### December 7, 2026

Released in [release-20261207-2259](https://github.com/Salesflare/TheMachine/releases/tag/release-20261207-2259).

**Added**

- Talk, check top to-dos, and review meeting notes on Wear OS ([#2539](https://github.com/Salesflare/TheMachine/pull/2539))
- Sign in on a new device with a phone passkey or an email link ([#2522](https://github.com/Salesflare/TheMachine/pull/2522))
- Start a free trial directly from the ChatGPT or Claude connector ([#2523](https://github.com/Salesflare/TheMachine/pull/2523))
- Create a project board directly from the board picker ([#2533](https://github.com/Salesflare/TheMachine/pull/2533), [#2540](https://github.com/Salesflare/TheMachine/pull/2540))

**Improved**

- Install The Machine browser extensions from the Chrome Web Store ([#2524](https://github.com/Salesflare/TheMachine/pull/2524))
- Possible duplicate people and organizations now appear in one compact review row ([#2530](https://github.com/Salesflare/TheMachine/pull/2530))
- Expired AI sign-ins now offer a quick switch to Included AI ([#2526](https://github.com/Salesflare/TheMachine/pull/2526))
- Desktop updates install automatically when the app is not in use ([#2519](https://github.com/Salesflare/TheMachine/pull/2519))
- Choose a Google Sheets or Slides file before editing it ([#2518](https://github.com/Salesflare/TheMachine/pull/2518))

**Fixed**

- Older time zone names no longer block sign-up or stop a Machine from starting ([#2531](https://github.com/Salesflare/TheMachine/pull/2531))
- Large Outlook messages now sync without attachments instead of blocking later mail ([#2535](https://github.com/Salesflare/TheMachine/pull/2535))
- A dashboard opened during a restart now reloads until the Machine is ready
- Dashboard links now work with either Tailscale Serve setup ([#2537](https://github.com/Salesflare/TheMachine/pull/2537))
- The dashboard stays reachable if another tool changes its connection settings ([#2536](https://github.com/Salesflare/TheMachine/pull/2536))
- The Team view opens without a long wait on a new Machine ([#2512](https://github.com/Salesflare/TheMachine/pull/2512))
- Android calls show Connected as soon as the phone connects ([#2538](https://github.com/Salesflare/TheMachine/pull/2538))
- Reconnect forms now appear under the correct connection category ([#2520](https://github.com/Salesflare/TheMachine/pull/2520))
- Add a card now lets trial users enter a promotion code without ending their trial
- The Todoist page clarifies that The Machine is independent of Todoist

## Older weeks

- [Week of November 30, 2026](changelog/2026-11-30.md)
- [Week of November 23, 2026](changelog/2026-11-23.md)
- [Week of November 16, 2026](changelog/2026-11-16.md)
- [Week of November 9, 2026](changelog/2026-11-09.md)
- [Week of November 2, 2026](changelog/2026-11-02.md)
- [Week of October 26, 2026](changelog/2026-10-26.md)
- [Week of October 19, 2026](changelog/2026-10-19.md)
- [Week of October 12, 2026](changelog/2026-10-12.md)
