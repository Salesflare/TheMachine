// Settings' tabs, links and what the rest of the page uses from Settings (Learning's Share and Votes boxes, the voice
// editor's links). Settings' own panels (settings-general, -ai, -export and -upkeep) load when first needed
// (dashboard_parts.LAZY); showSettings() opens Settings once they're in.
// Settings in tabs, a pill row like Graph and Connections. A Machine linked to a control plane account (hosted, or
// paired with the Network: status account_url) gets Account first, the account in short with buttons to its pages.
// Each part of Settings goes to a tab by its id; a part without one goes with the part before it (a heading with what
// follows it). A tab with nothing to show is left out. Links: #settings, #settings/apps (or #settings=apps); the last tab is kept.
const SETTINGS_TABS=[['account','Account'],['general','General'],['security','Security'],['activity','Activity'],['notify','Notifications'],['writing','Writing'],['apps','Apps'],['model','Model']];
const SETTINGS_OF={'settings-notify':'notify','settings-acct':'account','settings-addresses':'account','settings-domains':'account','settings-acct-end':'account',hours:'notify','notify-result-email':'notify','telegram-own':'notify','settings-signatures':'writing','settings-voices':'writing','settings-model':'model','agents-settings':'model','settings-browser':'general','settings-setup':'general','settings-try':'general','settings-fleet':'general','settings-account-block':'general','settings-locale':'general','settings-dictation':'general','settings-security':'security','settings-lookups':'security','settings-share':'security','settings-apps':'apps','settings-ai':'apps','ai-key-form':'apps','settings-export':'general'};
// Apps was AIs (#settings/ai) until 2026-11: an old link or a kept tab opens Apps
// Skills moved to Learning (2026-12): an old link (#settings/skills) opens Learning, Skills (showSettings)
const SETTINGS_OLD={hours:'notify',ai:'apps',ais:'apps'};
let settingsTab=SETTINGS_OLD[localStorage.getItem('settings-tab')]||localStorage.getItem('settings-tab')||'account',settingsNow='';
{const bar=document.createElement('div');bar.className='sub-tabs';bar.id='settings-tabs';bar.setAttribute('role','tablist');bar.setAttribute('aria-label','Settings');
 bar.innerHTML=SETTINGS_TABS.map(([id,label])=>`<button type="button" role="tab" data-settings-tab="${id}" aria-selected="false">${label}</button>`).join('');
 $('#settings').prepend(bar)}
// A tab can come later than its link (Account waits for the status): the row, the address and the focus follow it then.
function settingsSync(){const s=$('#settings'),bar=$('#settings-tabs'),from=settingsNow,shown=new Set();if(s.firstElementChild!==bar)s.prepend(bar);if(typeof settingsAccountPlace==='function')settingsAccountPlace(s);
 let tab='general';for(const el of s.children){if(el===bar)continue;tab=SETTINGS_OF[el.id]||(el.classList.contains('section-head')?SETTINGS_OF[el.nextElementSibling?.id]||'general':tab);el.dataset.stab=tab;if(!el.hidden&&!el.classList.contains('section-head'))shown.add(tab)}
 settingsNow=shown.has(settingsTab)?settingsTab:SETTINGS_TABS.map(t=>t[0]).find(t=>shown.has(t))||'general';const live=!s.hidden&&lazyIn('settings');if(live)loadSettingsViews();if(live&&state?.archive_on_done&&!$('#settings-archive'))lazyRun('archive',()=>arSettings());if(settingsNow==='account'&&live)loadAccount();if(typeof dictationShown==='function')dictationShown(settingsNow==='general'&&live);if(settingsNow==='general'&&live)loadExport();if((settingsNow==='general'||settingsNow==='model')&&live)upkeepShown();if(settingsNow==='activity'&&!s.hidden&&typeof actShown==='function')actShown();if(settingsNow==='apps'&&live&&!aiView)aiLoad();if(!s.hidden)helpLink('settings');
 for(const el of s.children)if(el!==bar)el.classList.toggle('stab-off',el.dataset.stab!==settingsNow);
 let moved=settingsNow!==from;for(const b of bar.querySelectorAll('[data-settings-tab]')){const off=!shown.has(b.dataset.settingsTab),on=String(b.dataset.settingsTab===settingsNow);if(b.hidden!==off){b.hidden=off;moved=true}if(b.getAttribute('aria-selected')!==on)b.setAttribute('aria-selected',on)}needsYouPlace();
 if(!moved||s.hidden)return;tabsShow(bar);if(settingsNow!==from){settingsHash();if(document.activeElement?.dataset.settingsTab===from)kbFocus(bar.querySelector('[aria-selected="true"]'))}}
new MutationObserver(settingsSync).observe($('#settings'),{childList:true,subtree:true,attributes:true,attributeFilter:['hidden']});
// The address keeps the tab a link asked for while that one isn't there yet, never the one shown in its place
const settingsHash=()=>{if(!$('#settings').hidden&&location.hash!=='#settings/'+settingsTab)history.replaceState(null,'',location.pathname+location.search+'#settings/'+settingsNow)};
function settingsOpen(tab){tab=SETTINGS_OLD[tab]||tab;if(SETTINGS_TABS.some(t=>t[0]===tab)){settingsTab=tab;localStorage.setItem('settings-tab',tab)}const was=!$('#settings').hidden;
 for(const b of document.querySelectorAll('nav button[data-tab]')){b.classList.remove('active');b.setAttribute('aria-current','false')}for(const x of document.querySelectorAll('main>section'))x.hidden=x.id!=='settings';tabsDue();$('#open-settings').setAttribute('aria-current','page');
 settingsSync();if(settingsNow==='apps'&&aiView)aiLoad();settingsHash();if(!was)scrollTo(0,0);requestAnimationFrame(()=>{tabsShow($('#settings-tabs'));if(!was)kbLand()})}
// Settings' panels load when first needed: Settings opens once they're in (and a Writing link's voice gets the focus)
// An email's "Turn these emails off" (#settings/resultmail, ai_signin.py): Notifications, at that switch once it is drawn
let settingsMail=false;const settingsMailShow=()=>{if(settingsMail&&$('#notify-result-email')){settingsMail=false;settingsAt('notify-result-email')}};
function showSettings(tab){if(tab==='resultmail'){settingsMail=true;tab='notify'}if(tab==='skills')return showTab('feedback','skills');if(lazyIn('settings')){settingsOpen(tab);settingsMailShow();return}lazyRun('settings',()=>{settingsOpen(tab);voiceEditShow();settingsMailShow()})}
$('#open-settings').onclick=()=>showSettings();
// A link to one setting (toastSettings): settingsAt, in Settings' own part
document.addEventListener('click',e=>{const a=e.target.closest('[data-settings-at]');if(!a)return;e.preventDefault();$('#toast').classList.remove('show');lazyRun('settings',()=>settingsAt(a.dataset.settingsAt))});
$('#settings-tabs').onclick=e=>{const b=e.target.closest('[data-settings-tab]');if(!b)return;showSettings(b.dataset.settingsTab)};
$('nav').addEventListener('click',e=>{if(!e.target.closest('button')?.dataset.tab)return;$('#open-settings').setAttribute('aria-current','false');if(location.hash.startsWith('#settings'))history.replaceState(null,'',location.pathname+location.search)});
// Feedback, Share learnings with The Machine team (machine/learning/team_learnings.py): a quiet card, then exactly what would be sent, item
// by item, to edit or remove. An item's error log goes only when ticked (off by default), the owner's email only when
// ticked. Send, Not now and Never ask; the Settings switch turns the asking on or off. A refresh keeps what is typed.
let shareOpen=false,shareKey='';const shareDraft={id:'',items:{},named:false,auto:false};
const sharePost=(action,args)=>request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action,args})});
const shareKept=a=>a.items.filter(i=>!shareDraft.items[i.n]?.removed);
const shareCount=n=>n===1?'1 learning':n+' learnings';
// Settings, Help improve The Machine: one switch over what goes to the team (machine/learning/help_improve.py). What stays off, or
// asks first, from an earlier choice is said under it, with Turn all on for the owner to press.
const improveKind=k=>k==='learnings'?t('tips'):k==='vote'?t('votes'):k==='help'?t('Help topics'):t('error reports');
const improveSay=(key,kinds)=>kinds.length?t(key,kinds.map(improveKind).join(/^(ja|zh)/.test(I18N.lang)?'、':', ')):'';
function renderShareOffer(){const tl=state.team_learnings,m=tl?.improve;$('#settings-share').hidden=!tl?.network||!m;if(!m)return;
 $('#improve-switch').setAttribute('aria-checked',String(m.on));$('#improve-fleet').hidden=!state.security?.fleets?.length;
 const note=$('#improve-note'),said=[improveSay(m.on?'Not sent, as you chose: {}.':'Stays off, as you chose: {}.',m.off),improveSay('Asks you first: {}.',m.ask)].filter(Boolean);
 note.hidden=!said.length;note.innerHTML=said.map(esc).join(' ')+(m.more?` <button type="button" class="quiet sec-forget" id="improve-all">${esc(t('Turn all on'))}</button>`:'')}
async function improveSet(b,args,said){b.disabled=true;
 try{const r=await sharePost('set_help_improve',args);state.team_learnings=r.team_learnings;if(r.security)state.security=r.security;renderShareOffer();
  if(lazyIn('settings'))renderSecurity();if(lazyIn('learning')){renderShare(true);renderVotes(true)}notice(said)}
 catch(err){errCaught(err);notice(err.message)}finally{b.disabled=false}}
$('#improve-switch').onclick=e=>{const b=e.currentTarget,on=b.getAttribute('aria-checked')!=='true';improveSet(b,{on},on?t('Thanks. This helps us improve The Machine.'):t('None of this goes to the team anymore.'))};
$('#improve-note').addEventListener('click',e=>{const b=e.target.closest('#improve-all');if(b)improveSet(b,{on:true,all:true},t('Thanks. This helps us improve The Machine.'))});
// Edit on a saved line (a card's chat, What I've learned): Settings, Writing, with that channel's line in view and ready to type in
let voiceEditing=null;
function voiceEditShow(){const ch=voiceEditing;if(ch==null||$('#settings').hidden)return;voiceEditing=null;
 const f=[...$('#voices').querySelectorAll('.voice-form:not([data-new])')].find(x=>x.dataset.channel===ch)||$('#voices .voice-form[data-new]'),t=f?.querySelector('textarea');if(!t)return;
 if(f.dataset.new!==undefined&&!f.querySelector('input').value)f.querySelector('input').value=ch;
 f.classList.remove('voice-flash');void f.offsetWidth;f.classList.add('voice-flash');t.scrollIntoView({block:'center'});t.focus({preventScroll:true});t.setSelectionRange(t.value.length,t.value.length)}
document.addEventListener('click',e=>{const a=e.target.closest('[data-voice-edit]');if(!a)return;e.preventDefault();voiceEditing=a.dataset.voiceEdit;
 if(location.hash==='#settings/writing'&&!$('#settings').hidden){voiceEditShow();return}if(location.hash==='#settings/writing'){showSettings('writing');voiceEditShow();return}location.hash='#settings/writing'});
addEventListener('hashchange',()=>requestAnimationFrame(voiceEditShow));
// Learning, Skills loads when first needed (learning-skills.js); a to-do card's skill hint and Create skill use these.
let skillsKey='',skillEditing=null,skillSharing=null;
const skillAct=async(action,args)=>{const v=await sharePost(action,args);if(v&&v.skills)state.skills=v;skillsKey='';if(lazyIn('skills'))renderSkills();renderNeedsYou();return v};
// "There's a skill for this": the agent judged that a skill would clearly help with a card. Quiet, dismissable.
const hintFor=id=>(state.skills?.hints||[]).find(h=>String(h.suggestion_id)===String(id));
const skillHintNote=s=>{const h=!closed(s)&&hintFor(s.id);return h?html`<p class="note skill-hint">There’s a skill for this: <button type="button" class="link" data-hint-look="${h.id}">${h.name}</button>${h.kind==='clawhub'?' on ClawHub':''}. <button type="button" class="link" data-hint-dismiss="${h.id}">Not now</button></p>`:''};
// A skill hint's buttons on a card work before Skills is in: the click waits for it, then goes on.
document.addEventListener('click',e=>{if(lazyIn('settings'))return;const b=e.target.closest('[data-hint-look],[data-hint-dismiss]');if(!b)return;
 e.preventDefault();e.stopImmediatePropagation();lazyRun('settings',()=>b.click())},true);
// Connected AIs' panel loads when first needed (settings-ai.js); its view, its requests and the pairing that
// Connections and General start too are here. aiView is set only once that panel is in.
var aiView=null;let aiPairTimer=0,aiPairUntil=0;
const aiPost=(action,args={})=>sharePost(action,args);
// Get your address (and Pair this Machine in Connections): the tab opens within the click, then goes to the account's
// page once it is known; a browser that blocks it goes there in this tab. Then ai_pair_state every 2.5 s, up to 10 minutes.
async function aiPairGo(done){const tab=window.open('','_blank');
 try{const r=await aiPost('ai_pair_start',{}),to=acctUrl(r.url);if(tab&&!tab.closed){tab.opener=null;tab.location.href=to}else location.href=to;
  if(aiView){aiView.reach={...(aiView.reach||{}),pairing:r.code?{url:r.url,code:r.code,state:'waiting'}:null};renderAi()}
  aiPairUntil=Date.now()+600000;aiPairPoll(done)}
 catch(e){if(tab)tab.close();errCaught(e);notice(e.message,true)}}
function aiPairPoll(done){clearTimeout(aiPairTimer);if(Date.now()>aiPairUntil)return;
 aiPairTimer=setTimeout(async()=>{let r;try{r=await aiPost('ai_pair_state',{fresh:true})}catch{return aiPairPoll(done)}
  if(aiView){aiView.reach=r.reach;renderAi()}
  if(done&&(r.state==='paired'||r.reach?.paired)){done(r);done=null}
  if(r.reach?.address)return notice(t('Your address is ready'));
  if(r.state!=='gone')aiPairPoll(done)},2500)}
