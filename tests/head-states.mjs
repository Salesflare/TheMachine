// Everything that can show above the first to-do, one fixture per state, made-up data only. tests/test_head_states_dashboard.mjs
// draws each one with the real page and measures it, and fails when something new is drawn there without a state here.
// A state: `is` (added to the base status), `run` (what the page does after it: a tap, a line it says by itself),
// `has` (the blocks it must show, named as headBlocks() in that test names them), `with` (a real combination, worked out
// from the conditions in the code, not a single thing).
export const NOW=Date.UTC(2026,9,28,10,14,0);  // a Wednesday
const iso=m=>new Date(NOW-m*6e4).toISOString();
export const id=(p,n)=>(p+n.toString(16)).padEnd(16,'0');
const DRAFT=n=>({kind:'email',revision:'r'+n,to:['sam@example.com'],subject:'The spring order',body:'Hi Sam,\n\nHere are the dates.\n\nAlex',from:'alex@example.org'});
export const card=(n,more={})=>({id:id('a',n),title:'Reply to Sam about the spring order',body:'Sam asked on Monday and needs an answer this week.',status:'prepared',preparation_status:'done',scope:'work',
 created_at:iso(60+n),event_ids:[n+1],next_actions:[DRAFT(n)],...more});
const done=n=>card(400+n,{status:'completed',closed_at:iso(30+n),decided_at:iso(30+n)});
const THREADS=[['Jamie Morgan','Landed! Taking the train home','Just letting you know they landed','whatsapp'],['Priya Okonedo','Re: Trial seats for Vantage Rail','Only copied in, Priya already added the seats','email'],
 ['Tomasz Nowak','Office is closed Friday for the move','Office news for everyone, nothing to do','slack']].map(([from,subject,why,source],i)=>({event:i+1,ids:String(i+1),n:1,from,subject,why,kind:source,source:source==='email'?source:'chat',at:iso(12+i*4)}));
export const base=()=>({try_next:null,suggestions:[card(1),card(2,{title:'Send Noor the signed contract'}),card(3,{title:'Answer Ria about the proposal'}),done(1),done(2),
  {...card(5),title:'Check the quote from Teodor',status:'prepared',next_actions:[],outcome:JSON.stringify({state:'waiting',who:'Teodor'})},{...card(6),title:'Book the venue',status:'snoozed',snoozed_until:new Date(NOW+3*864e5).toISOString()}],
 promises:[{id:1,who:'Noor',what:'the floor plan',direction:'theirs',state:'open',status:'open',made_at:iso(3000),check_at:new Date(NOW+864e5).toISOString(),due:null}],
 connectors:[{id:'mail',service:'gmail',email:'alex@example.org',display_name:'alex@example.org',status:'ok',state:'ok'},{id:'chat',service:'whatsapp',display_name:'WhatsApp',status:'ok',state:'ok'}],
 suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_runs:[],review_live:{runs:[]},fleet:{on:false,fleets:[]},reviews_on:true,clear_pace:40,done_counts:{all:1245,work:1000,personal:245},
 review_health:{worker:{status:'ok',review_saved:true},last_completed:iso(11)},check:{reviewed:iso(11),next_review:new Date(NOW+9e5).toISOString(),waiting:0,phase:null},
 mail_check:{at:iso(11),read:5,todos:0,held:0,held_until:null,more:0,threads:THREADS},
 done_tally:{day:'2026-10-28',week_of:'2026-10-26',today:1,week:24,one_click:4,cheer:null},digest_row:null,greeting:null,whats_new:null,first_tips:[],owner_name:'Alex Example'});
const tally=(today,week,one_click)=>({day:'2026-10-28',week_of:'2026-10-26',today,week,one_click,cheer:null});
const none=()=>base().suggestions.filter(s=>s.status==='completed'),UNTIL=NOW/1000+3*86400;
const SETUP={closed:false,dismissed:[],phones:0,whatsapp:true,calendar:false,mail_accounts:1,more:true,memory:true};
const FIXED=[{id:'f1',text:'Fixed: the Projects tab now opens on a phone.'}];
const SIGNED_OUT=[{id:'mail',service:'gmail',email:'alex@example.org',display_name:'alex@example.org',signed_out:true},{id:'chat',service:'whatsapp',display_name:'WhatsApp',status:'ok',state:'ok'}];
const PHONE=[{id:'phone',service:'android',transport:'app-feed',app:'The Machine',display_name:'Android phone',error:'android_offline',phones:[{id:'ph_1',label:'Moto G',away:true}],status:'ok',state:'{}'}];
const DIGEST={kind:'evening',at:iso(16*60),counts:{work:{done:12,open:3},personal:{done:1,open:2}}};
const REPEAT={key:'k1',title:'Send the team the weekly numbers',rule:{every:'week',days:[0]},anchor:'2026-10-26'};
const JUST=()=>[{...card(300),title:'Send the visa form',status:'completed',closed_at:iso(20),decided_at:iso(20),done_report:iso(20)},...base().suggestions];
export const TRIPS=[{id:'note:7',name:'Lisbon',area:'work',starts:'2026-10-29',ends:'2026-11-01',nights:1,rides:[{type:'flight',at:'2026-10-29T07:10',to:'Lisbon',seat:'12A'}]},
 {id:'note:8',name:'Llanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogoch and the islands',area:'personal',starts:'2026-11-02',ends:'2026-11-08',nights:0,rides:[{type:'train',at:'2026-11-02T10:40',to:'Holyhead',was:'2026-11-02T09:15'}]},
 {id:'note:9',name:'Porto',area:'personal',starts:'2026-11-10',ends:'2026-11-12',nights:2,rides:[]}];
const LIMIT={window:'week',until:UNTIL,name:'ChatGPT'},RESET={window:'week',used:92,until:UNTIL,name:'ChatGPT',resets:2,reached:false};
const DIG={runs:[],first_dig:{days:7,total:132,read:60,todos:0,unit:'email',pace:6}};
const SENDING=[{board:'Partner listings',group:'board:1',batch:'b1',going:true,done:2,total:8,sent:2,held:0,stopped:0}];
const KEPT="ktList=[{k:'new|noor@example.com|',id:'',to:'noor@example.com',name:'Noor Haddad',at:Date.now(),by:'',v:{s:'Floor plan',b:'Hi Noor'},o:[]}]";
const PUSH="phonePush='prompt';Object.assign(nudgeBox,{hidden:false});setHTML(nudgeBox,nudgeHTML())";
// Every extra there is, more than can come together: the row that names them when there are more than three (todos-extras.js)
const EXTRAS={setup_card:{...SETUP,calendar:true,since:iso(5*1440)},done_milestone:{count:1000},recurring_offer:REPEAT,reset_nudge:{...RESET,reached:true},suggestions:JUST(),digest_row:DIGEST,first_look_done:{at:iso(30),todos:3,kinds:{email:120,meeting:8}}};
export const EXTRA_BLOCKS={nudge:'device-nudge',setup:'setup-card',milestone:'milestone',offer:'repeat-offer',kept:'kept-rows',reset:'reset-nudge',just:'section-just-done',digest:'ad-entry',look:'first-look-note'};
const extras=(open,has)=>({with:1,is:EXTRAS,run:`${KEPT};${PUSH};render();xrOpen='${open}';xrSync()`,off:"ktList=[];nudgeBox.hidden=true;xrOpen=''",has:['head','xr-row',...has]});
const tap=s=>`document.querySelector(${JSON.stringify(s)}).click()`;
// Offline and slow are said by the page itself, not by the status: any answer from the Machine takes it back (request() in
// shell-network.js), and the page's own reads keep going (its calendar and theme a few seconds after it opens). So while
// it is drawn the Machine answers nothing: the page's reads wait, and get their answers once it is over. A read already on
// its way can't be held, so its answer comes in first (WATCH_READS, in the page from its start, knows of it).
const QUIET="heldReads=[];realFetch=fetch;fetch=(...a)=>new Promise(ok=>heldReads.push(()=>ok(realFetch(...a))));";
export const WATCH_READS="{const real=fetch;self.readsOut=new Set();fetch=(...a)=>{const p=real(...a).then(async r=>{await r.clone().arrayBuffer().catch(()=>{});return r}),done=()=>setTimeout(()=>readsOut.delete(p));readsOut.add(p);p.then(done,done);return p}}";
const quiet=draw=>`(async()=>{${QUIET}while(readsOut.size)await new Promise(r=>setTimeout(r,5));${draw}})()`;
const ANSWER=";fetch=realFetch;heldReads.splice(0).forEach(go=>go())";
export const STATES={
 // the head's one line
 plain:{has:['head']},
 'no counters yet':{is:{done_tally:tally(0,0,0)},has:['head']},
 'large counters':{is:{done_tally:tally(128,1864,1203)},has:['head']},
 'checked, opened':{run:tap('[data-check-open]'),has:['head','panel']},
 checking:{is:{check:{...base().check,reviewing:true,waiting:12}},has:['head']},
 'checking, no count':{is:{check:{...base().check,reviewing:true}},has:['head']},
 'check just ended':{is:{check:{...base().check,found:2}},run:'checkSay()',has:['head']},
 'check failed':{is:{review_health:{worker:{status:'failed',review_saved:false}}},has:['head']},
 'check late':{is:{check:{...base().check,waiting:3,next_review:iso(60)}},has:['head']},
 'before the first check':{is:{check:{reviewed:null,waiting:0},mail_check:null},has:['head']},
 hello:{is:{greeting:{name:'Alex',line:{person:'Sam',since:iso(9*1440),card:id('a',3)}},done_tally:tally(0,0,0)},has:['head']},
 // over it
 'usage limit':{is:{model_pause:LIMIT},has:['limit-banner','head']},
 'usage limit, fallback':{is:{model_pause:{...LIMIT,fallback:true}},has:['limit-banner','head']},
 'checks wait for the limit':{is:{review_pause:{...LIMIT,name:'Claude'}},has:['limit-banner','head']},
 fixed:{is:{fixed:FIXED},has:['fixed-notice','head']},
 'needs you':{is:{connectors:SIGNED_OUT},has:['needs-you','head']},
 'phone not connected':{is:{connectors:PHONE},has:['needs-you','head']},
 'needs you, twice':{is:{connectors:[...PHONE,...SIGNED_OUT]},has:['needs-you','head']},
 'checks are off':{is:{reviews_on:false},has:['needs-you','head']},
 // under it, over the list
 'a message':{run:"notice('Saved.')",off:"notice('')",has:['head','notice']},
 'an error':{run:"notice(t('Can’t reach your account right now. Try again.'),true)",off:"notice('')",has:['head','notice']},
 slow:{run:quiet('slowSet(true)'),off:'slowSet(false)'+ANSWER,has:['head'],phone:['head','stale-note']},
 offline:{run:quiet('netSet(true);netOut=true;netPaint()'),off:'netOut=false;netSet(false);netPaint()'+ANSWER,has:['head','offline-bar']},
 'turn on push':{run:"phonePush='prompt';Object.assign(nudgeBox,{hidden:false});setHTML(nudgeBox,nudgeHTML())",off:'nudgeBox.hidden=true',has:['head','device-nudge']},
 'setup guide':{is:{setup_card:SETUP},has:['head','setup-card']},
 // Try next's one row under it (try-next.js, a lazy part)
 'something to try':{is:{try_next:{id:'chatgpt',title:'Use your Machine in ChatGPT? 3 emails from OpenAI this month.',icon:'ai',run:'go-settings-apps'}},has:['head','try-next']},
 'something to try, under the setup guide':{is:{setup_card:{...SETUP,since:iso(5*1440)},try_next:{id:'claude',title:'Use your Machine in Claude? 4 emails from Anthropic this month.',icon:'ai',run:'go-settings-apps'}},has:['head','setup-card','try-next']},
 'setup guide, one line':{is:{setup_card:{...SETUP,since:iso(5*1440)}},has:['head','setup-card']},
 'connect your mail':{is:{setup_card:SETUP,connectors:[],suggestions:[],mail_check:null,check:null,done_tally:null},has:['head','setup-card'],phone:['setup-card']},
 'first look, with to-dos':{is:{review_live:DIG},has:['head','first-look']},
 'first look, nothing yet':{is:{review_live:DIG,suggestions:[]},has:['head','all-clear']},
 'first look ended, nothing':{is:{suggestions:[],first_look_done:{at:iso(30),todos:0,kinds:{email:120,meeting:8},read:{people:14,newsletters:60,notifications:46}}},has:['head','all-clear']},
 'first look ended':{is:{first_look_done:{at:iso(30),todos:3,kinds:{email:120,meeting:8}}},has:['head','first-look-note']},
 milestone:{is:{done_milestone:{count:1000}},has:['head','milestone']},
 'make it recurring':{is:{recurring_offer:REPEAT},has:['head','repeat-offer']},
 'turn on a routine':{is:{routine_offer:{key:'newsletters',n:14,what:'Design Weekly, Trade News'}},has:['head','repeat-offer']},
 'an unsent email':{run:"ktList=[{k:'new|noor@example.com|',id:'',to:'noor@example.com',name:'Noor Haddad',at:Date.now(),by:'',v:{s:'Floor plan',b:'Hi Noor'},o:[]}];render()",off:'ktList=[];render()',has:['head','kept-rows']},
 'resets left':{is:{reset_nudge:RESET},has:['head','reset-nudge']},
 'a trip ahead':{is:{trips:TRIPS.slice(0,1)},has:['head','trip-lines']},
 'three trips, a long name':{is:{trips:TRIPS},has:['head','trip-lines']},
 'just done':{is:{suggestions:JUST()},has:['head','section-just-done']},
 'work only':{run:"scopeSet('work')",off:"scopeSet('all')",has:['head','scope-note']},
 digest:{is:{digest_row:DIGEST},has:['head','ad-entry']},
 'follow-ups going out':{is:{follow_up_progress:SENDING},has:['head','fu-sending']},
 'sending your reply':{is:{suggestions:[card(1,{next_actions:[{...DRAFT(1),state:{snooze_status:'confirming'}}]}),...base().suggestions.slice(1)]},has:['head']},
 'all caught up':{is:{suggestions:none()},has:['head','all-clear']},
 // what can really come together
 'all caught up, checking':{with:1,is:{suggestions:none(),check:{...base().check,reviewing:true,waiting:12}},has:['head','all-clear']},
 'all caught up, check failed':{with:1,is:{suggestions:none(),review_health:{worker:{status:'failed',review_saved:false}}},has:['head','all-clear']},
 'two notices':{with:1,is:{model_pause:LIMIT,connectors:SIGNED_OUT},has:['limit-banner','needs-you','head']},
 'a notice and the setup guide':{with:1,is:{connectors:SIGNED_OUT,setup_card:SETUP},has:['needs-you','head','setup-card']},
 'checking, with a notice':{with:1,is:{connectors:SIGNED_OUT,check:{...base().check,reviewing:true,waiting:12}},has:['needs-you','head']},
 'hello, the setup guide and the first look':{with:1,is:{greeting:{name:'Alex',line:{person:'Sam',since:iso(9*1440),card:id('a',3)}},done_tally:tally(0,0,0),setup_card:SETUP,first_look_done:{at:iso(30),todos:3,kinds:{email:120,meeting:8}}},has:['head','setup-card','first-look-note']},
 'as full as it gets':{with:1,is:{model_pause:LIMIT,fixed:FIXED,connectors:SIGNED_OUT,setup_card:{...SETUP,calendar:true,since:iso(5*1440)},done_milestone:{count:1000},recurring_offer:REPEAT,reset_nudge:{...RESET,reached:true},trips:TRIPS,suggestions:JUST(),digest_row:DIGEST,follow_up_progress:SENDING},
  has:['limit-banner','fixed-notice','needs-you','head','xr-row','trip-lines','fu-sending']},
 'every extra, in the row':extras('',[]),
 ...Object.fromEntries(Object.entries(EXTRA_BLOCKS).map(([k,b])=>[`the row with ${b} open`,extras(k,[b])])),
 'every extra, all shown':extras('all',Object.values(EXTRA_BLOCKS)),
};
// The other states the code can make that draw the same blocks in the same place, so they need no fixture of their own:
// Included AI standing in for a limit (shell-standin.js: the limit banner with other words), a source that lost its
// sign-in or a skill to read (a Needs you line), "Today so far" (the digest row).
