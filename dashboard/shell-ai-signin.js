// A lazy part (dashboard_parts.LAZY 'aisheet'): signing in to an AI, in one sheet over the page, from Needs you, Settings,
// Connections and the links in emails and Telegram (#signin-ai=chatgpt). Only the provider's own page opens beside it. The same sheet for:
// - chatgpt, claude and codex on a hosted Machine: the account runs the Machine's own sign-in and says how it goes
//   (/_machine/ai-signin, the cloud's web/ai_signin.py). An account that can't yet: its own page, as before (aiAway);
// - codex on a self-hosted Machine (machine/agents/codex_signin.py);
// - own: The Machine's own ChatGPT sign-in (shell-chatgpt-ask.js starts it, settings-chatgpt.js has its words).
// The sign-in lives there, never here: a page that loads again, or an app that was away, asks how it stands and goes on.
// aiSi: p (which), v (how it stands), off (offline), opened (their page was opened), since (when it was
// first opened: a sign-in done before that is another one), test (ai_test's `at`), say (what that test found).
// Its style comes with it (the page's first load stays small)
document.head.append(Object.assign(document.createElement('style'),{textContent:`
#ai-sheet{width:min(440px,calc(100vw - 24px))}
#ai-sheet .snooze-heading{margin-bottom:var(--sp-2)}#ai-sheet .snooze-heading h2{margin:0;min-width:0}
#ai-sheet .snooze-heading button{flex:none;display:grid;place-items:center;width:34px;height:34px;padding:0}
.as-body{display:grid;gap:var(--sp-3)}.as-body p{margin:0;line-height:1.5}
.as-code{padding:14px 8px;border-radius:var(--r-md);background:var(--sunken);text-align:center;font:600 26px/1.3 ui-monospace,Menlo,monospace;letter-spacing:.12em;text-indent:.12em;user-select:all;overflow-wrap:anywhere}
.as-body :is(button,a).primary{display:grid;place-items:center;width:100%;min-height:46px;margin:0;padding:8px 14px;border-radius:var(--r-sm);box-sizing:border-box;background:var(--mint);color:var(--charcoal);font-weight:600;text-align:center;text-decoration:none}
.as-body label{display:grid;gap:6px;color:var(--muted);font-size:var(--fs-sm)}.as-body input{width:100%;margin:0;box-sizing:border-box}
.as-wait{display:flex;align-items:center;gap:10px;color:var(--muted)}.as-wait .spin{flex:none;width:14px;height:14px;border:2px solid var(--muted);border-right-color:transparent;border-radius:50%;animation:spin .8s linear infinite}
.as-more{display:flex;flex-wrap:wrap;gap:8px 16px}
.as-body .link,.as-more a{min-height:0;margin:0;padding:4px 0;border:0;background:none;box-shadow:none;color:var(--muted);font:inherit;font-size:var(--fs-sm);text-align:left;text-decoration:underline;text-underline-offset:2px}
.as-body details{font-size:var(--fs-sm);color:var(--muted)}.as-body summary{cursor:pointer;padding:4px 0}
.as-body dl{display:grid;gap:10px;margin:8px 0 0}.as-body dt{color:var(--text);font-weight:var(--fw-strong)}.as-body dd{margin:2px 0 0;line-height:1.5}
.as-off{padding:10px 12px;border-radius:var(--r-sm);background:var(--sunken);color:var(--text);font-size:var(--fs-sm)}
@media(prefers-reduced-motion:reduce){.as-wait .spin{animation-duration:3s}}`}));
var aiSi=null;
const AS_NAME={chatgpt:'ChatGPT',claude:'Claude',codex:'Codex',own:'ChatGPT'},AS_KEY='ai-sheet';
const AS_PAGE={claude:/^https:\/\/(?:[\w-]+\.)*(?:claude\.com|claude\.ai|anthropic\.com)\/\S*oauth\/authorize\?/,code:/^https:\/\/auth\.openai\.com\/codex\/device[\w/.-]*$/};
const AS_SECURITY='https://chatgpt.com/settings/security',AS_WORKSPACE='https://chatgpt.com/admin/permissions',AS_HELP='https://themachine.computer/help/chatgpt#work-plans';
const AS_GOING=['starting','code','link','checking','connecting'];
const asAway=()=>{const f=make('form',{method:'post',action:'/_machine/account-hop'},make('input',{type:'hidden',name:'to',value:'ai'}));f.hidden=true;document.body.append(f);f.submit()};
// Which sheet was open, for a page that loads again (an app the phone had put away): 20 minutes, never what it showed
const asKept=v=>{try{if(v===undefined){const k=JSON.parse(localStorage.getItem(AS_KEY)||'null');return k&&Date.now()-k.at<12e5&&AS_NAME[k.p]?k:null}v?localStorage.setItem(AS_KEY,JSON.stringify(v)):localStorage.removeItem(AS_KEY)}catch{return null}};
const asKeep=()=>asKept({p:aiSi.p,held:aiSi.held,lapsed:aiSi.lapsed,at:aiSi.since,opened:aiSi.opened,setup:aiSi.setup,choice:aiSi.choice,paste:aiSi.paste});
// A request the network dropped may never end: after 15 seconds it counts as no answer, and the usual way back goes on
const asSoon=(p,left=15e3)=>{let n;return Promise.race([p,new Promise((_,no)=>{n=setTimeout(()=>no(new TypeError('no answer')),left)})]).finally(()=>clearTimeout(n))};
// #signin-ai=<which> (emails, Telegram, a tapped notification), or the sheet this page had before it loaded again. A tapped
// notification may know more than a page that was open: how things stand now is read before the link is let go
let aiLinking;
async function aiSheetLink(){if(aiLinking)return;aiLinking=1;try{await asLinked()}finally{aiLinking=0}}
async function asLinked(){while(aiSi&&!$('#ai-sheet')?.open)await new Promise(r=>setTimeout(r,60));if(aiSi)return;  // one just closing: right after it
 const m=/^#signin-ai=(chatgpt|claude|codex|pick)$/.exec(location.hash),k=asKept(),p=m?m[1]:k?.p;if(!p)return;const back=k?.p===p;
 if(p==='pick'){history.replaceState(history.state,'',location.pathname+location.search);return state.manage_url?lazyRun('aipick',()=>aiPick()):showSettings('model')}
 // the ChatGPT this Machine works with may be its own sign-in: that one's sheet
 const own=()=>{const c=state.chatgpt_own;return (p==='own'||p==='chatgpt')&&(c?.dead||c?.start||c?.waiting)&&c},out=()=>back||p==='codex'||own()||(state.needs_you||[]).some(i=>i.sheet===p);
 if(k?.setup)return state.chatgpt_own&&aiSheet('own',{setup:1});
 // nothing read: the link stays, and the next read that works comes back to it (openConnectLink)
 for(let n=0;m&&n<3&&!out();n++){if(!await asSoon(refresh()).catch(()=>false)||aiSi||location.hash!==m[0])return;if(!shownCached)break}
 if(m)history.replaceState(history.state,'',location.pathname+location.search);
 if(own()||p==='own'){if(own()&&(m||own().waiting))aiSheet('own');else asKept(null);return}
 // a link in an old message, with that sign-in working again: nothing to do
 if(!out()){toast(t('You’re signed in to {} already.',AS_NAME[p]));return}
 aiSheet(p)}
function asDialog(){let d=$('#ai-sheet');if(!d){d=make('dialog',{id:'ai-sheet','aria-labelledby':'as-title'});document.body.append(d);d.addEventListener('click',asClick);d.addEventListener('submit',asSubmit);d.addEventListener('close',asClosed);d.addEventListener('cancel',e=>{if(aiSi?.setup){e.preventDefault();asuLeave(aiSi)}});
  for(const on of ['input','change'])d.addEventListener(on,e=>{const f=e.target.closest('[data-as-address]'),x=f?.value.trim();if(x&&(on==='change'||x.includes('state=')))asAnswer(f)})}return d}
// What waits for a sign-in: the to-dos held for it, and whether the AI that does the work is signed out
const asHeld=()=>(state.suggestions||[]).filter(s=>s.preparation_hold?.why==='signin').length,asLapsed=()=>!!state.chatgpt_own?.dead||(state.needs_you||[]).some(i=>/-signed-out$/.test(i.id));
// It worked: the window goes, they are back where they were, and one line says what is different now, and that what waited goes on.
// Still on the provider's page then: the line waits for them. A window stays only with something to do or to decide, in its title
const asSay=(text,held)=>{const say=()=>{toast(text+(held?' '+(held>1?t(['The {} to-do that waited goes on now.','The {} to-dos that waited go on now.'],held):t('The to-do that waited goes on now.')):''));toastFor(8e3)};
 document.hidden?document.addEventListener('visibilitychange',say,{once:true}):say()};
const asWorks=(name,again)=>again?t('{} does the work again.',name):t('{} does the work from now on.',name);
function asEnd(s,text,held){if(aiSi!==s)return;s.gone=1;asKept(null);clearTimeout(s.timer);const d=$('#ai-sheet');aiSi=null;if(d?.open){d.close();if(s.from?.isConnected)s.from.focus()}if(text)asSay(text,held&&s.held);needsYouPlace()}
// A window that opens: an earlier line goes, as it would cover the title (one with a button, an Undo, stays)
const asCalm=()=>toastEl.querySelector('button')||toastFor(0);
const asCodex=()=>asSay(t('Codex is signed in. Hand a coding to-do to Codex to use it.'));
// choice: from the window that chooses the AI (shell-ai-pick.js), which goes on once they are signed in
async function aiSheet(p,{have,from,steps,setup,choice}={}){if(p==='chatgpt'&&(state.chatgpt_own?.dead||state.chatgpt_own?.start))p='own';if(!state.manage_url&&/^(chatgpt|claude)$/.test(p))return showSettings('model');if(have)return asCodex();
 const kept=asKept(),back=kept?.p===p,s=aiSi={p,from,back,steps,setup,choice:choice||back&&kept.choice,v:{state:'starting'},held:back&&kept.held||asHeld(),lapsed:back&&kept.lapsed||asLapsed(),off:!navigator.onLine,opened:back&&kept.opened,paste:back&&kept.paste,since:back?kept.at:Date.now()};
 const d=asDialog();
 if(p==='own')await lazyPart('settings').then(()=>lazyPart('chatgptask')).then(()=>lazyPart('chatgptown')).then(()=>lazyPart('aiown')).then(()=>setup&&lazyPart('aisetup'));
 if(aiSi!==s||p==='own'&&!setup&&asOwnEnd(s))return;asKeep();
 delete d.dataset.shown;d.classList.toggle('as-setup',!!setup);if(setup)asuAsk(s);asDraw();asCalm();if(!d.open)d.showModal();
 if(p==='own')return asOwnPoll(s);
 await asFirst(s)}
// Codex by a link asks for one press first: once it is finished, their coding to-dos run on that Machine.
// One that is going, or that got done since the sheet was opened, is followed; anything else starts anew. One that ran out
// while the app was away says so, with one button for a new one
async function asFirst(s){const v=await asAsk(s,null,true);if(aiSi!==s||s.gone)return;
 if(s.v.error&&v===s.v)return;if(v&&(v.state==='none'||!s.back&&['expired','failed','missing'].includes(v.state)||v.state==='done'&&!asFresh(s,v))){if(s.p!=='codex'||s.from)return asStart(s);s.v={state:'ask'};return asDraw()}
 if(v?.state==='done')asDone(s);s.first=!v;asDraw();asPoll(s)}
const asFresh=(s,v)=>v.at&&Date.parse(v.at)>s.since-12e4;  // two minutes: this device's clock and the account's
async function asCall(s,body){
 if(!state.manage_url)return asSoon(sharePost(body?.do==='start'?'codex_signin':'codex_signin_state',{}));  // Codex on this very computer
 const r=await asSoon(fetch('/_machine/ai-signin'+(body?'':'?p='+s.p),{credentials:'same-origin',redirect:'manual',cache:'no-store',...body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({provider:s.p,...body})}:{}}));
 // an account that can't do this yet, is signed out here, or has another way for this Machine: its own page, as before
 if([401,404].includes(r.status))return {state:'away'};
 const v=await asSoon(r.json()).catch(()=>null);if(!v?.state)throw Object.assign(Error(v?.error||'unavailable'),{offline:!v?.error});return v}
// Asks how it stands (or starts, or hands Claude's code on) and draws it; null when nothing answered
async function asAsk(s,body,first){try{const v=await asCall(s,body);if(aiSi!==s)return v;s.off=false;if(!s.again||v.state!=='none')s.fails=s.down=0;  // a start that keeps failing counts on

  if(v.mark&&s.v.mark&&v.mark!==s.v.mark)s.opened=s.no=false;  // a newer attempt, from another tab: its own page and code first
  if(v.state==='busy'){asKept(null);s.gone=1;lazyPart('aipick').then(()=>aiSi===s&&aiPick({from:s.from,watch:1,already:1}),errCaught);return v}
  if(v.state==='away'){asKept(null);
   // a Machine with a ChatGPT sign-in of its own: that one, here. Else their account's page, never opened without a word
   if(s.p==='chatgpt'&&state.chatgpt_own&&!state.chatgpt_own.signed_in){s.gone=1;setTimeout(()=>{if(aiSi===s)aiSheet('own',{from:s.from,steps:true})});return v}
   s.v=v;asDraw();return v}
  if(first&&v.state==='done')return v;
  // nothing there any more: stopped in another window. A pasted code that was no code stays said until the next one
  if(body?.do==='code')s.no=v.refused;
  if(v.state==='none'){if(!first&&!s.again)s.v={state:'stopped'}}else s.v=v.state==='link'&&s.no?{...v,refused:true}:v;if(v.state==='done')asDone(s);asDraw();return v}
 catch(e){if(aiSi!==s)return null;
  // an answer that says no (the Machine isn't running, not in the demo): that, with Try again. No answer: offline
  if(navigator.onLine&&!e.offline&&!(e instanceof TypeError)){s.off=s.down=false;s.v={state:'failed',error:e.message};asDraw();return s.v}
  // Offline only when this browser is. Else our side answered with an error, or not at all: tried again, and from the
  // third time on (at once for a pasted code) it says so, with the account's page (asDown)
  s.fails=(s.fails||0)+(e.message==='no answer'?2:1);s.off=!navigator.onLine;s.down=!s.off&&(s.fails>2||body?.do==='code');asDraw();return null}}
async function asStart(s){s.v={state:'starting'};s.opened=s.back=false;s.first=false;s.test=s.say=s.no=null;s.since=Date.now();s.busy=1;asKeep();asDraw();
 const v=await asAsk(s,{do:'start',...s.p==='claude'?{renew:true}:{},...s.choice?{use:true}:{}});s.busy=0;if(s.quit)asStop(s,v);if(aiSi===s){s.again=!v;asPoll(s)}}
// Not now, for the attempt this sheet showed only; one still being started ends as soon as it says which it is
const asStop=(s,v)=>{if(v?.mark&&AS_GOING.includes(v.state)&&state.manage_url)asCall(s,{do:'stop',mark:v.mark}).catch(()=>{})};
function asPoll(s){clearTimeout(s.timer);if(aiSi!==s||s.gone||s.p==='own'||s.test||!s.off&&!s.first&&!AS_GOING.includes(s.v.state))return;s.timer=setTimeout(()=>asOn(s),2500)}
// On from where it was: the first question or the start that got no answer again, else how it stands now
const asOn=async s=>{if(aiSi!==s||s.gone)return;if(s.first)return asFirst(s);if(s.again){const v=await asAsk(s);if(aiSi!==s)return;if(v?.state==='none')return asStart(s);s.again=!v}else await asAsk(s);asPoll(s)};
// Back from the provider's page, or online again: at once
const asBack=()=>{const s=aiSi;if(!s||s.gone||s.busy||document.hidden||!navigator.onLine)return;clearTimeout(s.timer);if(s.p==='own')asOwnPoll(s);else if(s.test){s.off=false;asTestPoll(s)}else if(s.off||s.first||AS_GOING.includes(s.v.state))asOn(s)};
addEventListener('online',asBack);document.addEventListener('visibilitychange',asBack);
addEventListener('offline',()=>{const s=aiSi;if(s&&s.p!=='own'&&!s.say){s.off=true;asDraw()}});
// Signed in: the one real question (machine/app/ai_test.py) says whether it works
function asDone(s){if(s.p==='codex'){asKept(null);if(lazyIn('connections')){connectList=null;if($('#connect-add')?.offsetParent)connectAdd(true)}asEnd(s);asCodex();return}
 if(s.choice){s.gone=1;return void lazyPart('aipick').then(()=>aiSi===s&&aiPick({from:s.from,watch:1}),errCaught)}
 if(s.test!==s.v.at){s.test=s.v.at;asTest(s)}}
async function asTest(s,again){s.say=null;s.asked=Date.now();asDraw();
 try{state.ai_test=(await asSoon(sharePost('ai_test',{at:s.test,name:AS_NAME[s.p],...again?{again:true}:{}}))).ai_test;
  if(!state.ai_test)return await lazyPart('aiswitch').then(()=>asIncluded(s))}catch(e){errCaught(e)}  // Included AI does the work: nothing to ask theirs. An error: the Machine starts again after a sign-in, asked again below
 asTestPoll(s)}
function asTestPoll(s){clearTimeout(s.timer);if(aiSi!==s)return;const r=state.ai_test?.at===s.test?state.ai_test:null;
 if(!s.say&&r&&!['starting','testing'].includes(r.state))s.say=r.state==='failed'?r.why||'timeout':r.state;
 if(s.say==='works')return asEnd(s,asWorks(AS_NAME[s.p],s.lapsed),1);if(s.say==='limit')return asEnd(s,t('Your sign-in works. Only its limit is reached.'));
 asDraw();if(s.say){asKept(null);needsYouPlace();return}
 s.timer=setTimeout(()=>asSoon(refresh()).catch(()=>{}).then(()=>{if(aiSi!==s)return;state.ai_test?.at===s.test||Date.now()-s.asked<8000?asTestPoll(s):asTest(s)}),3000)}
function asOwnPoll(s){clearTimeout(s.timer);if(aiSi!==s||s.gone||!s.setup&&asOwnEnd(s))return;asDraw();if(s.setup&&asuWorks(state.chatgpt_own||{}))return void asuOn(s);if(state.chatgpt_own?.waiting||asOwnBusy(s)||s.sent&&!state.chatgpt_own?.signed_in)s.timer=setTimeout(()=>asSoon(refresh()).catch(()=>{}).then(()=>asOwnPoll(s)),3000)}
function asClosed(){const s=aiSi,d=$('#ai-sheet');aiSi=null;asKept(null);clearTimeout(s?.timer);d.replaceChildren();delete d.dataset.shown;  // no code stays in the page
 if(s?.from?.isConnected)s.from.focus()}
const asWait=text=>html`<p class="as-wait" role="status"><i class="spin" aria-hidden="true"></i><span>${text}</span></p>`;
const asGo=(act,label)=>html`<button type="button" class="primary" data-as="${act}">${label}</button>`;
const asLink=(act,label)=>html`<button type="button" class="link" data-as="${act}">${label}</button>`;
const asOut=(href,label)=>html`<a href="${href}" target="_blank" rel="noopener">${label}&nbsp;↗</a>`;
// The plan's own switch for codes: only when OpenAI refuses one, and where it is on each kind of plan
const asRefused=()=>html`<details><summary>${t('OpenAI turns the code down?')}</summary><dl><div><dt>${t('Personal plan')}</dt><dd>${t('Turn on device code sign-in, at the bottom of ChatGPT’s security settings.')} ${asOut(AS_SECURITY,t('Open security settings'))}</dd></div><div><dt>${t('Business or Enterprise')}</dt><dd>${t('Turn on device code authentication under Codex Local, in your workspace’s permissions.')} ${asOut(AS_WORKSPACE,t('Open workspace permissions'))}<br>${t('Not the admin?')} ${asOut(AS_HELP,t('Show them how'))}</dd></div></dl></details>`;
const asAccount=go=>state.manage_url?go('account',t('Manage on your account')):'';
// Our side doesn't answer: with a code in view a line above it, else this is the step
const asDown=go=>html`<p class="as-off" role="status">${state.manage_url?t('Can’t reach your account right now.'):t('Can’t reach your Machine right now. Try again in a moment.')}</p>${asAccount(go)}`;
function asBody(s){const v=s.v,n=AS_NAME[s.p],later=html`<div class="as-more">${asLink('stop',t('Not now'))}</div>`;
 if(s.p==='own')return asOwn();
 if(s.down&&!/code|link/.test(v.state))return html`${asDown(asGo)}${later}`;
 if(s.pick)return s.pick();
 if(s.test||v.state==='done'){
  if(s.say)return html`<p role="status">${s.say==='auth'?t('Your sign-in didn’t work.'):s.say==='billing'?t('Your AI is at its usage limit.'):t('Signed in, but {} didn’t answer.',n)}</p>${s.say==='auth'?asGo('start',t('Sign in again')):asGo('test',t('Try again'))}`;
  return asWait(t('Signed in. Asking {} a short question. This can take a minute.',n))}
 if(v.state==='code'&&AS_PAGE.code.test(v.url||''))return html`<p>${t('Enter this code at OpenAI. The button copies it.')}</p><div class="as-code" translate="no">${v.code}</div><p class="muted">${t('OpenAI’s page mentions Codex and a terminal. That’s expected for this code.')}</p><a class="primary" href="${v.url}" target="_blank" rel="noopener" data-as="open">${t('Copy code and open OpenAI')}</a>${s.opened&&!s.off?asWait(t('Waiting for OpenAI. This goes on by itself.')):''}${asRefused()}${later}`;
 if(v.state==='link'&&AS_PAGE.claude.test(v.url||'')){if(!s.opened)return html`<p>${t('Sign in on Claude’s page, copy the code it shows and paste it here.')}</p><a class="primary" href="${v.url}" target="_blank" rel="noopener" data-as="open">${t('Open Claude')}</a>${later}`;
  return html`<form class="as-body" data-as-code><label>${t('Paste the code from Claude')}<input type="text" name="code" autocomplete="one-time-code" autocapitalize="off" spellcheck="false" maxlength="600"></label>${v.refused?html`<p role="alert">${t('That code didn’t work. Copy it again from Claude’s page.')}</p>`:''}<button class="primary">${t('Sign in')}</button></form><div class="as-more"><a class="link" href="${v.url}" target="_blank" rel="noopener">${t('Open Claude again')}</a>${asLink('stop',t('Not now'))}</div>`}
 if(v.state==='away')return html`<p>${t('You sign in to {} on your account page.',n)}</p>${asGo('account',t('Go to your account'))}${later}`;
 if(v.state==='ask')return html`<p>${t('Coding to-dos on your ChatGPT plan')}</p>${asGo('start',t('Sign in'))}${later}`;
 if(v.state==='checking')return asWait(t('Checking the code…'));
 if(v.state==='connecting')return asWait(t('Signed in. Connecting it now.'));
 if(v.state==='expired')return html`<p role="status">${s.p==='claude'?t('This sign-in ran out. Start a new one to go on.'):t('This code ran out. Get a new one to go on.')}</p>${asGo('start',s.p==='claude'?t('Start again'):t('Get a new code'))}${s.p==='claude'?'':asRefused()}${later}`;
 if(v.state==='wait')return html`<p role="status">${t('That was a lot of new codes. Try again in an hour.')}</p>${asGo('close',t('Close'))}`;
 if(v.state==='missing')return html`<p>${t('Codex isn’t on this computer yet. Install it in a terminal, then try again.')}</p><pre class="signin-command">npm install -g @openai/codex</pre><div class="as-more"><button type="button" class="link" data-copy-command="npm install -g @openai/codex">${t('Copy command')}</button></div>${asGo('start',t('Try again'))}`;
 if(['failed','stopped'].includes(v.state))return html`<p role="status">${v.state==='failed'&&v.error?t(v.error):t('The sign-in didn’t finish. Try again.')}</p>${asGo('start',t('Try again'))}${s.p==='claude'?'':asRefused()}<div class="as-more">${asAccount(asLink)}${asLink('stop',t('Not now'))}</div>`;
 return s.off?later:html`${asWait(s.p==='claude'?t('Getting your sign-in from Claude…'):t('Getting a sign-in code from OpenAI…'))}${later}`}
function asDraw(){const s=aiSi,d=$('#ai-sheet');if(!s||!d)return;
 const n=AS_NAME[s.p],again=!s.choice&&(s.p==='chatgpt'||s.p==='claude'),c=state.chatgpt_own,done=s.say==='included';
 const title=s.title?s.title():s.p==='own'&&c?.signed_in&&!c.waiting&&(c.plan||!s.steps)?asOwnTitle(s):s.test&&!s.say?t('Signed in to {}',n):s.say&&s.say!=='auth'?asNotYet(n):again||s.p==='own'&&(c?.ended||c?.dead)?t('Sign in to {} again',n):s.setup?t('Sign in with {}',n):t('Sign in to {}',n),body=html`${s.off&&!done?html`<p class="as-off" role="status">${t('You’re offline. This goes on by itself once you’re back.')}</p>`:s.down&&/code|link/.test(s.v.state)?asDown(asLink):''}${asBody(s)}`;
 const h=s.setup?asuPage(s,title,body):html`<form method="dialog"><div class="snooze-heading"><h2 id="as-title">${title}</h2><button aria-label="${t('Close')}">×</button></div></form><div class="as-body">${body}</div>`;
 if(d.dataset.shown===h.s)return;const typed=d.querySelector('input')?.value,held=d.contains(document.activeElement)&&document.activeElement.tagName==='INPUT',open=d.querySelector('details')?.open;
 d.dataset.shown=h.s;setHTML(d,h);const f=d.querySelector('input');if(f&&typed)f.value=typed;if(f&&held)f.focus();if(open&&d.querySelector('details'))d.querySelector('details').open=true}
const asNotYet=n=>t('{} isn’t doing the work yet',n),asStays=()=>t('Your AI stays as it was');  // titles
const asCopy=text=>{try{navigator.clipboard?.writeText(text).catch(()=>{})}catch{}};
async function asClick(e){const s=aiSi,b=e.target.closest('[data-as]');if(!s||!b)return;const act=b.dataset.as;
 if(s.setup&&/^(close|stop|account)$/.test(act))return asuLeave(s);  // every way out is back to setup
 if(act==='open'){if(s.v.code)asCopy(s.v.code);s.opened=true;asKeep();setTimeout(asDraw,400);return}  // the link itself opens the page
 if(act==='close'||act==='stop'){asKept(null);if(act==='stop'){if(s.busy)s.quit=1;else asStop(s,s.v)}return $('#ai-sheet').close()}
 if(act==='choose')return lazyRun('aipick',()=>aiPick({from:s.from}));
 if(act==='account'){s.gone=1;$('#ai-sheet').close();return asAway()}
 if(act==='start')return asStart(s);
 if(act==='test')return asTest(s,true);
 if(act==='use')return s.use();
 if(act==='clip')return asClip();
 if(act==='app')return asApp(s);
 if(act==='paste'){s.paste=true;s.sent=false;s.steps=!state.chatgpt_own?.waiting;asKeep();asDraw();$('#ai-sheet input')?.focus();return}
 if(b.disabled)return;b.disabled=true;
 try{if(act==='cancel'){cgTried=true;await cgPost({do:'cancel'});s.setup?asuLeave(s):$('#ai-sheet').close()}else if(act==='plan'||act==='ask'){s.went=1;await cgPost({do:act==='ask'?'test':'use'})}else{cgTried=true;s.steps=s.bad=s.why=null;s.sent=false;s.paste=cgPastes();asKeep();await cgStart(act==='another')}}catch(err){errCaught(err);toast(err.message,true)}finally{b.disabled=false;chatgptOwnDraw();chatgptAsk();if(aiSi)asOwnPoll(aiSi)}}
async function asSubmit(e){const f=e.target.closest('[data-as-code]'),s=aiSi;if(!f)asKept(null);if(!f||!s)return;e.preventDefault();const code=f.elements.code.value.trim();if(!code)return f.elements.code.focus();
 f.elements.code.value='';const link=s.v;s.v={...s.v,state:'checking'};asDraw();if(!await asAsk(s,{do:'code',code,mark:link.mark})&&aiSi===s){s.v=link;asDraw();toast(s.off?t('Offline. Paste the code again once you’re back.'):t('Can’t reach your account right now. Try again.'),true)}asPoll(s)}
