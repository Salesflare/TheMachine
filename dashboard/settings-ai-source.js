// Settings, Model, AI: Included AI (the hosted account's own, no sign-in needed) or the owner's own sign-in (docs/models.md).
// The control plane's view (`ai` in /_machine/account, read by settings-upkeep.js) and the switch, through the owner's
// sign-in on this very host (POST /_machine/ai, a change only from this page). Another AI is
// picked in the app's own window (shell-ai-pick.js). Nothing shows without that view: a self-hosted Machine, or a control plane that doesn't offer it, keeps
// the panel as it was.
// aiSrc.busy: the pick on its way ({want}), shown before the account answers.
// aiSrc.said: this box says the own plan's limit, or Included AI used up (not the limit of the plan that then does the work), so the panel below and the banner above it don't again.
var aiSrc={};
document.head.append(Object.assign(document.createElement('style'),{textContent:`#ai-source{margin-bottom:var(--sp-3)}.ai-other{margin-top:4px;color:var(--muted);font-size:var(--fs-sm)}`}));
const aiHop=(d,label,cls)=>d.hop?html`<button type="button" class="${cls}" data-ai-sheet="pick">${label}</button>`:'';
// The own sign-in as the Machine sees it: its name, and whether it ended (Needs you's line, machine/app/status.py)
const aiOwn=()=>{const m=state.model_status||{};return{name:m.chatgpt?'ChatGPT':m.claude_plan?'Claude':'',ended:(state.needs_you||[]).some(i=>/-signed-out$/.test(i.id))}},
 aiAgain=n=>n?t('Sign in to {} again',n):t('Sign in again');
// The account's view with a pick on its way. A switch that failed is old news once the AI they want does the work
const aiSourceOf=()=>{const v=upkeepCloud()?.ai,a=v&&{...v,...aiSrc.busy};if(a?.want===a?.source)delete a?.error;return a?.offered&&a};
// The quiet way to another AI, on the model's own line (renderModelPanel) and away from the choice: whenever Included AI or an own
// one does the work, also after a switch that failed. Not where the one button is the way to their own
const aiSourceAgain=()=>{const a=aiSourceOf();return a&&(a.error||a.want===a.source&&(a.want==='own'?a.own&&!aiOwn().ended:a.own||!a.used_up))?html`<div class="ai-other">${aiHop(upkeepCloud(),t('Change your AI'),'link')}</div>`:''};
// Included AI picked while the model below is still the one before: that one and its plan's limits are not shown
const aiSourceOther=()=>{const a=aiSourceOf();return !!a&&a.want==='included'&&state.model_status?.provider!=='included'&&!['on','going'].includes(a.over?.state)};
function aiSourceDraw(){const d=upkeepCloud(),a=aiSourceOf(),panel=$('#model-panel');if(!panel)return;let box=$('#ai-source');
 if(!a){if(box)box.hidden=true;return}
 if(!box){box=document.createElement('div');box.id='ai-source';box.className='model-panel';panel.before(box)}box.hidden=false;$('#settings-model').hidden=false;
 // the month's use and a used-up month while Included AI runs, also when a switch to their own didn't finish (then
 // its Try again is the one way on)
 const inc=a.want==='included',on=a.source==='included',moving=a.want!==a.source&&!a.error,o=inc&&on&&a.over||null,cap=+a.cap||0,gone=a.used_up||['on','back'].includes(o?.state),pct=gone?100:cap?Math.min(100,Math.round(100*a.used/cap)||0):0,full=on&&gone;
 const off=aiSrc.busy||!d.hop?raw(' disabled'):'';
 const pick=(v,label)=>html`<label><input type="radio" name="ai-source" value="${v}"${a.want===v?raw(' checked'):''}${off}><span class="sg">${label}</span></label>`;
 const connect=()=>hop(t('Connect your own model'),'primary'),hop=(label,cls)=>aiHop(d,label,cls),
  // ChatGPT or Claude again: in the app's own sheet (shell-ai-signin.js); another AI's sign-in is on the account's page
  again=(name,label,cls)=>/^(ChatGPT|Claude)$/.test(name)?html`<button class="${cls}" data-ai-sheet="${name.toLowerCase()}">${label}</button>`:hop(label,cls);
 // Your own with none connected: nothing switches until one is, and the way to connect it is right there
 // (signed out of ChatGPT here a moment ago: the account hears that a little later)
 const none=!inc&&!full&&(!a.own||!on&&!!state.chatgpt_own&&!state.chatgpt_own.signed_in&&state.chatgpt_own.without==='none');
 // why it didn't finish, from the account's `why` (the probe's word, or not_listed); none from an older account
 const why=w=>({timeout:t('Your AI didn’t answer in time.'),rate_limit:t('Your AI is at its usage limit.'),billing:t('Your AI is at its usage limit.'),auth:t('Your sign-in didn’t work.')}[w]||'');
 // No answer from ChatGPT while the sign-in they had here is gone: that is why
 const cg=state.chatgpt_own;if(/^openai\/.*no_answer/.test(a.error)&&cg?.background_at&&!cg.signed_in)a.why='auth';
 // Their own plan at its limit: the sign-in works, so Included AI until the reset is the one button. Standing in: until when
 const mine=!inc&&!on&&a.own&&!moving&&!a.error,own=aiOwn(),p=state.model_pause,test=mine&&a.signed_in&&state.ai_test?.at===a.signed_in.at?state.ai_test:null,going=['starting','testing'].includes(test?.state),bad=test?.state==='failed',ended=mine&&!going&&(own.ended||bad&&test.why==='auth'),stands=mine&&!ended&&!going&&(p?.included||a.standin),limit=mine&&!ended&&!stands&&!going&&!bad&&(p?.standin||test?.state==='limit'),when=pauseWhen(p?.until);aiSrc.said=!!(stands||limit||full&&!(o?.state==='on'&&p));
 const said=none?on?t('Nothing of your own is connected yet. Included AI keeps working until you connect one.'):t('No AI is connected. Nothing gets checked until you choose one.'):moving?(inc?t('Switching to Included AI…'):t('Switching to your own AI…')):a.error&&on&&!inc&&!full?t('Included AI is still doing the work.')
  :going?test.state==='starting'?t('Signed in. Starting up, about a minute…'):t('Signed in. Asking your AI a short question…')
  :ended?bad?t('Your sign-in didn’t work.'):own.name?t('Your {} sign-in ended.',own.name):t('Your AI’s sign-in ended.')
  :stands?p?.included?when?t('Included AI is doing the work until {}. Then your own AI takes over again.',when):t('Included AI is doing the work until your limit resets.'):t('Setting up Included AI…')
  :limit?when?t('Your sign-in works. The limit resets at {}.',when):t('Your sign-in works. Only its limit is reached.')
  :bad?why(test.why)
  :test?.state==='works'?own.name?t('It works. Your {} is doing the work.',own.name):t('It works. Your own AI is doing the work.')
  :mine&&a.auto?own.name?t('Your {} is doing the work. At its limit, Included AI takes over until the reset.',own.name):t('Your own AI is doing the work. At its limit, Included AI takes over until the reset.')
  :mine?own.name?t('Your {} is doing the work. Included uses smaller models and needs no sign-in.',own.name):t('Your own AI is doing the work. Included uses smaller models and needs no sign-in.')
  :inc&&!full?t('Included AI is doing the work, with smaller models. Your own uses your ChatGPT, Claude or other AI.')
  :inc?t('Smaller models, fine for everyday use. No sign-in needed.'):t('Your plan’s stronger models, with your ChatGPT, Claude or other AI sign-in.');
 // The one button under the choice: Included AI until the reset, or the sign-in that really ended
 const main=none?connect():limit&&!a.used_up?html`<button type="button" class="primary" data-ai-standin="${p?.until||''}"${off}>${when?t('Use Included AI until {}',when):t('Use Included AI')}</button>`:bad&&!ended?html`<button type="button" class="primary" data-ai-test${off}>${t('Try again')}</button>`:ended||a.error&&a.why==='auth'?again(own.name,aiAgain(own.name),'primary'):'';
 const bar=on&&cap?html`<div class="usage${full?html` full`:''}"><span>${t('This month: {}% used',pct)}${a.resets_at?' · '+t('resets in {}',untilText(a.resets_at)):''}</span><progress max="100" value="${pct}">${pct}%</progress></div>`:'';
 // Their own AI once Included AI is used up (`over`): who does the work until the reset, with the press that stops or
 // starts it; before that, from 80%, that it will
 const day=pauseWhen(a.resets_at),named=o&&(o.name==='ChatGPT'||o.name==='Claude'),press=(v,label)=>html` <button type="button" class="link" data-ai-over="${v}"${off}>${label}</button>`,
  use=o&&(named?t('Use your {}',o.name):t('Use your own AI'));
 const overSaid=!o?null:o.state==='on'?html`${named?t('Included AI is used up until {}. Your {} is doing the work until then.',day,o.name):t('Included AI is used up until {}. Your own AI is doing the work until then.',day)}${press('off',named?t('Stop using {}',o.name):t('Stop using your own AI'))}`
  :o.state==='back'?t('Switching to Included AI…')
  :o.state==='failed'?html`${t('Included AI is used up until {}.',day)} ${why(o.why)||why('timeout')}${press('on',t('Try again'))}${o.why==='auth'?again(o.name,t('Sign in again'),'link'):''}`
  :o.state==='off'?html`${full?t('Included AI is used up until {}.',day):t('When Included AI is used up, work waits for the new month.')}${press('on',use)}`
  :full?named?t('Included AI is used up until {}. Switching to your {}…',day,o.name):t('Included AI is used up until {}. Switching to your own AI…',day)
  :pct>=80?named?t('When Included AI is used up, your {} takes over until {}.',o.name,day):t('When Included AI is used up, your own AI takes over until {}.',day):null;
 const next=overSaid?html`<p class="limit-note">${overSaid}</p>`:o&&!full?'':full?html`<p class="limit-note">${a.error?t('Included AI is used up for this month.'):html`${t('Included AI is used up for this month. Connect your own model to keep going.')}${connect()}`}</p>`
  :'';
 const h=html`<div class="list settings-list"><div><span class="grow"><strong>${t('AI')}</strong><small>${said}</small>${a.error&&!none?html`<small class="upkeep-error">${t('The switch didn’t finish.')} ${why(a.why)}${a.why==='auth'?'':html` <button type="button" class="link" data-ai-retry${off}>${t('Try again')}</button>`}</small>`:''}</span>
<span class="seg" role="radiogroup" aria-label="${t('AI')}">${pick('included',t('Included'))}${pick('own',t('Your own'))}</span></div>${main?html`<div>${main}</div>`:''}${bar||next?html`<div><span class="grow">${bar}${next}</span></div>`:''}</div>`;
 if(box.dataset.shown!==h.s){box.dataset.shown=h.s;setHTML(box,h);renderModelPanel();limitHide()}
 clearTimeout(aiSrc.timer);if(moving||['going','back'].includes(o?.state))aiSrc.timer=setTimeout(()=>aiSourceCall(),10000);
 // A sign-in that just finished on the account's page: tested once (machine/app/ai_test.py), its answer said here
 else if(going)aiSrc.timer=setTimeout(()=>refresh().then(aiSourceDraw,()=>aiSourceDraw()),3000);
 if(mine&&a.signed_in&&aiSrc.tested!==a.signed_in.at){aiSrc.tested=a.signed_in.at;if(!test)aiTest()}}
const aiTest=async again=>{const s=upkeepCloud()?.ai?.signed_in;if(!s)return;try{state.ai_test=(await sharePost('ai_test',{at:s.at,name:s.name,...again?{again:true}:{}})).ai_test}catch(e){errCaught(e);if(again)notice(t(e.message))}aiSourceDraw()};
// GET (no body) reads the view again while a switch is on its way; POST {source} switches
async function aiSourceCall(body){try{
  // the Machine first: a Do it or a chat pressed right after waits a moment for the new AI
  if(body?.source==='included'||body?.source==='own'&&acct.data?.ai?.own)await Promise.race([sharePost('ai_switch',{to:body.source}).catch(()=>{}),new Promise(r=>setTimeout(r,1500))]);
  const r=await fetch('/_machine/ai',{credentials:'same-origin',redirect:'manual',...(body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{})});
  if(!r.ok)throw Error(r.status===401?'Can’t reach your account right now. Try again.':'Can’t reach your Machine right now. Try again in a moment.');
  const v=await r.json();const was=aiSrc.source;aiSrc.source=v?.source;if(acct.data&&!acct.data.error)acct.data.ai=v;if(was&&was!==v?.source)refresh().catch(()=>{})}catch(e){errCaught(e);if(body)notice(t(e.message))}aiSourceDraw()}
// a pick, or Try again after a switch to their own that didn't finish (the account queues it anew)
const aiSourcePost=async body=>{if(aiSrc.busy)return;aiSrc.busy=body.on==null&&body.source!=='standin'?{want:body.source}:{};aiSourceDraw();try{await aiSourceCall(body)}finally{aiSrc.busy=0;aiSourceDraw()}};
$('#settings-model').addEventListener('change',e=>{const i=e.target.closest('input[name="ai-source"]');if(i)aiSourcePost({source:i.value})});
$('#settings-model').addEventListener('click',e=>{if(e.target.closest('[data-ai-retry]'))aiSourcePost({source:'own'});if(e.target.closest('[data-ai-test]'))aiTest(true);const s=e.target.closest('[data-ai-standin]');if(s)aiSourcePost({source:'standin',until:+s.dataset.aiStandin||null});const o=e.target.closest('[data-ai-over]');if(o)aiSourcePost({source:'over',on:o.dataset.aiOver==='on'})});
