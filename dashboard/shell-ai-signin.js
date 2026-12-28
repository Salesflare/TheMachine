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
.as-body .as-say{gap:var(--sp-3);color:var(--text);font-size:inherit;line-height:1.5}.as-steps{display:grid;gap:10px;margin:0;padding-left:1.4em;line-height:1.5}.as-steps li{padding-left:4px}
.as-more{display:flex;flex-wrap:wrap;gap:8px 18px}
.as-body .link{min-height:0;margin:0;padding:4px 0;border:0;background:none;box-shadow:none;color:var(--muted);font:inherit;font-size:var(--fs-sm);text-align:left;text-decoration:underline;text-underline-offset:2px}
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
const asKeep=()=>asKept({p:aiSi.p,at:aiSi.since,opened:aiSi.opened});
// A request the network dropped may never end: after 15 seconds it counts as no answer, and the usual way back goes on
const asSoon=(p,left=15e3)=>{let n;return Promise.race([p,new Promise((_,no)=>{n=setTimeout(()=>no(new TypeError('no answer')),left)})]).finally(()=>clearTimeout(n))};
// #signin-ai=<which> (emails, Telegram, a tapped notification), or the sheet this page had before it loaded again. A tapped
// notification may know more than a page that was open: how things stand now is read before the link is let go
let aiLinking;
async function aiSheetLink(){if(aiLinking)return;aiLinking=1;try{await asLinked()}finally{aiLinking=0}}
async function asLinked(){while(aiSi&&!$('#ai-sheet')?.open)await new Promise(r=>setTimeout(r,60));if(aiSi)return;  // one just closing: right after it
 const m=/^#signin-ai=(chatgpt|claude|codex)$/.exec(location.hash),k=asKept(),p=m?m[1]:k?.p;if(!p)return;const back=k?.p===p;
 // the ChatGPT this Machine works with may be its own sign-in: that one's sheet
 const own=()=>{const c=state.chatgpt_own;return (p==='own'||p==='chatgpt')&&(c?.dead||c?.waiting)&&c},out=()=>back||p==='codex'||own()||(state.needs_you||[]).some(i=>i.sheet===p);
 // nothing read: the link stays, and the next read that works comes back to it (openConnectLink)
 for(let n=0;m&&n<3&&!out();n++){if(!await asSoon(refresh()).catch(()=>false)||aiSi||location.hash!==m[0])return;if(!shownCached)break}
 if(m)history.replaceState(history.state,'',location.pathname+location.search);
 if(own()||p==='own'){if(own()&&(m||own().waiting))aiSheet('own');else asKept(null);return}
 // a link in an old message, with that sign-in working again: nothing to do
 if(!out()){toast(t('You’re signed in to {} already.',AS_NAME[p]));return}
 aiSheet(p)}
async function aiSheet(p,{have,from,steps}={}){if(p==='chatgpt'&&state.chatgpt_own?.dead)p='own';if(!state.manage_url&&/^(chatgpt|claude)$/.test(p))return showSettings('model');
 const kept=asKept(),back=kept?.p===p,s=aiSi={p,from,back,steps,v:{state:have?'done':'starting'},off:!navigator.onLine,opened:back&&kept.opened,since:back?kept.at:Date.now()};
 let d=$('#ai-sheet');if(!d){d=make('dialog',{id:'ai-sheet','aria-labelledby':'as-title'});document.body.append(d);d.addEventListener('click',asClick);d.addEventListener('submit',asSubmit);d.addEventListener('close',asClosed);
  for(const on of ['input','change'])d.addEventListener(on,e=>{const f=e.target.closest('[data-as-address]'),x=f?.value.trim();if(x&&(on==='change'||x.includes('state=')))asAnswer(f)})}
 if(p==='own')await lazyPart('settings').then(()=>lazyPart('chatgptask')).then(()=>lazyPart('chatgptown'));
 if(aiSi!==s)return;if(!have)asKeep();
 delete d.dataset.shown;asDraw();if(!d.open)d.showModal();
 if(have)return;if(p==='own')return asOwnPoll(s);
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
 const v=await asAsk(s,{do:'start',...s.p==='claude'?{renew:true}:{}});s.busy=0;if(s.quit)asStop(s,v);if(aiSi===s){s.again=!v;asPoll(s)}}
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
function asDone(s){if(s.p==='codex'){asKept(null);if(lazyIn('connections')){connectList=null;if($('#connect-add')?.offsetParent)connectAdd(true)}return}
 if(s.test!==s.v.at){s.test=s.v.at;asTest(s)}}
async function asTest(s,again){s.say=null;s.asked=Date.now();asDraw();
 try{state.ai_test=(await asSoon(sharePost('ai_test',{at:s.test,name:AS_NAME[s.p],...again?{again:true}:{}}))).ai_test;
  if(!state.ai_test)return await lazyPart('aiswitch').then(()=>asIncluded(s))}catch(e){errCaught(e)}  // Included AI does the work: nothing to ask theirs. An error: the Machine starts again after a sign-in, asked again below
 asTestPoll(s)}
function asTestPoll(s){clearTimeout(s.timer);if(aiSi!==s)return;const r=state.ai_test?.at===s.test?state.ai_test:null;
 if(!s.say&&r&&!['starting','testing'].includes(r.state))s.say=r.state==='failed'?r.why||'timeout':r.state;asDraw();
 if(s.say){asKept(null);needsYouPlace();return}
 s.timer=setTimeout(()=>asSoon(refresh()).catch(()=>{}).then(()=>{if(aiSi!==s)return;state.ai_test?.at===s.test||Date.now()-s.asked<8000?asTestPoll(s):asTest(s)}),3000)}
function asOwnPoll(s){clearTimeout(s.timer);if(aiSi!==s)return;asDraw();if(state.chatgpt_own?.waiting)s.timer=setTimeout(()=>asSoon(refresh()).catch(()=>{}).then(()=>asOwnPoll(s)),3000)}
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
  if(s.p==='codex')return html`<p role="status">${t('Codex is signed in. Hand a coding to-do to Codex to use it.')}</p>${asGo('close',t('Done'))}`;
  if(/works|limit/.test(s.say))return html`<p role="status">${s.say==='works'?t('It works. Your {} is doing the work.',n):t('Your sign-in works. Only its limit is reached.')}</p>${asGo('close',t('Done'))}`;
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
// The Machine's own ChatGPT sign-in: ChatGPT's page comes back by itself where The Machine's app or the Machine's own computer hears it, else its address is pasted here
function asOwn(){const c=state.chatgpt_own||{};
 if(c.signed_in&&c.plan&&!c.waiting)return html`<p role="status">${c.move==='switching'?cgSoon(c):t('You’re signed in to ChatGPT.')}</p>${asGo('close',t('Done'))}`;
 if(!c.waiting&&(aiSi.steps||!c.problem&&!cgTried)){const [head,line]=cgWhy(c),far=cgPastes();return html`${far&&!c.dead?'':html`<p><strong>${head}</strong> ${line}</p>`}${far?html`<ol class="as-steps"><li>${t('Say yes on ChatGPT’s page. It says it hasn’t verified The Machine. That’s expected.')}</li><li>${t('Your browser then shows a page that doesn’t open. That’s right.')}</li><li>${t('Copy that page’s address, come back here and paste it.')}</li></ol>`:''}<button type="button" class="cg-go" data-as="own"><i class="via-ico via-chatgpt" aria-hidden="true"></i><span>${t('Sign in with ChatGPT')}</span></button>${far?html`<small class="cg-expect">${cgPaid(c)?t('Needs a paid plan.')+' ':''}${t('In The Machine’s app you skip steps 2 and 3.')}</small>`:cgExpect(cgPaid(c))}<div class="as-more">${asLink('close',t('Not now'))}</div>`}
 if(!c.waiting)return html`${c.problem==='not_allowed'?'':html`<p role="status">${(CG_WHY[c.problem]||(()=>t('The sign-in didn’t finish. Try again.')))()}</p>`}${c.problem&&cgAdmin(c)?cgAdminSaid():''}${asGo('own',t('Try again'))}<div class="as-more">${c.problem==='other_account'?asLink('another',t('Use another account')):''}${asLink('close',t('Not now'))}</div>`;
 const paste=aiSi.paste||c.away&&cgPastes(),bad=aiSi.bad&&html`<p role="alert">${aiSi.bad}</p>`;
 // Theirs to do now: no spinner, and one press that pastes, where the browser can
 return paste?html`<label class="as-say">${t('Did you say yes? Copy the address of the page that didn’t open and paste it here:')}<input type="text" data-as-address autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="http://127.0.0.1…"></label>${bad||''}${navigator.clipboard?.readText?asGo('clip',t('Paste the address')):''}<div class="as-more">${asLink('own',t('Open ChatGPT again'))}${asLink('cancel',t('Cancel'))}</div>`
 :html`<p>${t('Say yes on ChatGPT’s page.')}</p>${bad||''}${asWait(t('Waiting for ChatGPT…'))}<div class="as-more">${asLink('own',t('Open ChatGPT again'))}${asLink('paste',t('Paste the address'))}${asLink('cancel',t('Cancel'))}</div>`}
function asDraw(){const s=aiSi,d=$('#ai-sheet');if(!s||!d)return;
 const n=AS_NAME[s.p],again=s.p==='chatgpt'||s.p==='claude',c=state.chatgpt_own,done=/works|limit|included/.test(s.say);
 const h=html`<form method="dialog"><div class="snooze-heading"><h2 id="as-title">${again||s.p==='own'&&(c?.ended||c?.dead)?t('Sign in to {} again',n):t('Sign in to {}',n)}</h2><button aria-label="${t('Close')}">×</button></div></form><div class="as-body">${s.off&&!done?html`<p class="as-off" role="status">${t('You’re offline. This goes on by itself once you’re back.')}</p>`:s.down&&/code|link/.test(s.v.state)?asDown(asLink):''}${asBody(s)}</div>`;
 if(d.dataset.shown===h.s)return;const typed=d.querySelector('input')?.value,held=d.contains(document.activeElement)&&document.activeElement.tagName==='INPUT',open=d.querySelector('details')?.open;
 d.dataset.shown=h.s;setHTML(d,h);const f=d.querySelector('input');if(f&&typed)f.value=typed;if(f&&held)f.focus();if(open&&d.querySelector('details'))d.querySelector('details').open=true}
const asCopy=text=>{try{navigator.clipboard?.writeText(text).catch(()=>{})}catch{}};
async function asClick(e){const s=aiSi,b=e.target.closest('[data-as]');if(!s||!b)return;const act=b.dataset.as;
 if(act==='open'){if(s.v.code)asCopy(s.v.code);s.opened=true;asKeep();setTimeout(asDraw,400);return}  // the link itself opens the page
 if(act==='close'||act==='stop'){asKept(null);if(act==='stop'){if(s.busy)s.quit=1;else asStop(s,s.v)}return $('#ai-sheet').close()}
 if(act==='account'){s.gone=1;$('#ai-sheet').close();return asAway()}
 if(act==='start')return asStart(s);
 if(act==='test')return asTest(s,true);
 if(act==='use')return s.use();
 if(act==='paste'){s.paste=true;asDraw();$('#ai-sheet input')?.focus();return}
 if(act==='clip'){const f=$('#ai-sheet [data-as-address]'),text=await navigator.clipboard.readText().catch(()=>'');if(!f?.isConnected)return;if(!text.trim())return f.focus();f.value=text;return asAnswer(f)}
 if(b.disabled)return;b.disabled=true;
 try{if(act==='cancel'){cgTried=true;await cgPost({do:'cancel'});$('#ai-sheet').close()}else{cgTried=true;s.steps=s.bad=null;await cgStart(act==='another')}}catch(err){errCaught(err);toast(err.message,true)}finally{b.disabled=false;asDraw();chatgptOwnDraw();chatgptAsk();if(aiSi)asOwnPoll(aiSi)}}
async function asSubmit(e){const f=e.target.closest('[data-as-code]'),s=aiSi;if(!f)asKept(null);if(!f||!s)return;e.preventDefault();const code=f.elements.code.value.trim();if(!code)return f.elements.code.focus();
 f.elements.code.value='';const link=s.v;s.v={...s.v,state:'checking'};asDraw();if(!await asAsk(s,{do:'code',code,mark:link.mark})&&aiSi===s){s.v=link;asDraw();toast(s.off?t('Offline. Paste the code again once you’re back.'):t('Can’t reach your account right now. Try again.'),true)}asPoll(s)}
// ChatGPT's answer holds a one-time code: only to the Machine, never shown again
async function asAnswer(f){const text=f.value.trim();f.value='';if(aiSi)Object.assign(aiSi,{paste:true,bad:null});await cgAnswer(text);asDraw();chatgptAsk()}
