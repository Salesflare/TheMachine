// Settings, Model: The Machine's own ChatGPT sign-in (machine/app/chatgpt_own.py), under the model's panel. Only where the
// Machine offers it (state.chatgpt_own). OpenAI's page opens in a tab of its own; its words, button and usage link are the
// ones OpenAI asks apps to use. The second choice, work it does by itself, shows once signed in and starts off.
// Its style comes with it; the button is dark with the logo, as OpenAI asks
document.head.append(Object.assign(document.createElement('style'),{textContent:`
#chatgpt-own .cg-go{display:inline-flex;align-items:center;gap:8px;background:var(--text);color:var(--bg);border-color:transparent;white-space:nowrap}
#chatgpt-own .cg-go .ai-mark{width:16px;height:16px;color:inherit}
#chatgpt-own .settings-list>div{flex-wrap:wrap}
#chatgpt-own .settings-list>div>.grow{flex:1 1 200px}
#chatgpt-own{margin-top:var(--sp-3)}
#chatgpt-own a{white-space:nowrap}
#chatgpt-own .cg-end{display:flex;flex-wrap:wrap;align-items:center;gap:16px}
#chatgpt-own .link{min-height:0;padding:4px 0;border:0;background:none;box-shadow:none;color:inherit;font:inherit;font-size:var(--fs-sm);text-decoration:underline;text-underline-offset:2px;white-space:nowrap}
#chatgpt-own a.primary{padding:8px 14px;border-radius:var(--r-sm);background:var(--mint);color:var(--charcoal);text-decoration:none}`}));
const CG_USAGE='https://chatgpt.com/settings/usage';
let cgTimer=null,cgBusy=false,cgTried=false;
// A work plan has one setting that only its admin can change; personal plans never read about it. Where the plan isn't known, only after a try
const CG_ADMIN='https://admin.openai.com/external-access?app=dynamic_agent&view=scopes';
const cgAdmin=c=>{const plan=(state.model_status?.plan||'').split(' ')[0],tried=cgTried||c.problem==='expired';
 return c.problem==='not_allowed'||!c.ended&&(/^(business|team)$/.test(plan)||tried&&!/^(free|go|plus|pro)$/.test(plan))};
const cgUsage=cls=>html`<a class="${cls}" href="${CG_USAGE}" target="_blank" rel="noopener">${t('Manage usage')} ↗</a>`;
// How it ended, for a person (own_chatgpt.Attempt's outcomes)
const CG_WHY={other_account:()=>t('That was another ChatGPT account than before.'),not_allowed:()=>t('Your work or school doesn’t allow this in ChatGPT yet.'),
 declined:()=>t('It wasn’t allowed on ChatGPT’s page. You can try again.'),expired:()=>t('Nothing came back from ChatGPT. Try again.'),
 openai_unreachable:()=>t('ChatGPT can’t be reached right now. Try again in a few minutes.'),not_saved:()=>t('Your Machine couldn’t save the sign-in. Try again.')};
function chatgptOwnDraw(){const c=state.chatgpt_own,after=$('#model-panel');if(!after)return;let box=$('#chatgpt-own');
 // OpenAI's page comes back to 127.0.0.1, the computer with the browser: elsewhere there is no sign-in to offer, only one to see and end
 const here=['127.0.0.1','localhost'].includes(location.hostname),dis=cgBusy?raw(' disabled'):'';
 if(!c||!here&&!c.signed_in){if(box)box.hidden=true;return}
 if(!box){box=document.createElement('div');box.id='chatgpt-own';box.className='model-panel';after.after(box)}box.hidden=false;
 const go=label=>html`<button type="button" class="cg-go" data-cg="sign_in"${dis}>${raw(aiMark('chatgpt'))}<span>${label}</span></button>`;
 const back=on=>html`<div><span class="grow"><strong>${t('Also for work it does by itself')}</strong><small>${t('Reviews, briefs and drafts it prepares. The messages for these go to OpenAI too.')}</small></span><button type="button" class="lookup-switch" role="switch" aria-checked="${on}" aria-label="${t('Also for work it does by itself')}" data-cg="background"${dis}></button></div>`;
 const why=c.vault===false?t('Your computer’s keyring is locked. Unlock it, then come back here.'):c.problem?(CG_WHY[c.problem]||(()=>t('The sign-in didn’t finish. Try again.')))():c.ended?t('ChatGPT ended this sign-in. Sign in again.'):'';
 const out=html`<button type="button" class="link" data-cg="sign_out"${dis}>${t('Sign out')}</button>`;let rows;
 if(c.signed_in&&c.plan)rows=html`<div><span class="grow"><strong>${t('Using ChatGPT plan')}</strong>${c.email?html`<small>${c.email}</small>`:''}${c.welcome?html`<small>${t('It counts toward your plan. You manage usage in ChatGPT’s settings.')} <button type="button" class="link" data-cg="seen"${dis}>${t('Got it')}</button></small>`:''}</span><span class="cg-end">${c.limited?'':cgUsage('link')}${out}</span></div>
${c.limited?html`<div><span class="grow"><strong>${t('Usage limit reached')}</strong><small>${t('Your plan, or your limit for The Machine. See it in ChatGPT’s settings.')}</small></span>${cgUsage('primary')}</div>`:''}${back(c.background)}`;
 // Someone OpenClaw already signed in with ChatGPT reads what this one adds
 else{const more=state.model_status?.chatgpt;
  rows=html`<div><span class="grow"><strong>${more?t('Faster answers with ChatGPT'):t('Use your ChatGPT plan')}</strong><small>${c.signed_in?t('You’re signed in, but The Machine may not use your plan yet.'):more?t('Connect The Machine itself to your ChatGPT plan, so small answers skip a step. It counts toward your plan.'):t('Small answers then come straight from ChatGPT. It counts toward your plan.')}</small><small>${t('Your question and the messages needed to answer it go to OpenAI.')} <a class="link" href="https://themachine.computer/privacy" target="_blank" rel="noopener">${t('Privacy')} ↗</a></small>${here&&cgAdmin(c)?html`<small>${t('Your work plan needs one setting first: set Use ChatGPT plan to Allowed.')} <a class="link" href="${CG_ADMIN}" target="_blank" rel="noopener">${t('Open the setting')} ↗</a> · <button type="button" class="link" data-cg="note">${t('Copy a note for your admin')}</button></small>`:''}${why&&here?html`<small class="upkeep-error">${why}${c.problem==='other_account'?html` <button type="button" class="link" data-cg="another"${dis}>${t('Use another account')}</button>`:''}</small>`:''}</span>${c.waiting?html`<span class="cg-end"><small>${t('Waiting for ChatGPT…')}</small>${here?html`<button type="button" class="link" data-cg="sign_in"${dis}>${t('Try again')}</button>`:''}<button type="button" class="link" data-cg="cancel"${dis}>${t('Cancel')}</button></span>`:html`<span class="cg-end">${here?go(t('Continue with ChatGPT')):''}${c.signed_in?out:''}</span>`}</div>`}
 const h=html`<div class="list settings-list">${rows}</div>`;if(box.dataset.shown!==h.s){box.dataset.shown=h.s;setHTML(box,h)}
 clearTimeout(cgTimer);if(c.waiting)cgTimer=setTimeout(()=>refresh().catch(()=>{}),3000)}
$('#settings-model').addEventListener('click',async e=>{const b=e.target.closest('[data-cg]');if(!b||cgBusy)return;const c=state.chatgpt_own,another=b.dataset.cg==='another',what=another?'sign_in':b.dataset.cg;
 if(what==='note'){try{await navigator.clipboard.writeText(t('Could you allow open-source apps to use our ChatGPT plan? It’s one setting: open {} and set “Use ChatGPT plan” to Allowed. It takes a global admin. I’d like to use it with The Machine (https://themachine.computer).',CG_ADMIN));toast(t('Copied. Send it to your admin.'))}catch(err){errCaught(err);toast(t('Couldn’t copy.'),true)}return}
 if(what==='cancel'||what==='sign_in'&&c.waiting)cgTried=true;
 if(what==='sign_out'&&!confirm(t('Sign out of ChatGPT here? Your Machine keeps working, with answers a little slower.')))return;
 // opened in the press itself, so the browser allows it
 const tab=what==='sign_in'&&!DEV.phoneApp?window.open('about:blank','_blank'):null;if(tab)tab.opener=null;
 cgBusy=true;chatgptOwnDraw();
 try{const r=await setPost('chatgpt_own',what==='sign_in'?{do:what,another}:what==='background'?{do:what,on:!c.background}:{do:what});
  state.chatgpt_own=r.chatgpt_own;if(r.url){if(tab)tab.location.href=r.url;else location.assign(r.url)}
  if(what==='sign_out')notice(r.confirmed?t('Signed out'):t('Signed out here. ChatGPT didn’t confirm: disconnect The Machine in its settings too.'))}
 catch(err){errCaught(err);tab?.close();toast(err.message,true)}finally{cgBusy=false;chatgptOwnDraw()}});
