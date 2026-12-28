// Settings, Model: choosing the AI on a Machine without OpenClaw or that took its AI over from there (machine/app/own_ai.py). First the ChatGPT card
// (settings-chatgpt.js), then this list: the Claude plan of the computer's own Claude Code, or an API key. The Machine
// tries it with a short question and keeps the one it had when that isn't answered. A key goes to the Machine once and
// is never shown again.
document.head.append(Object.assign(document.createElement('style'),{textContent:`
#own-ai{margin-top:var(--sp-3)}#own-ai .settings-list>div{flex-wrap:wrap}#own-ai .settings-list>div>.grow{flex:1 1 200px}
#own-ai form{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}#own-ai form input{flex:1 1 200px;min-width:0}#own-ai form select{flex:0 1 auto}`}));
let oaTimer=null,oaBusy=false;
function ownAiDraw(){const a=state.own_ai,after=$('#chatgpt-own')||$('#model-panel');if(!a||!after)return;let box=$('#own-ai');
 if(!box){box=document.createElement('div');box.id='own-ai';box.className='model-panel';after.after(box)}else if(after.nextElementSibling!==box)after.after(box);
 const off=oaBusy||a.trying?raw(' disabled'):'',key=a.keys.find(k=>k.provider===a.uses),trying=p=>a.trying===p,said=p=>a.failed===p&&a.problem?html`<small class="upkeep-error">${t(a.problem)}</small>`:'';
 const wait=html`<small role="status">${t('Trying it with a short question. This can take a minute.')}</small>`,used=html`<small>${t('In use')}</small>`;
 const bad=a.keys.find(k=>k.provider===a.failed),kept=box.querySelector('select')?.value||(key||bad)?.provider||a.keys[0].provider;
 const claude=html`<div><span class="grow"><strong>${t('Claude plan')}</strong><small>${a.claude?t('Through Claude Code on your Machine’s computer, with your own sign-in there.'):html`${t('First install Claude Code on your Machine’s computer and sign in there.')} <a class="link" href="https://claude.com/product/claude-code" target="_blank" rel="noopener">${t('Get Claude Code')} ↗</a>`}</small>${trying('claude')?wait:said('claude')}</span>${a.uses==='claude'?used:a.claude?html`<button type="button" data-oa="claude"${off}>${t('Use Claude')}</button>`:''}</div>`;
 const keys=html`<div><span class="grow"><strong>${t('API key')}</strong><small>${key?t('Your Machine uses your {} key.',key.name):t('You pay the provider for what your Machine uses.')}${key?.provider==='openai'?' '+t('Some ChatGPT Pro and Business plans include monthly API credits, which also cover Talk. You claim them in ChatGPT, under Settings, Billing.'):''}</small>${a.keys.some(k=>trying(k.provider))?wait:bad?said(bad.provider):''}<form data-oa-key><select name="provider" aria-label="${t('Provider')}"${off}>${a.keys.map(k=>html`<option value="${k.provider}"${k.provider===kept?raw(' selected'):''}>${k.name}</option>`)}</select><input name="key" type="password" required minlength="16" autocomplete="off" spellcheck="false" aria-label="${t('API key')}" placeholder="${t('Paste your key')}"${off}><button${off}>${t('Use this key')}</button></form><small><a class="link" data-oa-link href="${a.keys.find(k=>k.provider===kept).link}" target="_blank" rel="noopener">${t('Get a key')} ↗</a></small></span></div>`;
 let lead=$('#own-ai-lead');if(!lead){lead=document.createElement('p');lead.id='own-ai-lead';lead.className='muted';lead.textContent=t('Choose one. Your Machine needs an AI to work.')}$('#model-panel').before(lead);lead.hidden=!!a.uses;
 const h=html`<div class="list settings-list">${claude}${keys}</div>`;
 // never while a key is being typed
 if(box.dataset.shown!==h.s&&!box.querySelector('input')?.value){box.dataset.shown=h.s;setHTML(box,h)}
 clearTimeout(oaTimer);if(a.trying)oaTimer=setTimeout(()=>refresh().catch(()=>{}),2000)}
async function oaUse(args){if(oaBusy)return;oaBusy=true;ownAiDraw();let lost;
 try{state.own_ai=(await setPost('own_ai',args)).own_ai}catch(err){lost=args.key;errCaught(err);toast(err.message,true)}finally{oaBusy=false;ownAiDraw();const x=lost&&$('#own-ai [name=key]');if(x)x.value=lost}}  // not taken: the pasted key stays
$('#settings-model').addEventListener('click',e=>{const b=e.target.closest('[data-oa]');if(b)oaUse({provider:b.dataset.oa})});
$('#settings-model').addEventListener('change',e=>{const s=e.target.closest('#own-ai select');if(s)$('#own-ai [data-oa-link]').href=state.own_ai.keys.find(k=>k.provider===s.value).link});
$('#settings-model').addEventListener('submit',e=>{const f=e.target.closest('[data-oa-key]');if(!f)return;e.preventDefault();const key=f.key.value.trim(),provider=f.provider.value;f.key.value='';if(key)oaUse({provider,key})});
