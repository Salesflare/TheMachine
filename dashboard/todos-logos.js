// Every source's one-color mark: one set, keyed by source, for every small icon that says where something came from (the
// last check's rows, a to-do's source and its send button, search, a record's timeline, chat, learned styles). The
// same brands as the colored logos in + Add, drawn in the text's color so they sit quietly in a line. Each is a file,
// dashboard/logos/mono/<key>.svg (sources and terms in its NOTICE.md), loaded only when shown, as the mask of a
// .via-ico. A new connector ships with its mark here: tests/test_source_icons.py fails on one without.
const MONO=['airbnb','android','bol','booking','calendar','claude','discord','docs','dropbox','duolingo','etsy','exchange','facebook','figma','fitbit','gateway',
 'gbrain','github','gmail','google_docs','google_doc_page','google_meet','googlechrome','googledrive','googlekeep','googlemaps','googlemessages','googlephotos','handoff',
 'googleplay','googletasks','granola','fireflies','hubspot','icloud_calendar','imessage','instagram','intercom','komoot','lastpass','leaddelta','linear','linkedin','medium','messenger','mistral','netflix',
 'notion','obsidian','openai','outlook','outlook_calendar','paypal','phone','pinterest','podcastaddict','producthunt','proton_calendar','rankshift','reddit','revolut','rss',
 'salesflare','salesforce','search_console','shop','shopify','shortcut','signal','slack','snapchat','source','spotify','strava','stremio','stripe','tailscale','teams',
 'telegram','ticktick','tiktok','ms_todo','todoist','trakkr','trello','uber','vinted','waze','web_page','word_page','pdf_file','sheet_file','slides_file','whatsapp','wise','x','youtube','zoom'];
// Other names for a mark: a connector's own key, the older via- names; mail, cal and the rest are the line icons in
// todos-chat.css (Other email is the plain envelope, Other calendar and a calendar link the plain calendar)
const MONO_ALIAS={google_tasks:'googletasks',browser:'browser',crm:'salesflare',codex:'openai',codex_chat:'openai',claude_code:'claude',claude_ai:'claude',gdocs:'google_docs',gcal:'calendar',imap:'mail',caldav:'cal',ics:'cal',email:'mail',chatgpt:'openai',google:'gmail',microsoft:'outlook'};
// A phone notification by the app that posted it, when it's a brand with a mark here (machine/sources/android.py names them):
// the package's maker word when that is a mark's name (com.strava, com.whatsapp.w4b), else listed here
const MONO_APPS={'com.google.android.gm':'gmail','com.google.android.apps.tasks':'googletasks','com.android.chrome':'googlechrome',
 'com.google.android.calendar':'calendar','computer.themachine.app':'gateway','com.android.vending':'googleplay','com.Slack':'slack','com.microsoft.teams':'teams',
 'com.microsoft.office.outlook':'outlook','com.google.android.apps.messaging':'googlemessages','com.facebook.orca':'messenger','com.twitter.android':'x',
 'org.thoughtcrime.securesms':'signal','com.google.android.youtube':'youtube','com.google.android.apps.maps':'googlemaps','com.google.android.apps.photos':'googlephotos',
 'com.google.android.apps.docs':'googledrive','com.google.android.keep':'googlekeep','com.google.android.apps.meetings':'google_meet',
 'com.google.android.apps.tachyon':'google_meet','notion.id':'notion','com.zhiliaoapp.musically':'tiktok','com.google.android.apps.docs.editors.docs':'google_docs',
 'com.microsoft.skydrive':'docs','com.anthropic.claude':'claude','com.transferwise.android':'wise','com.ubercab':'uber','com.ubercab.eats':'uber',
 'com.bambuna.podcastaddict':'podcastaddict','com.producthuntmobile':'producthunt'};
const appMark=a=>{const w=String(a||'').split('.')[1];return MONO_APPS[a]||(MONO.includes(w)?w:'android')};
const monoKey=k=>MONO.includes(k)?k:MONO_ALIAS[k]||'';
{const st=document.createElement('style');
 st.textContent=[...MONO.map(k=>[k,k]),...Object.entries(MONO_ALIAS)].map(([a,k])=>`.via-${a}{--ico:${MONO.includes(k)?`url("brand/logos/mono/${k}.svg")`:`var(--i-${k})`}}`).join('');
 document.head.append(st)}
// A connected account's mark: its service, Docs by its provider (Google Docs, else Microsoft's)
const accountMark=id=>{const c=(state?.connectors||[]).find(c=>c.id===id);return !c?'':c.service==='docs'&&c.docs_provider==='google'?'google_docs':c.service||''};
// What a message's mark is: its kind ('slack.message'), the account it came in on (Gmail, Outlook or other mail; Google
// or Outlook Calendar) and, for a phone notification, the app that posted it. Unknown: the neutral mark.
const KIND_MARK={'android.call':'phone','meeting.notes':'cal','meeting.transcript':'cal','gateway.alert':'gateway','gateway.log':'gateway','owner.card':'note','invoice.payment_failed':'stripe',
 // a teammate's Machine handed it over: the email or Intercom chat it carried by its own mark, a message as a chat
 'fleet.email':'mail','fleet.intercom':'intercom','fleet.message':'chat'};
function sourceMark(kind,account,app){const k=String(kind||''),head=k.split('.')[0],svc=account?accountMark(account):'';
 if(k==='android.notification')return appMark(app);
 if(!k||head==='gmail'||head==='email')return ['gmail','outlook','imap'].includes(svc)?svc:'mail';
 if(k==='calendar.event')return /cal|ics|exch/.test(svc)?svc:'cal';
 if(head==='docs')return svc=='google_docs'?svc:'docs';
 if(KIND_MARK[k])return KIND_MARK[k];
 // The Machine's own: its routines' drafts and cleanups, a Fleet hand-off, its notes
 return ['machine','routine','fleet'].includes(head)?'gateway':monoKey(head)?head:'source'}
// The mark as a picture in a row (aria-hidden: the row names its source in words)
const markIco=k=>html`<i class="via-ico via-${monoKey(k)||['mail','cal','note','chat'].includes(k)&&k||'source'}" aria-hidden="true"></i>`;
