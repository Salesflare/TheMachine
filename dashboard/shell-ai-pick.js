// A lazy part (dashboard_parts.LAZY 'aipick'): choosing which AI does the work, in the sign-in sheet's window (shell-ai-signin.js),
// from Needs you, the setup card and Settings, Model. Included AI, a ChatGPT or Claude plan, or an API key. The account runs it
// (/_machine/ai-pick, the cloud's ai_pick.py): the AI in use goes on until the new one answered a short question. An account
// that can't yet: its own page, as before (asAway). An API key goes out once, in its own request, and is never kept or shown.
// aiSi here: d (what the account says), view (list, key, going, end), watch (this window follows a choice), slow (no answer yet)
document.head.append(Object.assign(document.createElement('style'),{textContent:`
.ap-list{list-style:none;margin:calc(-1*var(--sp-2)) 0 0;padding:0;display:grid;grid-template-columns:28px 1fr auto;column-gap:14px}
.ap-list li{display:grid;grid-column:1/-1;grid-template-columns:subgrid;align-items:center;min-height:48px;padding:12px 0;border-top:1px solid var(--border)}.ap-list li:first-child{border-top:0}
.ap-mark{display:grid;place-items:center;width:28px;height:28px}.ap-mark :is(i,img){width:24px;height:24px;opacity:1}
.ap-what{min-width:0;display:grid;gap:2px}.ap-what b{font-weight:600}.ap-what small{color:var(--muted);line-height:1.4;text-wrap:balance}
.ap-list button,.ap-used{min-width:86px;margin:0;text-align:center}.ap-list button{min-height:40px}.ap-used{color:var(--muted);font-size:var(--fs-sm)}
#ai-sheet .ap-key select{width:100%;margin:0;box-sizing:border-box}`}));
const AP_NAME={included:'Included AI',chatgpt:'ChatGPT',claude:'Claude'},AP_BAD='That key didn’t work. Check it and paste it again.';
// What the account can say about a key (its ai_keys.py)
const AP_SAID=['Your {} account has no credits, or it reached its spending limit. Add credits or raise the limit, then save the key again.','Your {} account has no credits, or it reached its spending limit. Use another AI, or save the key again once that is solved.','This key isn’t allowed to use {}’s models. Give it full access there, or make a new key.','Your OpenAI key can’t use {}. Allow it in your OpenAI project and save the key again, or use another AI.','Your {} key can’t use {}. Allow it there and save the key again, or use another AI.','{} couldn’t check the key just now. Try again in a minute.','Couldn’t reach {} to check the key. Try again in a minute.'];
// The page behind the window says what the account says now; after it closed halfway, until the choice is settled, which is then said (apOn)
const apSaid=()=>{refresh().then(needsYouPlace,()=>{});if(lazyIn('aisource'))aiSourceCall()},apOn=()=>aiSi||apCall().then(v=>{const g=v?.going;apSaid();if(apGoing(g))setTimeout(apOn,5e3);else if(g?.step==='done')asSay(apDone(apLast,g),apLast.held);else if(g?.step==='failed')asSay(apWhy(g))},()=>setTimeout(apOn,9e3));
let apLast;
// was: the AI before this choice. The same one, signed in to again, does the work again
const apDone=(s,g)=>AP_NAME[g.ai]?asWorks(AP_NAME[g.ai],s.was===g.ai):t('Your {} key does the work from now on.',g.name);
const apGoing=g=>['adding','trying'].includes(g?.step);
// null: this account or Machine can't do it here
async function apCall(body){const r=await asSoon(fetch('/_machine/ai-pick',{credentials:'same-origin',redirect:'manual',cache:'no-store',...body&&{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}}),body?.key?3e4:15e3);
 if([401,404,409].includes(r.status))return null;if(!r.ok)throw Error('unavailable');return r.json()}
async function aiPick({from,watch,already}={}){await lazyPart('aisheet');const s=apLast=aiSi={p:'pick',held:aiSi?.held||asHeld(),from,watch,already,gone:1,v:{state:'pick'},view:watch?'going':'list'};asKept(null);
 s.title=()=>s.view==='key'?t('Use an API key'):s.view==='end'&&s.d.using!=null?asStays():s.d?.using!=null?t('Change your AI'):t('Pick your AI');s.pick=()=>apBody(s);
 const d=asDialog(),open=()=>{if(aiSi!==s)return;delete d.dataset.shown;d.classList.remove('as-setup');asDraw();asCalm();if(!d.open)d.showModal()};if(!d.apReady){d.apReady=1;d.addEventListener('click',apClick);d.addEventListener('submit',apSubmit);d.addEventListener('close',()=>{if(apLast.watch){apLast.watch=0;setTimeout(apOn,2e3)}});d.addEventListener('change',e=>{if(e.target.name==='service'&&aiSi)aiSi.service=e.target.value})}
 // most answers are there at once: the window opens whole, not empty first
 const got=apLoad(s);if(d.open||await Promise.race([got,new Promise(r=>setTimeout(r,500,'slow'))])==='slow')open();if(await got&&!d.open)open()}
// false: this window is over, or their account's page opens
async function apLoad(s,body){clearTimeout(s.timer);let v;try{v=await apCall(body)}catch(e){errCaught(e);if(aiSi!==s)return false;s.fails=(s.fails||0)+1;s.slow=!s.watch||s.fails>2;if(s.watch)s.timer=setTimeout(()=>apLoad(s),4000);asDraw();return true}
 if(aiSi!==s)return false;if(!v){const d=$('#ai-sheet');if(d.open)d.close();else aiSi=null;asAway();return false}
 s.fails=0;s.slow=false;s.d=v;const g=v.going;if(v.busy)s.already=1;if(g?.step!=='done'&&s.was===undefined)s.was=v.using;
 if(v.refused&&s.view==='key')s.said=v.refused;else if(apGoing(g)||s.watch&&g?.step==='signin'){s.watch=1;s.view='going';s.timer=setTimeout(()=>apLoad(s),3000)}
 else if(s.watch&&g){s.watch=0;s.view='end';apSaid();if(g.step==='done'){asEnd(s,apDone(s,g),1);return false}}
 else if(s.view==='going')s.view='list';
 asDraw();return true}
const apName=g=>AP_NAME[g.ai]||t('{} key',g.name);
// Why it stays as it was
const apWhy=g=>({rate_limit:t('{} is at its usage limit, so nothing changed.',apName(g)),billing:t('{} has no credits left, so nothing changed.',apName(g)),auth:AP_NAME[g.ai]?t('{} didn’t accept the sign-in, so nothing changed.',g.name):t('Your {} key didn’t work, so nothing changed.',g.name),no_model:t('Your {} account has no model your Machine can use, so nothing changed.',g.name)}[g.why]||t('{} didn’t answer, so nothing changed.',apName(g)));
function apRow(r){const line={included:t('Smaller models. No sign-in needed.'),chatgpt:t('Go, Plus, Pro or Business plan.'),claude:t('Pro, Max, Team or Enterprise plan.')}[r.ai],go=(act,label)=>html`<button type="button" data-ap="${act}" data-ai="${r.ai}" aria-label="${AP_NAME[r.ai]}: ${label}">${label}</button>`;
 return html`<li><span class="ap-mark">${r.ai==='included'?html`<img src="brand/avatar.png" alt="" width="24" height="24">`:html`<i class="via-ico via-${r.ai}" aria-hidden="true"></i>`}</span><span class="ap-what"><b translate="no">${AP_NAME[r.ai]}</b><small>${r.state==='ended'?t('Your sign-in ended.'):r.state==='used_up'?t('Used up until {}.',pauseWhen(r.resets_at)):line}</small></span>${r.state==='in_use'?html`<span class="ap-used">${t('In use')}</span>`:r.state==='use'?go('use',t('Use it')):r.state==='used_up'?'':go('sign',r.state==='ended'?t('Sign in again'):t('Sign in'))}</li>`}
function apBody(s){const v=s.d,g=v?.going;
 if(s.slow)return html`<p class="as-off" role="status">${t('Can’t reach your account right now.')}</p>${s.watch?'':html`<button type="button" class="primary" data-ap="load">${t('Try again')}</button>`}<div class="as-more">${asLink('account',t('Manage on your account'))}</div>`;
 if(s.view==='key')return html`<form class="as-body ap-key"><label>${t('Service')}<select name="service" required${s.busy?raw(' disabled'):''}>${s.service?'':html`<option value="">${t('Choose a service')}</option>`}${v.keys.map(k=>html`<option value="${k.id}"${k.id===s.service?raw(' selected'):''}>${k.name}</option>`)}</select></label><label>${t('API key')}<input type="password" name="key" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="500" placeholder="${t('Paste your key')}"${s.said?raw(' aria-invalid="true"'):''}${s.busy?raw(' disabled'):''}></label>${s.busy?asWait(t('Trying your key with a short question…')):s.said?html`<p role="alert">${s.said.text===AP_BAD?t('{} didn’t accept this key. Copy it again, or make a new one.',v.keys.find(k=>k.id===s.service)?.name||''):AP_SAID.includes(s.said.text)?t(s.said.text,...s.said.names):t('That didn’t work. Try again.')}</p>`:html`<p class="muted">${t('Your Machine tries it with a short question before it saves it.')}</p>`}<button class="primary"${s.busy?raw(' disabled'):''}>${t('Connect')}</button></form><div class="as-more"><button type="button" class="link" data-ap="list">${t('Back')}</button></div>`;
 if(s.view==='going')return html`${s.already?html`<p>${t('Already trying another AI')}</p>`:''}${asWait(g?.name?t('Trying {} with a short question. This can take a minute.',apName(g)):t('One moment…'))}<p class="muted">${v?.using!=null&&v.using!==g?.ai?(AP_NAME[v.using]?t('{} keeps doing the work until then.',AP_NAME[v.using]):t('The AI you have keeps doing the work until then.'))+' ':''}${t('You can close this window.')}</p>`;
 if(s.view==='end'){const plan=/^(chatgpt|claude)$/.test(g.ai),again=plan&&g.why==='auth'?['sign',t('Sign in again')]:AP_NAME[g.ai]?['use',t('Try again')]:['key',t('Try again')];
  return html`<p role="status">${apWhy(g)}</p><button type="button" class="primary" data-ap="${again[0]}" data-ai="${g.ai}">${again[1]}</button><div class="as-more"><button type="button" class="link" data-ap="list">${t('Use another AI')}</button></div>`}
 if(!v)return asWait(t('One moment…'));
 const other=v.using!=null&&!AP_NAME[v.using];
 return html`${other?html`<p>${v.name?t('Your {} key is doing the work.',v.name):t('Your own AI is doing the work.')}</p>`:''}<ul class="ap-list">${v.rows.map(apRow)}</ul><div class="as-more"><button type="button" class="link" data-ap="key">${t('Use an API key')}</button></div>`}
async function apClick(e){const s=aiSi,b=e.target.closest('[data-ap]');if(!s||!b||s.busy&&b.dataset.ap!=='list')return;const act=b.dataset.ap,ai=b.dataset.ai;
 if(act==='load'){s.slow=false;asDraw();return apLoad(s)}
 if(act==='list'||act==='key'){s.view=act;s.said=null;s.busy=s.watch=0;if(act==='key'&&s.d.keys.some(k=>k.id===ai))s.service=ai;asDraw();if(act==='key')$(s.service?'#ai-sheet input':'#ai-sheet select').focus();else apLoad(s);return}
 if(act==='sign'){const own=s.d.rows.find(r=>r.ai===ai)?.own;return own?aiSheet('own',{from:s.from,steps:true}):aiSheet(ai,{from:s.from,choice:1})}
 s.busy=1;b.disabled=true;s.watch=1;s.already=0;await apLoad(s,{ai});s.busy=0;if(aiSi===s&&s.fails){b.disabled=false;toast(t('Can’t reach your account right now. Try again.'),true)}}
async function apSubmit(e){const f=e.target.closest('.ap-key'),s=aiSi;if(!f||!s)return;e.preventDefault();const key=f.elements.key.value.trim();if(s.busy)return;if(!f.elements.service.value)return f.elements.service.focus();if(!key)return f.elements.key.focus();
 s.service=f.elements.service.value;s.already=0;s.busy=1;s.said=null;asDraw();s.watch=1;const mine=s.turn=(s.turn||0)+1;await apLoad(s,{provider:s.service,key});if(aiSi!==s||s.turn!==mine)return;s.busy=0;if(s.view!=='key')return;
 s.watch=0;if(s.fails){clearTimeout(s.timer);s.said={}}asDraw();$('#ai-sheet input').focus()}
addEventListener('online',()=>{if(aiSi?.p==='pick'&&!aiSi.busy){aiSi.off=false;apLoad(aiSi)}});
