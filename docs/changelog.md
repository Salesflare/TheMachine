# Changelog

What changed in The Machine, day by day: new features, improvements and fixes, in the app and on themachine.computer. Newest first. Each line links to its change; site and hosted-service changes have no public link. Made each morning from the day before's merged changes (scripts/changelog.py).

## December 2026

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

### December 13, 2026

Released in [release-20261213-2136](https://github.com/Salesflare/TheMachine/releases/tag/release-20261213-2136).

**Added**

- With Goals on, a goal found in your messages asks on its own to-do, answered right there ([#2965](https://github.com/Salesflare/TheMachine/pull/2965))
- Routines can run when something happens, not just on a schedule ([#2947](https://github.com/Salesflare/TheMachine/pull/2947))
- A weekly Discoveries routine finds web updates that could affect your work ([#2897](https://github.com/Salesflare/TheMachine/pull/2897))
- Reactions on LinkedIn messages and X direct messages show on the message ([#2926](https://github.com/Salesflare/TheMachine/pull/2926))
- Google Docs and Word files are saved as searchable knowledge by default ([#2920](https://github.com/Salesflare/TheMachine/pull/2920), [#2915](https://github.com/Salesflare/TheMachine/pull/2915))
- Email attachments can provide searchable text from PDFs and Office files ([#2962](https://github.com/Salesflare/TheMachine/pull/2962))
- Learning can also learn how you work from what you write in Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn and X, and keep learning as new messages come in (off by default: history_notes_channels) ([#2881](https://github.com/Salesflare/TheMachine/pull/2881), [#2958](https://github.com/Salesflare/TheMachine/pull/2958))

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
- Mark Inbox conversations done or snooze them and move their linked to-dos with them ([#2825](https://github.com/Salesflare/TheMachine/pull/2825))
- Add Connect the dots as a weekly routine to find related to-dos across conversations ([#2894](https://github.com/Salesflare/TheMachine/pull/2894))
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
- The Machine is available as an agent in Microsoft 365 Copilot ([#2782](https://github.com/Salesflare/TheMachine/pull/2782))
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

- Inbox brings email and chat conversations together with their status and next action ([#2579](https://github.com/Salesflare/TheMachine/pull/2579))
- Reply to messages from the Inbox, timelines, and search in a ready-to-send window ([#2576](https://github.com/Salesflare/TheMachine/pull/2576), [#2599](https://github.com/Salesflare/TheMachine/pull/2599))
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

### December 6, 2026

Released in [release-20261206-2113](https://github.com/Salesflare/TheMachine/releases/tag/release-20261206-2113).

**Improved**

- Imported messages continue to be reviewed in the background ([#2508](https://github.com/Salesflare/TheMachine/pull/2508))
- Agent job failures explain whether to sign in, wait, or try again ([#2506](https://github.com/Salesflare/TheMachine/pull/2506))

**Fixed**

- The first look resumes after an AI provider's rate limit instead of appearing empty ([#2508](https://github.com/Salesflare/TheMachine/pull/2508), [#2510](https://github.com/Salesflare/TheMachine/pull/2510))
- Saving a project no longer errors if its dialog closes before the save finishes ([#2504](https://github.com/Salesflare/TheMachine/pull/2504))

### December 5, 2026

Released in [release-20261205-2233](https://github.com/Salesflare/TheMachine/releases/tag/release-20261205-2233).

**Added**

- Google Tasks joins Todoist and Microsoft To Do for task syncing with The Machine ([#2459](https://github.com/Salesflare/TheMachine/pull/2459))
- Task buttons open or hand off tasks in Todoist, Microsoft To Do, and Google Tasks ([#2465](https://github.com/Salesflare/TheMachine/pull/2465), [#2482](https://github.com/Salesflare/TheMachine/pull/2482))
- Connect Obsidian through Sync, a local folder, or the desktop app, and approve note edits ([#2460](https://github.com/Salesflare/TheMachine/pull/2460), [#2468](https://github.com/Salesflare/TheMachine/pull/2468), [#2474](https://github.com/Salesflare/TheMachine/pull/2474), [#2476](https://github.com/Salesflare/TheMachine/pull/2476), [#2480](https://github.com/Salesflare/TheMachine/pull/2480))
- Works with pages add Todoist, Microsoft To Do, Obsidian, LeadDelta, and clearer Linear sign-in steps

**Improved**

- Task copies now sort into Work and Personal and sync to every enabled task app ([#2463](https://github.com/Salesflare/TheMachine/pull/2463), [#2477](https://github.com/Salesflare/TheMachine/pull/2477), [#2489](https://github.com/Salesflare/TheMachine/pull/2489))
- Snoozing a to-do now moves its task-app copy's date without marking it done ([#2494](https://github.com/Salesflare/TheMachine/pull/2494))
- Prepared to-dos are paced to stay within Included AI's monthly allowance ([#2469](https://github.com/Salesflare/TheMachine/pull/2469), [#2471](https://github.com/Salesflare/TheMachine/pull/2471))
- Task links can open directly in The Machine's phone or desktop app when installed ([#2483](https://github.com/Salesflare/TheMachine/pull/2483), [#2486](https://github.com/Salesflare/TheMachine/pull/2486))
- New or changed connections start syncing without restarting the app ([#2478](https://github.com/Salesflare/TheMachine/pull/2478))
- Connection cards explain what each permission lets The Machine do ([#2488](https://github.com/Salesflare/TheMachine/pull/2488))
- Connection cards show clear Work and Personal choices without internal labels ([#2479](https://github.com/Salesflare/TheMachine/pull/2479))
- The support page now lists support hours and expected first reply time
- Privacy notice explains what Google Tasks data The Machine reads and writes

**Fixed**

- Microsoft To Do syncs on first connection, and connection errors now use clear messages ([#2481](https://github.com/Salesflare/TheMachine/pull/2481), [#2484](https://github.com/Salesflare/TheMachine/pull/2484))
- Routine suggestions no longer skip work when the AI is signed out ([#2498](https://github.com/Salesflare/TheMachine/pull/2498))
- Self-hosted Machines now pair with phone and browser history apps, including Firefox on port 8443 ([#2464](https://github.com/Salesflare/TheMachine/pull/2464), [#2466](https://github.com/Salesflare/TheMachine/pull/2466), [#2467](https://github.com/Salesflare/TheMachine/pull/2467))

### December 4, 2026

Released in [release-20261205-0313](https://github.com/Salesflare/TheMachine/releases/tag/release-20261205-0313).

**Added**

- Todoist tasks now sync both ways with The Machine ([#2447](https://github.com/Salesflare/TheMachine/pull/2447), [#2454](https://github.com/Salesflare/TheMachine/pull/2454))
- Microsoft To Do tasks now sync both ways with The Machine ([#2453](https://github.com/Salesflare/TheMachine/pull/2453), [#2457](https://github.com/Salesflare/TheMachine/pull/2457))
- Obsidian notes can inform searches, answers, reviews, and to-dos ([#2455](https://github.com/Salesflare/TheMachine/pull/2455))
- Connected AIs can mark open to-dos done, with Undo available in Activity ([#2442](https://github.com/Salesflare/TheMachine/pull/2442))
- LeadDelta connections add contact details to people in the Graph ([#2438](https://github.com/Salesflare/TheMachine/pull/2438), [#2461](https://github.com/Salesflare/TheMachine/pull/2461))
- Setup summaries highlight trials going well

**Improved**

- Connections separates project and task apps from code tools ([#2462](https://github.com/Salesflare/TheMachine/pull/2462))
- Batched reviews now follow the owner's saved preferences and instructions ([#2446](https://github.com/Salesflare/TheMachine/pull/2446))

**Fixed**

- Salesflare account links now open the account feed ([#2439](https://github.com/Salesflare/TheMachine/pull/2439))
- Interrupted nightly backups are retried after an agent restart
- Services that recover on their own no longer create unnecessary to-dos ([#2440](https://github.com/Salesflare/TheMachine/pull/2440))

### December 3, 2026

Released in [release-20261203-2204](https://github.com/Salesflare/TheMachine/releases/tag/release-20261203-2204).

**Added**

- Choose Included AI when your usual AI hits its limit, even during setup ([#2421](https://github.com/Salesflare/TheMachine/pull/2421), [#2424](https://github.com/Salesflare/TheMachine/pull/2424), [#2416](https://github.com/Salesflare/TheMachine/pull/2416))
- The Mac app is now available from the Mac App Store ([#2414](https://github.com/Salesflare/TheMachine/pull/2414))
- Search puts Ask first for questions, even without a question mark ([#2410](https://github.com/Salesflare/TheMachine/pull/2410))
- The Browser history page links to the extension download and setup instructions ([#2405](https://github.com/Salesflare/TheMachine/pull/2405))

**Improved**

- Browser history stays on your Machine until you remove it ([#2409](https://github.com/Salesflare/TheMachine/pull/2409))
- Writing profiles and voice studies are prepared earlier during setup ([#2423](https://github.com/Salesflare/TheMachine/pull/2423))

**Fixed**

- Signal stops cleanly when a linked device is unregistered instead of restarting repeatedly ([#2432](https://github.com/Salesflare/TheMachine/pull/2432))
- Spam decisions now apply to the actual sender, not everyone in a mailing group ([#2426](https://github.com/Salesflare/TheMachine/pull/2426))
- Browser history searches and visited pages now appear in Search, Ask, and Talk ([#2411](https://github.com/Salesflare/TheMachine/pull/2411), [#2425](https://github.com/Salesflare/TheMachine/pull/2425))
- Browser history stays out of to-do evidence and project updates shared with connected AI ([#2428](https://github.com/Salesflare/TheMachine/pull/2428))
- Installing or updating a Machine with browser history connected no longer fails ([#2431](https://github.com/Salesflare/TheMachine/pull/2431))
- The phone app and browser extension distinguish hosted connection addresses from self-hosted Machines ([#2429](https://github.com/Salesflare/TheMachine/pull/2429), [#2427](https://github.com/Salesflare/TheMachine/pull/2427))
- Connection options now match the source being set up ([#2420](https://github.com/Salesflare/TheMachine/pull/2420))
- Import what another AI knows is now a clear button during setup ([#2419](https://github.com/Salesflare/TheMachine/pull/2419))
- Restart warnings use the service name and no longer suggest terminal commands ([#2433](https://github.com/Salesflare/TheMachine/pull/2433))
- Expired ChatGPT sign-in codes explain how a workspace can allow sign-in

### December 2, 2026

Released in [release-20261202-2239](https://github.com/Salesflare/TheMachine/releases/tag/release-20261202-2239).

**Added**

- A browser extension adds visited pages and Google searches to The Machine ([#2394](https://github.com/Salesflare/TheMachine/pull/2394))
- Hosted accounts can choose Included AI or their own model and see each model’s role ([#2393](https://github.com/Salesflare/TheMachine/pull/2393), [#2400](https://github.com/Salesflare/TheMachine/pull/2400))
- AI assistants can find messages and read nearby conversation content ([#2397](https://github.com/Salesflare/TheMachine/pull/2397))
- Marking a to-do done can link it to what was handled elsewhere ([#2386](https://github.com/Salesflare/TheMachine/pull/2386))

**Improved**

- Phone and desktop notifications can be controlled separately ([#2392](https://github.com/Salesflare/TheMachine/pull/2392))
- To-do buttons now explain what they will prepare ([#2401](https://github.com/Salesflare/TheMachine/pull/2401))
- To-do preparation keeps work and personal details in their proper areas ([#2361](https://github.com/Salesflare/TheMachine/pull/2361), [#2366](https://github.com/Salesflare/TheMachine/pull/2366))
- Google phone notifications show the correct app names ([#2387](https://github.com/Salesflare/TheMachine/pull/2387))

**Fixed**

- Messages prepared ahead stay unsent, and voice approvals check recipients, attachments, and full text ([#2379](https://github.com/Salesflare/TheMachine/pull/2379), [#2378](https://github.com/Salesflare/TheMachine/pull/2378))
- Connected AIs follow message exclusions and stop access when turned off ([#2398](https://github.com/Salesflare/TheMachine/pull/2398), [#2374](https://github.com/Salesflare/TheMachine/pull/2374), [#2369](https://github.com/Salesflare/TheMachine/pull/2369))
- Sign-in codes are better protected from connected AIs and activity records ([#2376](https://github.com/Salesflare/TheMachine/pull/2376))
- Photos from excluded WhatsApp chats are no longer downloaded or analyzed ([#2391](https://github.com/Salesflare/TheMachine/pull/2391))
- Large backlogs in connected apps sync without repeatedly rereading the same items ([#2370](https://github.com/Salesflare/TheMachine/pull/2370), [#2371](https://github.com/Salesflare/TheMachine/pull/2371))
- Project columns accept drops across their full height ([#2384](https://github.com/Salesflare/TheMachine/pull/2384))
- The Browser panel no longer flashes when a to-do shows a live browser picture ([#2383](https://github.com/Salesflare/TheMachine/pull/2383))
- Keyless exports no longer include private account keys ([#2368](https://github.com/Salesflare/TheMachine/pull/2368), [#2375](https://github.com/Salesflare/TheMachine/pull/2375))
- Hosted restores keep items deleted or access turned off after a backup ([#2364](https://github.com/Salesflare/TheMachine/pull/2364))
- Paired Android phones keep uploads tied to the same hosted Machine after renames ([#2390](https://github.com/Salesflare/TheMachine/pull/2390))
- Hosted Machine updates no longer show a failure while the new version is starting

### December 1, 2026

Released in [release-20261202-0526](https://github.com/Salesflare/TheMachine/releases/tag/release-20261202-0526).

**Added**

- Android call history appears on the timeline, in person records, and in connections ([#2317](https://github.com/Salesflare/TheMachine/pull/2317), [#2339](https://github.com/Salesflare/TheMachine/pull/2339))
- Zoom now brings in summaries for recurring meetings and personal rooms ([#2334](https://github.com/Salesflare/TheMachine/pull/2334))
- The phone explains notifications before asking for permission ([#2348](https://github.com/Salesflare/TheMachine/pull/2348))

**Improved**

- Subscription to-dos now offer Keep and Cancel choices in chat ([#2328](https://github.com/Salesflare/TheMachine/pull/2328))
- Read-only to-dos now explain that they have nothing to do ([#2342](https://github.com/Salesflare/TheMachine/pull/2342))
- Android notification setup shows when connected and works again after removal ([#2325](https://github.com/Salesflare/TheMachine/pull/2325), [#2346](https://github.com/Salesflare/TheMachine/pull/2346))
- Switching connection types now closes the setup already in progress ([#2326](https://github.com/Salesflare/TheMachine/pull/2326), [#2327](https://github.com/Salesflare/TheMachine/pull/2327))
- New Google Docs now preserve paragraph spacing ([#2338](https://github.com/Salesflare/TheMachine/pull/2338))
- Self-hosted users can find how to join the Network from sign-up
- The privacy notice explains what Android notification and call data the app reads

**Fixed**

- Disconnecting a connection no longer restarts the Machine or syncs removed account data ([#2347](https://github.com/Salesflare/TheMachine/pull/2347), [#2353](https://github.com/Salesflare/TheMachine/pull/2353), [#2357](https://github.com/Salesflare/TheMachine/pull/2357), [#2358](https://github.com/Salesflare/TheMachine/pull/2358))
- Restores stop when backup records are incomplete and undo changes if a restore fails ([#2359](https://github.com/Salesflare/TheMachine/pull/2359))
- Usage limits no longer prompt another sign-in or send setup back to the AI step ([#2330](https://github.com/Salesflare/TheMachine/pull/2330))
- To-dos opened from notifications now land at the right place in the list ([#2354](https://github.com/Salesflare/TheMachine/pull/2354))
- Connected AIs no longer list completed-looking to-dos as open ([#2352](https://github.com/Salesflare/TheMachine/pull/2352))
- Personal projects no longer appear on work meetings just because guests are linked to them ([#2337](https://github.com/Salesflare/TheMachine/pull/2337))
- To-dos from meeting notes now show the meeting notes as their source ([#2336](https://github.com/Salesflare/TheMachine/pull/2336))
- Your sent messages are no longer mistaken for requests to reply ([#2333](https://github.com/Salesflare/TheMachine/pull/2333))
- Temporary mail server problems no longer look like a refused password ([#2320](https://github.com/Salesflare/TheMachine/pull/2320))

## November 2026

### November 30, 2026

Released in [release-20261201-0839](https://github.com/Salesflare/TheMachine/releases/tag/release-20261201-0839).

**Added**

- Android's Gemini can now use The Machine to manage to-dos and drafts ([#2310](https://github.com/Salesflare/TheMachine/pull/2310), [#2316](https://github.com/Salesflare/TheMachine/pull/2316), [#2318](https://github.com/Salesflare/TheMachine/pull/2318))
- Android phones can share notifications with The Machine ([#2304](https://github.com/Salesflare/TheMachine/pull/2304), [#2305](https://github.com/Salesflare/TheMachine/pull/2305), [#2306](https://github.com/Salesflare/TheMachine/pull/2306))
- Use Siri to manage to-dos, check promises, and send drafts ([#2301](https://github.com/Salesflare/TheMachine/pull/2301), [#2303](https://github.com/Salesflare/TheMachine/pull/2303))
- The Machine website has a new CRM page for people, companies, and deals
- WhatsApp voice notes can be transcribed when voice-note reading is enabled ([#2272](https://github.com/Salesflare/TheMachine/pull/2272))
- Connected AIs can read calendar events and to-dos due that day ([#2300](https://github.com/Salesflare/TheMachine/pull/2300))
- Connected AIs can read a spoken version of the morning brief ([#2302](https://github.com/Salesflare/TheMachine/pull/2302))
- Connected AIs can read a to-do's history and why it was not created ([#2268](https://github.com/Salesflare/TheMachine/pull/2268), [#2280](https://github.com/Salesflare/TheMachine/pull/2280))

**Improved**

- Meeting prep searches the web by default on hosted Machines

**Fixed**

- Talk and dictation retry microphone access and explain what to do when it fails ([#2314](https://github.com/Salesflare/TheMachine/pull/2314))
- Ask explains why an answer failed and what to try next ([#2312](https://github.com/Salesflare/TheMachine/pull/2312))
- Team Graph timelines now include client meetings without a board ([#2313](https://github.com/Salesflare/TheMachine/pull/2313))
- Connection setup errors now show the service name and clear next steps ([#2299](https://github.com/Salesflare/TheMachine/pull/2299))
- Restores keep removed connections and tighter privacy settings ([#2258](https://github.com/Salesflare/TheMachine/pull/2258), [#2259](https://github.com/Salesflare/TheMachine/pull/2259), [#2260](https://github.com/Salesflare/TheMachine/pull/2260))
- To-do runs continue while Slack finishes reading, without repeated waiting ([#2284](https://github.com/Salesflare/TheMachine/pull/2284), [#2286](https://github.com/Salesflare/TheMachine/pull/2286), [#2289](https://github.com/Salesflare/TheMachine/pull/2289), [#2291](https://github.com/Salesflare/TheMachine/pull/2291), [#2293](https://github.com/Salesflare/TheMachine/pull/2293))
- Hosted Machines are less likely to freeze during OpenClaw updates ([#2308](https://github.com/Salesflare/TheMachine/pull/2308))

### November 29, 2026

Released in [release-20261130-0758](https://github.com/Salesflare/TheMachine/releases/tag/release-20261130-0758).

**Added**

- Hosted and self-hosted backups can be protected with a recovery key ([#2235](https://github.com/Salesflare/TheMachine/pull/2235), [#2240](https://github.com/Salesflare/TheMachine/pull/2240))
- Calendar events keep attached files as links ([#2270](https://github.com/Salesflare/TheMachine/pull/2270))
- Older email can inform lessons about work habits without creating to-dos or replies ([#2176](https://github.com/Salesflare/TheMachine/pull/2176))
- Learning can flag outdated rules and facts for review ([#2223](https://github.com/Salesflare/TheMachine/pull/2223))

**Improved**

- Meeting prep searches the web by default when using the owner's ChatGPT or Claude sign-in ([#2266](https://github.com/Salesflare/TheMachine/pull/2266))
- Connections can sync as much history as their source provides ([#2213](https://github.com/Salesflare/TheMachine/pull/2213))
- Careful keeps the same history as Standard ([#2211](https://github.com/Salesflare/TheMachine/pull/2211))
- Knowledge exports include past decisions, to-do versions, and outcomes ([#2230](https://github.com/Salesflare/TheMachine/pull/2230), [#2256](https://github.com/Salesflare/TheMachine/pull/2256))
- Sign-up moves on without showing recovery codes ([#2265](https://github.com/Salesflare/TheMachine/pull/2265))
- Claude sign-in supports missed-work reviews, photo reading, and listing help ([#2254](https://github.com/Salesflare/TheMachine/pull/2254))
- ChatGPT and Claude pages explain what the connected AI learns and changes

**Fixed**

- Notion works with databases that have multiple data sources and clearly handles pages that are gone ([#2239](https://github.com/Salesflare/TheMachine/pull/2239), [#2246](https://github.com/Salesflare/TheMachine/pull/2246))
- Background reviews wait until Claude is signed in again ([#2248](https://github.com/Salesflare/TheMachine/pull/2248), [#2253](https://github.com/Salesflare/TheMachine/pull/2253))
- Knowledge exports leave out facts based on private or deleted messages ([#2267](https://github.com/Salesflare/TheMachine/pull/2267))
- Deleting a message at its source also removes its quoted text from learnings ([#2212](https://github.com/Salesflare/TheMachine/pull/2212), [#2252](https://github.com/Salesflare/TheMachine/pull/2252))
- Restoring a backup no longer brings back connections removed afterward
- Leaving one Work Fleet no longer removes records from other Fleets
- Owners can keep lessons about their own work habits when leaving a Work Fleet ([#2209](https://github.com/Salesflare/TheMachine/pull/2209))

### November 28, 2026

Released in [release-20261129-0002](https://github.com/Salesflare/TheMachine/releases/tag/release-20261129-0002).

**Added**

- Connected AIs can now respond to new to-dos, meeting briefings, and due promises ([#2184](https://github.com/Salesflare/TheMachine/pull/2184), [#2186](https://github.com/Salesflare/TheMachine/pull/2186))

**Improved**

- Your work history and learning records are kept until you delete them ([#2188](https://github.com/Salesflare/TheMachine/pull/2188))
- Team meeting briefings focus on the owner's next steps and arrive that morning ([#2173](https://github.com/Salesflare/TheMachine/pull/2173))
- ChatGPT can follow the connected-work guide even when learning tools aren't available ([#2177](https://github.com/Salesflare/TheMachine/pull/2177))

**Fixed**

- To-do counts and badges now include briefings and other items waiting to be read ([#2175](https://github.com/Salesflare/TheMachine/pull/2175))
- Known email addresses now connect to the right person in new to-dos and email drafts ([#2169](https://github.com/Salesflare/TheMachine/pull/2169))
- Handed-off tasks now go to the right teammate when names are shared ([#2171](https://github.com/Salesflare/TheMachine/pull/2171))
- Internal team meeting to-dos no longer name a colleague as the main person ([#2174](https://github.com/Salesflare/TheMachine/pull/2174))
- Learned rules no longer affect routines when a name appears only inside another word ([#2170](https://github.com/Salesflare/TheMachine/pull/2170))
- People's roles and organizations now rely on quotes that appear in their messages ([#2172](https://github.com/Salesflare/TheMachine/pull/2172))

### November 27, 2026

Released in [release-20261128-0706](https://github.com/Salesflare/TheMachine/releases/tag/release-20261128-0706).

**Added**

- Your profile shows learned details with options to edit or remove each one ([#2167](https://github.com/Salesflare/TheMachine/pull/2167))
- Waiting to-dos check messages and public pages against the original agreement before closing ([#2141](https://github.com/Salesflare/TheMachine/pull/2141), [#2154](https://github.com/Salesflare/TheMachine/pull/2154), [#2163](https://github.com/Salesflare/TheMachine/pull/2163), [#2151](https://github.com/Salesflare/TheMachine/pull/2151))
- Ask searches connected mailboxes when saved information doesn't answer ([#2149](https://github.com/Salesflare/TheMachine/pull/2149))
- Team meetings can get briefings that continue earlier meeting notes ([#2145](https://github.com/Salesflare/TheMachine/pull/2145))
- Connected AIs can read what was learned and save facts or propose rules for approval ([#2113](https://github.com/Salesflare/TheMachine/pull/2113), [#2115](https://github.com/Salesflare/TheMachine/pull/2115), [#2134](https://github.com/Salesflare/TheMachine/pull/2134))
- Stalled projects can prepare written work requested by the other side ([#2153](https://github.com/Salesflare/TheMachine/pull/2153))
- The Machine's browser can use this computer's internet connection ([#2108](https://github.com/Salesflare/TheMachine/pull/2108), [#2109](https://github.com/Salesflare/TheMachine/pull/2109))
- Settings and setup now link to desktop app downloads ([#2104](https://github.com/Salesflare/TheMachine/pull/2104))
- The Linux desktop app can update itself ([#2105](https://github.com/Salesflare/TheMachine/pull/2105))
- A link can bring the desktop app to the front ([#2130](https://github.com/Salesflare/TheMachine/pull/2130))

**Improved**

- Ask answers past questions using facts that were true at the time ([#2148](https://github.com/Salesflare/TheMachine/pull/2148), [#2160](https://github.com/Salesflare/TheMachine/pull/2160))
- Preparations and routines find facts and rules relevant to their work ([#2165](https://github.com/Salesflare/TheMachine/pull/2165), [#2138](https://github.com/Salesflare/TheMachine/pull/2138))
- Learned rules stay within the people, channel, or area where they apply ([#2147](https://github.com/Salesflare/TheMachine/pull/2147), [#2164](https://github.com/Salesflare/TheMachine/pull/2164))
- Personal check-ins use personal context and revisit upcoming events at the right time ([#2166](https://github.com/Salesflare/TheMachine/pull/2166), [#2142](https://github.com/Salesflare/TheMachine/pull/2142))
- Outreach to separate contacts no longer piles into one catch-all project ([#2157](https://github.com/Salesflare/TheMachine/pull/2157))
- People suggestions are less likely to confuse contacts with similar names ([#2152](https://github.com/Salesflare/TheMachine/pull/2152), [#2155](https://github.com/Salesflare/TheMachine/pull/2155))
- Team answer drafts only claim experience the owner took part in ([#2139](https://github.com/Salesflare/TheMachine/pull/2139))
- Reviews keep moving when one item repeatedly fails ([#2111](https://github.com/Salesflare/TheMachine/pull/2111))
- How it's going counts completion only after a to-do is truly done ([#2144](https://github.com/Salesflare/TheMachine/pull/2144))
- Claude sign-ins can last about a year ([#2135](https://github.com/Salesflare/TheMachine/pull/2135))
- Claude sign-in expiry appears in Needs you, with an email reminder ([#2112](https://github.com/Salesflare/TheMachine/pull/2112), [#2132](https://github.com/Salesflare/TheMachine/pull/2132), [#2127](https://github.com/Salesflare/TheMachine/pull/2127))
- The desktop robot appears on the monitor showing the app ([#2103](https://github.com/Salesflare/TheMachine/pull/2103))
- The Windows taskbar shows to-do counts up to 99+ ([#2106](https://github.com/Salesflare/TheMachine/pull/2106))
- Connected AI sign-ins stay active across devices ([#2131](https://github.com/Salesflare/TheMachine/pull/2131))

**Fixed**

- The picture dialog shows an avatar photo instead of its markup ([#2150](https://github.com/Salesflare/TheMachine/pull/2150))
- Browser previews and View in browser find the correct tab ([#2125](https://github.com/Salesflare/TheMachine/pull/2125))
- Continue resumes after signing in on another tab ([#2119](https://github.com/Salesflare/TheMachine/pull/2119))
- To-do quick buttons remain after undo ([#2117](https://github.com/Salesflare/TheMachine/pull/2117))
- Notes in meeting briefings can be answered and saved ([#2114](https://github.com/Salesflare/TheMachine/pull/2114))
- Linux desktop popups no longer crash the app ([#2126](https://github.com/Salesflare/TheMachine/pull/2126))
- Linux desktop scrolling no longer flashes white in dark mode ([#2102](https://github.com/Salesflare/TheMachine/pull/2102))
- Edited promises match the reply that was actually sent ([#2143](https://github.com/Salesflare/TheMachine/pull/2143))
- Notion sync continues past deleted pages and databases with multiple data sources ([#2120](https://github.com/Salesflare/TheMachine/pull/2120), [#2133](https://github.com/Salesflare/TheMachine/pull/2133))
- Teams sync continues after chats, channels, or meetings are deleted ([#2107](https://github.com/Salesflare/TheMachine/pull/2107))
- Files linked in to-do chats can be edited ([#2140](https://github.com/Salesflare/TheMachine/pull/2140))

### November 26, 2026

Released in [release-20261127-1021](https://github.com/Salesflare/TheMachine/releases/tag/release-20261127-1021).

**Added**

- Edit linked Google Sheets and Slides from to-dos after granting access and approving changes ([#2093](https://github.com/Salesflare/TheMachine/pull/2093))
- Google Docs edits can now add formatting, links, lists, and page breaks ([#2092](https://github.com/Salesflare/TheMachine/pull/2092))
- The How it works page now links to Windows, Mac, and Linux desktop downloads

**Improved**

- Linux AppImages now run with fuse3, without requiring the older libfuse2 package ([#2099](https://github.com/Salesflare/TheMachine/pull/2099))
- Markdown result files display headings, lists, bold text, and links as formatted content ([#2091](https://github.com/Salesflare/TheMachine/pull/2091))

**Fixed**

- Edits to messages now update the related to-do instead of leaving outdated details ([#2087](https://github.com/Salesflare/TheMachine/pull/2087))
- Telegram change prompts show their reply box again ([#2083](https://github.com/Salesflare/TheMachine/pull/2083))

### November 25, 2026

Released in [release-20261126-0248](https://github.com/Salesflare/TheMachine/releases/tag/release-20261126-0248).

**Improved**

- Ask in Search finds recent messages by sender, time, and mailbox ([#2064](https://github.com/Salesflare/TheMachine/pull/2064), [#2059](https://github.com/Salesflare/TheMachine/pull/2059), [#2058](https://github.com/Salesflare/TheMachine/pull/2058), [#2057](https://github.com/Salesflare/TheMachine/pull/2057))
- After a long pause, reviews catch up first and prioritize recent messages before upcoming drafts ([#2075](https://github.com/Salesflare/TheMachine/pull/2075), [#2078](https://github.com/Salesflare/TheMachine/pull/2078))
- Paying during a pause now restarts the Machine and shows its startup status
- To-dos that need Slack information save more reliably ([#2079](https://github.com/Salesflare/TheMachine/pull/2079))
- Calendar overlaps now create one clash to-do instead of duplicates ([#2055](https://github.com/Salesflare/TheMachine/pull/2055))
- To-do sources clearly identify the app, sender, and recipient ([#2074](https://github.com/Salesflare/TheMachine/pull/2074), [#2073](https://github.com/Salesflare/TheMachine/pull/2073), [#2071](https://github.com/Salesflare/TheMachine/pull/2071), [#2070](https://github.com/Salesflare/TheMachine/pull/2070), [#2069](https://github.com/Salesflare/TheMachine/pull/2069), [#2061](https://github.com/Salesflare/TheMachine/pull/2061))
- Mark done is easier to find beside Snooze on wider screens ([#2063](https://github.com/Salesflare/TheMachine/pull/2063))
- Monospace text uses the intended font on more computers ([#2050](https://github.com/Salesflare/TheMachine/pull/2050))

**Fixed**

- Desktop sign-in now returns to the app and opens the dashboard
- To-do runs handle long instructions, saved results, and longer follow-up questions correctly ([#2046](https://github.com/Salesflare/TheMachine/pull/2046), [#2047](https://github.com/Salesflare/TheMachine/pull/2047), [#2049](https://github.com/Salesflare/TheMachine/pull/2049))
- To-do runs now wait for AI plan limits to reset instead of failing ([#2062](https://github.com/Salesflare/TheMachine/pull/2062))
- Self-hosted installs no longer get stuck setting up access for other apps ([#2068](https://github.com/Salesflare/TheMachine/pull/2068))
- Extra status messages no longer appear while a to-do run is working ([#2076](https://github.com/Salesflare/TheMachine/pull/2076))
- Signal keeps its name in translated text ([#2051](https://github.com/Salesflare/TheMachine/pull/2051))
- Help pages correctly explain when urgent to-dos wait ([#2082](https://github.com/Salesflare/TheMachine/pull/2082))

### November 24, 2026

Released in [release-20261124-2149](https://github.com/Salesflare/TheMachine/releases/tag/release-20261124-2149).

**Added**

- To-dos can read linked Google Sheets and Slides, including links from more places ([#2036](https://github.com/Salesflare/TheMachine/pull/2036), [#2044](https://github.com/Salesflare/TheMachine/pull/2044))
- Schedule approved messages to send later, with controls to change or cancel them ([#2016](https://github.com/Salesflare/TheMachine/pull/2016))
- Unsent drafts and messages stay available after closing, reloading, or switching pages ([#2024](https://github.com/Salesflare/TheMachine/pull/2024), [#2015](https://github.com/Salesflare/TheMachine/pull/2015))
- Family answers can be sent automatically for people the owner chooses ([#1946](https://github.com/Salesflare/TheMachine/pull/1946))
- Meeting briefings now cover recurring meetings when there's new information ([#2019](https://github.com/Salesflare/TheMachine/pull/2019))
- Meeting briefings include notes and history from earlier meetings with the same people ([#2013](https://github.com/Salesflare/TheMachine/pull/2013), [#2017](https://github.com/Salesflare/TheMachine/pull/2017))

**Improved**

- Help chat finds better answers to everyday questions in more languages ([#2004](https://github.com/Salesflare/TheMachine/pull/2004), [#2026](https://github.com/Salesflare/TheMachine/pull/2026))
- Meeting briefings read each chat as a conversation, so they capture what was agreed ([#2023](https://github.com/Salesflare/TheMachine/pull/2023))
- Forwarded email counts as a reply only when it reaches the sender or their company ([#2005](https://github.com/Salesflare/TheMachine/pull/2005), [#1996](https://github.com/Salesflare/TheMachine/pull/1996))
- Email checks ignore quoted history and consider attached files before closing to-dos or promises ([#1989](https://github.com/Salesflare/TheMachine/pull/1989), [#1999](https://github.com/Salesflare/TheMachine/pull/1999))
- Draft checks accept normal wording and names across more languages ([#1997](https://github.com/Salesflare/TheMachine/pull/1997))
- People who book through a link in a chat are more likely to match correctly ([#2018](https://github.com/Salesflare/TheMachine/pull/2018))
- Company details follow someone's latest work information ([#1998](https://github.com/Salesflare/TheMachine/pull/1998))
- Setup explains when Claude needs a paid plan or ChatGPT is on a free plan ([#2028](https://github.com/Salesflare/TheMachine/pull/2028))
- AI setup explains when free trial days begin and what remains to finish sign-up
- Sign-up emails say whether connecting AI or choosing a plan is still needed
- To-dos show Needs you when a holding reply or unanswered question needs attention ([#2033](https://github.com/Salesflare/TheMachine/pull/2033), [#1981](https://github.com/Salesflare/TheMachine/pull/1981))
- Snooze confirmations show when reminders return and identify the to-do being snoozed ([#2029](https://github.com/Salesflare/TheMachine/pull/2029))
- Sent messages show a clear send time, with follow-up actions kept separate ([#1979](https://github.com/Salesflare/TheMachine/pull/1979))
- To-do evidence labels update when the draft changes ([#1983](https://github.com/Salesflare/TheMachine/pull/1983))
- Long-running commands no longer hold up background preparations ([#2007](https://github.com/Salesflare/TheMachine/pull/2007))
- The dashboard recognizes when it's open in the desktop app ([#1992](https://github.com/Salesflare/TheMachine/pull/1992))
- Desktop app sign-in returns to the app
- Desktop app appears as a computer, not an iPhone, in account security
- Instructions for unreadable links point to a search method available on this Machine ([#2031](https://github.com/Salesflare/TheMachine/pull/2031))

**Fixed**

- Phone and browser notifications go out even when Telegram can't send its message ([#2037](https://github.com/Salesflare/TheMachine/pull/2037))
- Waiting emails are sent only if no push or Telegram alert reached the owner ([#2030](https://github.com/Salesflare/TheMachine/pull/2030))
- Desktop notifications are less likely to be missed when no browser can show them ([#2012](https://github.com/Salesflare/TheMachine/pull/2012), [#2021](https://github.com/Salesflare/TheMachine/pull/2021))
- Snoozing a to-do now says when its reminder will return ([#2029](https://github.com/Salesflare/TheMachine/pull/2029))
- Unreadable emails say they couldn't be read instead of appearing empty ([#2002](https://github.com/Salesflare/TheMachine/pull/2002))
- The calendar no longer reports free time when availability couldn't be confirmed ([#2001](https://github.com/Salesflare/TheMachine/pull/2001))
- Long to-do titles stay visible while being edited on phones ([#1978](https://github.com/Salesflare/TheMachine/pull/1978))
- Trial end dates match across account pages and emails
- Card-free trials go offline when they end
- Checkout confirms payment only after payment is verified
- A refused trial now returns to the plan page with an explanation
- Sign-up progress marks only steps that were actually completed

### November 23, 2026

Released in [release-20261124-0418](https://github.com/Salesflare/TheMachine/releases/tag/release-20261124-0418).

**Added**

- Family members can ask another member's Machine questions and approve answers before they're sent ([#1939](https://github.com/Salesflare/TheMachine/pull/1939), [#1949](https://github.com/Salesflare/TheMachine/pull/1949))
- Open a compact dashboard view for a single to-do in a small window ([#1966](https://github.com/Salesflare/TheMachine/pull/1966))
- Search OneDrive for PDFs and other file types, and read PDF text ([#1943](https://github.com/Salesflare/TheMachine/pull/1943))
- Setup suggests a useful connection, with a reason, during the first two weeks ([#1897](https://github.com/Salesflare/TheMachine/pull/1897))

**Improved**

- Greetings, digests, and drafts use the owner's saved name when available ([#1956](https://github.com/Salesflare/TheMachine/pull/1956), [#1958](https://github.com/Salesflare/TheMachine/pull/1958), [#1962](https://github.com/Salesflare/TheMachine/pull/1962))
- Project preparation notes name who made each promise ([#1970](https://github.com/Salesflare/TheMachine/pull/1970))
- Messages opened from a check now include the surrounding conversation ([#1957](https://github.com/Salesflare/TheMachine/pull/1957))
- Learned skills waiting for review survive restarts ([#1955](https://github.com/Salesflare/TheMachine/pull/1955))
- Preparations show related items when meaning-based search is unavailable ([#1907](https://github.com/Salesflare/TheMachine/pull/1907))
- To-do results show what's ready, lead with the right next step, and label drafts clearly ([#1908](https://github.com/Salesflare/TheMachine/pull/1908), [#1934](https://github.com/Salesflare/TheMachine/pull/1934), [#1928](https://github.com/Salesflare/TheMachine/pull/1928))
- Dialogs keep their title and close button visible while you scroll ([#1931](https://github.com/Salesflare/TheMachine/pull/1931))
- Stripe message details use plain language and show the customer's name once ([#1930](https://github.com/Salesflare/TheMachine/pull/1930))
- Cyrillic text uses the same consistent font in the app and demo ([#1919](https://github.com/Salesflare/TheMachine/pull/1919))
- Mail-check status fits on phones and clearly says when there are no new to-dos ([#1910](https://github.com/Salesflare/TheMachine/pull/1910), [#1914](https://github.com/Salesflare/TheMachine/pull/1914), [#1916](https://github.com/Salesflare/TheMachine/pull/1916))
- Homepage verdict labels appear one at a time as you scroll

**Fixed**

- Promise to-dos show the right person and Work or Personal area ([#1975](https://github.com/Salesflare/TheMachine/pull/1975), [#1974](https://github.com/Salesflare/TheMachine/pull/1974))
- Crash-related to-dos show the full program name and stay out of Work and Personal digests ([#1973](https://github.com/Salesflare/TheMachine/pull/1973))
- X connections keep working with its new web app ([#1971](https://github.com/Salesflare/TheMachine/pull/1971))
- Dark-mode image close buttons are easy to see and use ([#1961](https://github.com/Salesflare/TheMachine/pull/1961), [#1963](https://github.com/Salesflare/TheMachine/pull/1963))
- Salesflare keeps syncing other accounts when one account refuses access ([#1959](https://github.com/Salesflare/TheMachine/pull/1959))
- Microsoft file sync stays connected when shared-file listings are unavailable ([#1945](https://github.com/Salesflare/TheMachine/pull/1945))
- A run's drafted step is restored if a later save would lose it ([#1935](https://github.com/Salesflare/TheMachine/pull/1935))
- Intercom conversations show the right person for the opening message ([#1933](https://github.com/Salesflare/TheMachine/pull/1933))
- PDF attachments no longer hold up other work while being read ([#1944](https://github.com/Salesflare/TheMachine/pull/1944))
- The Mac app no longer gets stuck showing a blank window ([#1926](https://github.com/Salesflare/TheMachine/pull/1926))
- Dashboard sign-in no longer hangs when a sign-in tool is still closing ([#1924](https://github.com/Salesflare/TheMachine/pull/1924))
- Telegram change prompts now reach the service reliably ([#1918](https://github.com/Salesflare/TheMachine/pull/1918), [#1921](https://github.com/Salesflare/TheMachine/pull/1921))
- Replies work from the account where the original message arrived, even after moving a to-do ([#1920](https://github.com/Salesflare/TheMachine/pull/1920))
- Waiting-email summaries list each to-do once, with its latest status ([#1911](https://github.com/Salesflare/TheMachine/pull/1911))
- Copy draft appears only when a result has a draft or text file ([#1909](https://github.com/Salesflare/TheMachine/pull/1909))
- Trial extension emails reflect the new end date

### November 22, 2026

Released in [release-20261123-0800](https://github.com/Salesflare/TheMachine/releases/tag/release-20261123-0800).

**Added**

- Older to-dos now appear in a folded group below For you ([#1842](https://github.com/Salesflare/TheMachine/pull/1842))
- Queued to-dos now have a Do it button to start them right away ([#1841](https://github.com/Salesflare/TheMachine/pull/1841))
- To-dos offer available usage resets before background work pauses ([#1845](https://github.com/Salesflare/TheMachine/pull/1845), [#1854](https://github.com/Salesflare/TheMachine/pull/1854))
- To-do chats show the latest step while work is underway ([#1892](https://github.com/Salesflare/TheMachine/pull/1892))
- Reviews can set aside automated messages and learn from missed ones ([#1846](https://github.com/Salesflare/TheMachine/pull/1846), [#1868](https://github.com/Salesflare/TheMachine/pull/1868))

**Improved**

- The dashboard starts showing to-dos sooner, especially on phones ([#1835](https://github.com/Salesflare/TheMachine/pull/1835), [#1836](https://github.com/Salesflare/TheMachine/pull/1836), [#1885](https://github.com/Salesflare/TheMachine/pull/1885))
- Message search responds faster ([#1884](https://github.com/Salesflare/TheMachine/pull/1884))
- To-do drafts better match the length of your usual chat replies ([#1838](https://github.com/Salesflare/TheMachine/pull/1838))
- Claude plan usage windows now appear in usage details ([#1840](https://github.com/Salesflare/TheMachine/pull/1840))
- Reviews pause at usage limits and use a working fallback when available ([#1878](https://github.com/Salesflare/TheMachine/pull/1878))
- French app and website translations read more naturally and consistently ([#1879](https://github.com/Salesflare/TheMachine/pull/1879))
- Dutch app and website translations read more naturally and consistently ([#1877](https://github.com/Salesflare/TheMachine/pull/1877))
- Brazilian Portuguese app and website translations read more naturally and consistently ([#1873](https://github.com/Salesflare/TheMachine/pull/1873), [#1857](https://github.com/Salesflare/TheMachine/pull/1857))
- Russian app and website translations read more naturally and consistently ([#1872](https://github.com/Salesflare/TheMachine/pull/1872), [#1853](https://github.com/Salesflare/TheMachine/pull/1853))
- Simplified Chinese app and website translations read more naturally and consistently ([#1871](https://github.com/Salesflare/TheMachine/pull/1871), [#1864](https://github.com/Salesflare/TheMachine/pull/1864))
- Japanese app and website translations read more naturally and consistently ([#1870](https://github.com/Salesflare/TheMachine/pull/1870), [#1859](https://github.com/Salesflare/TheMachine/pull/1859))
- Italian app and website translations read more naturally and consistently ([#1865](https://github.com/Salesflare/TheMachine/pull/1865), [#1851](https://github.com/Salesflare/TheMachine/pull/1851))
- Korean app and website translations read more naturally and consistently ([#1874](https://github.com/Salesflare/TheMachine/pull/1874), [#1861](https://github.com/Salesflare/TheMachine/pull/1861))
- Spanish app and website translations read more naturally and consistently ([#1856](https://github.com/Salesflare/TheMachine/pull/1856), [#1858](https://github.com/Salesflare/TheMachine/pull/1858))
- German app and website translations read more naturally and consistently ([#1855](https://github.com/Salesflare/TheMachine/pull/1855), [#1860](https://github.com/Salesflare/TheMachine/pull/1860))
- The Signal app keeps its name across languages ([#1862](https://github.com/Salesflare/TheMachine/pull/1862))

**Fixed**

- Sent notices now appear only for the to-do that was actually sent ([#1905](https://github.com/Salesflare/TheMachine/pull/1905))
- Promises and their to-dos stay open until there’s evidence the work is done ([#1832](https://github.com/Salesflare/TheMachine/pull/1832), [#1901](https://github.com/Salesflare/TheMachine/pull/1901), [#1887](https://github.com/Salesflare/TheMachine/pull/1887))
- To-do chat replies now match what was actually saved, and title changes appear right away ([#1896](https://github.com/Salesflare/TheMachine/pull/1896), [#1833](https://github.com/Salesflare/TheMachine/pull/1833))
- Snooze notices show the correct day and appear only after a time is chosen ([#1895](https://github.com/Salesflare/TheMachine/pull/1895))
- Go through counts only to-dos that actually closed ([#1890](https://github.com/Salesflare/TheMachine/pull/1890))
- Failed connection setups no longer show misleading progress ([#1888](https://github.com/Salesflare/TheMachine/pull/1888))
- To-dos needing your input now say Needs you instead of Prepared ([#1849](https://github.com/Salesflare/TheMachine/pull/1849))
- Evening digests go out only on days you used the app ([#1837](https://github.com/Salesflare/TheMachine/pull/1837))
- Sign-in waits no longer turn off learned skills ([#1898](https://github.com/Salesflare/TheMachine/pull/1898))
- A panel scrolling on its own no longer moves the page ([#1847](https://github.com/Salesflare/TheMachine/pull/1847))
- Export verification emails arriving just before export are now recognized ([#1834](https://github.com/Salesflare/TheMachine/pull/1834))
- The Graph sidebar no longer mentions the removed Notes section ([#1894](https://github.com/Salesflare/TheMachine/pull/1894))

### November 21, 2026

Released in [release-20261121-1704](https://github.com/Salesflare/TheMachine/releases/tag/release-20261121-1704).

**Improved**

- LastPass exports are easier to complete, with clearer guidance and fewer repeated steps ([#1829](https://github.com/Salesflare/TheMachine/pull/1829), [#1827](https://github.com/Salesflare/TheMachine/pull/1827), [#1826](https://github.com/Salesflare/TheMachine/pull/1826), [#1824](https://github.com/Salesflare/TheMachine/pull/1824), [#1819](https://github.com/Salesflare/TheMachine/pull/1819), [#1830](https://github.com/Salesflare/TheMachine/pull/1830))
- Saved facts and learned rules are kept even when they haven’t been used recently ([#1817](https://github.com/Salesflare/TheMachine/pull/1817))
- The homepage to-do demo now matches the app’s current design

### November 20, 2026

Released in [release-20261120-1551](https://github.com/Salesflare/TheMachine/releases/tag/release-20261120-1551).

**Added**

- To-dos can now send approved replies in their original Microsoft Teams chat ([#1811](https://github.com/Salesflare/TheMachine/pull/1811))
- After a card-free trial, adding a card now starts checkout and accepts promotion codes

**Improved**

- The homepage has a calmer layout, clearer privacy copy, and improved reading order on phones
- The homepage explains its to-do automation and uses shorter labels for message outcomes
- The homepage’s privacy illustration now shows your data inside a sealed vault
- The website’s help, legal, and connection pages now match the refreshed homepage design

**Fixed**

- Reopened to-dos now resume preparation even when their chat was archived ([#1814](https://github.com/Salesflare/TheMachine/pull/1814), [#1816](https://github.com/Salesflare/TheMachine/pull/1816))
- Sent Telegram and Signal to-dos now show the correct message type ([#1812](https://github.com/Salesflare/TheMachine/pull/1812))

### November 19, 2026

Released in [release-20261119-1620](https://github.com/Salesflare/TheMachine/releases/tag/release-20261119-1620).

**Fixed**

- WhatsApp reconnects now offer a clear way to link again after logout ([#1809](https://github.com/Salesflare/TheMachine/pull/1809), [#1807](https://github.com/Salesflare/TheMachine/pull/1807))
- Follow-ups stay open until handled, and items without drafts explain what’s needed ([#1805](https://github.com/Salesflare/TheMachine/pull/1805), [#1801](https://github.com/Salesflare/TheMachine/pull/1801))

### November 18, 2026

Released in [release-20261119-1002](https://github.com/Salesflare/TheMachine/releases/tag/release-20261119-1002).

**Added**

- To-dos stuck after a failed run get one fresh try after an update ([#1796](https://github.com/Salesflare/TheMachine/pull/1796))

**Improved**

- ChatGPT background work now uses GPT-6.2 Sol when available ([#1780](https://github.com/Salesflare/TheMachine/pull/1780), [#1785](https://github.com/Salesflare/TheMachine/pull/1785))
- Saved sign-ins show account names and let you change whether each is Work or Personal ([#1784](https://github.com/Salesflare/TheMachine/pull/1784))
- Password manager exports now open in the Machine's browser ([#1787](https://github.com/Salesflare/TheMachine/pull/1787))
- The sign-in import notice now includes an illustration ([#1783](https://github.com/Salesflare/TheMachine/pull/1783))
- To-do cards line up more consistently on the home page

**Fixed**

- Signal reviews and preparation steps no longer fail with models that use tool search ([#1794](https://github.com/Salesflare/TheMachine/pull/1794))
- HTML emails now show their full content in the message viewer ([#1788](https://github.com/Salesflare/TheMachine/pull/1788))
- Activity now shows the approval behind work that resumes after a snooze ([#1786](https://github.com/Salesflare/TheMachine/pull/1786))
- Claude sign-in now shows its link and code during setup

### November 17, 2026

Released in [release-20261118-0628](https://github.com/Salesflare/TheMachine/releases/tag/release-20261118-0628).

**Added**

- Trips group bookings, travel between stops, and missing details into one journey ([#1727](https://github.com/Salesflare/TheMachine/pull/1727))
- Meeting prep briefs capture more conversation context and useful research, and older briefs are refreshed ([#1765](https://github.com/Salesflare/TheMachine/pull/1765), [#1771](https://github.com/Salesflare/TheMachine/pull/1771))
- Offline notices explain when Tailscale may be off and offer a shortcut to open it ([#1764](https://github.com/Salesflare/TheMachine/pull/1764))
- Works with pages show each app’s full, unclipped brand mark
- How it works now lists more supported connections, grouped by type
- The security page now explains its attack tests and shares results

**Improved**

- Search by meaning returns results faster ([#1774](https://github.com/Salesflare/TheMachine/pull/1774))
- Drafted emails and messages use simpler wording while keeping the owner’s voice ([#1767](https://github.com/Salesflare/TheMachine/pull/1767))
- Setup shows connection progress sooner instead of falsely reporting a slow Machine ([#1779](https://github.com/Salesflare/TheMachine/pull/1779))
- Reviews can run even when a board’s history is large ([#1777](https://github.com/Salesflare/TheMachine/pull/1777))
- Imported facts lose unnecessary quote marks and leave more room for existing personal details ([#1766](https://github.com/Salesflare/TheMachine/pull/1766))
- The homepage now explains how The Machine prepares a to-do list
- Homepage sharing previews now match the site’s headline and include a new image

**Fixed**

- Open in Gmail now opens the Gmail app on Android ([#1769](https://github.com/Salesflare/TheMachine/pull/1769))
- The app no longer shows a blank window on a Mac after sleep ([#1770](https://github.com/Salesflare/TheMachine/pull/1770))

### November 16, 2026

Released in [release-20261117-1443](https://github.com/Salesflare/TheMachine/releases/tag/release-20261117-1443).

**Added**

- Connect Linear to follow assigned issues, mentions, comments, reviews, and due dates ([#1734](https://github.com/Salesflare/TheMachine/pull/1734))
- Connect Notion to follow comments, mentions, and assigned tasks ([#1725](https://github.com/Salesflare/TheMachine/pull/1725))
- Connect Shortcut with sign-in or a pasted API token ([#1715](https://github.com/Salesflare/TheMachine/pull/1715), [#1730](https://github.com/Salesflare/TheMachine/pull/1730))
- Bring knowledge from another AI into Learning after reviewing it line by line ([#1751](https://github.com/Salesflare/TheMachine/pull/1751))
- Successful Do it tasks can teach reusable skills for the same site or workflow ([#1750](https://github.com/Salesflare/TheMachine/pull/1750))
- Connect Granola to bring meeting notes and transcripts into Calendar ([#1736](https://github.com/Salesflare/TheMachine/pull/1736))
- Get quiet reminders when items from a Shopify store may be due for reorder ([#1733](https://github.com/Salesflare/TheMachine/pull/1733))
- Save multiple sign-ins for each site and import them from a password manager ([#1749](https://github.com/Salesflare/TheMachine/pull/1749))

**Improved**

- Lookalike email addresses stay separate from real contacts, even when they share a name or thread ([#1740](https://github.com/Salesflare/TheMachine/pull/1740), [#1752](https://github.com/Salesflare/TheMachine/pull/1752))
- Contact roles and saved facts reflect what the owner actually confirmed ([#1741](https://github.com/Salesflare/TheMachine/pull/1741), [#1743](https://github.com/Salesflare/TheMachine/pull/1743), [#1746](https://github.com/Salesflare/TheMachine/pull/1746))
- Projects are no longer created from unverified messages ([#1742](https://github.com/Salesflare/TheMachine/pull/1742))
- Automated tasks only open web pages linked in information they have read ([#1745](https://github.com/Salesflare/TheMachine/pull/1745))
- People with only a first name in common are no longer suggested as the same person ([#1732](https://github.com/Salesflare/TheMachine/pull/1732))
- Connection sign-ins in the phone app return to the app when finished ([#1739](https://github.com/Salesflare/TheMachine/pull/1739))
- Microsoft 365 email accounts can sign in with Microsoft instead of a password ([#1738](https://github.com/Salesflare/TheMachine/pull/1738))
- Dashboard sections and to-do lists load when opened, making the first view faster ([#1687](https://github.com/Salesflare/TheMachine/pull/1687), [#1691](https://github.com/Salesflare/TheMachine/pull/1691), [#1694](https://github.com/Salesflare/TheMachine/pull/1694), [#1695](https://github.com/Salesflare/TheMachine/pull/1695), [#1696](https://github.com/Salesflare/TheMachine/pull/1696), [#1697](https://github.com/Salesflare/TheMachine/pull/1697))
- The Connections tab shows its cards as soon as it opens ([#1729](https://github.com/Salesflare/TheMachine/pull/1729))
- The Team view loads faster ([#1706](https://github.com/Salesflare/TheMachine/pull/1706))
- Notes are no longer shown; trips and events remain in Calendar ([#1705](https://github.com/Salesflare/TheMachine/pull/1705), [#1726](https://github.com/Salesflare/TheMachine/pull/1726))
- Buttons and short labels on the website use more natural wording
- The website headline no longer runs under the robot on small screens
- Graph corrections no longer hold up other requests while the graph updates ([#1712](https://github.com/Salesflare/TheMachine/pull/1712))

**Fixed**

- Notifications open the to-do itself, even if it has moved since the page was loaded ([#1714](https://github.com/Salesflare/TheMachine/pull/1714), [#1711](https://github.com/Salesflare/TheMachine/pull/1711))
- Chat messages stay visible while they are being saved ([#1721](https://github.com/Salesflare/TheMachine/pull/1721))
- The Monday agenda loads both weeks together ([#1688](https://github.com/Salesflare/TheMachine/pull/1688))
- Morning digests include to-dos added by the owner and show the right waiting count ([#1707](https://github.com/Salesflare/TheMachine/pull/1707))
- Claude sign-ins now work with setup checks, Help, and other one-time tasks ([#1722](https://github.com/Salesflare/TheMachine/pull/1722), [#1723](https://github.com/Salesflare/TheMachine/pull/1723))
- Notion pages and edits made by the connection no longer appear as new activity ([#1731](https://github.com/Salesflare/TheMachine/pull/1731))
- Long names no longer squeeze Graph labels on phones ([#1748](https://github.com/Salesflare/TheMachine/pull/1748))
- Meaning-based search no longer fails on overly long text
- Notes drafts can be checked while a to-do is being prepared ([#1708](https://github.com/Salesflare/TheMachine/pull/1708))

### November 15, 2026

Released in [release-20261116-0036](https://github.com/Salesflare/TheMachine/releases/tag/release-20261116-0036).

**Added**

- Graph Notes lets you create linked pages and organize them in a nested tree ([#1594](https://github.com/Salesflare/TheMachine/pull/1594))
- Notes can draw on conversations across mail, chat, and meeting sources ([#1670](https://github.com/Salesflare/TheMachine/pull/1670))
- Home, Health, and Kids notes organize useful details from personal mail and other sources ([#1605](https://github.com/Salesflare/TheMachine/pull/1605), [#1606](https://github.com/Salesflare/TheMachine/pull/1606), [#1611](https://github.com/Salesflare/TheMachine/pull/1611), [#1626](https://github.com/Salesflare/TheMachine/pull/1626), [#1625](https://github.com/Salesflare/TheMachine/pull/1625), [#1624](https://github.com/Salesflare/TheMachine/pull/1624), [#1620](https://github.com/Salesflare/TheMachine/pull/1620), [#1665](https://github.com/Salesflare/TheMachine/pull/1665), [#1631](https://github.com/Salesflare/TheMachine/pull/1631))
- Trips and ticketed events become Notes, and trips appear across their dates in Calendar ([#1603](https://github.com/Salesflare/TheMachine/pull/1603), [#1612](https://github.com/Salesflare/TheMachine/pull/1612), [#1618](https://github.com/Salesflare/TheMachine/pull/1618), [#1619](https://github.com/Salesflare/TheMachine/pull/1619), [#1628](https://github.com/Salesflare/TheMachine/pull/1628), [#1604](https://github.com/Salesflare/TheMachine/pull/1604), [#1666](https://github.com/Salesflare/TheMachine/pull/1666))
- OpenClaw memory can populate Notes with lasting facts ([#1682](https://github.com/Salesflare/TheMachine/pull/1682))
- Notes now include cited summaries and daily overviews of their folders ([#1671](https://github.com/Salesflare/TheMachine/pull/1671), [#1679](https://github.com/Salesflare/TheMachine/pull/1679))
- Second-hand search routines find promising listings on a schedule ([#1580](https://github.com/Salesflare/TheMachine/pull/1580))
- Promised refunds are tracked, with a follow-up to-do if one is late ([#1590](https://github.com/Salesflare/TheMachine/pull/1590))
- WhatsApp chats can send files ([#1623](https://github.com/Salesflare/TheMachine/pull/1623))
- Chinese, Japanese, Korean, and Russian are available across the app and website ([#1485](https://github.com/Salesflare/TheMachine/pull/1485))
- Slack's website page explains privacy and includes an Add to Slack button
- RSS feeds are available on hosted Machines, with a Works with page
- Web page connections now have a Works with page

**Improved**

- The dashboard loads faster and stays steady during its first screen ([#1681](https://github.com/Salesflare/TheMachine/pull/1681), [#1655](https://github.com/Salesflare/TheMachine/pull/1655), [#1648](https://github.com/Salesflare/TheMachine/pull/1648), [#1643](https://github.com/Salesflare/TheMachine/pull/1643), [#1640](https://github.com/Salesflare/TheMachine/pull/1640), [#1634](https://github.com/Salesflare/TheMachine/pull/1634))
- The Graph loads updates instead of its full overview on every visit ([#1669](https://github.com/Salesflare/TheMachine/pull/1669))
- People pages open faster when stored details have not changed ([#1668](https://github.com/Salesflare/TheMachine/pull/1668))
- Notes pages show their full folder path as clickable breadcrumbs ([#1632](https://github.com/Salesflare/TheMachine/pull/1632))
- Connection status uses Gmail and Other email consistently ([#1641](https://github.com/Salesflare/TheMachine/pull/1641))

**Fixed**

- Meeting invitations, replies, and cancellations stay in Calendar instead of becoming Notes ([#1675](https://github.com/Salesflare/TheMachine/pull/1675))
- Fleet rule fields keep typed text when the list refreshes ([#1658](https://github.com/Salesflare/TheMachine/pull/1658))
- Opening a chat no longer jumps to the top during a page redraw ([#1660](https://github.com/Salesflare/TheMachine/pull/1660))
- Same-name contacts across unrelated or lookalike domains are no longer suggested as matches ([#1659](https://github.com/Salesflare/TheMachine/pull/1659))
- To-dos identify the person who asked and count relative dates from the message ([#1608](https://github.com/Salesflare/TheMachine/pull/1608))
- Do it runs no longer treat connected calendars as missing ([#1609](https://github.com/Salesflare/TheMachine/pull/1609))
- Ask keeps the caret in place when entering a new question ([#1592](https://github.com/Salesflare/TheMachine/pull/1592))
- Removing the Slack app clears its saved sign-ins

### November 14, 2026

Released in [release-20261115-0032](https://github.com/Salesflare/TheMachine/releases/tag/release-20261115-0032).

**Added**

- Watch a web page and get a to-do only when something important changes ([#1531](https://github.com/Salesflare/TheMachine/pull/1531))
- Stay in touch suggests reaching out only when there’s a real reason ([#1579](https://github.com/Salesflare/TheMachine/pull/1579))
- Subscriptions and trials routine spots upcoming renewals and expiring trials ([#1500](https://github.com/Salesflare/TheMachine/pull/1500), [#1526](https://github.com/Salesflare/TheMachine/pull/1526))
- Signal reviews pause overnight and catch up before the morning summary ([#1539](https://github.com/Salesflare/TheMachine/pull/1539))
- Activity now shows what approved each action The Machine took ([#1528](https://github.com/Salesflare/TheMachine/pull/1528))
- Model settings link to ChatGPT or Claude’s training controls, with a reminder owners can dismiss ([#1576](https://github.com/Salesflare/TheMachine/pull/1576))

**Improved**

- Connections are now organized by source type, with connected sources and setup options together ([#1478](https://github.com/Salesflare/TheMachine/pull/1478))
- To-dos load and refresh faster, even while sources sync ([#1491](https://github.com/Salesflare/TheMachine/pull/1491), [#1492](https://github.com/Salesflare/TheMachine/pull/1492), [#1493](https://github.com/Salesflare/TheMachine/pull/1493), [#1480](https://github.com/Salesflare/TheMachine/pull/1480), [#1481](https://github.com/Salesflare/TheMachine/pull/1481), [#1548](https://github.com/Salesflare/TheMachine/pull/1548), [#1577](https://github.com/Salesflare/TheMachine/pull/1577))
- Search results show keyword matches immediately while meaning matches load ([#1494](https://github.com/Salesflare/TheMachine/pull/1494), [#1496](https://github.com/Salesflare/TheMachine/pull/1496))
- Fleet sharing details appear after the overview, instead of leaving the page blank ([#1486](https://github.com/Salesflare/TheMachine/pull/1486))
- Connections shows connected sources and recently removed accounts under the right source type ([#1497](https://github.com/Salesflare/TheMachine/pull/1497), [#1484](https://github.com/Salesflare/TheMachine/pull/1484))
- Delivery statuses on Connections now have clear labels ([#1540](https://github.com/Salesflare/TheMachine/pull/1540))
- The command help now lists every built-in connection source ([#1562](https://github.com/Salesflare/TheMachine/pull/1562))
- Connected AI settings now point to Settings, Apps, Connected AIs ([#1565](https://github.com/Salesflare/TheMachine/pull/1565))
- Connected service names no longer appear as people’s names ([#1524](https://github.com/Salesflare/TheMachine/pull/1524))
- Rules learned from notes are saved only when the note supports them ([#1542](https://github.com/Salesflare/TheMachine/pull/1542))
- The first look reviews signals most likely to produce a useful to-do first ([#1479](https://github.com/Salesflare/TheMachine/pull/1479))
- Email reviews find unanswered messages faster ([#1569](https://github.com/Salesflare/TheMachine/pull/1569))
- Fleet pages are easier to scan, with clearer actions and hidden safety numbers ([#1471](https://github.com/Salesflare/TheMachine/pull/1471))
- Graph record pages on phones have one clear back link ([#1474](https://github.com/Salesflare/TheMachine/pull/1474))
- Hosted RSS feeds only read public pages and refresh at least 15 minutes apart ([#1572](https://github.com/Salesflare/TheMachine/pull/1572))
- Setup waits for an AI to pass a real check and explains when it fails ([#1482](https://github.com/Salesflare/TheMachine/pull/1482))
- The Machine is no longer labeled beta on the website and account pages
- The homepage’s phone and computer previews now better match the app
- Account pages and emails show the list price alongside the early adopter price
- Website pages now match the app’s connection setup and Network settings

**Fixed**

- Chat apps no longer appear in forwarded Android notifications ([#1567](https://github.com/Salesflare/TheMachine/pull/1567))
- Lookalike senders no longer appear as known contacts or receive verification requests ([#1543](https://github.com/Salesflare/TheMachine/pull/1543))
- Promises from unfamiliar senders are marked unverified instead of treated as trusted ([#1544](https://github.com/Salesflare/TheMachine/pull/1544))
- Slack conversations still being read no longer leave a to-do stuck ([#1546](https://github.com/Salesflare/TheMachine/pull/1546))
- Changing a project in chat still works if the chat refreshes while projects load ([#1533](https://github.com/Salesflare/TheMachine/pull/1533))
- Documents created for a to-do can now be edited from its chat ([#1516](https://github.com/Salesflare/TheMachine/pull/1516))
- Nightly updates that change the bridge now restart it safely instead of failing ([#1517](https://github.com/Salesflare/TheMachine/pull/1517))
- Memory rebuilds can finish overnight instead of restarting from scratch each time ([#1520](https://github.com/Salesflare/TheMachine/pull/1520))
- Chat memory searches now wait for busy services and find more of the facts they need ([#1487](https://github.com/Salesflare/TheMachine/pull/1487))
- Facts saved in chat no longer fail just because the person isn’t in the Graph ([#1488](https://github.com/Salesflare/TheMachine/pull/1488))
- Connected AIs can now see snoozed to-dos in Graph records ([#1501](https://github.com/Salesflare/TheMachine/pull/1501))

### November 13, 2026

Released in [release-20261113-2345](https://github.com/Salesflare/TheMachine/releases/tag/release-20261113-2345).

**Added**

- Meeting prep to-dos bring together guests, recent conversations, promises, and open questions ([#1475](https://github.com/Salesflare/TheMachine/pull/1475))
- Stalled projects get one specific next step each week ([#1469](https://github.com/Salesflare/TheMachine/pull/1469))
- Read and copy a digest of completed and open to-dos by area ([#1382](https://github.com/Salesflare/TheMachine/pull/1382))
- Unsubscribe pages can now be completed in The Machine’s browser ([#1424](https://github.com/Salesflare/TheMachine/pull/1424))
- Check-ins draft a message for a teammate to review and send ([#1435](https://github.com/Salesflare/TheMachine/pull/1435))
- Team brief to-dos explain what was asked and why it matters ([#1408](https://github.com/Salesflare/TheMachine/pull/1408))
- Paired self-hosted Machines can connect Microsoft Teams ([#1437](https://github.com/Salesflare/TheMachine/pull/1437))
- Spam cleanup can be added with read-only Gmail access ([#1466](https://github.com/Salesflare/TheMachine/pull/1466))
- Works with has a page for additional calendar services
- Milestone sharing on computers offers image preview, download, and copy ([#1457](https://github.com/Salesflare/TheMachine/pull/1457), [#1476](https://github.com/Salesflare/TheMachine/pull/1476))

**Improved**

- The homepage introduces the app with phone and computer demos
- Microsoft sign-up connects mail and calendar in one step
- Sign-up can resume after hours or days without repeating consent
- Email and Calendar have separate groups in Connections and Works with ([#1432](https://github.com/Salesflare/TheMachine/pull/1432))
- Connection cards use clearer account names and distinguish similar accounts ([#1434](https://github.com/Salesflare/TheMachine/pull/1434), [#1442](https://github.com/Salesflare/TheMachine/pull/1442), [#1440](https://github.com/Salesflare/TheMachine/pull/1440), [#1453](https://github.com/Salesflare/TheMachine/pull/1453))
- Connection cards show current product logos ([#1454](https://github.com/Salesflare/TheMachine/pull/1454))
- Chats in Messages look and read like their messaging apps ([#1409](https://github.com/Salesflare/TheMachine/pull/1409))
- Organization avatars are round, with clearer photos and logos ([#1427](https://github.com/Salesflare/TheMachine/pull/1427), [#1407](https://github.com/Salesflare/TheMachine/pull/1407), [#1444](https://github.com/Salesflare/TheMachine/pull/1444))
- Calendar meeting links show their service, and dates follow your format ([#1465](https://github.com/Salesflare/TheMachine/pull/1465))
- Phone back closes the topmost open dialog or sheet ([#1419](https://github.com/Salesflare/TheMachine/pull/1419))
- To-do notifications open the to-do in the list ([#1452](https://github.com/Salesflare/TheMachine/pull/1452))
- Digests show clearer counts, avoid duplicate to-dos, and use cleaner lists ([#1431](https://github.com/Salesflare/TheMachine/pull/1431), [#1417](https://github.com/Salesflare/TheMachine/pull/1417), [#1416](https://github.com/Salesflare/TheMachine/pull/1416), [#1459](https://github.com/Salesflare/TheMachine/pull/1459), [#1421](https://github.com/Salesflare/TheMachine/pull/1421))
- Fleet answers and chat hints stay readable on phones ([#1461](https://github.com/Salesflare/TheMachine/pull/1461), [#1473](https://github.com/Salesflare/TheMachine/pull/1473))
- Settings rows and controls fit neatly on phones ([#1468](https://github.com/Salesflare/TheMachine/pull/1468))
- Snooze options are easier to use on phones and computers ([#1464](https://github.com/Salesflare/TheMachine/pull/1464))
- Message rows show readable account names and transcript speaker turns ([#1470](https://github.com/Salesflare/TheMachine/pull/1470))
- Projects get checked for blockers even when there are no new messages ([#1403](https://github.com/Salesflare/TheMachine/pull/1403))
- Account pages make Connections easier to find and keep deletion actions separate
- Website and account pages have cleaner spacing and alignment
- The demo opens with a calmer to-do list

**Fixed**

- A new promise date updates the existing promise instead of creating another ([#1477](https://github.com/Salesflare/TheMachine/pull/1477))
- To-do chats load correctly for coding-agent tasks ([#1447](https://github.com/Salesflare/TheMachine/pull/1447))
- Intercom to-dos close when a reply arrives after they are created ([#1446](https://github.com/Salesflare/TheMachine/pull/1446))
- To-do source lines show the icon for the message they name ([#1433](https://github.com/Salesflare/TheMachine/pull/1433), [#1405](https://github.com/Salesflare/TheMachine/pull/1405))
- The browser pane displays correctly and adjusts when the screen changes size ([#1450](https://github.com/Salesflare/TheMachine/pull/1450))
- The app no longer shows a blank window after sleep ([#1439](https://github.com/Salesflare/TheMachine/pull/1439))
- Microsoft reconnection works from a paired self-hosted Machine ([#1402](https://github.com/Salesflare/TheMachine/pull/1402))
- Newsletter cleanup no longer unsubscribes through a mailing list ([#1430](https://github.com/Salesflare/TheMachine/pull/1430))
- Meeting follow-ups no longer create a separate duplicate card ([#1445](https://github.com/Salesflare/TheMachine/pull/1445))
- Finished newsletter cleanup to-dos offer Mark done ([#1428](https://github.com/Salesflare/TheMachine/pull/1428))
- Handoff to-dos no longer repeat their title in the request ([#1423](https://github.com/Salesflare/TheMachine/pull/1423))
- Email details show recipient information only when it adds something ([#1425](https://github.com/Salesflare/TheMachine/pull/1425))
- Open project and repeat pickers stay open after a refresh ([#1410](https://github.com/Salesflare/TheMachine/pull/1410))
- Calendar promises start with a capital, and event rows align correctly ([#1460](https://github.com/Salesflare/TheMachine/pull/1460))
- Milestone counts start at zero and never go below it ([#1441](https://github.com/Salesflare/TheMachine/pull/1441))
- The demo robot no longer shows broken images while moving

### November 12, 2026

Released in [release-20261113-0323](https://github.com/Salesflare/TheMachine/releases/tag/release-20261113-0323).

**Added**

- Connect Signal to read and reply to chats ([#1367](https://github.com/Salesflare/TheMachine/pull/1367))
- Connect iCloud, CalDAV, Proton, ICS links, and Exchange calendars ([#1344](https://github.com/Salesflare/TheMachine/pull/1344))
- Get an evening digest of completed work and what’s ahead ([#1343](https://github.com/Salesflare/TheMachine/pull/1343))
- Get a daily digest of the newsletter pieces worth reading ([#1331](https://github.com/Salesflare/TheMachine/pull/1331))
- Connect other email providers and send approved messages from their mailboxes ([#1308](https://github.com/Salesflare/TheMachine/pull/1308), [#1337](https://github.com/Salesflare/TheMachine/pull/1337), [#1321](https://github.com/Salesflare/TheMachine/pull/1321), [#1326](https://github.com/Salesflare/TheMachine/pull/1326))
- Email addresses open an in-app composer for writing and sending messages ([#1329](https://github.com/Salesflare/TheMachine/pull/1329))
- Add photos to to-dos with a phone camera and view them as thumbnails ([#1373](https://github.com/Salesflare/TheMachine/pull/1373), [#1371](https://github.com/Salesflare/TheMachine/pull/1371))
- Team brief items appear as to-dos with context and links ([#1318](https://github.com/Salesflare/TheMachine/pull/1318))
- Bills to pay by hand become to-dos with payment details ([#1328](https://github.com/Salesflare/TheMachine/pull/1328), [#1336](https://github.com/Salesflare/TheMachine/pull/1336))
- Get an offer to turn on newsletter or spam cleanup when that mail piles up ([#1325](https://github.com/Salesflare/TheMachine/pull/1325))
- Connect Shortcut with a single pasted token ([#1335](https://github.com/Salesflare/TheMachine/pull/1335))

**Improved**

- People, organizations, and teammates show photos from supported work sources ([#1352](https://github.com/Salesflare/TheMachine/pull/1352), [#1365](https://github.com/Salesflare/TheMachine/pull/1365), [#1366](https://github.com/Salesflare/TheMachine/pull/1366), [#1372](https://github.com/Salesflare/TheMachine/pull/1372))
- Switch between Work and Personal to-dos from the filter line ([#1374](https://github.com/Salesflare/TheMachine/pull/1374))
- Morning digests arrive after snoozed to-dos return ([#1361](https://github.com/Salesflare/TheMachine/pull/1361), [#1380](https://github.com/Salesflare/TheMachine/pull/1380))
- Claude settings show thinking levels, with a consistent default model ([#1346](https://github.com/Salesflare/TheMachine/pull/1346))
- Claude sign-in finishes sooner during setup
- The dashboard loads less content on first visit ([#1363](https://github.com/Salesflare/TheMachine/pull/1363))
- Learning shows clear progress before there’s enough information for statistics ([#1351](https://github.com/Salesflare/TheMachine/pull/1351))
- Source rows show recognizable app names and marks ([#1341](https://github.com/Salesflare/TheMachine/pull/1341), [#1386](https://github.com/Salesflare/TheMachine/pull/1386), [#1388](https://github.com/Salesflare/TheMachine/pull/1388))
- Shared timelines show each event once in the viewer’s language ([#1358](https://github.com/Salesflare/TheMachine/pull/1358), [#1401](https://github.com/Salesflare/TheMachine/pull/1401))
- Shared board tiles show clearer status and context ([#1357](https://github.com/Salesflare/TheMachine/pull/1357))
- Salesflare sync checks changed accounts more efficiently ([#1369](https://github.com/Salesflare/TheMachine/pull/1369), [#1395](https://github.com/Salesflare/TheMachine/pull/1395))
- Connections shows suggested sources in their regular groups ([#1333](https://github.com/Salesflare/TheMachine/pull/1333), [#1338](https://github.com/Salesflare/TheMachine/pull/1338), [#1349](https://github.com/Salesflare/TheMachine/pull/1349))
- The morning summary names ready to-dos and links every listed item ([#1302](https://github.com/Salesflare/TheMachine/pull/1302))
- Connection totals include messages imported from history ([#1303](https://github.com/Salesflare/TheMachine/pull/1303))

**Fixed**

- Messages show recognizable sender names and cleaner, easier-to-read content ([#1360](https://github.com/Salesflare/TheMachine/pull/1360), [#1391](https://github.com/Salesflare/TheMachine/pull/1391), [#1392](https://github.com/Salesflare/TheMachine/pull/1392), [#1394](https://github.com/Salesflare/TheMachine/pull/1394), [#1377](https://github.com/Salesflare/TheMachine/pull/1377), [#1378](https://github.com/Salesflare/TheMachine/pull/1378), [#1400](https://github.com/Salesflare/TheMachine/pull/1400), [#1307](https://github.com/Salesflare/TheMachine/pull/1307), [#1375](https://github.com/Salesflare/TheMachine/pull/1375))
- Outlook mail keeps syncing through temporary Microsoft service failures ([#1393](https://github.com/Salesflare/TheMachine/pull/1393), [#1397](https://github.com/Salesflare/TheMachine/pull/1397), [#1399](https://github.com/Salesflare/TheMachine/pull/1399))
- LinkedIn reads recent replies in archived chats and long conversations ([#1311](https://github.com/Salesflare/TheMachine/pull/1311), [#1327](https://github.com/Salesflare/TheMachine/pull/1327))
- To-dos close automatically when the work is confirmed complete ([#1317](https://github.com/Salesflare/TheMachine/pull/1317), [#1322](https://github.com/Salesflare/TheMachine/pull/1322))
- Choosing to handle a returned to-do yourself restores it to your list ([#1340](https://github.com/Salesflare/TheMachine/pull/1340))
- Handoff starts with the named teammate, and choices fit narrow screens ([#1323](https://github.com/Salesflare/TheMachine/pull/1323), [#1324](https://github.com/Salesflare/TheMachine/pull/1324))
- Waiting to-dos recognize newer messages with the people they depend on ([#1339](https://github.com/Salesflare/TheMachine/pull/1339))
- To-dos awaiting a result no longer look done after an interim reply ([#1298](https://github.com/Salesflare/TheMachine/pull/1298))
- A person selected while creating a to-do appears right away ([#1310](https://github.com/Salesflare/TheMachine/pull/1310))
- Pasting into the browser view works without clipboard permission ([#1309](https://github.com/Salesflare/TheMachine/pull/1309))
- Desktop links open the intended to-do, including during an update ([#1304](https://github.com/Salesflare/TheMachine/pull/1304), [#1319](https://github.com/Salesflare/TheMachine/pull/1319))
- To-do source lines name the app or event instead of showing misleading labels ([#1398](https://github.com/Salesflare/TheMachine/pull/1398), [#1387](https://github.com/Salesflare/TheMachine/pull/1387))
- Recent sync times are easier to scan, and recovered failures look calm ([#1301](https://github.com/Salesflare/TheMachine/pull/1301))

### November 11, 2026

Released in [release-20261111-2225](https://github.com/Salesflare/TheMachine/releases/tag/release-20261111-2225).

**Added**

- Main chat can remember, find, and forget facts shared in chat ([#1296](https://github.com/Salesflare/TheMachine/pull/1296), [#1297](https://github.com/Salesflare/TheMachine/pull/1297), [#1275](https://github.com/Salesflare/TheMachine/pull/1275), [#1277](https://github.com/Salesflare/TheMachine/pull/1277))
- To-dos and projects can track what counts as done, including projects without a board ([#1235](https://github.com/Salesflare/TheMachine/pull/1235), [#1244](https://github.com/Salesflare/TheMachine/pull/1244), [#1247](https://github.com/Salesflare/TheMachine/pull/1247), [#1266](https://github.com/Salesflare/TheMachine/pull/1266), [#1288](https://github.com/Salesflare/TheMachine/pull/1288))
- Spam cleanup checks new mail every hour ([#1239](https://github.com/Salesflare/TheMachine/pull/1239))
- Projects can be split into smaller projects, with Undo ([#1160](https://github.com/Salesflare/TheMachine/pull/1160))
- Facebook birthday imports can add profile pictures for matched people without photos ([#1267](https://github.com/Salesflare/TheMachine/pull/1267))
- Joining a Family plan adds it to your own calendar, with Undo ([#1228](https://github.com/Salesflare/TheMachine/pull/1228))
- Confirming a missed to-do adds it to your list, with Undo ([#1229](https://github.com/Salesflare/TheMachine/pull/1229))
- The website now has Works with pages for supported connections
- The homepage shows three quotes with people’s roles and links to their posts
- Knowledge exports include past facts and what replaced them ([#1255](https://github.com/Salesflare/TheMachine/pull/1255))
- To-do chats offer a way to update the routine that made a reply ([#1237](https://github.com/Salesflare/TheMachine/pull/1237))
- One Send can review and send several prepared emails ([#1174](https://github.com/Salesflare/TheMachine/pull/1174))

**Improved**

- Memory search finds learned facts by meaning, word forms, and short words ([#1293](https://github.com/Salesflare/TheMachine/pull/1293), [#1295](https://github.com/Salesflare/TheMachine/pull/1295), [#1274](https://github.com/Salesflare/TheMachine/pull/1274), [#1281](https://github.com/Salesflare/TheMachine/pull/1281), [#1272](https://github.com/Salesflare/TheMachine/pull/1272))
- Reviews, preparations, and to-do chats can use relevant past facts, including newer facts learned mid-session ([#1257](https://github.com/Salesflare/TheMachine/pull/1257), [#1273](https://github.com/Salesflare/TheMachine/pull/1273), [#1279](https://github.com/Salesflare/TheMachine/pull/1279))
- Routines use learned facts and match the writing style for each channel ([#1256](https://github.com/Salesflare/TheMachine/pull/1256), [#1276](https://github.com/Salesflare/TheMachine/pull/1276))
- People and company pages show richer profile details ([#1269](https://github.com/Salesflare/TheMachine/pull/1269))
- LinkedIn connections show when you connected and clearer role details ([#1264](https://github.com/Salesflare/TheMachine/pull/1264))
- People and organization lists have their own filters and sorting options ([#1207](https://github.com/Salesflare/TheMachine/pull/1207), [#1209](https://github.com/Salesflare/TheMachine/pull/1209))
- People, organizations, and projects show what was updated today ([#1169](https://github.com/Salesflare/TheMachine/pull/1169))
- The last-check line includes chats, notifications, and other updates, not just email ([#1242](https://github.com/Salesflare/TheMachine/pull/1242))
- Urgent and soon-due to-dos get prepared first ([#1226](https://github.com/Salesflare/TheMachine/pull/1226))
- To-dos being prepared stay in For you instead of moving between sections ([#1225](https://github.com/Salesflare/TheMachine/pull/1225))
- Learning saves new facts even when memory is full and catches edits in long drafts ([#1250](https://github.com/Salesflare/TheMachine/pull/1250), [#1251](https://github.com/Salesflare/TheMachine/pull/1251))
- Tapping folded text opens it, just like Show more ([#1238](https://github.com/Salesflare/TheMachine/pull/1238))
- The dashboard loads faster on phones ([#1248](https://github.com/Salesflare/TheMachine/pull/1248))

**Fixed**

- Teams syncs skip inaccessible chats without asking you to reconnect ([#1292](https://github.com/Salesflare/TheMachine/pull/1292))
- Switching Graph sections keeps the selected section after a reload ([#1282](https://github.com/Salesflare/TheMachine/pull/1282), [#1284](https://github.com/Salesflare/TheMachine/pull/1284))
- A project stays open if a board refresh finishes while you view it ([#1271](https://github.com/Salesflare/TheMachine/pull/1271))
- Messages search keeps the best matches near the top and gives questions a short answer ([#1270](https://github.com/Salesflare/TheMachine/pull/1270))
- Company profiles show the country from the address, not an incorrect country code ([#1265](https://github.com/Salesflare/TheMachine/pull/1265))
- Automated mail alone no longer creates an unsupported to-do ([#1220](https://github.com/Salesflare/TheMachine/pull/1220))
- The review skips the app’s own informational emails ([#1236](https://github.com/Salesflare/TheMachine/pull/1236))
- Handed-off to-dos show Working while the assigned job runs ([#1241](https://github.com/Salesflare/TheMachine/pull/1241))
- Spam cleanup recognizes replies, known senders, and your spam decisions more accurately ([#1240](https://github.com/Salesflare/TheMachine/pull/1240))
- To-dos handed to someone else stay waiting when their deadline is today or past ([#1234](https://github.com/Salesflare/TheMachine/pull/1234))
- Long cleanup lists no longer leave items out of a to-do or its run summary ([#1231](https://github.com/Salesflare/TheMachine/pull/1231))
- Fixing a fact updates other ready drafts that depend on it ([#1230](https://github.com/Salesflare/TheMachine/pull/1230))
- Facebook birthday imports load reliably and preserve added contacts and Undo ([#1210](https://github.com/Salesflare/TheMachine/pull/1210), [#1223](https://github.com/Salesflare/TheMachine/pull/1223))
- Links in email open in the phone app’s browser ([#1222](https://github.com/Salesflare/TheMachine/pull/1222))
- A to-do’s body no longer repeats its title ([#1216](https://github.com/Salesflare/TheMachine/pull/1216))

### November 10, 2026

Released in [release-20261111-0044](https://github.com/Salesflare/TheMachine/releases/tag/release-20261111-0044).

**Added**

- Import Facebook birthdays, add unmatched friends as contacts, and sign in when needed ([#1150](https://github.com/Salesflare/TheMachine/pull/1150), [#1201](https://github.com/Salesflare/TheMachine/pull/1201), [#1202](https://github.com/Salesflare/TheMachine/pull/1202), [#1205](https://github.com/Salesflare/TheMachine/pull/1205))
- People pages show editable birthdays that stay removed when cleared and match contacts reliably ([#1159](https://github.com/Salesflare/TheMachine/pull/1159), [#1184](https://github.com/Salesflare/TheMachine/pull/1184), [#1147](https://github.com/Salesflare/TheMachine/pull/1147))
- People pages let you add a friend or prepare an invitation email ([#1145](https://github.com/Salesflare/TheMachine/pull/1145), [#1192](https://github.com/Salesflare/TheMachine/pull/1192))
- Project pages show short descriptions that stay up to date ([#1131](https://github.com/Salesflare/TheMachine/pull/1131))
- Facts about people, organizations, and projects now live on their records ([#1122](https://github.com/Salesflare/TheMachine/pull/1122), [#1125](https://github.com/Salesflare/TheMachine/pull/1125), [#1157](https://github.com/Salesflare/TheMachine/pull/1157), [#1121](https://github.com/Salesflare/TheMachine/pull/1121))
- Ask can use saved promises, facts, summaries, and meeting notes ([#1103](https://github.com/Salesflare/TheMachine/pull/1103))
- Template routines show their instructions and can be edited ([#1127](https://github.com/Salesflare/TheMachine/pull/1127))
- Suggested routines can be edited and tried again before adding them ([#1144](https://github.com/Salesflare/TheMachine/pull/1144))
- Repeating to-dos can follow nth or last workdays of the month ([#1162](https://github.com/Salesflare/TheMachine/pull/1162))

**Improved**

- The browser and LinkedIn sign-in pages use the app's language ([#1195](https://github.com/Salesflare/TheMachine/pull/1195), [#1203](https://github.com/Salesflare/TheMachine/pull/1203))
- Graph edits and board moves appear right away without waiting for a full refresh ([#1124](https://github.com/Salesflare/TheMachine/pull/1124), [#1153](https://github.com/Salesflare/TheMachine/pull/1153), [#1186](https://github.com/Salesflare/TheMachine/pull/1186), [#1189](https://github.com/Salesflare/TheMachine/pull/1189))
- Dashboard pages load more smoothly, with faster status, sidebar counts, and page sections ([#1166](https://github.com/Salesflare/TheMachine/pull/1166), [#1167](https://github.com/Salesflare/TheMachine/pull/1167), [#1171](https://github.com/Salesflare/TheMachine/pull/1171), [#1173](https://github.com/Salesflare/TheMachine/pull/1173), [#1176](https://github.com/Salesflare/TheMachine/pull/1176))
- Recent contact dates use natural wording across the Graph and website demo ([#1191](https://github.com/Salesflare/TheMachine/pull/1191))
- The Birthdays routine finds Google birthdays and explains when no birthday information is available ([#1180](https://github.com/Salesflare/TheMachine/pull/1180), [#1146](https://github.com/Salesflare/TheMachine/pull/1146))
- Repeating to-dos keep their instructions and handle early completions correctly ([#1177](https://github.com/Salesflare/TheMachine/pull/1177), [#1183](https://github.com/Salesflare/TheMachine/pull/1183))
- To-do counts say what they count ([#1185](https://github.com/Salesflare/TheMachine/pull/1185))
- Team boards show every shared project, its logo, and clearer sharing details ([#1129](https://github.com/Salesflare/TheMachine/pull/1129), [#1130](https://github.com/Salesflare/TheMachine/pull/1130), [#1135](https://github.com/Salesflare/TheMachine/pull/1135), [#1138](https://github.com/Salesflare/TheMachine/pull/1138), [#1139](https://github.com/Salesflare/TheMachine/pull/1139))
- Team-shared updates appear in the regular Timeline ([#1140](https://github.com/Salesflare/TheMachine/pull/1140))
- Graph roles appear directly on records without a separate Who's who review ([#1154](https://github.com/Salesflare/TheMachine/pull/1154))
- Projects and to-dos show organizations based on their subject, not their members' employers ([#1142](https://github.com/Salesflare/TheMachine/pull/1142), [#1165](https://github.com/Salesflare/TheMachine/pull/1165))
- Calendar loads the weeks on screen first, then fills in surrounding weeks ([#1161](https://github.com/Salesflare/TheMachine/pull/1161))
- Settings shows the phone app in one place and Machine unpairing under Account ([#1178](https://github.com/Salesflare/TheMachine/pull/1178), [#1179](https://github.com/Salesflare/TheMachine/pull/1179))
- Saved Skills appear right away after a restart ([#1158](https://github.com/Salesflare/TheMachine/pull/1158))
- New connections appear without restarting, and connection pages stay available during updates ([#1132](https://github.com/Salesflare/TheMachine/pull/1132))
- Office files made from earlier files keep their formatting and are checked before sending ([#1175](https://github.com/Salesflare/TheMachine/pull/1175))
- The email sender picker is easy to read in dark mode ([#1168](https://github.com/Salesflare/TheMachine/pull/1168))
- The larger live browser view has a Stop button ([#1118](https://github.com/Salesflare/TheMachine/pull/1118))
- To-do chats keep the live browser view visible while a run is working ([#1164](https://github.com/Salesflare/TheMachine/pull/1164))
- Nudging a promise drafts a follow-up without leaving the list ([#1148](https://github.com/Salesflare/TheMachine/pull/1148))
- Long meetings and conversations are searchable by their full contents ([#1093](https://github.com/Salesflare/TheMachine/pull/1093))
- The first look shows which messages it is reading and progress from the start ([#1094](https://github.com/Salesflare/TheMachine/pull/1094))

**Fixed**

- To-dos no longer count as contact on a person's record ([#1190](https://github.com/Salesflare/TheMachine/pull/1190))
- Older email and meeting history now appears in people's and organizations' Timelines ([#1152](https://github.com/Salesflare/TheMachine/pull/1152))
- To-do answers appear separately from the questions they answer ([#1172](https://github.com/Salesflare/TheMachine/pull/1172))
- Newsletter cleanup identifies the original sender and avoids unsubscribing from mailing groups ([#1143](https://github.com/Salesflare/TheMachine/pull/1143))
- Earlier stays open while another routine runs ([#1155](https://github.com/Salesflare/TheMachine/pull/1155))
- To-do summaries show more only when text is actually cut off ([#1141](https://github.com/Salesflare/TheMachine/pull/1141))
- People no longer merge just because they share an address or name ([#1091](https://github.com/Salesflare/TheMachine/pull/1091))
- Preparation updates use plain descriptions instead of agent step titles ([#1096](https://github.com/Salesflare/TheMachine/pull/1096))
- Drafts no longer send empty holding replies when information is missing ([#1111](https://github.com/Salesflare/TheMachine/pull/1111))
- Hosted Machines no longer create to-dos about server problems owners cannot fix ([#1128](https://github.com/Salesflare/TheMachine/pull/1128))
- Salesflare notices sooner when team access to its feed is enabled ([#1117](https://github.com/Salesflare/TheMachine/pull/1117))
- The dashboard's back arrow now lines up with the chat title ([#1187](https://github.com/Salesflare/TheMachine/pull/1187))

### November 9, 2026

Released in [release-20261110-0052](https://github.com/Salesflare/TheMachine/releases/tag/release-20261110-0052).

**Added**

- Salesforce connects with optional contact detail updates ([#1068](https://github.com/Salesflare/TheMachine/pull/1068))
- Birthday routines prepare a greeting for each close contact, without sending it ([#1083](https://github.com/Salesflare/TheMachine/pull/1083))
- Promises offer Do it and Nudge, alongside clearer completion choices ([#1077](https://github.com/Salesflare/TheMachine/pull/1077))
- Graph records show a dated history of recent changes ([#1062](https://github.com/Salesflare/TheMachine/pull/1062))
- Ready-made newsletter and spam cleanup routines are available ([#1056](https://github.com/Salesflare/TheMachine/pull/1056))
- First look ends with a work-focused summary owners can review and correct ([#1059](https://github.com/Salesflare/TheMachine/pull/1059))
- Routines are suggested for repeated forwarding and replies ([#1061](https://github.com/Salesflare/TheMachine/pull/1061))
- Slack and Teams bring in about a year of older messages ([#1066](https://github.com/Salesflare/TheMachine/pull/1066))
- LinkedIn and X bring in 90 days of message history ([#1065](https://github.com/Salesflare/TheMachine/pull/1065))
- LinkedIn adds current job details to people already in the Graph ([#1069](https://github.com/Salesflare/TheMachine/pull/1069))
- Your data page summarizes key privacy facts and links to more detail
- Slack offers direct sign-in, with Maton still available as another option ([#1052](https://github.com/Salesflare/TheMachine/pull/1052))
- Sidebar to-do menus now include Mark done, Snooze, and Not needed ([#1029](https://github.com/Salesflare/TheMachine/pull/1029))
- Connections show which account is already connected before adding another ([#1064](https://github.com/Salesflare/TheMachine/pull/1064))

**Improved**

- To-dos appear in one urgency-ranked For you list, with clear status labels ([#1049](https://github.com/Salesflare/TheMachine/pull/1049))
- Notifications focus on urgent items, keep automated follow-ups quiet, and avoid duplicate reminders ([#1048](https://github.com/Salesflare/TheMachine/pull/1048), [#1047](https://github.com/Salesflare/TheMachine/pull/1047), [#1046](https://github.com/Salesflare/TheMachine/pull/1046))
- Dashboard pages load faster by bringing larger sections in only when needed ([#1060](https://github.com/Salesflare/TheMachine/pull/1060), [#1081](https://github.com/Salesflare/TheMachine/pull/1081), [#1010](https://github.com/Salesflare/TheMachine/pull/1010), [#1009](https://github.com/Salesflare/TheMachine/pull/1009), [#1008](https://github.com/Salesflare/TheMachine/pull/1008), [#985](https://github.com/Salesflare/TheMachine/pull/985))
- One Google sign-in now connects Gmail and Calendar from any setup flow ([#1002](https://github.com/Salesflare/TheMachine/pull/1002))
- Routine editing includes the routine name, with script steps under Advanced ([#1057](https://github.com/Salesflare/TheMachine/pull/1057), [#999](https://github.com/Salesflare/TheMachine/pull/999))
- Work or Personal is suggested from an account address and checked against its mail ([#998](https://github.com/Salesflare/TheMachine/pull/998))
- Board changes save faster, while renamed stages keep their history and follow-up settings ([#1044](https://github.com/Salesflare/TheMachine/pull/1044))
- To-dos from routines identify their source and name the action ([#1030](https://github.com/Salesflare/TheMachine/pull/1030))
- Sidebar filters clearly highlight the selected All, Work, or Personal view ([#1034](https://github.com/Salesflare/TheMachine/pull/1034))
- The homepage highlights The Machine's vision and beliefs, with a dedicated Vision page ([#1084](https://github.com/Salesflare/TheMachine/pull/1084))
- Website privacy details now accurately explain approved sending and account access
- Routine instructions can be updated for future runs when the owner approves ([#1035](https://github.com/Salesflare/TheMachine/pull/1035))

**Fixed**

- Salesflare shows accurate access and sync status, and explains when team access is needed ([#1063](https://github.com/Salesflare/TheMachine/pull/1063), [#1080](https://github.com/Salesflare/TheMachine/pull/1080), [#1082](https://github.com/Salesflare/TheMachine/pull/1082), [#1089](https://github.com/Salesflare/TheMachine/pull/1089))
- An unreadable Slack conversation no longer blocks other conversations from syncing ([#1075](https://github.com/Salesflare/TheMachine/pull/1075), [#1088](https://github.com/Salesflare/TheMachine/pull/1088))
- Work Fleet requests no longer include personal to-dos or unrelated accounts ([#1087](https://github.com/Salesflare/TheMachine/pull/1087))
- To-dos update when newer messages change or cancel the plan ([#1058](https://github.com/Salesflare/TheMachine/pull/1058))
- Meeting follow-ups come from meeting notes instead of duplicate summary emails ([#1073](https://github.com/Salesflare/TheMachine/pull/1073))
- Email checks explain when messages need no follow-up ([#1074](https://github.com/Salesflare/TheMachine/pull/1074))
- To-dos show the main person involved and exclude unrelated plans ([#1013](https://github.com/Salesflare/TheMachine/pull/1013))
- Handoffs check conversations with everyone involved before marking work ready ([#1067](https://github.com/Salesflare/TheMachine/pull/1067))
- Slack messages show their sender when handed to a teammate ([#1037](https://github.com/Salesflare/TheMachine/pull/1037))
- Handing a promise to its recipient creates a task for them ([#1038](https://github.com/Salesflare/TheMachine/pull/1038))
- Promises tied to deadlines are checked before those deadlines arrive ([#1012](https://github.com/Salesflare/TheMachine/pull/1012))
- Already-done to-dos can be closed directly from their cards ([#1036](https://github.com/Salesflare/TheMachine/pull/1036))
- Calendar no longer lists to-dos that already look done as due ([#1055](https://github.com/Salesflare/TheMachine/pull/1055))
- Outlook snoozes wait until a sent reply appears ([#1076](https://github.com/Salesflare/TheMachine/pull/1076))
- Talk stays connected for the full conversation ([#1054](https://github.com/Salesflare/TheMachine/pull/1054))
- Phone notifications fill in their details after the phone reconnects ([#1033](https://github.com/Salesflare/TheMachine/pull/1033))
- The app badge now matches the To-dos count ([#1050](https://github.com/Salesflare/TheMachine/pull/1050))
- People review removes pairs after they are merged or kept apart ([#1045](https://github.com/Salesflare/TheMachine/pull/1045))
- Routine test results keep refreshing after a temporary read failure ([#1000](https://github.com/Salesflare/TheMachine/pull/1000))
- Google sign-in now completes the restart and opens the new connection ([#996](https://github.com/Salesflare/TheMachine/pull/996))
- Slack reads fresh messages through its connection, without asking to enable browser access ([#1015](https://github.com/Salesflare/TheMachine/pull/1015))
- Routine tasks start in the Work or Personal area of the account they use ([#1042](https://github.com/Salesflare/TheMachine/pull/1042))
- Similar reminder emails now match to-dos already marked done ([#1031](https://github.com/Salesflare/TheMachine/pull/1031))
- First-look counts stay accurate as reading progresses ([#1071](https://github.com/Salesflare/TheMachine/pull/1071))
- Your own other mailbox is no longer shown as someone waiting on a reply ([#1072](https://github.com/Salesflare/TheMachine/pull/1072))
- ChatGPT sign-in failures no longer appear as a completed setup
- Fixed notices let owners confirm a fix or send a follow-up report ([#1039](https://github.com/Salesflare/TheMachine/pull/1039))
- Setup no longer asks to install an app that's already installed ([#1040](https://github.com/Salesflare/TheMachine/pull/1040))
- Learning avoids storing the same fact repeatedly ([#993](https://github.com/Salesflare/TheMachine/pull/993))
- Chat shows saved learning beneath the reply it came from ([#989](https://github.com/Salesflare/TheMachine/pull/989))
- First notifications no longer say Reminder when a to-do is new ([#1046](https://github.com/Salesflare/TheMachine/pull/1046))

### November 8, 2026

Released in [release-20261109-0251](https://github.com/Salesflare/TheMachine/releases/tag/release-20261109-0251).

**Added**

- Scheduled routines can research the web, use scripts and skills, and preview results before saving ([#916](https://github.com/Salesflare/TheMachine/pull/916), [#930](https://github.com/Salesflare/TheMachine/pull/930), [#958](https://github.com/Salesflare/TheMachine/pull/958), [#957](https://github.com/Salesflare/TheMachine/pull/957), [#953](https://github.com/Salesflare/TheMachine/pull/953), [#966](https://github.com/Salesflare/TheMachine/pull/966), [#969](https://github.com/Salesflare/TheMachine/pull/969), [#970](https://github.com/Salesflare/TheMachine/pull/970), [#983](https://github.com/Salesflare/TheMachine/pull/983), [#986](https://github.com/Salesflare/TheMachine/pull/986))
- New to-dos can attach messages from email, chat, and other sources ([#907](https://github.com/Salesflare/TheMachine/pull/907))
- To-do chats offer specific next-step suggestions ([#848](https://github.com/Salesflare/TheMachine/pull/848))
- Search answers can focus on someone's messages from a specific time ([#909](https://github.com/Salesflare/TheMachine/pull/909))
- Overlapping work and personal meetings can create one to-do to help resolve the clash ([#847](https://github.com/Salesflare/TheMachine/pull/847))
- Family to-dos show when a teammate marked a matching item done ([#931](https://github.com/Salesflare/TheMachine/pull/931))
- Mistral is available as an AI provider, with clear model choices and key removal
- Google Docs and Google Meet are available to connect
- Tailscale setup helps route hosted sign-ins through a home computer
- The homepage introduces The Machine as a machine of your own
- The vision page presents the updated product vision
- Social sharing previews now show the site's headline and artwork

**Improved**

- Dashboard loading and common actions feel faster, especially on phones and busy to-do lists ([#978](https://github.com/Salesflare/TheMachine/pull/978), [#976](https://github.com/Salesflare/TheMachine/pull/976), [#964](https://github.com/Salesflare/TheMachine/pull/964), [#950](https://github.com/Salesflare/TheMachine/pull/950), [#896](https://github.com/Salesflare/TheMachine/pull/896), [#893](https://github.com/Salesflare/TheMachine/pull/893), [#881](https://github.com/Salesflare/TheMachine/pull/881), [#853](https://github.com/Salesflare/TheMachine/pull/853), [#885](https://github.com/Salesflare/TheMachine/pull/885), [#884](https://github.com/Salesflare/TheMachine/pull/884), [#882](https://github.com/Salesflare/TheMachine/pull/882))
- Chat messages appear immediately after sending ([#980](https://github.com/Salesflare/TheMachine/pull/980))
- Do it and follow-up choices show their results before the full dashboard refresh finishes ([#979](https://github.com/Salesflare/TheMachine/pull/979), [#945](https://github.com/Salesflare/TheMachine/pull/945))
- Learning keeps useful facts available and lets you review facts set aside ([#990](https://github.com/Salesflare/TheMachine/pull/990))
- Your own dated promises appear as to-dos the morning before they are due ([#984](https://github.com/Salesflare/TheMachine/pull/984))
- Person summaries update sooner when a matter changes and name people more clearly ([#971](https://github.com/Salesflare/TheMachine/pull/971), [#921](https://github.com/Salesflare/TheMachine/pull/921))
- New sources get their first review sooner ([#972](https://github.com/Salesflare/TheMachine/pull/972))
- Messages from people are reviewed within about 15 minutes; newsletters and receipts within an hour ([#960](https://github.com/Salesflare/TheMachine/pull/960))
- Connections suggests useful sources and groups the list for easier browsing ([#905](https://github.com/Salesflare/TheMachine/pull/905))
- Settings pairs this Machine with the Network in one step ([#955](https://github.com/Salesflare/TheMachine/pull/955))
- People without a Machine are directed to setup before pairing
- The homepage sharing and signup copy now uses the same clear brand message
- Security and privacy pages clarify how hosted Machines protect message keys

**Fixed**

- Connections setup resumes where you left off, with clearer sign-in steps ([#963](https://github.com/Salesflare/TheMachine/pull/963), [#1001](https://github.com/Salesflare/TheMachine/pull/1001))
- Machines without connected mail explain how to connect Gmail or Outlook ([#962](https://github.com/Salesflare/TheMachine/pull/962), [#936](https://github.com/Salesflare/TheMachine/pull/936))
- Newly found mail is no longer skipped before it gets reviewed ([#975](https://github.com/Salesflare/TheMachine/pull/975))
- Emails with bill attachments can still become payment to-dos ([#924](https://github.com/Salesflare/TheMachine/pull/924))
- To-do chats load replies again when required packages are missing ([#929](https://github.com/Salesflare/TheMachine/pull/929))
- Quotes and Read buttons display correctly on person and organization pages ([#927](https://github.com/Salesflare/TheMachine/pull/927))
- Browser links open in the browser pane on installed phone dashboards ([#926](https://github.com/Salesflare/TheMachine/pull/926))
- To-do chat steps group repeated actions and show their website ([#925](https://github.com/Salesflare/TheMachine/pull/925))
- Personal to-dos no longer ask to use mail already labeled Personal ([#932](https://github.com/Salesflare/TheMachine/pull/932))
- Due promises join an existing related to-do instead of creating a duplicate ([#940](https://github.com/Salesflare/TheMachine/pull/940))
- Promises from WhatsApp numbers and email addresses show the person's name ([#939](https://github.com/Salesflare/TheMachine/pull/939))
- Quick Merge taps no longer make matched pairs disappear and return ([#903](https://github.com/Salesflare/TheMachine/pull/903))
- Status updates no longer replace the text box being edited ([#919](https://github.com/Salesflare/TheMachine/pull/919))
- Confirming a to-do is not needed closes its editor right away ([#889](https://github.com/Salesflare/TheMachine/pull/889))
- Slow responses no longer make the dashboard report that the Machine is offline ([#829](https://github.com/Salesflare/TheMachine/pull/829))
- Waiting emails show working links and avoid repeating a to-do title

### November 7, 2026

Released in [release-20261108-0002](https://github.com/Salesflare/TheMachine/releases/tag/release-20261108-0002).

**Added**

- Search can answer questions using your messages and link to the sources ([#796](https://github.com/Salesflare/TheMachine/pull/796), [#805](https://github.com/Salesflare/TheMachine/pull/805))
- Connect Microsoft Teams to read chats, channels, and, with admin approval, channels and meeting notes ([#792](https://github.com/Salesflare/TheMachine/pull/792))
- Hosted Machines can connect Google Docs to read linked docs, edit with approval, and create private docs ([#775](https://github.com/Salesflare/TheMachine/pull/775), [#779](https://github.com/Salesflare/TheMachine/pull/779))
- The Machine can turn computer problems into to-dos with suggested fixes ([#826](https://github.com/Salesflare/TheMachine/pull/826))
- Clear Ready guides you through drafts one at a time, with the full draft and recipient ([#802](https://github.com/Salesflare/TheMachine/pull/802))
- Notifications offer quick actions for to-dos, drafts, results, and questions ([#801](https://github.com/Salesflare/TheMachine/pull/801))
- A new Vision page explains what The Machine believes and what it aims to do
- Weekly recaps are available by email and can be managed in Settings ([#766](https://github.com/Salesflare/TheMachine/pull/766), [#814](https://github.com/Salesflare/TheMachine/pull/814))
- Install the dashboard as a computer app from Settings ([#763](https://github.com/Salesflare/TheMachine/pull/763))
- Manage Fleet members, invites, roles, and requests from the Fleet tab ([#771](https://github.com/Salesflare/TheMachine/pull/771))
- See live first-look progress, including who it has found and when to expect to-dos ([#794](https://github.com/Salesflare/TheMachine/pull/794))
- Connect Google sign-in and Gmail with one consent screen during sign-up
- New visitors can start sign-up directly from the website’s Get your Machine links

**Improved**

- Swipe or drag to dismiss any toast, including success messages with Undo ([#852](https://github.com/Salesflare/TheMachine/pull/852))
- Dashboard theme follows the Omarchy desktop theme automatically ([#824](https://github.com/Salesflare/TheMachine/pull/824))
- To-do actions respond immediately, with Undo for snoozes and completed items ([#823](https://github.com/Salesflare/TheMachine/pull/823), [#791](https://github.com/Salesflare/TheMachine/pull/791))
- Search and Graph now include relevant message history ([#780](https://github.com/Salesflare/TheMachine/pull/780))
- Graph pages and merges load faster, including for large histories ([#833](https://github.com/Salesflare/TheMachine/pull/833), [#828](https://github.com/Salesflare/TheMachine/pull/828), [#822](https://github.com/Salesflare/TheMachine/pull/822), [#816](https://github.com/Salesflare/TheMachine/pull/816), [#809](https://github.com/Salesflare/TheMachine/pull/809))
- To-do source messages show the surrounding conversation, with a way to view earlier messages ([#776](https://github.com/Salesflare/TheMachine/pull/776))
- Personal to-dos can reply from the work mailbox their conversation came through ([#807](https://github.com/Salesflare/TheMachine/pull/807))
- Ready drafts take less space and show the full draft on demand ([#808](https://github.com/Salesflare/TheMachine/pull/808))
- Digest previews open in view, avoid duplicate to-dos, and put ready drafts first ([#798](https://github.com/Salesflare/TheMachine/pull/798))
- Setup cards fold to a quiet reminder after the first day ([#795](https://github.com/Salesflare/TheMachine/pull/795))
- To-do actions use consistent names across the app and website ([#806](https://github.com/Salesflare/TheMachine/pull/806))
- Fleet links open the right settings, cost, leave, or start page ([#821](https://github.com/Salesflare/TheMachine/pull/821), [#772](https://github.com/Salesflare/TheMachine/pull/772))
- Account settings show Network for Friends status and link to billing ([#769](https://github.com/Salesflare/TheMachine/pull/769))
- Self-hosted owners can view account details and manage sign-in, friends, and account deletion in Settings ([#767](https://github.com/Salesflare/TheMachine/pull/767))
- Settings show version and update controls, plus the Search by meaning switch ([#773](https://github.com/Salesflare/TheMachine/pull/773))
- Account pages guide you to focused settings for your Machine and each Fleet
- The dashboard’s Apps section puts phone apps first and explains how to install them ([#730](https://github.com/Salesflare/TheMachine/pull/730))
- First-time sign-up keeps the free trial offer and your choices when payments are unavailable
- Account pages show early adopter pricing without a crossed-out list price
- Signatures in Safari save correctly after pasting or dropping text and images ([#768](https://github.com/Salesflare/TheMachine/pull/768))
- Android setup explains how to receive phone notifications as they arrive ([#735](https://github.com/Salesflare/TheMachine/pull/735))

**Fixed**

- Log-based to-dos can be marked not needed, and rejected findings stay gone ([#850](https://github.com/Salesflare/TheMachine/pull/850))
- Phone notifications show to-do details and draft recipients after a slow response ([#843](https://github.com/Salesflare/TheMachine/pull/843))
- Failed to-do saves no longer cause messages to be skipped during review ([#842](https://github.com/Salesflare/TheMachine/pull/842), [#830](https://github.com/Salesflare/TheMachine/pull/830))
- People from Telegram and other sources can now be merged successfully ([#835](https://github.com/Salesflare/TheMachine/pull/835))
- Completed document to-dos no longer show an undefined label before their result ([#818](https://github.com/Salesflare/TheMachine/pull/818))
- To-dos answered in another app move to Done automatically ([#811](https://github.com/Salesflare/TheMachine/pull/811))
- Folded to-dos no longer count in the app badge or digest ([#812](https://github.com/Salesflare/TheMachine/pull/812))
- Accepted friend requests remove stale Network suggestions ([#793](https://github.com/Salesflare/TheMachine/pull/793))
- Fleet requests appear consistently in the sidebar and decision counts ([#789](https://github.com/Salesflare/TheMachine/pull/789))
- When a full email fails to load, its saved text remains visible with a retry notice ([#788](https://github.com/Salesflare/TheMachine/pull/788))
- Salesflare connections recover from repeated timeouts ([#782](https://github.com/Salesflare/TheMachine/pull/782))
- Voice input works on a computer that has just started ([#817](https://github.com/Salesflare/TheMachine/pull/817))
- Voice input dropdowns now fit inside Settings cards on phones ([#778](https://github.com/Salesflare/TheMachine/pull/778))
- Tab links open the right dashboard section and stay in the address ([#799](https://github.com/Salesflare/TheMachine/pull/799))
- Setup suggestions appear even when earlier setup steps are complete ([#774](https://github.com/Salesflare/TheMachine/pull/774))
- Activity shows Gmail instead of an internal connection name ([#722](https://github.com/Salesflare/TheMachine/pull/722))
- Dashboard clicks and text selections survive background refreshes ([#790](https://github.com/Salesflare/TheMachine/pull/790))
- Fleet Activity no longer shows support staff SSH sign-ins

### November 6, 2026

Released in [release-20261106-2357](https://github.com/Salesflare/TheMachine/releases/tag/release-20261106-2357).

**Added**

- Search and read about a year of older mail, meetings, and WhatsApp chats ([#700](https://github.com/Salesflare/TheMachine/pull/700), [#708](https://github.com/Salesflare/TheMachine/pull/708), [#713](https://github.com/Salesflare/TheMachine/pull/713))
- Calendar reaches further back and marks where its available history begins ([#703](https://github.com/Salesflare/TheMachine/pull/703), [#690](https://github.com/Salesflare/TheMachine/pull/690))
- Export or import Machine data from Settings or the hosted Account page ([#715](https://github.com/Salesflare/TheMachine/pull/715), [#712](https://github.com/Salesflare/TheMachine/pull/712))
- Export what The Machine learned in formats other AI tools can read ([#711](https://github.com/Salesflare/TheMachine/pull/711), [#715](https://github.com/Salesflare/TheMachine/pull/715))
- One setup to-do tracks setup, offers one phone-app QR code, and restores dismissed steps ([#675](https://github.com/Salesflare/TheMachine/pull/675), [#692](https://github.com/Salesflare/TheMachine/pull/692), [#683](https://github.com/Salesflare/TheMachine/pull/683))
- Check now reads new messages and starts a review right away ([#674](https://github.com/Salesflare/TheMachine/pull/674), [#687](https://github.com/Salesflare/TheMachine/pull/687))
- To-do runs can read email attachments without signing in through a browser ([#673](https://github.com/Salesflare/TheMachine/pull/673))
- To-dos untouched for a week ask whether they are still needed ([#656](https://github.com/Salesflare/TheMachine/pull/656))
- Morning digests include waiting to-dos when nothing else is scheduled ([#655](https://github.com/Salesflare/TheMachine/pull/655))
- WhatsApp can optionally read photos shared in chats ([#651](https://github.com/Salesflare/TheMachine/pull/651))
- Connections can stop collecting updates separately from allowing the assistant to take actions ([#652](https://github.com/Salesflare/TheMachine/pull/652))
- Google Meet notes include meeting names and participants to help surface next steps ([#701](https://github.com/Salesflare/TheMachine/pull/701))
- To-do chats can search older Gmail and Outlook messages directly ([#667](https://github.com/Salesflare/TheMachine/pull/667))

**Improved**

- New messages are checked within about 15 minutes ([#684](https://github.com/Salesflare/TheMachine/pull/684))
- The app and website now call regular message reviews checks ([#723](https://github.com/Salesflare/TheMachine/pull/723))
- To-do chats can carry out requested document edits and other steps directly ([#721](https://github.com/Salesflare/TheMachine/pull/721))
- To-dos show the message behind a draft, with a link that opens in the app ([#661](https://github.com/Salesflare/TheMachine/pull/661), [#707](https://github.com/Salesflare/TheMachine/pull/707))
- Updates keep local files and set-aside fixes, bringing changes back as to-dos ([#696](https://github.com/Salesflare/TheMachine/pull/696), [#698](https://github.com/Salesflare/TheMachine/pull/698), [#677](https://github.com/Salesflare/TheMachine/pull/677), [#679](https://github.com/Salesflare/TheMachine/pull/679))
- New to-dos are automatically placed in the most likely Work or Personal area ([#668](https://github.com/Salesflare/TheMachine/pull/668))
- Intercom to-dos follow conversation ownership and close when a teammate takes over ([#654](https://github.com/Salesflare/TheMachine/pull/654))
- Claude Code is ready before sign-in, so setup no longer waits for installation
- Signature edits and pasted text reliably show Save without losing the editor ([#720](https://github.com/Salesflare/TheMachine/pull/720), [#688](https://github.com/Salesflare/TheMachine/pull/688))
- To-do cards and website demos now space content evenly ([#724](https://github.com/Salesflare/TheMachine/pull/724))
- Homepage and comparison pages explain The Machine more clearly
- Status messages use plain language instead of internal product names ([#702](https://github.com/Salesflare/TheMachine/pull/702))

**Fixed**

- Confirming one to-do step no longer closes its other unfinished steps ([#726](https://github.com/Salesflare/TheMachine/pull/726))
- WhatsApp connects right after pairing, with history progress and a retry when it stalls ([#694](https://github.com/Salesflare/TheMachine/pull/694))
- Phone alerts include details, and new notifications are no longer dropped when busy ([#706](https://github.com/Salesflare/TheMachine/pull/706), [#718](https://github.com/Salesflare/TheMachine/pull/718))
- A malformed message no longer prevents WhatsApp and other connections from syncing ([#695](https://github.com/Salesflare/TheMachine/pull/695), [#699](https://github.com/Salesflare/TheMachine/pull/699))
- Recurring Outlook meetings show their series name, location, and attendees ([#689](https://github.com/Salesflare/TheMachine/pull/689))
- To-do titles and message details identify the right person without repeating the source ([#680](https://github.com/Salesflare/TheMachine/pull/680), [#707](https://github.com/Salesflare/TheMachine/pull/707))
- First-day greetings name the sender of the to-do's own message ([#665](https://github.com/Salesflare/TheMachine/pull/665))
- Long project names wrap instead of being cut off on phones ([#676](https://github.com/Salesflare/TheMachine/pull/676))
- Shared task-page links now open the page ([#660](https://github.com/Salesflare/TheMachine/pull/660))
- To-dos that pause for help show their questions and retry options ([#659](https://github.com/Salesflare/TheMachine/pull/659))
- Phone connection status shows disconnected when it stops delivering updates ([#658](https://github.com/Salesflare/TheMachine/pull/658))
- WhatsApp linked devices show The Machine instead of internal names ([#693](https://github.com/Salesflare/TheMachine/pull/693))
- Fleet selector chips no longer cover Fleet names on phones
- Offline banners leave space below Check now ([#719](https://github.com/Salesflare/TheMachine/pull/719))
- Salesflare connections keep syncing after a restart ([#653](https://github.com/Salesflare/TheMachine/pull/653))

### November 5, 2026

Released in [release-20261105-2252](https://github.com/Salesflare/TheMachine/releases/tag/release-20261105-2252).

**Added**

- Share a file into a to-do, and The Machine can read PDFs to help fill it in ([#643](https://github.com/Salesflare/TheMachine/pull/643), [#644](https://github.com/Salesflare/TheMachine/pull/644))
- Report a problem from any main chat and review it before sending ([#632](https://github.com/Salesflare/TheMachine/pull/632), [#648](https://github.com/Salesflare/TheMachine/pull/648))
- GitHub to-dos can file issues through your signed-in connection, with buttons named in your language ([#639](https://github.com/Salesflare/TheMachine/pull/639))

**Improved**

- To-dos account for newer messages before suggesting promised tasks ([#650](https://github.com/Salesflare/TheMachine/pull/650))
- Search sent to-dos by recipient, see where they went, and sort closed items newest first ([#646](https://github.com/Salesflare/TheMachine/pull/646))
- Dialogs fill the screen on phones, with buttons easy to reach ([#641](https://github.com/Salesflare/TheMachine/pull/641))
- Chat to-dos show messages as one clear thread ([#640](https://github.com/Salesflare/TheMachine/pull/640))
- Open to-dos show due-soon items first, then newer items ([#638](https://github.com/Salesflare/TheMachine/pull/638))
- Replies to Slack and WhatsApp to-dos stay connected to the original message ([#637](https://github.com/Salesflare/TheMachine/pull/637))
- To-dos without an area are placed by context, and searches include older email ([#636](https://github.com/Salesflare/TheMachine/pull/636))
- The Docs connection is now called Microsoft OneDrive ([#635](https://github.com/Salesflare/TheMachine/pull/635))
- Open to-dos show their source message and where the draft will go ([#633](https://github.com/Salesflare/TheMachine/pull/633))
- Slack reads the most overdue conversations first ([#626](https://github.com/Salesflare/TheMachine/pull/626))
- The review checks for matching open to-dos before filling in a new one ([#624](https://github.com/Salesflare/TheMachine/pull/624))
- The GitHub connection explains that issues are filed only after confirmation ([#647](https://github.com/Salesflare/TheMachine/pull/647))
- Ready labels in Dutch, Spanish, and Brazilian Portuguese now clearly mean ready to review ([#629](https://github.com/Salesflare/TheMachine/pull/629))
- The demo's send dialog uses the same snooze wording as the app
- The privacy policy explains what Google Meet data is read and how it's used

**Fixed**

- All-day events stay on the right date in calendar summaries and views ([#642](https://github.com/Salesflare/TheMachine/pull/642))
- Fulfilled promises no longer appear in people's summaries ([#642](https://github.com/Salesflare/TheMachine/pull/642))
- Claude Code replies appear once, without working notes ([#628](https://github.com/Salesflare/TheMachine/pull/628), [#631](https://github.com/Salesflare/TheMachine/pull/631))
- Done to-dos have a working Reopen menu ([#627](https://github.com/Salesflare/TheMachine/pull/627), [#630](https://github.com/Salesflare/TheMachine/pull/630))
- Upcoming calendar events already known to The Machine no longer reopen to-dos ([#625](https://github.com/Salesflare/TheMachine/pull/625))
- Notifications no longer label waiting to-dos as ready ([#623](https://github.com/Salesflare/TheMachine/pull/623))
- Morning and team brief notifications now include a useful summary ([#622](https://github.com/Salesflare/TheMachine/pull/622))
- Sign-in keeps links pointed at the right page
- Trial emails now make clear that no card is on file and nothing will be charged

### November 4, 2026

Released in [release-20261104-2255](https://github.com/Salesflare/TheMachine/releases/tag/release-20261104-2255).

**Added**

- First look shows steady progress, recovers from interruptions, explains results, and suggests next steps ([#607](https://github.com/Salesflare/TheMachine/pull/607), [#611](https://github.com/Salesflare/TheMachine/pull/611), [#613](https://github.com/Salesflare/TheMachine/pull/613), [#614](https://github.com/Salesflare/TheMachine/pull/614), [#618](https://github.com/Salesflare/TheMachine/pull/618))
- Notifications now open the matching view for briefs, recaps, Fleet updates, and to-dos ([#600](https://github.com/Salesflare/TheMachine/pull/600), [#602](https://github.com/Salesflare/TheMachine/pull/602))
- Completed final steps now appear under Just done and send a Done notification ([#603](https://github.com/Salesflare/TheMachine/pull/603))
- The dashboard and how-it-works page now link to the iOS and Android apps ([#610](https://github.com/Salesflare/TheMachine/pull/610))
- Unfinished to-dos show Change how, and phone actions fit without awkward wrapping ([#606](https://github.com/Salesflare/TheMachine/pull/606), [#619](https://github.com/Salesflare/TheMachine/pull/619))
- The mascot blinks, hops, glances aside, and waves while the Machine works ([#617](https://github.com/Salesflare/TheMachine/pull/617))
- The empty People page explains when messages were reviewed but no people were found ([#608](https://github.com/Salesflare/TheMachine/pull/608))

**Improved**

- Card-free trials skip payment details during setup and show a quiet reminder in Account
- Setup restarts show Setting up instead of Offline, and the dashboard returns sooner ([#609](https://github.com/Salesflare/TheMachine/pull/609))
- The dashboard shows when ChatGPT or Claude is still connecting ([#605](https://github.com/Salesflare/TheMachine/pull/605))

**Fixed**

- Disconnecting one Machine no longer signs out the same Google account on other Machines ([#615](https://github.com/Salesflare/TheMachine/pull/615))
- Family matters in a work inbox are labeled Personal instead of Work ([#620](https://github.com/Salesflare/TheMachine/pull/620))
- Google sign-in works more reliably after Workspace reauthentication
- Reconnect clears sign-in warnings right away ([#616](https://github.com/Salesflare/TheMachine/pull/616))
- Talk live connects after ChatGPT sign-in
- Signup keeps the AI sign-in step visible until sign-in finishes
- Slack handoffs recognize the right teammate even when their name differs ([#601](https://github.com/Salesflare/TheMachine/pull/601))
- Older Android app browsers can now load the dashboard ([#598](https://github.com/Salesflare/TheMachine/pull/598))

### November 3, 2026

Released in [release-20261103-2245](https://github.com/Salesflare/TheMachine/releases/tag/release-20261103-2245).

**Added**

- Phone notifications show to-do details, offer actions, and clear when handled ([#590](https://github.com/Salesflare/TheMachine/pull/590), [#592](https://github.com/Salesflare/TheMachine/pull/592))
- Hosted account settings now live in the Machine dashboard ([#581](https://github.com/Salesflare/TheMachine/pull/581))
- To-dos can use their source messages across areas and switch email when stuck ([#591](https://github.com/Salesflare/TheMachine/pull/591))
- New Word documents are created privately during preparation; edits and sharing still need approval ([#586](https://github.com/Salesflare/TheMachine/pull/586))
- The phone app can connect to self-hosted Machines on their own HTTPS domain ([#564](https://github.com/Salesflare/TheMachine/pull/564))
- Self-hosted Linux Machines install signed updates automatically overnight ([#568](https://github.com/Salesflare/TheMachine/pull/568))
- Zoom meetings can connect through Maton ([#567](https://github.com/Salesflare/TheMachine/pull/567))

**Improved**

- Microphone, file sharing, and browser controls work in the phone app ([#565](https://github.com/Salesflare/TheMachine/pull/565))
- Hosted signup shows connection progress and opens the dashboard when setup finishes
- Subscription signup asks for the Machine address first and explains when a trial isn't available
- More eligible signups can start a trial without a payment card
- Talk keeps the latest messages and to-do controls in view ([#570](https://github.com/Salesflare/TheMachine/pull/570))
- Connection cards wrap cleanly, and calendars show event counts ([#589](https://github.com/Salesflare/TheMachine/pull/589))
- Reviews and to-do runs can read longer owner instructions and flag when text is cut off ([#588](https://github.com/Salesflare/TheMachine/pull/588))
- Fleet members see their self-hosted Machine as running on their computer

**Fixed**

- Follow-up to-dos no longer mistake their own sent messages or answered replies for new messages ([#584](https://github.com/Salesflare/TheMachine/pull/584))
- Android keyboard suggestions and autocorrect work in app fields ([#583](https://github.com/Salesflare/TheMachine/pull/583))
- Talk understands snooze times in your time zone and reads them back locally ([#580](https://github.com/Salesflare/TheMachine/pull/580))
- Outlook messages with unusual headers no longer prevent reviews from starting ([#579](https://github.com/Salesflare/TheMachine/pull/579))
- Hand-off works on phones, sends from the right mailbox, and keeps messages readable ([#566](https://github.com/Salesflare/TheMachine/pull/566))
- Hand-off menus work when asking for a review is the only option ([#576](https://github.com/Salesflare/TheMachine/pull/576))
- Promises heading matches the other to-do sections again ([#575](https://github.com/Salesflare/TheMachine/pull/575))
- Long hand-off messages stay inside their field and scroll there ([#574](https://github.com/Salesflare/TheMachine/pull/574))
- Self-hosted phone sign-in uses the Tailscale address that actually works ([#572](https://github.com/Salesflare/TheMachine/pull/572), [#563](https://github.com/Salesflare/TheMachine/pull/563))
- Self-hosted sign-in explains how to connect when the Machine has no address
- Calendar times fit their column with a 12-hour clock ([#562](https://github.com/Salesflare/TheMachine/pull/562))

### November 2, 2026

Released in [release-20261103-1214](https://github.com/Salesflare/TheMachine/releases/tag/release-20261103-1214).

**Added**

- A phone app opens your Machine, including self-hosted Machines, and receives notifications ([#529](https://github.com/Salesflare/TheMachine/pull/529), [#525](https://github.com/Salesflare/TheMachine/pull/525), [#534](https://github.com/Salesflare/TheMachine/pull/534))
- Start a hosted trial without a credit card
- Move to-dos between Personal and Work areas ([#506](https://github.com/Salesflare/TheMachine/pull/506), [#507](https://github.com/Salesflare/TheMachine/pull/507))
- Find Network contacts by phone number when there's a mutual reason ([#510](https://github.com/Salesflare/TheMachine/pull/510))
- Add The Machine to ChatGPT from its app directory ([#527](https://github.com/Salesflare/TheMachine/pull/527))
- New owners see prepared work and a brief greeting ([#524](https://github.com/Salesflare/TheMachine/pull/524))
- Passkeys make setup's second-factor step quicker
- Get a setup reminder email if setup is unfinished
- Setup hints appear after you handle your first to-do ([#520](https://github.com/Salesflare/TheMachine/pull/520), [#530](https://github.com/Salesflare/TheMachine/pull/530))
- Project reviews can require proof before marking a project complete ([#518](https://github.com/Salesflare/TheMachine/pull/518))

**Improved**

- Sign-up starts the Machine while you finish setup
- Sign-up is a guided, step-by-step flow
- The signup plan page is simpler and easier to scan
- Sign-in pages use a simpler, more welcoming card
- To-do menus are shorter, with common actions easier to find ([#533](https://github.com/Salesflare/TheMachine/pull/533))
- Looks-done to-dos now appear at the top of Done ([#536](https://github.com/Salesflare/TheMachine/pull/536))
- Connected AI apps appear once each, with controls under Change ([#535](https://github.com/Salesflare/TheMachine/pull/535))
- Account menus show only options available at each setup stage
- Account pages explain search and exports more clearly
- The pricing page and website closing message avoid repeated information
- Account dates use US order
- Needs you shows connection problems and a sign-in action for each account ([#539](https://github.com/Salesflare/TheMachine/pull/539))
- People show Network matches, and group labels fit on phones ([#509](https://github.com/Salesflare/TheMachine/pull/509))
- Company names display correctly instead of squashed email domains ([#540](https://github.com/Salesflare/TheMachine/pull/540))
- Coding-agent results are easier to read, with a shorter change-request button ([#547](https://github.com/Salesflare/TheMachine/pull/547), [#541](https://github.com/Salesflare/TheMachine/pull/541))

**Fixed**

- Settings saves AI agent changes again ([#511](https://github.com/Salesflare/TheMachine/pull/511))
- To-do cards keep link text when showing result files ([#503](https://github.com/Salesflare/TheMachine/pull/503))
- To-dos wait when the AI service is offline instead of showing a live timer ([#505](https://github.com/Salesflare/TheMachine/pull/505))
- The AI service retries after failed starts ([#504](https://github.com/Salesflare/TheMachine/pull/504))
- Learning decisions show to-do titles and clearer explanations ([#508](https://github.com/Salesflare/TheMachine/pull/508))

### November 1, 2026

Released in [release-20261101-2107](https://github.com/Salesflare/TheMachine/releases/tag/release-20261101-2107).

**Added**

- Coordinate meeting times with other Machine owners or share a booking link with anyone ([#479](https://github.com/Salesflare/TheMachine/pull/479), [#481](https://github.com/Salesflare/TheMachine/pull/481), [#485](https://github.com/Salesflare/TheMachine/pull/485))
- Hand off a work to-do by email with selected details and a link to join the work group ([#487](https://github.com/Salesflare/TheMachine/pull/487))
- Get a timely prompt to invite someone to your Family, with their details ready ([#483](https://github.com/Salesflare/TheMachine/pull/483))
- Ask Talk to recall details from earlier conversations ([#501](https://github.com/Salesflare/TheMachine/pull/501))
- Limit follow-up drafts to workdays ([#469](https://github.com/Salesflare/TheMachine/pull/469))
- Add The Machine to Claude from its connector directory in one click ([#500](https://github.com/Salesflare/TheMachine/pull/500), [#502](https://github.com/Salesflare/TheMachine/pull/502))

**Improved**

- Search messages from the dashboard or phone ([#468](https://github.com/Salesflare/TheMachine/pull/468))
- Talk finds people by phone number and shows their latest messages, open to-dos, and promises ([#475](https://github.com/Salesflare/TheMachine/pull/475), [#480](https://github.com/Salesflare/TheMachine/pull/480))
- The worth-it chart starts when the first to-do is decided and shows daily or weekly results ([#490](https://github.com/Salesflare/TheMachine/pull/490))
- People's titles and organizations display consistently across Talk and Graph ([#476](https://github.com/Salesflare/TheMachine/pull/476))
- Telegram and Slack messages no longer generate link previews automatically ([#496](https://github.com/Salesflare/TheMachine/pull/496), [#497](https://github.com/Salesflare/TheMachine/pull/497))
- Connected AI tools have clearer names and safety descriptions ([#477](https://github.com/Salesflare/TheMachine/pull/477))

**Fixed**

- Connected AI to-dos now appear immediately, including on weekends and without a matching account ([#495](https://github.com/Salesflare/TheMachine/pull/495), [#493](https://github.com/Salesflare/TheMachine/pull/493))
- Connecting an AI to a hosted Machine now completes reliably, even with longer sign-in details ([#494](https://github.com/Salesflare/TheMachine/pull/494))
- Salesflare email sync continues when an email has an unreadable date ([#467](https://github.com/Salesflare/TheMachine/pull/467))
- Calendar arrows no longer change weeks while typing or using modifier keys ([#492](https://github.com/Salesflare/TheMachine/pull/492))
- Paused reviews now say no to-dos will arrive yet ([#492](https://github.com/Salesflare/TheMachine/pull/492))

## October 2026

### October 31, 2026

Released in [release-20261031-2129](https://github.com/Salesflare/TheMachine/releases/tag/release-20261031-2129).

**Added**

- Create recurring to-dos that repeat on a schedule ([#449](https://github.com/Salesflare/TheMachine/pull/449))
- Connect other AIs to read information and create drafts with your permission ([#443](https://github.com/Salesflare/TheMachine/pull/443))
- Connect AIs through a shared or private address, and pair self-hosted Machines with one click ([#466](https://github.com/Salesflare/TheMachine/pull/466), [#453](https://github.com/Salesflare/TheMachine/pull/453), [#454](https://github.com/Salesflare/TheMachine/pull/454), [#461](https://github.com/Salesflare/TheMachine/pull/461))
- Connected AIs can update Graph records, with changes shown in Activity and available to undo ([#459](https://github.com/Salesflare/TheMachine/pull/459))
- Allow connected AIs to search and read messages with a switch for each connection ([#463](https://github.com/Salesflare/TheMachine/pull/463))
- See a history of what The Machine did, including refused or blocked actions ([#447](https://github.com/Salesflare/TheMachine/pull/447))
- See a sourced summary at the top of each person's Graph page ([#442](https://github.com/Salesflare/TheMachine/pull/442))
- Correct information from a to-do's chat, right where it came from ([#445](https://github.com/Salesflare/TheMachine/pull/445))
- Work Fleet learnings now guide every teammate's work drafts ([#441](https://github.com/Salesflare/TheMachine/pull/441))

**Improved**

- Talk reports whether a message was sent and matches its countdown to the real wait time ([#460](https://github.com/Salesflare/TheMachine/pull/460))
- Scheduled to-dos show the right delivery channel and clearer names for people known by email ([#458](https://github.com/Salesflare/TheMachine/pull/458))
- Connected AI activity entries show clearer details without repeating their titles ([#464](https://github.com/Salesflare/TheMachine/pull/464))
- Preparations now say what recent information is missing instead of guessing ([#439](https://github.com/Salesflare/TheMachine/pull/439))
- Saved facts can have types and end dates, so outdated details stop shaping responses ([#440](https://github.com/Salesflare/TheMachine/pull/440))
- Work can continue on a separately billed backup provider after usage limits are reached ([#452](https://github.com/Salesflare/TheMachine/pull/452))
- Shared Work Fleet updates can be withdrawn faster, even when sharing limits are reached ([#450](https://github.com/Salesflare/TheMachine/pull/450))
- The terms clarify responsibility for payments and other actions taken by The Machine

**Fixed**

- Slack messages among teammates stay off shared client boards and show names instead of IDs ([#444](https://github.com/Salesflare/TheMachine/pull/444), [#451](https://github.com/Salesflare/TheMachine/pull/451))
- Connecting an AI now works when completing the consent page on a phone ([#462](https://github.com/Salesflare/TheMachine/pull/462))

### October 30, 2026

Released in [release-20261030-1951](https://github.com/Salesflare/TheMachine/releases/tag/release-20261030-1951).

**Added**

- Create and edit Google Docs and Word files after reviewing changes ([#409](https://github.com/Salesflare/TheMachine/pull/409), [#438](https://github.com/Salesflare/TheMachine/pull/438))
- Ask a teammate or Family member to review a to-do before it goes out ([#431](https://github.com/Salesflare/TheMachine/pull/431))
- Connect Microsoft Word without connecting Outlook ([#427](https://github.com/Salesflare/TheMachine/pull/427), [#424](https://github.com/Salesflare/TheMachine/pull/424))
- Pause follow-ups by board or project without closing open to-dos ([#426](https://github.com/Salesflare/TheMachine/pull/426))
- Choose Fast replies for to-do chats ([#418](https://github.com/Salesflare/TheMachine/pull/418))
- Stop a to-do's browser run directly from the Browser pane ([#415](https://github.com/Salesflare/TheMachine/pull/415))
- See a to-do's live browser view in its chat ([#413](https://github.com/Salesflare/TheMachine/pull/413))
- Press N to create a new to-do ([#430](https://github.com/Salesflare/TheMachine/pull/430))
- Report a problem directly from Talk ([#411](https://github.com/Salesflare/TheMachine/pull/411))

**Improved**

- Connection cards explain what each service can access and when it can act ([#421](https://github.com/Salesflare/TheMachine/pull/421))
- Follow-up drafts now follow the writing guidance in a matching skill ([#419](https://github.com/Salesflare/TheMachine/pull/419))
- To-dos that propose a skill now offer a Create skill action ([#420](https://github.com/Salesflare/TheMachine/pull/420))
- Talk only sends what was spoken or selected ([#411](https://github.com/Salesflare/TheMachine/pull/411))
- Talk's Undo notice shows the recipient before a message is sent ([#411](https://github.com/Salesflare/TheMachine/pull/411), [#428](https://github.com/Salesflare/TheMachine/pull/428))
- Talk distinguishes starting a task from finishing it ([#411](https://github.com/Salesflare/TheMachine/pull/411))
- Connection sign-ins and other work stay responsive while the people graph updates ([#423](https://github.com/Salesflare/TheMachine/pull/423), [#425](https://github.com/Salesflare/TheMachine/pull/425))
- Sync retries temporary service and network failures before reporting them ([#433](https://github.com/Salesflare/TheMachine/pull/433), [#414](https://github.com/Salesflare/TheMachine/pull/414))
- Weekly recap choices appear in separate messages with clear buttons ([#434](https://github.com/Salesflare/TheMachine/pull/434))

**Fixed**

- Reviews no longer stall after a Machine has been running for days ([#435](https://github.com/Salesflare/TheMachine/pull/435))
- Talk recognizes spoken languages correctly and no longer discards valid replies ([#411](https://github.com/Salesflare/TheMachine/pull/411), [#436](https://github.com/Salesflare/TheMachine/pull/436))
- Email replies now stay in the original email thread ([#422](https://github.com/Salesflare/TheMachine/pull/422))
- Routine recurring meetings now appear on the calendar and in Talk ([#412](https://github.com/Salesflare/TheMachine/pull/412))
- Email replies hide quoted history in to-do chats and previews ([#410](https://github.com/Salesflare/TheMachine/pull/410))
- The Browser pane fits correctly after reconnecting while hidden ([#416](https://github.com/Salesflare/TheMachine/pull/416))
- An open to-do chat stays open when its to-do moves ([#417](https://github.com/Salesflare/TheMachine/pull/417))
- The project picker stays within the screen on phones ([#437](https://github.com/Salesflare/TheMachine/pull/437))
- Skill names with special characters display safely on the dashboard ([#408](https://github.com/Salesflare/TheMachine/pull/408))

### October 29, 2026

Released in [release-20261029-2243](https://github.com/Salesflare/TheMachine/releases/tag/release-20261029-2243).

**Added**

- Talk lets you speak with your Machine across to-dos and hear answers aloud ([#349](https://github.com/Salesflare/TheMachine/pull/349), [#371](https://github.com/Salesflare/TheMachine/pull/371), [#394](https://github.com/Salesflare/TheMachine/pull/394), [#395](https://github.com/Salesflare/TheMachine/pull/395), [#401](https://github.com/Salesflare/TheMachine/pull/401), [#402](https://github.com/Salesflare/TheMachine/pull/402), [#403](https://github.com/Salesflare/TheMachine/pull/403))
- Boards can schedule, review, and send follow-up messages when projects get no reply ([#352](https://github.com/Salesflare/TheMachine/pull/352), [#354](https://github.com/Salesflare/TheMachine/pull/354), [#356](https://github.com/Salesflare/TheMachine/pull/356), [#358](https://github.com/Salesflare/TheMachine/pull/358), [#359](https://github.com/Salesflare/TheMachine/pull/359), [#360](https://github.com/Salesflare/TheMachine/pull/360), [#362](https://github.com/Salesflare/TheMachine/pull/362), [#365](https://github.com/Salesflare/TheMachine/pull/365), [#369](https://github.com/Salesflare/TheMachine/pull/369), [#374](https://github.com/Salesflare/TheMachine/pull/374))
- Connect Google Meet with Google sign-in, without connecting Gmail ([#388](https://github.com/Salesflare/TheMachine/pull/388))
- Connect Codex with a sign-in code, right from the setup page ([#380](https://github.com/Salesflare/TheMachine/pull/380))
- Connect Trello and Intercom with sign-in instead of pasted credentials ([#386](https://github.com/Salesflare/TheMachine/pull/386))
- Meeting transcripts can be turned into notes by The Machine ([#370](https://github.com/Salesflare/TheMachine/pull/370))
- Telegram profile pictures now appear on people’s pages ([#367](https://github.com/Salesflare/TheMachine/pull/367))
- First-use tips explain how to change to-dos and approve drafts ([#373](https://github.com/Salesflare/TheMachine/pull/373))
- The Machine’s robot stickers show its moods in the app and demo ([#400](https://github.com/Salesflare/TheMachine/pull/400))
- The website now has a page about Telegram chats
- Source links on the How it works page now open their service pages

**Improved**

- To-dos are easier to scan, with titles first and extra details folded away ([#350](https://github.com/Salesflare/TheMachine/pull/350))
- To-dos that look done appear together in a folded group ([#378](https://github.com/Salesflare/TheMachine/pull/378))
- Preparing to-dos start sooner and fit better on phone screens ([#383](https://github.com/Salesflare/TheMachine/pull/383), [#398](https://github.com/Salesflare/TheMachine/pull/398))
- Meeting details, notes, and transcripts open together wherever a meeting appears ([#382](https://github.com/Salesflare/TheMachine/pull/382))
- Organization pages show logos when they’re available ([#381](https://github.com/Salesflare/TheMachine/pull/381), [#387](https://github.com/Salesflare/TheMachine/pull/387))
- People appear in the Work or Personal list that matches their type ([#384](https://github.com/Salesflare/TheMachine/pull/384))
- New Machines use lower AI thinking by default when supported ([#393](https://github.com/Salesflare/TheMachine/pull/393))
- Contact discovery is on by default at Standard security and off at Careful ([#361](https://github.com/Salesflare/TheMachine/pull/361))
- App and website copy uses clearer everyday language ([#392](https://github.com/Salesflare/TheMachine/pull/392), [#364](https://github.com/Salesflare/TheMachine/pull/364))
- Trello connections show the board name and card changes ([#397](https://github.com/Salesflare/TheMachine/pull/397))
- Follow-up drafts show full messages in one smooth-scrolling list ([#359](https://github.com/Salesflare/TheMachine/pull/359))
- Follow-up settings and status are easier to find ([#360](https://github.com/Salesflare/TheMachine/pull/360), [#374](https://github.com/Salesflare/TheMachine/pull/374))
- Follow-up emails are spaced out, with progress shown while they send ([#354](https://github.com/Salesflare/TheMachine/pull/354))
- The email send screen is easier to read on phones ([#355](https://github.com/Salesflare/TheMachine/pull/355))
- Waiting to-dos show clearer sign-in instructions and Telegram code delivery ([#351](https://github.com/Salesflare/TheMachine/pull/351), [#366](https://github.com/Salesflare/TheMachine/pull/366))
- Feedback lists explain where to-dos came from in plain language ([#391](https://github.com/Salesflare/TheMachine/pull/391))
- Website pricing and account pages use clearer plan and Machine wording

**Fixed**

- Finished to-dos keep their original titles ([#377](https://github.com/Salesflare/TheMachine/pull/377))
- To-dos tied to a specific time close automatically when appropriate ([#376](https://github.com/Salesflare/TheMachine/pull/376))
- Chat sources show names instead of raw handles ([#375](https://github.com/Salesflare/TheMachine/pull/375))
- LinkedIn sign-in pages no longer jump away while entering a code ([#389](https://github.com/Salesflare/TheMachine/pull/389))
- Closing the send panel no longer holds up updates; meeting notes load again ([#385](https://github.com/Salesflare/TheMachine/pull/385))
- Account buttons and sign-ins work in Chrome
- The website’s waiting-for-you email displays to-dos as a list with a clear dashboard button
- Trial reminders now reflect when the first real payment is due
- Starting a source again replaces its abandoned setup ([#353](https://github.com/Salesflare/TheMachine/pull/353))
- Unavailable sign-in options no longer open a broken page ([#357](https://github.com/Salesflare/TheMachine/pull/357))
- Replies proposing terms now get a prepared to-do ([#363](https://github.com/Salesflare/TheMachine/pull/363))
- To-dos waiting for your action no longer appear finished ([#346](https://github.com/Salesflare/TheMachine/pull/346))

### October 28, 2026

Released in [release-20261028-2339](https://github.com/Salesflare/TheMachine/releases/tag/release-20261028-2339).

**Added**

- Connect Telegram chats to read conversations and reply after approval ([#342](https://github.com/Salesflare/TheMachine/pull/342))
- Speak messages into to-dos, Help, and other message boxes for review before sending ([#338](https://github.com/Salesflare/TheMachine/pull/338))
- Use the dashboard offline, with changes and messages waiting to send ([#334](https://github.com/Salesflare/TheMachine/pull/334), [#337](https://github.com/Salesflare/TheMachine/pull/337))
- Group suggested sharing choices and share with selected teammates ([#333](https://github.com/Salesflare/TheMachine/pull/333))
- Calendar meetings show separate notes and transcripts from Zoom and Google Meet ([#317](https://github.com/Salesflare/TheMachine/pull/317), [#327](https://github.com/Salesflare/TheMachine/pull/327), [#319](https://github.com/Salesflare/TheMachine/pull/319), [#329](https://github.com/Salesflare/TheMachine/pull/329))
- Connect optional GBrain memory on self-hosted Machines ([#315](https://github.com/Salesflare/TheMachine/pull/315))
- Find connection details and setup steps on new website pages for each service
- Early adopter pricing is available for hosted plans, Work seats, and Family Fleets
- Share a link with a Microsoft 365 admin to request approval ([#326](https://github.com/Salesflare/TheMachine/pull/326))
- See a dashboard notice when a reported bug is fixed ([#322](https://github.com/Salesflare/TheMachine/pull/322))

**Improved**

- Bug reports send right away and confirm when they are submitted ([#330](https://github.com/Salesflare/TheMachine/pull/330))
- Model menus are easier to read and use on phones ([#316](https://github.com/Salesflare/TheMachine/pull/316), [#325](https://github.com/Salesflare/TheMachine/pull/325))
- Connections show when paused sources will read again ([#313](https://github.com/Salesflare/TheMachine/pull/313))
- The Connections badge counts only sources that need attention ([#312](https://github.com/Salesflare/TheMachine/pull/312))
- The dashboard’s all-clear message is shorter and shows when it last checked ([#311](https://github.com/Salesflare/TheMachine/pull/311))
- Resending an invite confirms it and extends the link’s validity
- Connections started from the dashboard return there with the result ([#321](https://github.com/Salesflare/TheMachine/pull/321))

**Fixed**

- Graph buttons and menus stay on screen on phones ([#348](https://github.com/Salesflare/TheMachine/pull/348))
- The app opens the updated dashboard after a restart or reload ([#328](https://github.com/Salesflare/TheMachine/pull/328))
- Opening the menu on a phone no longer moves the page ([#332](https://github.com/Salesflare/TheMachine/pull/332))
- People, Organizations, and Projects open even when empty ([#318](https://github.com/Salesflare/TheMachine/pull/318))
- Leaving a page quickly no longer moves keyboard focus unexpectedly ([#335](https://github.com/Salesflare/TheMachine/pull/335))
- First reviews look further for useful to-dos and retry after failures ([#341](https://github.com/Salesflare/TheMachine/pull/341), [#305](https://github.com/Salesflare/TheMachine/pull/305))
- Fleet sharing no longer shows an error after sharing succeeds ([#320](https://github.com/Salesflare/TheMachine/pull/320))
- Meeting rooms are no longer mistaken for people ([#308](https://github.com/Salesflare/TheMachine/pull/308), [#325](https://github.com/Salesflare/TheMachine/pull/325))
- Shared email and website hosts no longer show unrelated company profiles ([#324](https://github.com/Salesflare/TheMachine/pull/324))
- The sidebar scrolls as one column at every window height ([#314](https://github.com/Salesflare/TheMachine/pull/314))
- Shared Graph updates no longer resend items teammates already received ([#310](https://github.com/Salesflare/TheMachine/pull/310))
- A company’s X account is no longer labeled as another company ([#309](https://github.com/Salesflare/TheMachine/pull/309))
- Transcript lengths use clear time units in other languages ([#331](https://github.com/Salesflare/TheMachine/pull/331))
- Email footer addresses no longer turn into map links

### October 27, 2026

Released in [release-20261027-2340](https://github.com/Salesflare/TheMachine/releases/tag/release-20261027-2340).

**Added**

- Email drafts support bold, italics, lists, and links ([#304](https://github.com/Salesflare/TheMachine/pull/304))
- Connections offer simpler setup forms and sign-in without leaving the dashboard ([#296](https://github.com/Salesflare/TheMachine/pull/296), [#303](https://github.com/Salesflare/TheMachine/pull/303))
- Connect Stripe with sign-in and share it with a Work Fleet ([#288](https://github.com/Salesflare/TheMachine/pull/288))
- Word, OneDrive, and SharePoint documents show comments, mentions, and suggested edits ([#245](https://github.com/Salesflare/TheMachine/pull/245), [#281](https://github.com/Salesflare/TheMachine/pull/281))
- Run Codex jobs on your own computer instead of in the cloud ([#284](https://github.com/Salesflare/TheMachine/pull/284))
- Send email from verified aliases marked as yours ([#287](https://github.com/Salesflare/TheMachine/pull/287))
- Share a contact directly with a teammate, friend, or Family member ([#244](https://github.com/Salesflare/TheMachine/pull/244))
- Attach files when creating a to-do ([#262](https://github.com/Salesflare/TheMachine/pull/262))
- Attach files to chats and stop a running reply ([#240](https://github.com/Salesflare/TheMachine/pull/240))
- Choose push, Telegram, and email notifications by type, with a morning digest ([#236](https://github.com/Salesflare/TheMachine/pull/236), [#253](https://github.com/Salesflare/TheMachine/pull/253))
- Ask Help questions in the dashboard and report a bug from an answer ([#235](https://github.com/Salesflare/TheMachine/pull/235), [#250](https://github.com/Salesflare/TheMachine/pull/250))
- Choose whether learning votes are automatic, require approval, or are off ([#276](https://github.com/Salesflare/TheMachine/pull/276))
- Choose the model and thinking level for each chat ([#271](https://github.com/Salesflare/TheMachine/pull/271))
- Link to-dos to projects and see them on project pages ([#242](https://github.com/Salesflare/TheMachine/pull/242))
- Handle team brief requests in one place with clear sharing choices ([#269](https://github.com/Salesflare/TheMachine/pull/269), [#279](https://github.com/Salesflare/TheMachine/pull/279), [#285](https://github.com/Salesflare/TheMachine/pull/285))
- Teammates can receive an email when a handoff cannot reach them another way ([#277](https://github.com/Salesflare/TheMachine/pull/277), [#283](https://github.com/Salesflare/TheMachine/pull/283))
- Add another company domain so its people are recognized as colleagues ([#302](https://github.com/Salesflare/TheMachine/pull/302))
- Allow support access to settings and errors on self-hosted Machines ([#263](https://github.com/Salesflare/TheMachine/pull/263))
- The app and website are available in Dutch, French, German, Spanish, Italian, and Brazilian Portuguese ([#246](https://github.com/Salesflare/TheMachine/pull/246), [#248](https://github.com/Salesflare/TheMachine/pull/248))

**Improved**

- Address settings clearly distinguish personal addresses from shared team addresses ([#273](https://github.com/Salesflare/TheMachine/pull/273), [#302](https://github.com/Salesflare/TheMachine/pull/302))
- Project boards share filters with the project list ([#301](https://github.com/Salesflare/TheMachine/pull/301))
- Shared board cards show recent activity and offer Mine, Needs me, and All views ([#278](https://github.com/Salesflare/TheMachine/pull/278))
- Graph pages offer clearer filters, owner details, and inline editing ([#241](https://github.com/Salesflare/TheMachine/pull/241))
- Review and send opens with the draft ready to edit ([#267](https://github.com/Salesflare/TheMachine/pull/267))
- Handed-off to-dos clearly show who has them and offer check-in options ([#274](https://github.com/Salesflare/TheMachine/pull/274))
- To-do filters stay in sync across devices and show when the list is filtered ([#257](https://github.com/Salesflare/TheMachine/pull/257))
- The dashboard no longer reloads while someone is using it ([#256](https://github.com/Salesflare/TheMachine/pull/256))
- Help answers better match your question and the app's built-in features ([#254](https://github.com/Salesflare/TheMachine/pull/254))
- Help chat has a clearer message layout and typing indicator ([#249](https://github.com/Salesflare/TheMachine/pull/249))
- Connection cards show clearer sync progress and details ([#238](https://github.com/Salesflare/TheMachine/pull/238), [#265](https://github.com/Salesflare/TheMachine/pull/265))
- Connected Zoom and Intercom accounts keep the setup form out of the way
- The website has simpler menus and a language picker beside the theme switch
- Writing preferences update as soon as they are saved ([#280](https://github.com/Salesflare/TheMachine/pull/280))

**Fixed**

- The theme switch works consistently on the app and website ([#295](https://github.com/Salesflare/TheMachine/pull/295))
- Codex follow-ups stay in the same conversation and stop only after real activity ends ([#293](https://github.com/Salesflare/TheMachine/pull/293))
- Related search keeps working when an email contains unusually long text ([#292](https://github.com/Salesflare/TheMachine/pull/292))
- To-do pages load even when they include your own to-dos ([#260](https://github.com/Salesflare/TheMachine/pull/260))
- A to-do waiting for sign-in continues and updates after you sign in ([#259](https://github.com/Salesflare/TheMachine/pull/259))
- Ctrl or Command plus Enter sends a chat message instead of starting the to-do ([#255](https://github.com/Salesflare/TheMachine/pull/255))
- Intercom to-dos keep their conversation link and reply in Intercom ([#270](https://github.com/Salesflare/TheMachine/pull/270))
- Zoom sign-in works when you are already signed in to Zoom
- Completed promise to-dos no longer return as duplicates ([#237](https://github.com/Salesflare/TheMachine/pull/237))
- Browser and calendar views fit the window and stay in place ([#266](https://github.com/Salesflare/TheMachine/pull/266), [#264](https://github.com/Salesflare/TheMachine/pull/264), [#239](https://github.com/Salesflare/TheMachine/pull/239))
- The live demo loads correctly, closes dialogs, and supports contact sharing
- Bug reports are saved and sent later when the service is unavailable ([#261](https://github.com/Salesflare/TheMachine/pull/261))
- WhatsApp no longer shows empty system messages as conversations ([#233](https://github.com/Salesflare/TheMachine/pull/233))
- Setup shows when a sign-in is still being completed

### October 26, 2026

Released in [release-20261027-0316](https://github.com/Salesflare/TheMachine/releases/tag/release-20261027-0316).

**Added**

- The dashboard suggests useful connections and coding tools when relevant ([#227](https://github.com/Salesflare/TheMachine/pull/227))

**Improved**

- Setup now starts with email and calendar, with optional connections under Add more anytime
- Cards are now called to-dos throughout the app and website ([#229](https://github.com/Salesflare/TheMachine/pull/229))
- Background tasks use less model usage, leaving more for your own chats ([#226](https://github.com/Salesflare/TheMachine/pull/226))
- ChatGPT sign-ins now default to GPT-6.1 Sol

**Fixed**

- Shared work no longer echoes emails, duplicates facts, or bypasses privacy choices ([#230](https://github.com/Salesflare/TheMachine/pull/230))
- Region settings now save correctly ([#230](https://github.com/Salesflare/TheMachine/pull/230))
- Intercom and Zoom connections now finish signing in correctly
- WhatsApp setup shows a QR code first and keeps your account choice ([#227](https://github.com/Salesflare/TheMachine/pull/227))

### October 25, 2026

Released in [release-20261025-2241](https://github.com/Salesflare/TheMachine/releases/tag/release-20261025-2241).

**Added**

- Projects and organizations now link to each other in the Graph ([#221](https://github.com/Salesflare/TheMachine/pull/221))
- Set regional date and time formats, and new Machines start with the owner's region ([#217](https://github.com/Salesflare/TheMachine/pull/217), [#204](https://github.com/Salesflare/TheMachine/pull/204))
- Skill suggestions can update an existing skill instead of creating a duplicate ([#219](https://github.com/Salesflare/TheMachine/pull/219))
- Shared boards now include project timelines, meetings, and chats ([#200](https://github.com/Salesflare/TheMachine/pull/200), [#215](https://github.com/Salesflare/TheMachine/pull/215))
- Board sharing offers clear choices for private, selected people, or the whole team ([#207](https://github.com/Salesflare/TheMachine/pull/207))

**Improved**

- Sharing a board with the whole team completes much faster ([#220](https://github.com/Salesflare/TheMachine/pull/220))
- Automatic work and personal labels better reflect what contact information shows ([#216](https://github.com/Salesflare/TheMachine/pull/216))
- Desktop tabs wrap instead of disappearing when there's not enough room ([#218](https://github.com/Salesflare/TheMachine/pull/218))
- Action-needed notices now appear only in the sections where they belong ([#213](https://github.com/Salesflare/TheMachine/pull/213))
- Settings links to clearer guidance for managing a Machine ([#213](https://github.com/Salesflare/TheMachine/pull/213))
- Fleet connections show familiar service names, and sharing details wrap cleanly on phones ([#212](https://github.com/Salesflare/TheMachine/pull/212))
- Upcoming events are separated from other calendar items ([#207](https://github.com/Salesflare/TheMachine/pull/207))
- Phone send confirmations now open as a bottom sheet ([#210](https://github.com/Salesflare/TheMachine/pull/210))
- Checkboxes and radio buttons match the app's colors ([#209](https://github.com/Salesflare/TheMachine/pull/209))
- Offline status now appears across phone screens ([#211](https://github.com/Salesflare/TheMachine/pull/211))
- Chat handoff forms sit directly below the conversation ([#211](https://github.com/Salesflare/TheMachine/pull/211))

**Fixed**

- Usage limits no longer make a connected ChatGPT account appear signed out
- Shared project summaries no longer reveal information from withheld messages ([#205](https://github.com/Salesflare/TheMachine/pull/205))
- Manual skill edits are no longer overwritten during updates ([#222](https://github.com/Salesflare/TheMachine/pull/222))
- Phone notifications stay clear of buttons and appear reliably ([#222](https://github.com/Salesflare/TheMachine/pull/222), [#210](https://github.com/Salesflare/TheMachine/pull/210))
- Board tiles stay in place during refreshes and drags ([#208](https://github.com/Salesflare/TheMachine/pull/208))
- Phone project pages no longer jump after changing stages ([#214](https://github.com/Salesflare/TheMachine/pull/214))
- Calendar items stay within their day, even when titles are long ([#206](https://github.com/Salesflare/TheMachine/pull/206))
- The Graph refresh no longer closes the order menu ([#204](https://github.com/Salesflare/TheMachine/pull/204))
- Model choices show only connected providers and explain when a list fails
- Edit forms clear errors as soon as a field is corrected ([#209](https://github.com/Salesflare/TheMachine/pull/209))
- CSV import dialogs stay steady as previews load ([#211](https://github.com/Salesflare/TheMachine/pull/211))

### October 24, 2026

Released in [release-20261024-2154](https://github.com/Salesflare/TheMachine/releases/tag/release-20261024-2154).

**Added**

- Create and manage people, organizations, and projects directly in the Graph ([#158](https://github.com/Salesflare/TheMachine/pull/158), [#168](https://github.com/Salesflare/TheMachine/pull/168))
- Track sales pipelines, custom fields, and tags on boards and records ([#184](https://github.com/Salesflare/TheMachine/pull/184), [#185](https://github.com/Salesflare/TheMachine/pull/185))
- Filter, sort, and assign owners to people, organizations, and projects ([#181](https://github.com/Salesflare/TheMachine/pull/181))
- Import records from CSV with AI-assisted column matching and suggested fixes ([#181](https://github.com/Salesflare/TheMachine/pull/181), [#189](https://github.com/Salesflare/TheMachine/pull/189), [#190](https://github.com/Salesflare/TheMachine/pull/190))
- Review timelines with email, meetings, chats, cards, and project updates ([#171](https://github.com/Salesflare/TheMachine/pull/171), [#187](https://github.com/Salesflare/TheMachine/pull/187))
- Create and edit calendar events, invite guests, and find places while scheduling ([#144](https://github.com/Salesflare/TheMachine/pull/144), [#153](https://github.com/Salesflare/TheMachine/pull/153), [#166](https://github.com/Salesflare/TheMachine/pull/166), [#169](https://github.com/Salesflare/TheMachine/pull/169), [#177](https://github.com/Salesflare/TheMachine/pull/177))
- Choose Standard or Careful security for a Machine or Work Fleet ([#180](https://github.com/Salesflare/TheMachine/pull/180))
- Let Work Fleets securely share a team Graph across members' Machines ([#80](https://github.com/Salesflare/TheMachine/pull/80), [#156](https://github.com/Salesflare/TheMachine/pull/156))
- Sign in to a Work Fleet with a company Google or Microsoft account
- Sign in to Google, Microsoft, or Zoom from a paired self-hosted Machine ([#142](https://github.com/Salesflare/TheMachine/pull/142))
- Connect Intercom from a paired self-hosted Machine ([#94](https://github.com/Salesflare/TheMachine/pull/94))
- See WhatsApp profile pictures on people in the Graph ([#131](https://github.com/Salesflare/TheMachine/pull/131), [#137](https://github.com/Salesflare/TheMachine/pull/137), [#143](https://github.com/Salesflare/TheMachine/pull/143))
- Send general learnings to The Machine team only after approval ([#102](https://github.com/Salesflare/TheMachine/pull/102))
- New boards can find fitting projects across your full history ([#147](https://github.com/Salesflare/TheMachine/pull/147), [#165](https://github.com/Salesflare/TheMachine/pull/165))
- Add suggested projects in bulk or split bundles into separate projects ([#154](https://github.com/Salesflare/TheMachine/pull/154), [#174](https://github.com/Salesflare/TheMachine/pull/174))

**Improved**

- Calendar and Graph headers take less room on phones, and search stays below the top bar ([#201](https://github.com/Salesflare/TheMachine/pull/201))
- Calendar weeks open near the first meeting and fill more of the screen ([#114](https://github.com/Salesflare/TheMachine/pull/114), [#118](https://github.com/Salesflare/TheMachine/pull/118))
- Search from the top bar to find cards, Graph pages, and commands ([#103](https://github.com/Salesflare/TheMachine/pull/103))
- Long lists load a page at a time, with tabs and counts for Graph records ([#108](https://github.com/Salesflare/TheMachine/pull/108))
- The dashboard keeps its place during refreshes and loads more smoothly ([#155](https://github.com/Salesflare/TheMachine/pull/155), [#162](https://github.com/Salesflare/TheMachine/pull/162), [#163](https://github.com/Salesflare/TheMachine/pull/163))
- Card chat stays in place while the conversation scrolls on phones ([#179](https://github.com/Salesflare/TheMachine/pull/179))
- Person and organization pages have clearer details and a shared Edit action ([#120](https://github.com/Salesflare/TheMachine/pull/120))
- Organization names are easier to read when only a domain is available ([#112](https://github.com/Salesflare/TheMachine/pull/112), [#116](https://github.com/Salesflare/TheMachine/pull/116))
- People profiles include more details and photos from connected services ([#113](https://github.com/Salesflare/TheMachine/pull/113))
- Merge all currently listed possible duplicate people at once ([#111](https://github.com/Salesflare/TheMachine/pull/111))
- Board suggestions explain who and what supports a match ([#182](https://github.com/Salesflare/TheMachine/pull/182))
- Projects on boards are sorted with an explanation, and failed sorting is shown ([#132](https://github.com/Salesflare/TheMachine/pull/132))
- Handed-off cards stay in Later until a reply or deadline needs attention ([#193](https://github.com/Salesflare/TheMachine/pull/193))
- Redirect a pending handoff to someone else or take it back ([#196](https://github.com/Salesflare/TheMachine/pull/196), [#198](https://github.com/Salesflare/TheMachine/pull/198))
- Card chats show handoff replies and offer a retry when a handoff fails ([#188](https://github.com/Salesflare/TheMachine/pull/188))
- Open a task's browser page again when its tab has closed ([#194](https://github.com/Salesflare/TheMachine/pull/194))
- Cards show when a confirmed step is paused or stuck ([#115](https://github.com/Salesflare/TheMachine/pull/115), [#121](https://github.com/Salesflare/TheMachine/pull/121))
- Cards offer Done and planning options for steps only the owner can do ([#150](https://github.com/Salesflare/TheMachine/pull/150))
- Card chats show what a note taught, with options to edit or undo it ([#138](https://github.com/Salesflare/TheMachine/pull/138), [#141](https://github.com/Salesflare/TheMachine/pull/141))
- Snooze messages now match how the card will return ([#159](https://github.com/Salesflare/TheMachine/pull/159))
- Intercom connections show who replies are sent as, or that they only read ([#129](https://github.com/Salesflare/TheMachine/pull/129))
- The website, legal pages, and emails now use US English spelling ([#178](https://github.com/Salesflare/TheMachine/pull/178))

**Fixed**

- Overnight calendar events keep the correct date when edited ([#199](https://github.com/Salesflare/TheMachine/pull/199))
- Personal contacts and threads stay out of Work Fleet sharing ([#164](https://github.com/Salesflare/TheMachine/pull/164))
- Threads shared by name now appear in team Graph reviews ([#191](https://github.com/Salesflare/TheMachine/pull/191))
- Calendar locations show their local names and aren't repeated ([#169](https://github.com/Salesflare/TheMachine/pull/169), [#175](https://github.com/Salesflare/TheMachine/pull/175))
- People pages no longer include system or relay addresses as contacts ([#127](https://github.com/Salesflare/TheMachine/pull/127))
- Long labels in Connections no longer break inside words ([#129](https://github.com/Salesflare/TheMachine/pull/129), [#133](https://github.com/Salesflare/TheMachine/pull/133))
- Card chats no longer cause sideways scrolling from long notes ([#146](https://github.com/Salesflare/TheMachine/pull/146))
- A card's page title now matches the person, organization, or project shown ([#170](https://github.com/Salesflare/TheMachine/pull/170))

### October 23, 2026

Released in [release-20261023-2158](https://github.com/Salesflare/TheMachine/releases/tag/release-20261023-2158).

**Added**

- Calendar shows meetings and promises in agenda, week, and month views ([#61](https://github.com/Salesflare/TheMachine/pull/61), [#65](https://github.com/Salesflare/TheMachine/pull/65), [#71](https://github.com/Salesflare/TheMachine/pull/71), [#96](https://github.com/Salesflare/TheMachine/pull/96))
- Projects can be organized on customizable boards with suggested stages ([#72](https://github.com/Salesflare/TheMachine/pull/72), [#92](https://github.com/Salesflare/TheMachine/pull/92))
- Open card chats to follow conversations, review drafts, and see results ([#14](https://github.com/Salesflare/TheMachine/pull/14), [#18](https://github.com/Salesflare/TheMachine/pull/18), [#19](https://github.com/Salesflare/TheMachine/pull/19), [#20](https://github.com/Salesflare/TheMachine/pull/20), [#28](https://github.com/Salesflare/TheMachine/pull/28))
- Create cards in your own words, with optional dates and people ([#52](https://github.com/Salesflare/TheMachine/pull/52))
- Connect Intercom and reply to conversations from cards after approving a draft ([#58](https://github.com/Salesflare/TheMachine/pull/58), [#67](https://github.com/Salesflare/TheMachine/pull/67), [#73](https://github.com/Salesflare/TheMachine/pull/73))
- Zoom meeting summaries can fill in missing follow-up details ([#63](https://github.com/Salesflare/TheMachine/pull/63), [#97](https://github.com/Salesflare/TheMachine/pull/97))
- Promises have their own pages with details, status, and history ([#83](https://github.com/Salesflare/TheMachine/pull/83))
- View conversations as readable transcripts on people, project, and organization pages ([#35](https://github.com/Salesflare/TheMachine/pull/35))
- Open the Machine's browser in the dashboard on a computer ([#49](https://github.com/Salesflare/TheMachine/pull/49), [#21](https://github.com/Salesflare/TheMachine/pull/21), [#25](https://github.com/Salesflare/TheMachine/pull/25), [#57](https://github.com/Salesflare/TheMachine/pull/57))
- Search help articles and browse guides by topic ([#75](https://github.com/Salesflare/TheMachine/pull/75), [#99](https://github.com/Salesflare/TheMachine/pull/99))
- Get quiet reminders to install the app and turn on notifications ([#90](https://github.com/Salesflare/TheMachine/pull/90))
- Search cards, people, and projects with keyboard shortcuts ([#91](https://github.com/Salesflare/TheMachine/pull/91), [#100](https://github.com/Salesflare/TheMachine/pull/100))

**Improved**

- Dashboard navigation adapts to phones and computers, with browsable people, organizations, and projects ([#38](https://github.com/Salesflare/TheMachine/pull/38), [#44](https://github.com/Salesflare/TheMachine/pull/44), [#55](https://github.com/Salesflare/TheMachine/pull/55), [#66](https://github.com/Salesflare/TheMachine/pull/66), [#76](https://github.com/Salesflare/TheMachine/pull/76), [#95](https://github.com/Salesflare/TheMachine/pull/95))
- People pages show saved photos, job titles, locations, and professional profiles ([#70](https://github.com/Salesflare/TheMachine/pull/70), [#79](https://github.com/Salesflare/TheMachine/pull/79), [#87](https://github.com/Salesflare/TheMachine/pull/87), [#98](https://github.com/Salesflare/TheMachine/pull/98))
- The weekly recap puts urgent promises and the week ahead first ([#69](https://github.com/Salesflare/TheMachine/pull/69))
- Coding agent results now carry through to card summaries and follow-up work ([#39](https://github.com/Salesflare/TheMachine/pull/39), [#41](https://github.com/Salesflare/TheMachine/pull/41), [#42](https://github.com/Salesflare/TheMachine/pull/42), [#17](https://github.com/Salesflare/TheMachine/pull/17))
- Handoff cards show clearer check-in times and open directly from their rows ([#24](https://github.com/Salesflare/TheMachine/pull/24), [#31](https://github.com/Salesflare/TheMachine/pull/31), [#89](https://github.com/Salesflare/TheMachine/pull/89))
- Organization pages show logos when available ([#51](https://github.com/Salesflare/TheMachine/pull/51))
- Card titles written by the Machine stay current as situations change ([#50](https://github.com/Salesflare/TheMachine/pull/50))
- Final-step confirmations show exactly which files will be uploaded ([#53](https://github.com/Salesflare/TheMachine/pull/53))
- Saved sign-ins are easier to review and forget ([#29](https://github.com/Salesflare/TheMachine/pull/29))
- The website homepage better explains what the Machine does and what it costs
- The website's phone menu keeps Sign in and Get your Machine in view
- The website explains The Machine's AGPL-3.0 license
- The website's mascots blink occasionally ([#48](https://github.com/Salesflare/TheMachine/pull/48))
- Demo cards now show consistent, distinct conversations ([#56](https://github.com/Salesflare/TheMachine/pull/56))

**Fixed**

- Organization edits can now be saved easily on phones ([#81](https://github.com/Salesflare/TheMachine/pull/81))
- Long details on person and organization pages no longer get cut off on phones ([#93](https://github.com/Salesflare/TheMachine/pull/93))
- Other dashboard tabs scroll normally after opening a card chat ([#23](https://github.com/Salesflare/TheMachine/pull/23))
- Dashboard refreshes recover cleanly when the service restarts ([#22](https://github.com/Salesflare/TheMachine/pull/22))
- Card preparation can use an existing WhatsApp conversation when requested ([#101](https://github.com/Salesflare/TheMachine/pull/101))
- Invited newcomers stay on their invitation instead of seeing signup or payment pages
- ChatGPT sign-in now shows as connected as soon as it succeeds
- Hosted Stripe setup now accepts the account ID entered during connection
- Mail connections show a company name even when none was entered
- Setup clearly shows when the Machine is ready to open

### October 22, 2026

Released in [release-20261022-2138](https://github.com/Salesflare/TheMachine/releases/tag/release-20261022-2138).

**Added**

- Hand cards to Claude Code or Codex, with editable briefs and follow-ups ([#15](https://github.com/Salesflare/TheMachine/pull/15))
- Turn recurring task notes into skills you can review and create ([16ef3b5](https://github.com/Salesflare/TheMachine/commit/16ef3b515e), [#5](https://github.com/Salesflare/TheMachine/pull/5))
- Open a task's completed webpage in The Machine's browser ([9e07b7e](https://github.com/Salesflare/TheMachine/commit/9e07b7e407))
- Answer task questions with quick picks directly from the card ([740a205](https://github.com/Salesflare/TheMachine/commit/740a20588e), [397ee9b](https://github.com/Salesflare/TheMachine/commit/397ee9b353))
- Preview and edit chat replies before submitting them ([6e8a10a](https://github.com/Salesflare/TheMachine/commit/6e8a10af7d))
- See shared Fleet members in Graph, with their shared names ([1a52961](https://github.com/Salesflare/TheMachine/commit/1a52961852), [48e8a99](https://github.com/Salesflare/TheMachine/commit/48e8a995a8))
- Decline a Fleet handoff with an optional reason ([7c2c9e8](https://github.com/Salesflare/TheMachine/commit/7c2c9e8131))
- Set sharing rules that automatically answer matching Fleet requests ([fc64257](https://github.com/Salesflare/TheMachine/commit/fc64257e05))
- New hosted accounts get a seven-day free trial
- Add and manage passkeys separately for each device
- Setup shows first-card progress and turns on reviews when connections are ready
- Explore an interactive dashboard with made-up data on the website
- Compare The Machine with other assistants on new website pages
- The website explains how WhatsApp connects to The Machine
- Settings are organized into tabs, with an account link when available ([cc7def3](https://github.com/Salesflare/TheMachine/commit/cc7def3ef0), [19039e1](https://github.com/Salesflare/TheMachine/commit/19039e1b1a))
- The browser viewer explains what a task is doing and when it needs a sign-in ([5f8385e](https://github.com/Salesflare/TheMachine/commit/5f8385ecef))
- Website signup explains Google sign-in and shows prices in your chosen currency

**Improved**

- Writing suggestions learn your style for each channel and keep your own edits ([#6](https://github.com/Salesflare/TheMachine/pull/6), [92e9e1c](https://github.com/Salesflare/TheMachine/commit/92e9e1c515), [#9](https://github.com/Salesflare/TheMachine/pull/9), [9255a7e](https://github.com/Salesflare/TheMachine/commit/9255a7e881))
- Drafts follow your channel-specific style and use relevant notes and examples ([fa8fcf7](https://github.com/Salesflare/TheMachine/commit/fa8fcf7528))
- Find my skills searches the selected account and shows progress for each source ([#8](https://github.com/Salesflare/TheMachine/pull/8), [982d253](https://github.com/Salesflare/TheMachine/commit/982d253e5b))
- The first review reaches newer mail sooner, then continues with a full review ([#12](https://github.com/Salesflare/TheMachine/pull/12))
- Graph can show where someone works when a source states it ([#10](https://github.com/Salesflare/TheMachine/pull/10))
- Links in cards display clearly, and handoff drafts keep links readable ([9b04144](https://github.com/Salesflare/TheMachine/commit/9b0414485e), [e96e44a](https://github.com/Salesflare/TheMachine/commit/e96e44a822))
- Cards show one clear status and distinguish answered tasks from completed work ([b6f418b](https://github.com/Salesflare/TheMachine/commit/b6f418ba93), [4fc3a7a](https://github.com/Salesflare/TheMachine/commit/4fc3a7a483), [566fe3b](https://github.com/Salesflare/TheMachine/commit/566fe3bda1), [6e8a10a](https://github.com/Salesflare/TheMachine/commit/6e8a10af7d))
- Cards explain when an outside service fails and retrying needs no action ([b25c7fb](https://github.com/Salesflare/TheMachine/commit/b25c7fb31d))
- The website's security page uses clearer promises and explains its security checks
- The homepage explains the product more clearly and adds interactive examples
- The Network page gives clearer previews of Work, Family, and Friends features ([b6aef8b](https://github.com/Salesflare/TheMachine/commit/b6aef8bcfc), [0bf6819](https://github.com/Salesflare/TheMachine/commit/0bf6819c97))
- The website explains what the first day and hosted plan include
- A sign-in makes its provider's model usable when the current model cannot run ([#13](https://github.com/Salesflare/TheMachine/pull/13))

**Fixed**

- Editing a reopened card's draft works after an earlier reply was sent ([f0e60d8](https://github.com/Salesflare/TheMachine/commit/f0e60d83bf))
- Refreshing the dashboard no longer closes the open More menu ([f057070](https://github.com/Salesflare/TheMachine/commit/f057070720))
- A wrong export passphrase is no longer mistaken for a damaged file ([f057070](https://github.com/Salesflare/TheMachine/commit/f057070720))
- The open-source page now fits on phone screens

### October 21, 2026

Released in [release-20261021-2150](https://github.com/Salesflare/TheMachine/releases/tag/release-20261021-2150).

**Added**

- Connect Outlook mail and calendars to The Machine ([50c1b3b](https://github.com/Salesflare/TheMachine/commit/50c1b3bee1), [fa9a493](https://github.com/Salesflare/TheMachine/commit/fa9a493b7f))
- Sign in with a passkey instead of a code
- Import skills from Claude, ChatGPT, or your computer ([a34885f](https://github.com/Salesflare/TheMachine/commit/a34885f8ce), [4974477](https://github.com/Salesflare/TheMachine/commit/4974477abf))
- Browse installed skills and search for new ones ([a259390](https://github.com/Salesflare/TheMachine/commit/a259390f1f), [901b195](https://github.com/Salesflare/TheMachine/commit/901b195796), [f99c562](https://github.com/Salesflare/TheMachine/commit/f99c562c95), [e819f18](https://github.com/Salesflare/TheMachine/commit/e819f18bee))
- Give each Fleet its own billing account and payment details ([99369cf](https://github.com/Salesflare/TheMachine/commit/99369cf9bf))
- Remove a Work Fleet's work accounts and data while keeping personal sources ([3dcece5](https://github.com/Salesflare/TheMachine/commit/3dcece5332), [cc058b1](https://github.com/Salesflare/TheMachine/commit/cc058b15f6))
- Hand off tasks to a teammate's Machine for them to review ([d9eb9f4](https://github.com/Salesflare/TheMachine/commit/d9eb9f48c3))
- Keep updates about the same matter on one card ([ee28349](https://github.com/Salesflare/TheMachine/commit/ee28349acc))
- Preview a preparing card's browser activity and read its email ahead ([13697ee](https://github.com/Salesflare/TheMachine/commit/13697eeb4f), [2419587](https://github.com/Salesflare/TheMachine/commit/24195876b5))
- Encrypt message contents and saved email attachments on your Machine ([fe84922](https://github.com/Salesflare/TheMachine/commit/fe8492289a), [a43f2ba](https://github.com/Salesflare/TheMachine/commit/a43f2ba607), [d3b4d72](https://github.com/Salesflare/TheMachine/commit/d3b4d72fbd), [5f1d2a3](https://github.com/Salesflare/TheMachine/commit/5f1d2a379a), [e6634c3](https://github.com/Salesflare/TheMachine/commit/e6634c363a), [d317084](https://github.com/Salesflare/TheMachine/commit/d31708434d), [d99cf32](https://github.com/Salesflare/TheMachine/commit/d99cf326a8))
- Encrypt messages between Machines end to end ([d8808fe](https://github.com/Salesflare/TheMachine/commit/d8808fe0eb))
- Run The Machine on macOS or try the Windows beta ([862521c](https://github.com/Salesflare/TheMachine/commit/862521ce50))
- Import and edit email signatures in Settings ([ebfad8e](https://github.com/Salesflare/TheMachine/commit/ebfad8e333), [fa9a493](https://github.com/Salesflare/TheMachine/commit/fa9a493b7f))

**Improved**

- Add, reconnect, or disconnect sources from the dashboard ([d23e756](https://github.com/Salesflare/TheMachine/commit/d23e7560d8), [13697ee](https://github.com/Salesflare/TheMachine/commit/13697eeb4f))
- Choose one sharing rule for friends, with exceptions for individuals ([906f194](https://github.com/Salesflare/TheMachine/commit/906f194c30))
- Find people through connected email and calendar addresses ([b3a2eab](https://github.com/Salesflare/TheMachine/commit/b3a2eabd50))
- Check for people you know daily and soon after meeting someone new ([4496191](https://github.com/Salesflare/TheMachine/commit/4496191425))
- See what each source brings before connecting it ([ea46858](https://github.com/Salesflare/TheMachine/commit/ea46858eb4))
- Review the most active Slack conversations first during the initial import ([a4a386a](https://github.com/Salesflare/TheMachine/commit/a4a386a3da), [40d1b98](https://github.com/Salesflare/TheMachine/commit/40d1b9890f))
- Start the first review as soon as a new mailbox finishes importing ([5391376](https://github.com/Salesflare/TheMachine/commit/539137642d))
- Keep promise cards waiting until reviews are turned on ([e5d4972](https://github.com/Salesflare/TheMachine/commit/e5d4972b9c))
- Show only unanswered messages that need the team's attention in Fleet briefs ([2b5ac45](https://github.com/Salesflare/TheMachine/commit/2b5ac45215))
- Stop suggesting people who already share a Fleet with you ([f00f3d6](https://github.com/Salesflare/TheMachine/commit/f00f3d66b0))
- Sign in to LinkedIn or X and continue setup automatically ([a4dfb65](https://github.com/Salesflare/TheMachine/commit/a4dfb656ca))
- Explain which kind of sign-in code a page needs ([41cd2c8](https://github.com/Salesflare/TheMachine/commit/41cd2c8506), [2419587](https://github.com/Salesflare/TheMachine/commit/24195876b5))
- See Claude plan models without changing your main model ([26c1852](https://github.com/Salesflare/TheMachine/commit/26c18528a7), [4ca55ac](https://github.com/Salesflare/TheMachine/commit/4ca55ac746))
- Use clear, consistent tabs and calmer styling across the app and website ([f05b7f3](https://github.com/Salesflare/TheMachine/commit/f05b7f3c89), [d8c328a](https://github.com/Salesflare/TheMachine/commit/d8c328ab54), [165f05c](https://github.com/Salesflare/TheMachine/commit/165f05c8ba))
- See source setup in clear tiles that fit phone screens
- See a clearer security page explaining how your data is protected
- See plan prices clearly, with VAT added where it applies
- Keep mail sign-in details on your Machine, not the hosting service ([c8badfc](https://github.com/Salesflare/TheMachine/commit/c8badfcfef))

**Fixed**

- Connections can reconnect expired accounts, and adding a source works again ([d23e756](https://github.com/Salesflare/TheMachine/commit/d23e7560d8))
- Friend request buttons now show whether a request was accepted or declined ([5cefd21](https://github.com/Salesflare/TheMachine/commit/5cefd21cd0))
- Sign out now returns to the website and ends the browser session ([8ee1fb5](https://github.com/Salesflare/TheMachine/commit/8ee1fb5412))
- Press Ctrl+Enter to submit a filled form ([bf2b8fd](https://github.com/Salesflare/TheMachine/commit/bf2b8fdb2f))
- A newly connected Outlook account retries while Microsoft finishes granting access ([7ee856d](https://github.com/Salesflare/TheMachine/commit/7ee856debc))

### October 20, 2026

Released in [release-20261021-1818](https://github.com/Salesflare/TheMachine/releases/tag/release-20261021-1818).

**Added**

- Connect Shortcut as a source ([#2](https://github.com/Salesflare/TheMachine/pull/2))
- Create, approve, and share skills with other Machines ([f24a0f0](https://github.com/Salesflare/TheMachine/commit/f24a0f0e9a))
- Find people you know through private contact discovery and connection suggestions ([4ce0bed](https://github.com/Salesflare/TheMachine/commit/4ce0bed27d))
- Coordinate availability, to-dos, and plans with family for free ([f5edfcd](https://github.com/Salesflare/TheMachine/commit/f5edfcd473))
- Add friends by username and let your Machines help each other ([3081fe5](https://github.com/Salesflare/TheMachine/commit/3081fe5285))
- Ask teammates for a warm introduction to someone they know ([bf3975c](https://github.com/Salesflare/TheMachine/commit/bf3975ca8c), [9c30787](https://github.com/Salesflare/TheMachine/commit/9c30787c6b))
- Hand off work cards to teammates with a summary to review ([fa05c25](https://github.com/Salesflare/TheMachine/commit/fa05c251fd), [319c896](https://github.com/Salesflare/TheMachine/commit/319c896f75))
- Split meeting follow-ups among teammates to avoid duplicate work ([5a41d52](https://github.com/Salesflare/TheMachine/commit/5a41d52cb4))
- Ask a Work Fleet a question and review each teammate's answer ([6b16c8f](https://github.com/Salesflare/TheMachine/commit/6b16c8f411))
- Get a ranked team brief of unanswered messages, shared meetings, and quiet accounts ([58b1e0e](https://github.com/Salesflare/TheMachine/commit/58b1e0e4ee), [1e6eade](https://github.com/Salesflare/TheMachine/commit/1e6eade071))
- Share a task with someone outside the Network through a private link
- Search for related messages by meaning on hosted servers
- New installs can automatically preview recent activity without changing anything ([4cc40d4](https://github.com/Salesflare/TheMachine/commit/4cc40d4aa1), [0bf4616](https://github.com/Salesflare/TheMachine/commit/0bf4616126))
- View and control work hours in Settings ([817a2cd](https://github.com/Salesflare/TheMachine/commit/817a2cd056), [a4dc19a](https://github.com/Salesflare/TheMachine/commit/a4dc19a78a))
- See which model is active and when its usage limits reset ([d7c778e](https://github.com/Salesflare/TheMachine/commit/d7c778e80d))
- View a live browser window from the dashboard, including on a phone ([16d96f0](https://github.com/Salesflare/TheMachine/commit/16d96f0855), [f0954bc](https://github.com/Salesflare/TheMachine/commit/f0954bc699))
- Review and send message drafts from Telegram ([c50353d](https://github.com/Salesflare/TheMachine/commit/c50353deb3))
- Manage account billing and cancel a subscription from the account page

**Improved**

- Set sharing rules for each question type, with exceptions for individual teammates ([bc4edcc](https://github.com/Salesflare/TheMachine/commit/bc4edcc1ea), [a1e5562](https://github.com/Salesflare/TheMachine/commit/a1e5562a86), [73e7c09](https://github.com/Salesflare/TheMachine/commit/73e7c09284), [8e1c883](https://github.com/Salesflare/TheMachine/commit/8e1c883b03))
- Manage several Work Fleets separately, each with its own members and rules ([6bd0762](https://github.com/Salesflare/TheMachine/commit/6bd0762ad1))
- Fleet requests appear as actionable cards under Suggestions ([ab4c888](https://github.com/Salesflare/TheMachine/commit/ab4c888e2c), [714b4eb](https://github.com/Salesflare/TheMachine/commit/714b4eb916))
- Fleet pages are easier to navigate and fit better on phones ([e70086b](https://github.com/Salesflare/TheMachine/commit/e70086bbce), [465528d](https://github.com/Salesflare/TheMachine/commit/465528db42), [b2ec0f1](https://github.com/Salesflare/TheMachine/commit/b2ec0f1fa5))
- The Network now encrypts questions and answers between Machines ([46795ff](https://github.com/Salesflare/TheMachine/commit/46795ffe00))
- Export files without keys open on Windows, macOS, and Linux ([cadf8d9](https://github.com/Salesflare/TheMachine/commit/cadf8d93c2))
- Fleet setup and account pages explain who pays and show seat prices
- The homepage introduces Work and Family Fleets and shows their prices
- Setup can finish without Telegram, and completed steps stay up to date
- Sign-in prompts open the right website and continue the waiting task automatically ([d55f69e](https://github.com/Salesflare/TheMachine/commit/d55f69ef0e), [9725a82](https://github.com/Salesflare/TheMachine/commit/9725a824bd), [0d4a086](https://github.com/Salesflare/TheMachine/commit/0d4a086c03))
- Add several Fleet invite addresses at once
- The Network is free for friends and family coordination

**Fixed**

- Dashboard graphs, sign-in guidance, and the copy-command button are back ([9720248](https://github.com/Salesflare/TheMachine/commit/97202489c3))
- The Fleet view returns after disconnecting and reconnecting ([8d18eab](https://github.com/Salesflare/TheMachine/commit/8d18eab32c))
- Interrupted tasks resume without using up a retry ([8afdd49](https://github.com/Salesflare/TheMachine/commit/8afdd49447))
- LinkedIn and X pages open correctly when read ([5c5a1f1](https://github.com/Salesflare/TheMachine/commit/5c5a1f13eb))
- Sign-in no longer gets stuck looking for a closed browser tab ([d55f69e](https://github.com/Salesflare/TheMachine/commit/d55f69ef0e))

### October 19, 2026

Released in [release-20261021-1818](https://github.com/Salesflare/TheMachine/releases/tag/release-20261021-1818).

**Added**

- Trello brings board cards, comments, and activity into your sources ([#1](https://github.com/Salesflare/TheMachine/pull/1))
- Sign in to LinkedIn or X from a dashboard dialog ([c287a3b](https://github.com/Salesflare/TheMachine/commit/c287a3bae9), [ac439ec](https://github.com/Salesflare/TheMachine/commit/ac439ec3aa))
- Connect WhatsApp from Setup with a QR code or pairing code
- Review and approve WhatsApp replies before they are sent ([8a0168f](https://github.com/Salesflare/TheMachine/commit/8a0168f420))
- Choose a main model, add fallbacks, or connect a custom model provider
- Check model usage limits and reset times from the dashboard ([7a8d02d](https://github.com/Salesflare/TheMachine/commit/7a8d02d41d))
- Move a complete assistant setup to another computer with export and import ([b2c1b74](https://github.com/Salesflare/TheMachine/commit/b2c1b74921), [c2d5f9a](https://github.com/Salesflare/TheMachine/commit/c2d5f9a163))
- Choose a personal address for your hosted assistant
- Choose a larger server plan with more memory
- Pair an Android phone to forward notifications to your assistant ([0095c10](https://github.com/Salesflare/TheMachine/commit/0095c107b8))
- Use light mode on The Machine’s website and dashboard
- Open a task’s browser from its card, including when it needs your help ([a76957d](https://github.com/Salesflare/TheMachine/commit/a76957d558))
- Give each LinkedIn or X account its own browser ([2677052](https://github.com/Salesflare/TheMachine/commit/2677052715))
- Edit an organization’s details or flag a mistaken company match ([4a44b3a](https://github.com/Salesflare/TheMachine/commit/4a44b3a368))
- Hide email warm-up traffic from the organization graph ([c2dbafc](https://github.com/Salesflare/TheMachine/commit/c2dbafce90))
- Confirm all listed roles with one action ([0b7df81](https://github.com/Salesflare/TheMachine/commit/0b7df81811))
- Send support a report with optional, scrubbed diagnostics ([79747d1](https://github.com/Salesflare/TheMachine/commit/79747d1ad0))
- Try a sample task and explore how The Machine works on the homepage
- Answer questions during a custom connector build and retry failed builds
- Choose a Tailscale exit node or your own proxy for the server’s browser
- Skip Telegram during setup and use the dashboard app instead

**Improved**

- The dashboard highlights setup steps and connection issues that need your attention ([607b6a8](https://github.com/Salesflare/TheMachine/commit/607b6a878c))
- Setup shows when each source last read and keeps details available while the server is offline
- Slack reads conversations before catching up on thread replies ([1cf5622](https://github.com/Salesflare/TheMachine/commit/1cf5622367))
- Organization reviews include people’s roles and projects, and revisit changes sooner ([a6a7ece](https://github.com/Salesflare/TheMachine/commit/a6a7ecedbc), [9bcfd94](https://github.com/Salesflare/TheMachine/commit/9bcfd947a5))
- Setup makes browser connection choices clearer and explains when actions are waiting
- Hosted servers install security updates automatically
- The phone menu opens over the page instead of shifting it down
- The homepage explains how data is protected and how to export or erase a setup

**Fixed**

- LinkedIn and X reads work more reliably on slow or busy servers, with clear sign-in notices ([6879799](https://github.com/Salesflare/TheMachine/commit/68797996b9), [d1dba59](https://github.com/Salesflare/TheMachine/commit/d1dba597fb), [d3a39d1](https://github.com/Salesflare/TheMachine/commit/d3a39d162f))
- Undoing Done no longer restarts a blocked task preparation ([e079ec8](https://github.com/Salesflare/TheMachine/commit/e079ec88ab))
- Tasks can send from the matching Gmail account ([55b33f4](https://github.com/Salesflare/TheMachine/commit/55b33f4033))
- WhatsApp sending works when its command setting is left blank ([4409b8a](https://github.com/Salesflare/TheMachine/commit/4409b8a11e))
- A task waiting on a browser keeps its Open the browser button ([4c85f99](https://github.com/Salesflare/TheMachine/commit/4c85f991b3))
- New connections and model changes appear as soon as they finish
- Long organization names no longer squeeze title buttons ([8fcfb60](https://github.com/Salesflare/TheMachine/commit/8fcfb60e15))
- The dashboard keeps the last known model sign-in after a server restart

### October 18, 2026

Released in [release-20261021-1818](https://github.com/Salesflare/TheMachine/releases/tag/release-20261021-1818).

**Added**

- Connect Gmail and Calendar through the hosted service ([f0ecd30](https://github.com/Salesflare/TheMachine/commit/f0ecd30b3e))
- Start a hosted Machine with Google sign-in and subscription checkout
- View company details gathered from organization domains ([47e51a8](https://github.com/Salesflare/TheMachine/commit/47e51a8baa))
- Review message evidence for people’s roles and correct it for future reviews ([0a52006](https://github.com/Salesflare/TheMachine/commit/0a52006742), [6830d72](https://github.com/Salesflare/TheMachine/commit/6830d7276a), [ae3b831](https://github.com/Salesflare/TheMachine/commit/ae3b83116e), [60cd613](https://github.com/Salesflare/TheMachine/commit/60cd61342e), [57673e9](https://github.com/Salesflare/TheMachine/commit/57673e994f), [31985e2](https://github.com/Salesflare/TheMachine/commit/31985e2f6b), [5468f2c](https://github.com/Salesflare/TheMachine/commit/5468f2cb4c), [70a2a7d](https://github.com/Salesflare/TheMachine/commit/70a2a7d3fc))
- Rename people, organizations, and projects in the Graph tab ([60cd613](https://github.com/Salesflare/TheMachine/commit/60cd61342e))
- See open promises, cards, and related facts for people and projects ([1715d12](https://github.com/Salesflare/TheMachine/commit/1715d12bd8))
- Set up OpenClaw with guided steps when it’s missing or not yet configured ([c05bc0f](https://github.com/Salesflare/TheMachine/commit/c05bc0f467), [e53c8ec](https://github.com/Salesflare/TheMachine/commit/e53c8ec1a6))
- Choose from available models during setup
- Enroll in two-factor authentication by tapping a link on your phone

**Improved**

- Reviews better understand promises from conversation context ([70a2a7d](https://github.com/Salesflare/TheMachine/commit/70a2a7d3fc))
- People’s names no longer include extra labels or credentials ([3782db6](https://github.com/Salesflare/TheMachine/commit/3782db610c), [901e9a9](https://github.com/Salesflare/TheMachine/commit/901e9a9a3f))
- Setup page actions, labels, and navigation are easier to scan
- Choose your time zone from a region-grouped list
- New hosted machines are ready sooner after signup

**Fixed**

- Reviews recover when a run ends unexpectedly ([aa8e0e5](https://github.com/Salesflare/TheMachine/commit/aa8e0e5a6a))
- RSS sources no longer show successful updates as failed ([dcf331b](https://github.com/Salesflare/TheMachine/commit/dcf331b4fd))
- Paused machines come back online after resuming
- Checkout terms now link to The Machine’s terms
- Gmail and Calendar wait until the mail client is configured
- Promise and Graph edits work more reliably on phones ([e11c5b9](https://github.com/Salesflare/TheMachine/commit/e11c5b976a))

### October 17, 2026

Released in [release-20261021-1818](https://github.com/Salesflare/TheMachine/releases/tag/release-20261021-1818).

**Added**

- Reviews now track implied promises and show follow-ups in the dashboard ([2facf8d](https://github.com/Salesflare/TheMachine/commit/2facf8d0a2), [361e73a](https://github.com/Salesflare/TheMachine/commit/361e73a627))
- The Machine can fix its own errors, with fixes available to undo ([c91d5e0](https://github.com/Salesflare/TheMachine/commit/c91d5e0be4), [b1c9853](https://github.com/Salesflare/TheMachine/commit/b1c9853303), [d9ee44f](https://github.com/Salesflare/TheMachine/commit/d9ee44f7b9))
- Prepared forms, payments, and bookings can be completed with one final confirmation ([71835b7](https://github.com/Salesflare/TheMachine/commit/71835b75f3), [4d55f3c](https://github.com/Salesflare/TheMachine/commit/4d55f3c3af))
- Draft a writing profile from your messages, with a distinct voice for each channel ([1189100](https://github.com/Salesflare/TheMachine/commit/1189100f1f), [38d7b7e](https://github.com/Salesflare/TheMachine/commit/38d7b7ed29), [ae4cd34](https://github.com/Salesflare/TheMachine/commit/ae4cd3409f))
- New installations can access the dashboard without a custom domain ([59cc832](https://github.com/Salesflare/TheMachine/commit/59cc83223f))
- Pokes offer a mini game and more varied replies, without repeating jokes ([8b74b28](https://github.com/Salesflare/TheMachine/commit/8b74b28b55), [ae9d420](https://github.com/Salesflare/TheMachine/commit/ae9d420564), [6a95e21](https://github.com/Salesflare/TheMachine/commit/6a95e2107e), [1147af6](https://github.com/Salesflare/TheMachine/commit/1147af635b), [008f7ae](https://github.com/Salesflare/TheMachine/commit/008f7ae911))

**Improved**

- Setup now guides different account types and supports multiple accounts per service ([54a3e7f](https://github.com/Salesflare/TheMachine/commit/54a3e7fa42), [b8f7be0](https://github.com/Salesflare/TheMachine/commit/b8f7be0c90), [48c7e91](https://github.com/Salesflare/TheMachine/commit/48c7e914a2))
- Feedback now shows more detail about learned facts and decisions ([f34bb1d](https://github.com/Salesflare/TheMachine/commit/f34bb1d919))
- Setup asks before skipping phone notifications from apps already connected ([ea67600](https://github.com/Salesflare/TheMachine/commit/ea676001e7))
- Routine phone alerts and unchanged calendar blocks are filtered out ([dbe8eee](https://github.com/Salesflare/TheMachine/commit/dbe8eee7fa))
- Get started steps are shorter and easier to follow ([aebc7d0](https://github.com/Salesflare/TheMachine/commit/aebc7d0c82), [0ca8079](https://github.com/Salesflare/TheMachine/commit/0ca80797e1))

**Fixed**

- Account setup no longer fails when the shared browser is busy or a service is unavailable ([bf99504](https://github.com/Salesflare/TheMachine/commit/bf995041ae))

### October 16, 2026

Released in [release-20261021-1818](https://github.com/Salesflare/TheMachine/releases/tag/release-20261021-1818).

**Added**

- Explore people, organizations, and projects in a living graph across connected accounts ([5c2b9ad](https://github.com/Salesflare/TheMachine/commit/5c2b9ad1c3), [eb0e9a5](https://github.com/Salesflare/TheMachine/commit/eb0e9a5215), [048cfd7](https://github.com/Salesflare/TheMachine/commit/048cfd7219))
- Search events across all accounts by words or meaning ([a93c4c0](https://github.com/Salesflare/TheMachine/commit/a93c4c0c93), [8cf064e](https://github.com/Salesflare/TheMachine/commit/8cf064e1f9), [9c935f3](https://github.com/Salesflare/TheMachine/commit/9c935f309f))
- Read X replies, mentions, and DMs, and send replies or DMs from the signed-in account ([079acbd](https://github.com/Salesflare/TheMachine/commit/079acbd555), [94a747b](https://github.com/Salesflare/TheMachine/commit/94a747ba0c))
- Connect GitHub and Stripe to review important updates in one place ([9cf5721](https://github.com/Salesflare/TheMachine/commit/9cf5721f4e))
- Read and send LinkedIn messages through the signed-in account ([c427c4e](https://github.com/Salesflare/TheMachine/commit/c427c4efcc))
- Send Slack messages to hand off tasks, with follow-ups when recipients reply ([2dc11f8](https://github.com/Salesflare/TheMachine/commit/2dc11f8cf8))
- Edit email drafts before sending, and prepare suggestions ahead for approval ([6a64afe](https://github.com/Salesflare/TheMachine/commit/6a64afe093))
- Preview real review results during setup without sending or preparing anything ([823ad07](https://github.com/Salesflare/TheMachine/commit/823ad07a27))
- Reviews flag unanswered questions and promised follow-ups without repeating items already on cards ([c9f0b29](https://github.com/Salesflare/TheMachine/commit/c9f0b296f9), [f1a3dee](https://github.com/Salesflare/TheMachine/commit/f1a3dee655), [c7e26e8](https://github.com/Salesflare/TheMachine/commit/c7e26e8441))
- Track card usefulness and first-try success by source, with daily and weekly trends ([37bf32d](https://github.com/Salesflare/TheMachine/commit/37bf32d118), [c7e26e8](https://github.com/Salesflare/TheMachine/commit/c7e26e8441), [29df160](https://github.com/Salesflare/TheMachine/commit/29df1609dc))
- Open any event in the dashboard reader, and tap anywhere on a person row ([ea48abc](https://github.com/Salesflare/TheMachine/commit/ea48abc2c5))
- Try the interactive website demo, with privacy points visitors can check off ([6121870](https://github.com/Salesflare/TheMachine/commit/612187033c), [9586fef](https://github.com/Salesflare/TheMachine/commit/9586fef3fb), [b60ed5f](https://github.com/Salesflare/TheMachine/commit/b60ed5f3dd))
- Poke the sleeping robot or play Catch the Zzz when your inbox is empty ([6ed9f0e](https://github.com/Salesflare/TheMachine/commit/6ed9f0e792), [b58c459](https://github.com/Salesflare/TheMachine/commit/b58c459cf6))

**Improved**

- Dashboard cards show drafts clearly, fold long results, and keep key actions easy to find ([c39e86e](https://github.com/Salesflare/TheMachine/commit/c39e86e8da), [6199f1c](https://github.com/Salesflare/TheMachine/commit/6199f1c27e), [c1782fd](https://github.com/Salesflare/TheMachine/commit/c1782fde6c), [cfe85a4](https://github.com/Salesflare/TheMachine/commit/cfe85a485e))
- Weekly recaps are easier to scan, with readable source names and accurate draft outcomes ([8563888](https://github.com/Salesflare/TheMachine/commit/8563888e74), [c82b037](https://github.com/Salesflare/TheMachine/commit/c82b0374c1), [97125dd](https://github.com/Salesflare/TheMachine/commit/97125dd859))
- Results show whether work is done or needs attention, and lasting style notes guide future drafts ([cc4e238](https://github.com/Salesflare/TheMachine/commit/cc4e2389a8))
- Dashboard lists show the latest items first, with an option to see more ([737db40](https://github.com/Salesflare/TheMachine/commit/737db40934))
- The assistant asks before drafting replies that depend on a personal decision ([97125dd](https://github.com/Salesflare/TheMachine/commit/97125dd859))
- Website privacy information is shorter and easier to scan ([1bc7a4e](https://github.com/Salesflare/TheMachine/commit/1bc7a4eaa3))
- Draft checks catch missing attachments, broken links, and unfinished placeholders before saving ([c7e26e8](https://github.com/Salesflare/TheMachine/commit/c7e26e8441))

**Fixed**

- Event details fit narrow screens, and X posts open on X ([97125dd](https://github.com/Salesflare/TheMachine/commit/97125dd859), [60a00fd](https://github.com/Salesflare/TheMachine/commit/60a00fd1ba))
- The website get-started section now fits on phone screens ([c321b2a](https://github.com/Salesflare/TheMachine/commit/c321b2a0dd))
- Active dashboard tabs stay readable when hovered in light mode ([5c2b9ad](https://github.com/Salesflare/TheMachine/commit/5c2b9ad1c3))
- Mark done now works on new Telegram cards, and action buttons fit together better ([2dc11f8](https://github.com/Salesflare/TheMachine/commit/2dc11f8cf8))

### October 15, 2026

Released in [release-20261021-1818](https://github.com/Salesflare/TheMachine/releases/tag/release-20261021-1818).

**Added**

- The Machine is now open source ([f002fc3](https://github.com/Salesflare/TheMachine/commit/f002fc3327))
