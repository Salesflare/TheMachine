// A lazy part (dashboard_parts.LAZY 'goal', drawn through goalBox): work that keeps coming back, offered on a to-do (machine/routines/takeover_offer.py).
// Review examples opens in it: what came in, what you wrote, what I'd have written. A change in your own words makes the examples again. The yes is the
// card's lead (cardActions) and sends the version that was shown.
const tkShown=new Map(),tkOpen=new Set();  // to-do -> its examples ('' while they load); the rows that are open
const tkDay=x=>localeDate(new Date(x.length>10?x:x+'T12:00'),DL,{day:'numeric',month:'short'});
const tkSays=e=>e.same?t(e.small?'After a small change':e.yours?'Like yours':'Left alone, like you'):t({would_write:'I’d have written, you waited',would_wait:'You wrote, I’d have waited',day:'On another day',files:'Other files'}[e.what]||'Other words');
const tkText=(label,m)=>html`<div class="tk-text"><small>${label}${m.at||m.on?html` · ${tkDay(m.at||m.on)}`:''}</small><p translate="no">${m.text||t('(no text, only passed on)')}</p>${m.passes_on?html`<small>${t('With the message above')}</small>`:''}${m.files?.length?html`<small translate="no">${m.files.join(', ')}</small>`:''}</div>`;
// one and the same person each time (an accountant) says nothing: then what it was about
function tkRow(s,e,one){const k=s.id+e.event_id,head=one&&(e.came?.subject||e.yours?.subject)||e.who,none=x=>html`<div class="tk-text"><small>${x}</small></div>`;
 return html`<details class="xp-fold tk-one" data-tk-key="${k}"${tkOpen.has(k)?html` open`:''}><summary><span><strong translate="no">${head}</strong><small${e.same?'':html` class="tk-off"`}>${tkDay(e.at)} · ${tkSays(e)}</small></span></summary><div>
 ${e.came?tkText(t(e.came.mine?'What you sent first':'What came in'),e.came):''}<div class="tk-two">${e.yours?tkText(t('What you wrote'),e.yours):none(t('You left it alone.'))}${e.mine?tkText(t('What I’d have written'),e.mine):none(t('I’d have left it alone.')+' '+e.why)}</div>
 ${e.difference&&(e.small||!e.same)?html`<p class="note">${e.difference}</p>`:''}</div></details>`}
// It paused itself, as it wasn't used: go on, go on with a change, or stop (machine/routines/takeover_follow.py)
const tkAsk=(s,x)=>html`<div class="tk-box"><p>${s.body}</p>${x.board?'':html`<form class="tk-ask" data-tk-go="${s.id}"><input name="text" maxlength="600" placeholder="${t('What should change?')}" aria-label="${t('What should change?')}"><button type="submit" class="ghost">${t('Change it')}</button></form>`}</div>`;
const tkGo=(id,what,text)=>sharePost('takeover_follow',{id,what,text}).then(()=>{toast(t(what==='stop'?'Stopped.':'I go on with these.'));return refresh()});
function tkBox(s,x){if(closed(s))return x.state==='on'?html`<p class="note">${t(x.board?'Follow-ups are on for this board now.':'It’s one of your routines now. You approve each one before it goes.')}</p>`:'';
 if(x.ask)return tkAsk(s,x);
 if(x.gone)return html`<p class="note">${t('The messages this came from were deleted.')}</p>`;
 const list=tkShown.get(s.id),when=x.always&&list===undefined&&!x.asked&&!x.failed;if(x.trying)tkWait(s.id);
 return html`<div class="tk-box">${s.body.split('\n').map(line=>html`<p>${line}</p>`)}<button type="button" class="quiet tk-toggle" data-tk-review="${s.id}" aria-expanded="${list!==undefined}">${t(list!==undefined?'Hide examples':'Review examples')}</button>
 ${list===undefined?'':list===''?html`<p class="note">${t('Loading…')}</p>`:html`${x.always?html`<p class="note">${t('You always sent one, so I don’t know yet when you wouldn’t.')}</p>`:''}<div class="tk-list">${list.map(e=>tkRow(s,e,list.every(x=>x.who===list[0].who)))}</div>`}
 ${list===undefined&&!when&&!x.asked&&!x.trying&&!x.failed?'':html`${x.asked?html`<p class="note">${t('You asked: {}',x.asked)}</p>`:''}${x.trying?html`<p class="note" role="status">${t('Trying your change on earlier ones. This takes a few minutes.')}</p>`:html`<form class="tk-ask" data-tk-form="${s.id}"${when?html` data-tk-when="1"`:''}><input name="text" maxlength="500" value="${x.failed||''}" placeholder="${t(when?'When shouldn’t I?':'What should I do differently?')}" aria-label="${t(when?'When shouldn’t I?':'What should I do differently?')}"><button type="submit" class="ghost">${t('Try it')}</button></form>${x.failed?html`<p class="note">${t('That couldn’t be tried. Try again.')}</p>`:''}`}`}</div>`}
// The to-do's buttons (cardActions): the yes leads, and the no is in sight
function tkActs(s,choices,lead){if(s.takeover.ask&&!closed(s))return[[['tk-on','Go on as before']],[k=>html`<button type="button" class="${k('primary','button')}" data-tk-stop="${s.id}">${t('Stop it')}</button>`]];
 return closed(s)?[choices,lead]:[choices.filter(([c])=>c!=='complete').map(x=>x[0]==='reject'?['tk-no','Not interested']:x),s.takeover.trying||s.takeover.gone?lead:[k=>html`<button type="button" class="${k('primary','button')}" data-tk-start="${s.id}">${t('Start preparing these for me')}</button>`]]}
const tkOf=id=>(state.suggestions||[]).find(s=>s.id===id);
async function tkLoad(id){tkShown.set(id,'');render();try{tkShown.set(id,(await sharePost('takeover_examples',{id})).examples)}catch(err){errCaught(err);tkShown.delete(id);toast(err.message,true)}render()}
// While a change is tried: looked at again every few seconds, and the examples are read again once it's done
let tkTimer=0;function tkWait(id){if(tkTimer)return;tkTimer=setTimeout(async()=>{tkTimer=0;try{await refresh()}catch(err){errCaught(err)}const s=tkOf(id);if(s?.takeover?.trying)tkWait(id);else if(s&&tkShown.has(id))tkLoad(id)},5000)}
document.addEventListener('toggle',e=>{const k=e.target.dataset?.tkKey;if(k)tkOpen[e.target.open?'add':'delete'](k)},true);
document.addEventListener('click',async e=>{const r=e.target.closest('[data-tk-review]');if(r){const id=r.dataset.tkReview;if(tkShown.has(id)){tkShown.delete(id);render()}else tkLoad(id);return}
 const go=e.target.closest('[data-tk-stop]');if(go){go.disabled=true;return tkGo(go.dataset.tkStop,'stop').catch(err=>{errCaught(err);go.disabled=false;toast(err.message,true)})}
 const b=e.target.closest('[data-tk-start]'),s=b&&tkOf(b.dataset.tkStart);if(!s?.takeover)return;b.disabled=true;
 try{const made=await sharePost('takeover_start',{id:s.id,version:s.takeover.version});toast(t(made.board?'Follow-ups are on for this board. You approve each one.':'I prepare these from now on. You approve each one.'));await refresh()}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
// Not interested: no form asking why, its Undo is there
document.addEventListener('click',e=>{const b=e.target.closest('[data-choice^="tk-"]'),id=b?.dataset.id;if(!id)return;e.preventDefault();e.stopImmediatePropagation();(b.dataset.choice==='tk-on'?tkGo(id,'on'):saveDecision(id,'reject')).catch(err=>{errCaught(err);toast(err.message,true)})},true);
document.addEventListener('submit',async e=>{const g=e.target.closest('[data-tk-go]'),f=g||e.target.closest('[data-tk-form]');if(!f)return;e.preventDefault();const text=f.text.value.trim(),b=f.querySelector('button');if(!text){f.text.focus();return}b.disabled=true;
 try{if(g)await tkGo(g.dataset.tkGo,'change',text);else{await sharePost('takeover_change',{id:f.dataset.tkForm,text:f.dataset.tkWhen?t('Don’t do it in this case: {}',text):text});await refresh()}}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
