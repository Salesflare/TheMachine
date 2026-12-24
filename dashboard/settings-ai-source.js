// Settings, Model, AI: Included AI (the hosted account's own, no sign-in needed) or the owner's own sign-in (docs/models.md).
// The control plane's view (`ai` in /_machine/account, read by settings-upkeep.js) and the switch, through the owner's
// sign-in on this very host (POST /_machine/ai, a change only from this page). Your own sign-ins are the account's AI step
// (a hop, to=ai). Nothing shows without that view: a self-hosted Machine, or a control plane that doesn't offer it, keeps
// the panel as it was.
// aiSrc.busy: the pick on its way ({want}), shown before the account answers.
var aiSrc={};
// Included AI picked while the model below is still the one before: that one and its plan's limits are not shown
const aiSourceOther=()=>{const d=upkeepCloud(),a=d?.ai&&{...d.ai,...aiSrc.busy};return !!a?.offered&&a.want==='included'&&state.model_status?.provider!=='included'&&!['on','going'].includes(a.over?.state)};
function aiSourceDraw(){const d=upkeepCloud(),a=d?.ai&&{...d.ai,...aiSrc.busy},panel=$('#model-panel');if(!panel)return;let box=$('#ai-source');
 if(!a?.offered){if(box)box.hidden=true;return}
 if(!box){box=document.createElement('div');box.id='ai-source';box.className='model-panel';panel.before(box)}box.hidden=false;$('#settings-model').hidden=false;
 // the month's use and a used-up month while Included AI runs, also when a switch to their own didn't finish (then
 // its Try again is the one way on)
 const inc=a.want==='included',on=a.source==='included',moving=a.want!==a.source&&!a.error,o=inc&&on&&a.over||null,cap=+a.cap||0,gone=a.used_up||['on','back'].includes(o?.state),pct=gone?100:cap?Math.min(100,Math.round(100*a.used/cap)||0):0,full=on&&gone;
 const off=aiSrc.busy||!d.hop?raw(' disabled'):'';
 const pick=(v,label)=>html`<label><input type="radio" name="ai-source" value="${v}"${a.want===v?raw(' checked'):''}${off}><span class="sg">${label}</span></label>`;
 const connect=()=>hop(t('Connect your own model'),'primary'),hop=(label,cls)=>d.hop?html`<form method="post" action="/_machine/account-hop" class="inline"><input type="hidden" name="to" value="ai"><button class="${cls}">${label}</button></form>`:'';
 // Your own with none connected: nothing switches until one is, and the way to connect it is right there
 const none=!inc&&!a.own&&!full;
 const said=none?t('Nothing of your own is connected yet. Included AI keeps working until you connect one.'):moving?(inc?t('Switching to Included AI…'):t('Switching to your own AI…')):a.error&&on&&!inc&&!full?t('Included AI is still doing the work.'):inc?t('Smaller models, fine for everyday use. No sign-in needed.'):t('Your plan’s stronger models, with your ChatGPT, Claude or other AI sign-in.');
 // why it didn't finish, from the account's `why` (the probe's word, or not_listed); none from an older account
 const why=w=>({timeout:t('Your AI didn’t answer in time.'),rate_limit:t('Your AI is at its usage limit.'),billing:t('Your AI is at its usage limit.'),auth:t('Your sign-in didn’t work. Change sign-in, then try again.')}[w]||'');
 const bar=on&&cap?html`<div class="usage${full?html` full`:''}"><span>${t('This month: {}% used',pct)}${a.resets_at?' · '+t('resets in {}',untilText(a.resets_at)):''}</span><progress max="100" value="${pct}">${pct}%</progress></div>`:'';
 // Their own AI once Included AI is used up (`over`): who does the work until the reset, with the press that stops or
 // starts it; before that, from 80%, that it will
 const day=pauseWhen(a.resets_at),named=o&&(o.name==='ChatGPT'||o.name==='Claude'),press=(v,label)=>html` <button type="button" class="link" data-ai-over="${v}"${off}>${label}</button>`,
  use=o&&(named?t('Use your {}',o.name):t('Use your own AI'));
 const overSaid=!o?null:o.state==='on'?html`${named?t('Included AI is used up until {}. Your {} is doing the work until then.',day,o.name):t('Included AI is used up until {}. Your own AI is doing the work until then.',day)}${press('off',named?t('Stop using {}',o.name):t('Stop using your own AI'))}`
  :o.state==='back'?t('Switching to Included AI…')
  :o.state==='failed'?html`${t('Included AI is used up until {}.',day)} ${why(o.why)||why('timeout')}${press('on',t('Try again'))}${o.why==='auth'?hop(t('Change sign-in'),'link'):''}`
  :o.state==='off'?html`${full?t('Included AI is used up until {}.',day):t('When Included AI is used up, work waits for the new month.')}${press('on',use)}`
  :full?named?t('Included AI is used up until {}. Switching to your {}…',day,o.name):t('Included AI is used up until {}. Switching to your own AI…',day)
  :pct>=80?named?t('When Included AI is used up, your {} takes over until {}.',o.name,day):t('When Included AI is used up, your own AI takes over until {}.',day):null;
 const next=overSaid?html`<p class="limit-note">${overSaid}</p>`:o&&!full?'':full?html`<p class="limit-note">${a.error?t('Included AI is used up for this month.'):html`${t('Included AI is used up for this month. Connect your own model to keep going.')}${connect()}`}</p>`
  :'';
 const h=html`<div class="list settings-list"><div><span class="grow"><strong>${t('AI')}</strong><small>${said}</small>${!inc&&a.own&&!moving?hop(t('Change sign-in'),'link'):''}${a.error&&!none?html`<small class="upkeep-error">${t('The switch didn’t finish.')} ${why(a.why)} <button type="button" class="link" data-ai-retry${off}>${t('Try again')}</button></small>`:''}</span>
<span class="seg" role="radiogroup" aria-label="${t('AI')}">${pick('included',t('Included'))}${pick('own',t('Your own'))}</span></div>${none?html`<div>${connect()}</div>`:''}${bar||next?html`<div><span class="grow">${bar}${next}</span></div>`:''}</div>`;
 if(box.dataset.shown!==h.s){box.dataset.shown=h.s;setHTML(box,h);renderModelPanel()}
 clearTimeout(aiSrc.timer);if(moving||['going','back'].includes(o?.state))aiSrc.timer=setTimeout(()=>aiSourceCall(),10000)}
// GET (no body) reads the view again while a switch is on its way; POST {source} switches
async function aiSourceCall(body){try{
  // the Machine first: a Do it or a chat pressed right after waits a moment for the new AI
  if(body?.source==='included'||body?.source==='own'&&acct.data?.ai?.own)await Promise.race([sharePost('ai_switch',{to:body.source}).catch(()=>{}),new Promise(r=>setTimeout(r,1500))]);
  const r=await fetch('/_machine/ai',{credentials:'same-origin',redirect:'manual',...(body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{})});
  if(!r.ok)throw Error(r.status===401?'Can’t reach your account right now. Try again.':'Can’t reach your Machine right now. Try again in a moment.');
  const v=await r.json();const was=aiSrc.source;aiSrc.source=v?.source;if(acct.data&&!acct.data.error)acct.data.ai=v;if(was&&was!==v?.source)refresh().catch(()=>{})}catch(e){errCaught(e);if(body)notice(t(e.message))}aiSourceDraw()}
// a pick, or Try again after a switch to their own that didn't finish (the account queues it anew)
const aiSourcePost=async body=>{if(aiSrc.busy)return;aiSrc.busy=body.on==null?{want:body.source}:{};aiSourceDraw();try{await aiSourceCall(body)}finally{aiSrc.busy=0;aiSourceDraw()}};
$('#settings-model').addEventListener('change',e=>{const i=e.target.closest('input[name="ai-source"]');if(i)aiSourcePost({source:i.value})});
$('#settings-model').addEventListener('click',e=>{if(e.target.closest('[data-ai-retry]'))aiSourcePost({source:'own'});const o=e.target.closest('[data-ai-over]');if(o)aiSourcePost({source:'over',on:o.dataset.aiOver==='on'})});
