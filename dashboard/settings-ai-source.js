// Settings, Model, AI: Included AI (the hosted account's own, no sign-in needed) or the owner's own sign-in (docs/models.md).
// The control plane's view (`ai` in /_machine/account, read by settings-upkeep.js) and the switch, through the owner's
// sign-in on this very host (POST /_machine/ai, a change only from this page). Your own sign-ins are the account's AI step
// (a hop, to=ai). Nothing shows without that view: a self-hosted Machine, or a control plane that doesn't offer it, keeps
// the panel as it was.
var aiSrc={busy:false,timer:null};
function aiSourceDraw(){const d=upkeepCloud(),a=d?.ai,panel=$('#model-panel');if(!panel)return;let box=$('#ai-source');
 if(!a?.offered){if(box)box.hidden=true;return}
 if(!box){box=document.createElement('div');box.id='ai-source';box.className='model-panel';panel.before(box)}box.hidden=false;$('#settings-model').hidden=false;
 // the month's use and a used-up month while Included AI runs, also when a switch to their own didn't finish (then
 // its Try again is the one way on)
 const inc=a.want==='included',on=a.source==='included',moving=a.want!==a.source&&!a.error,cap=+a.cap||0,pct=a.used_up?100:cap?Math.min(100,Math.round(100*a.used/cap)||0):0,full=on&&a.used_up;
 const pick=(v,label)=>html`<label><input type="radio" name="ai-source" value="${v}"${a.want===v?raw(' checked'):''}${aiSrc.busy||!d.hop?raw(' disabled'):''}><span class="sg">${label}</span></label>`;
 const hop=(label,cls)=>d.hop?html`<form method="post" action="/_machine/account-hop" class="inline"><input type="hidden" name="to" value="ai"><button class="${cls}">${label}</button></form>`:'';
 const said=moving?(inc?t('Switching to Included AI…'):t('Switching to your own AI…')):inc?t('Smaller models, fine for everyday use. No sign-in needed.'):t('Your plan’s stronger models, with your ChatGPT, Claude or other AI sign-in.');
 // why it didn't finish, from the account's `why` (the probe's word, or not_listed); none from an older account
 const why={timeout:t('Your AI didn’t answer in time.'),rate_limit:t('Your AI is at its usage limit.'),billing:t('Your AI is at its usage limit.'),auth:t('Your sign-in didn’t work. Change sign-in, then try again.')}[a.why]||'';
 const bar=on&&cap?html`<div class="usage${full?html` full`:''}"><span>${t('This month: {}% used',pct)}${a.resets_at?' · '+t('resets in {}',untilText(a.resets_at)):''}</span><progress max="100" value="${pct}">${pct}%</progress></div>`:'';
 const next=full?html`<p class="limit-note">${a.error?t('Included AI is used up for this month.'):html`${t('Included AI is used up for this month. Connect your own model to keep going.')}${hop(t('Connect your own model'),'primary')}`}</p>`
  :!inc&&!a.own?html`<p class="limit-note">${t('Nothing of your own is connected yet. Included AI keeps working until you connect one.')}${hop(t('Connect your own model'),'primary')}</p>`
  :'';
 const h=html`<div class="list settings-list"><div><span class="grow"><strong>${t('AI')}</strong><small>${said}</small>${!inc&&a.own&&!moving?hop(t('Change sign-in'),'link'):''}${a.error?html`<small class="upkeep-error">${t('The switch didn’t finish.')} ${why} <button type="button" class="link" data-ai-retry${aiSrc.busy?raw(' disabled'):''}>${t('Try again')}</button></small>`:''}</span>
<span class="seg" role="radiogroup" aria-label="${t('AI')}">${pick('included',t('Included'))}${pick('own',t('Your own'))}</span></div>${bar||next?html`<div><span class="grow">${bar}${next}</span></div>`:''}</div>`;
 if(box.dataset.shown!==h.s){box.dataset.shown=h.s;setHTML(box,h)}
 clearTimeout(aiSrc.timer);if(moving)aiSrc.timer=setTimeout(()=>aiSourceCall(),10000)}
// GET (no body) reads the view again while a switch is on its way; POST {source} switches
async function aiSourceCall(body){try{const r=await fetch('/_machine/ai',{credentials:'same-origin',redirect:'manual',...(body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{})});
  if(!r.ok)throw Error(r.status===401?'Can’t reach your account right now. Try again.':'Can’t reach your Machine right now. Try again in a moment.');
  const v=await r.json();if(acct.data&&!acct.data.error)acct.data.ai=v}catch(e){errCaught(e);if(body)notice(t(e.message))}aiSourceDraw()}
// a pick, or Try again after a switch to their own that didn't finish (the account queues it anew)
const aiPick=async v=>{if(aiSrc.busy)return;aiSrc.busy=true;aiSourceDraw();try{await aiSourceCall({source:v})}finally{aiSrc.busy=false;aiSourceDraw()}};
$('#settings-model').addEventListener('change',e=>{const i=e.target.closest('input[name="ai-source"]');if(i)aiPick(i.value)});
$('#settings-model').addEventListener('click',e=>{if(e.target.closest('[data-ai-retry]'))aiPick('own')});
