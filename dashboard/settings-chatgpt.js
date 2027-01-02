// Settings, Model: The Machine's own ChatGPT sign-in (machine/app/chatgpt_own.py), under the model's panel. Only where the
// Machine offers it (state.chatgpt_own). OpenAI's page opens in a tab of its own; its words, button and usage link are the
// ones OpenAI asks apps to use. The second choice, work it does by itself, shows once signed in and starts off.
// Its style comes with it; its button's is in shell-chatgpt-ask.js
document.head.append(Object.assign(document.createElement('style'),{textContent:`
@media(max-width:560px){#chatgpt-own .cg-go{margin-top:var(--sp-2)}}
#chatgpt-own .settings-list>div{flex-wrap:wrap}
#chatgpt-own .settings-list>div>.grow{flex:1 1 200px}
#chatgpt-own{margin-top:var(--sp-3)}
#chatgpt-own summary{padding:4px 0;font-size:var(--fs-sm);cursor:pointer}
#chatgpt-own a{white-space:nowrap}
#chatgpt-own .cg-end{display:flex;flex-wrap:wrap;align-items:center;gap:16px}
#chatgpt-own .link{min-height:0;padding:4px 0;border:0;background:none;box-shadow:none;color:inherit;font:inherit;font-size:var(--fs-sm);text-decoration:underline;text-underline-offset:2px;white-space:nowrap}
#chatgpt-own a.primary{padding:8px 14px;border-radius:var(--r-sm);background:var(--mint);color:var(--charcoal);text-decoration:none}`}));
const CG_USAGE='https://chatgpt.com/settings/usage';
let cgTimer=null,cgBusy=false;
const cgUsage=cls=>html`<a class="${cls}" href="${CG_USAGE}" target="_blank" rel="noopener">${t('Manage usage')} ↗</a>`;
// How it ended, for a person (own_chatgpt.Attempt's outcomes). A work plan's admin setting is no error: cgAdmin's line says it, and OpenClaw's sign-in goes on
const CG_WHY={other_account:()=>t('That was another ChatGPT account than before.'),
 // with a free plan OpenAI's own page leaves only Cancel, which comes back as this
 declined:()=>t('It wasn’t allowed on ChatGPT’s page. You can try again.')+(cgMaybeFree()?' '+t('It needs a paid plan: Go, Plus, Pro or Business.'):''),expired:()=>t('That took too long. Try again.'),
 turned_down:()=>t('ChatGPT didn’t accept this sign-in, so nothing changed. It needs a paid plan: Go, Plus, Pro or Business. If you have one, try again.'),
 openai_unreachable:()=>t('ChatGPT can’t be reached right now. Try again in a few minutes.'),kept_before:()=>t('The new sign-in didn’t answer, so your Machine keeps the one it had.'),not_saved:()=>t('Your Machine couldn’t save the sign-in. Try again.'),
 restarted:()=>cgCut()};
// What goes on without it here (chatgpt_own_without)
const CG_OUT={none:()=>t('Sign out of ChatGPT here? Your Machine stops working until you choose an AI again.'),openclaw:()=>t('Sign out of ChatGPT here? Your Machine keeps working, with answers a little slower.'),
 other:()=>t('Sign out of ChatGPT here? Your Machine keeps working with the AI it uses now.'),
 included:c=>c.backup?t('Sign out of ChatGPT here? Included AI keeps doing the work, but ChatGPT no longer takes over when it’s used up.'):t('Sign out of ChatGPT here? Included AI keeps doing the work.')};
function chatgptOwnDraw(){const c=state.chatgpt_own,after=$('#model-panel');if(!after)return;let box=$('#chatgpt-own');
 // OpenAI's page comes back to 127.0.0.1 of the device with the browser: the Machine itself on its own computer, else The Machine's app
 // there (desktop/src/chatgpt.rs, mobile's SignInAnswer), which hands it over as `machinesignin`. A browser without it: they paste the
 // address in the sheet (shell-ai-signin.js), which has the whole wait
 const dis=cgBusy?raw(' disabled'):'';
 if(!c){if(box)box.hidden=true;return}
 if(!box){box=document.createElement('div');box.id='chatgpt-own';box.className='model-panel';after.after(box)}box.hidden=false;
 const go=label=>html`<button type="button" class="cg-go" data-cg="sign_in"${dis}>${raw(aiMark('chatgpt'))}<span>${label}</span></button>`;
 const mv=c.move,wait=mv==='background'?t('Questions you ask use your new sign-in. Reviews, briefs and drafts still run the old way until you turn this on.'):'',
  far=mv==='answer'?t('ChatGPT hasn’t answered your Machine yet. It tries again by itself, and everything works as before.'):mv==='model'?t('Your ChatGPT plan doesn’t have {}, so that work still goes the old way. Choose another model above.',c.no_model)
  :mv==='family'?t('Answers to your family’s questions can’t use this sign-in yet, so those still go the old way.'):mv==='switching'?cgSoon(c):'';
 const back=on=>html`<div><span class="grow"><strong>${t('Also for work it does by itself')}</strong><small>${t('Reviews, briefs and drafts it prepares. The messages for these go to OpenAI too.')}${wait?html`<br>${wait}`:''}${state.own_ai&&!on?' '+t('While this is off, your Machine only works when you ask it to.'):''}</small></span><button type="button" class="lookup-switch" role="switch" aria-checked="${on}" aria-label="${t('Also for work it does by itself')}" data-cg="background"${dis}></button></div>`;
 const why=c.vault===false?t('Your computer’s keyring is locked. Unlock it, then come back here.'):c.problem==='not_allowed'?'':c.problem?(CG_WHY[c.problem]||(()=>t('The sign-in didn’t finish. Try again.')))():c.ended?t('ChatGPT ended this sign-in. Sign in again.'):'';
 const oa=c.start?{trying:c.taking&&'chatgpt',failed:c.not_taken&&'chatgpt',problem:c.not_taken}:state.own_ai?.uses!=='chatgpt'&&state.own_ai;  // signed in, but the Machine works with another AI now (settings-own-ai.js)
 const out=html`<button type="button" class="link" data-cg="sign_out"${dis}>${t('Sign out')}</button>`;let rows;
 if(c.signed_in&&c.plan)rows=html`<div><span class="grow"><strong>${oa||c.backup?t('ChatGPT plan'):t('Using ChatGPT plan')}</strong>${c.start?html`<small>${cgWhy(c)[1]}</small>`:''}${c.backup?html`<small>${t('Your backup: it takes over when Included AI is used up.')}</small>`:''}${c.email?html`<small>${c.email}</small>`:''}${far?html`<small role="status">${far}</small>`:''}${c.spare?html`<small>${t('The Machine doesn’t need OpenClaw anymore. To turn it off:')} <code>assistant openclaw off</code></small>`:''}${c.welcome?html`<small>${t('It counts toward your plan. You manage usage in ChatGPT’s settings.')} <button type="button" class="link" data-cg="seen"${dis}>${t('Got it')}</button></small>`:''}${oa?.trying==='chatgpt'?html`<small role="status">${t('Trying it with a short question. This can take a minute.')}</small>`:oa?.failed==='chatgpt'&&oa.problem?html`<small class="upkeep-error">${t(oa.problem)}</small>`:''}${why?html`<small class="upkeep-error">${why}</small>`:''}</span><span class="cg-end">${c.limited||oa?'':cgUsage('link')}${out}${oa?html`<button type="button" ${raw(c.start?'data-cg="use"':'data-oa="chatgpt"')}${oa.trying?raw(' disabled'):c.start?dis:''}>${t('Use ChatGPT')}</button>`:''}</span></div>
${c.limited?html`<div><span class="grow"><strong>${t('Usage limit reached')}</strong><small>${t('Your plan, or your limit for The Machine. See it in ChatGPT’s settings.')}</small></span>${cgUsage('primary')}</div>`:''}${oa?'':back(c.background)}`;
 // Someone OpenClaw already signed in with ChatGPT reads what this one adds
 else{const more=!state.own_ai&&state.model_status?.chatgpt,short=c.problem&&!c.waiting&&!c.start&&cgAdmin(c);  // tried, and their admin has to allow it first
  rows=html`<div><span class="grow"><strong>${(mv==='sign_in'||c.start)&&!c.signed_in?cgWhy(c)[0]:more?t('Faster answers with ChatGPT'):t('Use your ChatGPT plan')}</strong>${short?html`${cgSetting(c)}<details><summary>${t('More')}</summary>`:''}<small>${(mv==='sign_in'||c.start)&&!c.signed_in?cgWhy(c)[1]:c.signed_in?t('You’re signed in, but The Machine isn’t allowed to use your plan yet.'):more?t('Connect The Machine itself to your ChatGPT plan, so small answers skip a step. It counts toward your plan.'):state.own_ai?t('Your Machine works with it. It counts toward your plan.'):t('Small answers then come straight from ChatGPT. It counts toward your plan.')}</small><small>${state.own_ai||mv||c.start?t('What your Machine reads to answer and to work goes to OpenAI.'):t('Your question and the messages needed to answer it go to OpenAI.')}${cgPaid(c)?' '+t('It needs a paid plan: Go, Plus, Pro or Business.'):''} <a class="link" href="https://themachine.computer/privacy" target="_blank" rel="noopener">${t('Privacy')} ↗</a></small>${cgAdmin(c)?html`${cgAdminSaid(c,short)}${state.own_ai?'':html`<small>${t('Without it, everything keeps working as it does now.')}</small>`}`:''}${c.waiting||cgPastes()?'':cgExpect()}${short?raw('</details>'):''}${why?html`<small class="upkeep-error">${why}${c.problem==='other_account'?html` <button type="button" class="link" data-cg="another"${dis}>${t('Use another account')}</button>`:''}</small>`:''}</span>${c.waiting?html`<span class="cg-end"><small>${t('Waiting for ChatGPT…')}</small><button type="button" class="link" data-cg="sheet">${t('Show')}</button></span>`:html`<span class="cg-end">${go(mv?t('Sign in with ChatGPT'):t('Continue with ChatGPT'))}${c.signed_in?out:''}</span>`}</div>`}
 const h=html`<div class="list settings-list">${rows}</div>`;if(box.dataset.shown!==h.s){box.dataset.shown=h.s;setHTML(box,h)}
 clearTimeout(cgTimer);if(c.waiting||c.taking)cgTimer=setTimeout(()=>refresh().catch(()=>{}),3000)}
$('#settings-model').addEventListener('click',async e=>{const b=e.target.closest('[data-cg]');if(!b||cgBusy)return;const c=state.chatgpt_own,another=b.dataset.cg==='another',what=another?'sign_in':b.dataset.cg;
 const steps=what==='sign_in'&&!another&&cgPastes();if(what==='sheet'||steps)return lazyRun('aisheet',()=>aiSheet('own',{from:b,steps}));
 if(what==='sign_out'&&!confirm((CG_OUT[c.without]||CG_OUT.none)(c)))return;
 try{const going=what==='sign_in'?cgStart(another):cgPost(what==='background'?{do:what,on:!c.background}:{do:what});cgBusy=true;chatgptOwnDraw();const r=await going;if(what==='sign_in')lazyRun('aisheet',()=>aiSheet('own',{from:b}));
  if(what==='sign_out')notice(r.confirmed?t('Signed out'):t('Signed out here. ChatGPT didn’t confirm: disconnect The Machine in its settings too.'))}
 catch(err){errCaught(err);toast(err.message,true)}finally{cgBusy=false;chatgptOwnDraw();chatgptAsk()}});
// What the browser came back with. It holds a one-time code: only to the Machine, never shown again
async function cgAnswer(address){if(cgBusy||!state.chatgpt_own?.waiting)return;cgBusy=true;chatgptOwnDraw();
 try{state.chatgpt_own=(await setPost('chatgpt_own',address?{do:'answer',address}:{do:'cancel'})).chatgpt_own}
 catch(err){errCaught(err);const s=self.aiSi;if(s?.p==='own'){await asSoon(refresh()).catch(()=>{});
  // ended meanwhile (own_chatgpt.WAIT): the steps again, whose button makes a new link
  Object.assign(s,state.chatgpt_own?.waiting?{bad:err.message}:{why:'late',steps:true,paste:true})}else toast(err.message,true)}finally{cgBusy=false;chatgptOwnDraw();if(self.aiSi?.p==='own')asOwnPoll(aiSi)}}
addEventListener('machinesignin',e=>{if(typeof e.detail==='string')cgAnswer(e.detail);
 else if(self.aiSi?.p==='own'&&state.chatgpt_own?.away){aiSi.paste=true;asDraw()}});  // the app stopped listening, before the link ran out: they paste
