// Reviews off (a new install, before --activate or the hosted "Turn it on" step): said on every tab, with the way to turn them on; with cards already there, that they came from the one-time first look.
// Hosted, still setting up: the step that is missing on its setup page (no AI yet, or no mail), since reviews turn on by themselves after it.
// A new hosted Machine (reviews_auto): reviews turn on by themselves once its AI and mail are connected, so it never
// says "Checks are off" or offers to turn them on; only a step that is really missing, else how far it is (SETUP_LINE).
const startsByItself=()=>state.reviews_on===false&&!!state.manage_url&&!!state.reviews_auto;
const SETUP_LINE='Reading your mail, first to-dos in a few minutes';
// The AI the owner is signing in to on the setup page right now (ChatGPT, Claude), while the first look still waits for a
// model: "Connecting ChatGPT…" in place of "Pick your AI", which comes back only when that sign-in fails or runs out.
const aiConnecting=()=>{const live=state.review_live;return state.manage_url&&state.reviews_on===false&&live?.first_look?.why==='model'&&live.ai_connecting?.name||null};
const setupLine=()=>{const ai=aiConnecting();return ai?t('Connecting {}…',ai):t(SETUP_LINE)};
// A copy of the status (shownCached: the page's first drawing) can be from before the mail was connected: a missing mail in
// it says nothing until the current status is in, a moment later. Offline the copy is all there is.
const mailUnknown=()=>shownCached&&!netDown&&!(state.connectors||[]).some(c=>SETUP_MAIL.includes(c.service));
const setupStep=()=>{if(mailUnknown())return null;const why=state.manage_url&&state.reviews_on===false&&state.review_live?.first_look?.why,mail=(state.connectors||[]).some(c=>['gmail','outlook','imap'].includes(c.service));
 if(why==='model'&&(aiConnecting()||state.review_live.first_look.starting))return null;
 if(why&&aiFailed(state.review_live.first_look))return state.review_live.first_look.limit==='limit'&&!state.review_live.first_look.free_tier||state.review_live.first_look.unreached?null:{url:state.manage_url+'#model',sheet:'pick',action:'Pick your AI',text:aiFailedText(state.review_live.first_look)};
 return why==='model'?{url:state.manage_url+'#model',sheet:'pick',action:'Pick your AI',text:'Pick your AI to get your first to-dos.'}:(why==='sources'||startsByItself())&&!mail?{url:'#connections=mail',action:'Connect mail',text:'Connect your mail to get your first to-dos.'}:null};
// A key whose limits are too low (model_check.free_tier: a free-tier key, its check and reviews stopped at the limit):
// waiting never helps, so say what does. Hosted: the account's AI step, with Use Included AI beside it (shell-ai-offer.js);
// self-hosted: Settings, Model. In the phone app without the billing part.
const aiFreeText=()=>t(self.NO_BUY?'Your AI key keeps hitting its limits, as free-tier keys do.':'Your AI key keeps hitting its limits, as free-tier keys do. Use a key with billing turned on.');
const aiFreeItem=()=>state.model_pause?.free_tier&&!setupStep()?{home:'health',stay:1,text:aiFreeText(),...state.manage_url?{url:state.manage_url+'#model',sheet:'pick',action:'Pick your AI'}:{tab:'model',action:'Show'}}:null;
// Hosted: Turn on checks does it right here (shell-here.js); its link stays for an account from before that
const turnOn=()=>{const step=setupStep();return step?{url:step.url,sheet:step.sheet,action:step.action}:state.manage_url?self.checksGoing?{said:t('Turning on…')}:{url:state.manage_url+'#turn-on',here:'checks',action:'Turn on checks'}:{action:'Run: ./install.sh --activate'}};
// Whose sign-in a source's sign-in problem is: Google (Gmail, Calendar) or Microsoft (Outlook and its calendar), else ''
const accountOf=c=>/google_signin_expired/.test(c.error)||['gmail','calendar'].includes(c.service)?'Google'
 :/microsoft_signin_(expired|blocked)/.test(c.error)||['outlook','outlook_calendar'].includes(c.service)?'Microsoft':'';
// A connection's own next step, as on its card: its sign-in form, else its steps here (connect_name), else that card
const connStep=(c,action)=>state.manage_url&&c.hosted_signin?{hosted:c,action}:c.connect_name?{reconnect:c,action}:{conn:c.id,tab:'health',action:'Show'};
function renderNeedsYou(){const manage=state.manage_url,items=(state.needs_you||[]).map(i=>{
 // "… is not fully set up yet" on a hosted Machine: Finish it opens that connection's step, not all of + Add
 const c=manage&&(state.connectors||[]).find(c=>'setup-'+c.id===i.id);return c?{...i,url:null,...connStep(c,i.action)}:i});
if(state.reviews_on===false&&!mailUnknown()&&(!startsByItself()||setupStep()))items.unshift({home:'health',card:setupStepOn(),text:setupStep()?.text||((state.suggestions||[]).length?'Checks are off: the to-dos here come from a one-time first look, and no new ones arrive yet.':'Checks are off, so no to-dos arrive yet.'),...turnOn()});
for(const c of state.connectors||[])if(c.signed_out)items.push({home:'health',conn:c.id,text:t('Signed out of {} ({}).',service(c.service),c.display_name||c.id),url:c.sign_in_url||null,action:c.sign_in_url?'Sign in again':'Show',tab:c.sign_in_url?null:'health',blank:true});
// The Machine app's phone reads as "Your phone"; with several, by the one it is about (phone_app.settle_open)
else if(c.error==='android_offline')items.push({home:'health',conn:c.id,text:c.silent_phone||!c.phones?t('{} is not connected. Open {} on it.',c.silent_phone||c.display_name,c.app||'OpenClaw'):t('Your phone is not connected. Open {} on it.',c.app||'OpenClaw'),action:'Show',tab:'health'});
else if(c.error&&connectorHealth(c).tone==='orange'&&!items.some(i=>i.id==='setup-'+c.id)){
 // One line per account, not per service: a Google or Microsoft sign-in covers all of its services (Gmail and Calendar
 // share one sign-in), so one Reconnect restores them all
 const who=accountOf(c),name=c.email||c.display_name||c.id,key=who&&who+'|'+name;if(key&&items.some(i=>i.key===key))continue;
 // Only its organization's admin can fix it: no Reconnect
 if(c.error==='microsoft_signin_blocked'){items.push({home:'health',conn:c.id,key,text:t('Your organization blocks {}. Ask your admin to allow The Machine.',name),action:'Show',tab:'health'});continue}
 // An own connector whose code doesn't load: only new code helps
 if(c.error==='connector_code'){items.push({home:'health',conn:c.id,key,text:t('{} needs its code updated. Ask The Machine in chat to fix it.',c.display_name||c.id),action:'Show',tab:'health'});continue}
 // Its card has both ways out: another brand there, or Reconnect
 if(/_no_brand$/.test(c.error)){items.push({home:'health',conn:c.id,text:t('{} no longer follows a brand of yours.',service(c.service)),action:'Show',tab:'health'});continue}
 if(c.error==='search_console_site_required'){items.push({home:'health',conn:c.id,text:t('Choose which sites {} follows.',service(c.service)),action:'Show',tab:'health'});continue}
 const connect=connectLabel(c),docs=c.error==='docs_not_connected';
 items.push({home:'health',conn:c.id,key,text:connect?name:TELEGRAM_STOP[c.error]||/:not_installed$/.test(c.error)?syncError(c.error)+'.':who?t('Sign in to {} again. {}',who,name):docs?(c.docs_provider==='google'?'Google Docs waits for your OK to read your files.':'Microsoft OneDrive waits for your OK to read your files.'):`${c.display_name||c.id} needs you to sign in again.`,...connStep(c,connect||(docs?'Connect':'Reconnect'))});}
// Trouble that isn't theirs (the source itself, a limit, no network): tried again by itself, so one line only after a day
for(const c of state.connectors||[])if(c.error&&!c.shared_by&&connectorHealth(c).tone==='amber'&&Date.now()-Date.parse(c.last_success||'')>Math.max(864e5,(c.poll_seconds||0)*3000)){
 const who=accountOf(c),name=c.email||c.display_name||c.id,key=who&&who+'|'+name;if(key&&items.some(i=>i.key===key))continue;
 items.push({home:'health',conn:c.id,key,text:t('{} hasn’t answered since {}. Your Machine keeps trying.',c.display_name||c.id,localeDate(c.last_success,DL,{weekday:'short',day:'numeric',month:'short',hour:'numeric',minute:'2-digit',hour12:H12})),action:'Show',tab:'health'})}
const free=aiFreeItem();if(free)items.unshift(free);
const skill=skillItem();if(skill)items.push(skill);
// A new owner's first views: only the hello and the prepared work (Store.greeting). A setup step still missing and a
// signed-out or broken connection, or an AI that can't run (stay), stay: without them the Machine can't work
if(state.greeting&&state.reviews_on!==false)items.splice(0,items.length,...items.filter(i=>i.conn||i.stay));
const box=$('#needs-you');
box.replaceChildren(...items.length?[make('strong',{},'Needs you'),make('ul',{},items.map(i=>make('li',{'data-home':i.home||'','data-card':i.card||'','data-needs':i.conn||''},make('span',i.skill?{class:'cut',title:i.text}:{},i.text),needsYouAction(i))))]:[]);needsYouPlace()
// No working AI on a hosted Machine: Use Included AI beside its link to the AI step, where the account offers it (shell-ai-offer.js)
if(manage&&box.querySelector('a[href$="model"]'))lazyRun('aioffer',()=>aiOffer())}
// The skills that wait for the owner (written by the Machine, or shared by someone): which one and what happened, and its
// button opens that skill itself, over the page they are on. More than one: how many, and the first.
function skillItem(){const all=(state.skills?.skills||[]).filter(s=>/incoming|proposed/.test(s.status)),s=all[0],n=all.length;if(!s)return;
 const by=s.status==='incoming'&&(s.author||t('A teammate')),who=by.length>28?by.slice(0,27)+'…':by;
 return{home:'feedback:skills',skill:s.id,action:s.update?'Review':'Read',text:n>1?t(['{} skill waits for your OK. First: “{}”','{} skills wait for your OK. First: “{}”'],n,s.name)
  :by?t(s.update?'{} has an update for “{}”':'{} shared a skill: “{}”',who,s.name):t(s.update?'Your Machine has an update for “{}”':'Your Machine wrote a skill: “{}”',s.name)}}
// The one link or button on a Needs you line
function needsYouReconnect(i){const c=i.hosted||i.reconnect;
 const attrs=i.hosted?{'data-hosted-reconnect':c.hosted_signin,...c.email&&{'data-email':c.email},...c.service==='whatsapp'&&{'data-account':c.id??''}}
 :{'data-reconnect':c.connect_name??'','data-account':c.id??'',...c.signin&&{'data-signin-source':c.signin}};
 return make('button',{type:'button',class:'head-link',...attrs},i.action||'Reconnect')}
const needsYouAction=i=>i.said?make('small',{role:'status'},i.said):i.url?make('a',{class:'head-link',href:i.url,...i.here&&{'data-here':i.here},...i.sheet&&{'data-ai-sheet':i.sheet},...i.blank&&{target:'_blank',rel:'noopener'}},i.action||'Open')
 :i.hosted||i.reconnect?needsYouReconnect(i)
 :i.skill?make('button',{type:'button',class:'head-link','data-skill-open':i.skill},i.action)
 :i.tab?make('button',{type:'button',class:'head-link',[i.conn?'data-conn-show':'data-show']:i.conn||i.tab},i.action):i.action?needsYouCopy(i.action.replace(/^Run: /,'')):'';
const needsYouCopy=c=>make('div',{class:'copy-line'},make('code',{},c),make('button',{type:'button',class:'quiet','data-copy-command':c},t('Copy')));
// Each thing that needs you shows on Suggestions, and on the tab it belongs to (a source on Connections, skills on
// Learning › Skills); never on every tab, and never stacked over another tab's own notice. A step the card at the top of
// To-dos has (setupStepOn) isn't said there again
function needsYouPlace(){limitHide();const box=$('#needs-you');if(!box)return;const tab=[...document.querySelectorAll('main>section')].find(x=>!x.hidden)?.id||'inbox',here=tab==='settings'?'settings:'+settingsNow:tab==='feedback'?'feedback:'+learnPane:tab;let n=0;
 for(const li of box.querySelectorAll('li')){const on=tab==='inbox'&&!li.dataset.card||li.dataset.home===tab||li.dataset.home===here;li.hidden=!on;n+=on}box.hidden=!n}
// Show opens the thing its line is about: that skill, that connection's card, or Settings, Model
$('#needs-you').onclick=e=>{const {skillOpen,connShow,show}=e.target.closest('button')?.dataset||{};if(skillOpen)lazyOpen('skills',()=>skillRead(skillOpen));
 else if(connShow){showTab('health');lazyRun('connections',()=>cardShow(connShow,true))}else if(show)showSettings(show)};
