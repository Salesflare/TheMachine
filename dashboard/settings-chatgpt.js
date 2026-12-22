// Settings, Model: The Machine's own ChatGPT sign-in (machine/app/chatgpt_own.py), under the model's panel. Only where the
// Machine offers it (state.chatgpt_own). OpenAI's page opens in a tab of its own; its words, button and usage link are the
// ones OpenAI asks apps to use. The second choice, work it does by itself, starts unticked.
const CG_USAGE='https://chatgpt.com/settings/usage';
let cgBack=false,cgTimer=null,cgBusy=false;
const cgUsage=cls=>html`<a class="${cls}" href="${CG_USAGE}" target="_blank" rel="noopener">${t('Manage usage')} ↗</a>`;
function chatgptOwnDraw(){const c=state.chatgpt_own,after=$('#model-panel');if(!after)return;let box=$('#chatgpt-own');
 if(!c){if(box)box.hidden=true;return}
 if(!box){box=document.createElement('div');box.id='chatgpt-own';box.className='model-panel';after.after(box)}box.hidden=false;
 const here=location.hostname==='127.0.0.1',dis=cgBusy?raw(' disabled'):'';
 const go=label=>html`<button type="button" class="cg-go" data-cg="sign_in"${dis}>${raw(aiMark('chatgpt'))}<span>${label}</span></button>`;
 const back=(on,attr)=>html`<div><span class="grow"><strong>${t('Also for work it does by itself')}</strong><small>${t('Reviews, briefs and drafts it prepares.')}</small></span><button type="button" class="lookup-switch" role="switch" aria-checked="${on}" aria-label="${t('Also for work it does by itself')}" data-cg="${attr}"${dis}></button></div>`;
 const why=c.vault===false?t('Your computer’s keyring is locked. Unlock it, then come back here.'):c.problem==='other_account'?t('That was another ChatGPT account than before.'):c.problem?t('The sign-in didn’t finish. Try again.'):c.ended?t('ChatGPT ended this sign-in. Sign in again.'):'';
 let rows;
 if(c.signed_in&&c.plan)rows=html`<div><span class="grow"><strong>${t('Using ChatGPT plan')}</strong><small>${c.email||t('What you ask goes straight to ChatGPT.')}</small></span>${c.limited?'':cgUsage('link')}<button type="button" class="link" data-cg="sign_out"${dis}>${t('Sign out')}</button></div>
${c.limited?html`<div><span class="grow"><strong>${t('Usage limit reached')}</strong><small>${t('Your plan, or your limit for The Machine. See it in ChatGPT’s settings.')}</small></span>${cgUsage('primary')}</div>`:''}
${c.welcome?html`<div><span class="grow"><strong>${t('You’re using your ChatGPT plan')}</strong><small>${t('What The Machine sends to ChatGPT counts toward your plan. You manage it in ChatGPT’s settings.')}</small></span><button type="button" data-cg="seen"${dis}>${t('Got it')}</button></div>`:''}${back(c.background,'background')}`;
 else rows=html`<div><span class="grow"><strong>${t('Use your ChatGPT plan')}</strong><small>${c.signed_in?t('You’re signed in, but The Machine may not use your plan yet.'):t('What you ask goes straight to ChatGPT, so answers come sooner. It counts toward your plan.')}</small>${why?html`<small class="upkeep-error">${why}${c.problem==='other_account'?html` <button type="button" class="link" data-cg="another"${dis}>${t('Use another account')}</button>`:''}</small>`:here?'':html`<small>${t('Sign in with a browser on the computer The Machine runs on.')}</small>`}</span>${c.waiting?html`<small>${t('Waiting for ChatGPT…')}</small><button type="button" class="link" data-cg="cancel"${dis}>${t('Cancel')}</button>`:go(t('Continue with ChatGPT'))}</div>${c.waiting?'':back(cgBack,'choose')}`;
 const h=html`<div class="list settings-list">${rows}</div>`;if(box.dataset.shown!==h.s){box.dataset.shown=h.s;setHTML(box,h)}
 clearTimeout(cgTimer);if(c.waiting)cgTimer=setTimeout(()=>refresh().catch(()=>{}),3000)}
$('#settings-model').addEventListener('click',async e=>{const b=e.target.closest('[data-cg]');if(!b||cgBusy)return;const c=state.chatgpt_own,another=b.dataset.cg==='another',what=another?'sign_in':b.dataset.cg;
 if(what==='choose'){cgBack=!cgBack;chatgptOwnDraw();return}
 if(what==='sign_out'&&!confirm(t('Sign out of ChatGPT here? Your Machine keeps working, with answers a little slower.')))return;
 // opened in the press itself, so the browser allows it
 const tab=what==='sign_in'&&!DEV.phoneApp?window.open('about:blank','_blank'):null;if(tab)tab.opener=null;
 cgBusy=true;chatgptOwnDraw();
 try{const r=await setPost('chatgpt_own',what==='sign_in'?{do:what,background:cgBack,another}:what==='background'?{do:what,on:!c.background}:{do:what});
  state.chatgpt_own=r.chatgpt_own;if(r.url){if(tab)tab.location.href=r.url;else location.assign(r.url)}
  if(what==='sign_out'){cgBack=false;notice(r.confirmed?t('Signed out'):t('Signed out here. ChatGPT didn’t confirm: disconnect The Machine in its settings too.'))}}
 catch(err){errCaught(err);tab?.close();toast(err.message,true)}finally{cgBusy=false;chatgptOwnDraw()}});
