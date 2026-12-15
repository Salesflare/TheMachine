// A lazy part (dashboard_parts.LAZY 'clearrun', with todos-clear.css's dialog rules): Go through's dialog, one to-do
// at a time. todos-clear.js draws the header's Go through and opens this through lazyRun('clearrun').
// The run is every to-do in For you that can be gone through now, and it stays current while it is open (crTick): a
// to-do that joins For you, or one acted on here whose result is ready again (Do it, Ask for changes), joins at the
// end, the latter marked New draft. Those still being prepared are counted at the end, and the run goes on to them
// once they are ready.
// cr: {ids, at, sent, left (ids done with here, not sent), started, busy, asking, prep (counted at the end),
// w (id: {text: the changes asked, on: 1 saved, 2 back with its result}), shown (the to-do on screen)}
let cr=null,crTimer=0;
function crDialog(){let d=$('#clear-run');if(d)return d;d=make('dialog',{id:'clear-run',class:'clear-run','aria-label':t('Go through'),tabindex:'-1'});document.body.append(d);
 d.addEventListener('close',()=>{cr=null;clearInterval(crTimer);document.body.append(crToast);d.replaceChildren();render()});
 d.addEventListener('click',crUndo,true);d.addEventListener('click',crClick);d.addEventListener('keydown',crKey);return d}
// The page's toast sits in the dialog while it is open, so its Undo can be seen and pressed over it (outside, the modal
// dialog covers it). Undo on a to-do marked done here reopens it the same way and brings the run back to it.
// On a phone it sits at the top, beside the count (todos-clear.css), off the run's buttons.
// todos-clear.css holds Go through's dialog (its comments would ship, so they are here). A key badge and its label line
// up on what is drawn, not on the font's line spacing: the label (a span) and the key are trimmed to cap height and
// baseline (text-box), both in the app's own font (a computer's fallback fonts would each sit differently), and the
// arrow is drawn. Boxes and text baselines land on whole pixels, so heights are picked for that: the 43px button and
// 19px badge are odd (a centered box stays on a whole pixel), and 15px labels and 12px keys then put their baseline
// there too. Ask for changes opens its box in the same action row, its buttons keyed like the rest; the box keeps one
// height focused or not and grows with what is typed (field-sizing). On touch
// the next to-do's buttons land under the finger, so no hover look carries over from the tap (hover:none).
const crToast=$('#toast'),crPut=(d,h)=>{setHTML(d,h);d.append(crToast)},crOf=id=>state.suggestions.find(s=>s.id===id);
async function crUndo(e){const id=e.target.closest('[data-undo]')?.dataset.undo,i=cr?cr.ids.indexOf(id):-1;if(i<0)return;e.stopPropagation();
 try{await saveDecision(id,'undo')}catch(err){toast(err.message,true)}if(cr){cr.w.delete(id);cr.left=cr.left.filter(x=>x!==id);cr.at=Math.min(cr.at,i);crDraw()}}
// The run kept current, its saves behind the screen and Ask for changes' box: a part of its own that loads with it
// (todos-clear-live.js, dashboard_parts.LAZY 'clearlive')
function openClearRun(key){lazyRun('clearlive',()=>{const ids=crFuv?crList(crFuv,key).map(s=>s.id):[];if(!ids.length)return;cr={ids,at:0,sent:0,left:[],started:Date.now(),w:new Map};const d=crDialog();crDraw();if(!d.open)d.showModal();d.focus();crTimer=setInterval(crTick,1500)})}
// The one being rewritten stays on screen (Rewriting…, crRedo) until the owner moves on
const crNow=()=>{while(cr&&cr.at<cr.ids.length&&!crKind(crOf(cr.ids[cr.at]))&&!crRedo(cr.ids[cr.at]))cr.at++;return cr&&crOf(cr.ids[cr.at])};
// Its count, also set alone (crCount: todos-clear-live.js crTick, as to-dos join) so the to-do on screen isn't drawn again
const crAt=()=>t('{} of {}',cr.at+1,cr.ids.length),crCount=()=>{$('#clear-run .cr-pos').firstChild.textContent=crAt()};
const crClock=ms=>{const s=Math.round(ms/1000);return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
function crDraw(error=''){const d=crDialog(),s=crNow();
 if(!s){const took=crClock(Date.now()-cr.started);
  // cleared: only the ones that closed. Those still being prepared in For you are counted; the run goes on to them once ready
  const done=cr.left.map(crOf).filter(x=>x&&closed(x)).length,n=cr.prep=crPrep(),prep=n?t(['{} more to-do is still being prepared.','{} more to-dos are still being prepared.'],n):'';
  crPut(d,html`<div class="cr-end"><p class="cr-done">${cr.sent?t(['{} reply out in {}','{} replies out in {}'],cr.sent,took):done?t(['{} to-do cleared in {}','{} to-dos cleared in {}'],done,took):prep||t('Nothing cleared.')}</p>${prep&&(cr.sent||done)?html`<p>${prep}</p>`:''}<button type="button" class="primary" data-cr="close">${t('Back to the list')}</button></div>`);
  d.querySelector('[data-cr="close"]').focus();return}
 const kind=crKind(s),w=cr.w.get(s.id),redo=crRedo(s.id),a=!redo&&/se|di/.test(kind)&&crDraft(s),q=a?a.still_owed&&s.needs_owner:needsAsk(s)||s.needs_owner;
 const go=redo?t('Next'):kind==='do'?t(s.labels?.accept||doVerb(s)):a&&t(SENDS.includes(a.kind)?'Send':sendLabel(a)),ask=t(q?'Answer':'Ask for changes');
 const b=(c,l,v,p,x='')=>html`<button type="button"${p?html` class="primary"`:''} data-cr="${c}"${x}><span>${l}</span><kbd class="cr-key" aria-hidden="true">${v}</kbd></button>`;
 crPut(d,html`<div class="cr-top"><span class="cr-pos">${crAt()}${crNew(w)}</span><button type="button" class="cr-x" data-cr="close" aria-label="${t('Close')}">×</button></div>
 <div class="cr-main"><h2 class="cr-title" translate="no">${s.title}</h2>${redo?html`<div class="cr-draft">${crRedoBox(w)}</div>`:html`${q?html`<p class="draft-why">${q}</p>`:''}${a?html`<div class="cr-draft">${draftBox(s,a,'')}</div>`:html`<div class="cr-body" translate="no">${chasing(s)?html`${stillWaiting(s)} ${t('A short nudge may help now.')}`:format(bodyAfterTitle(s.title,s.body))}</div>`}`}</div>
 <p class="cr-error" role="alert">${error}</p>
 <div class="cr-acts">${cr.asking?crAskBar(s,q,ask,b):html`${go?b('go',go,'Enter',1,html` data-rev="${a?.revision||''}"${kind==='do'&&!redo?html` title="${t(DO_TIP)}"`:''}`):''}${redo?'':b('ask',ask,go?'C':'Enter',!go)}${b('done',t('Done'),'D')}${b('snooze',t('Snooze'),'S')}${redo?'':b('skip',t('Skip'),html`<svg viewBox="0 0 8 8"><path d="M0 4h7M4 1l3 3-3 3"/></svg>`)}`}</div>`);
 const main=d.querySelector('.cr-main');main.scrollTop=0;if(cr.asking)crBox().focus();else d.focus();
 // the next to-do slides in, short, so moving on is seen (not with reduced motion)
 if(cr.shown&&cr.shown!==s.id&&!matchMedia('(prefers-reduced-motion: reduce)').matches)main.animate([{opacity:0,transform:'translateX(18px)'},{opacity:1,transform:'none'}],{duration:220,easing:'cubic-bezier(.2,.8,.2,1)'});cr.shown=s.id}
// Snooze has the to-do's new state at once (decideAtOnce); a send is known once the Machine says so
function crAfter(dialog,id,sent){$(dialog).addEventListener('close',async()=>{if(!cr)return;if(sent)await refresh().catch(()=>{});
 if(crKind(crOf(id))){crDraw();return}sent?cr.sent++:cr.left.push(id);cr.at++;crDraw()},{once:true})}
async function crAct(what){if(!cr||cr.busy)return;const s=crNow();if(!s)return;const id=s.id,kind=crKind(s),redo=crRedo(id);
 if(what==='go'&&(redo||kind==='look'))what=redo?'skip':'ask';
 if(what==='skip'){cr.at++;crDraw();return}
 if(what==='snooze')return openSnooze(id,false,()=>crAfter('#snooze-dialog',id,false));
 if(/^ask(-b|$)/.test(what)){if(!redo)cr.asking=what==='ask',crDraw();return}
 if(what==='ask-save')return crAskSave(s);
 // Mark done: the card's own path (saveDecision), its toast with Undo shows over this dialog
 if(what==='done')return crLater(id,{},()=>saveDecision(id,'complete'));
 if(what!=='go')return;
 if(kind==='do')return crLater(id,{},()=>saveDecision(id,'accept'));
 // Only the draft on screen goes
 const shown=$('#clear-run [data-cr="go"]')?.dataset.rev,a=crDraft(s),box=$('#clear-run .draft[data-rev]');
 if(!shown||a?.revision!==shown||(box&&box.dataset.rev!==shown)){crDraw(t('That draft changed. Review the current result.'));return}
 if(kind==='dialog'){openSend(id,shown);crAfter('#send-dialog',id,true);return}
 cr.busy=true;try{await sendConfirmed(id,shown,a.kind);cr.sent++;cr.at++;refresh().catch(()=>{});crDraw()}catch(e){errCaught(e);crDraw(e.offline&&!e.slow?t('Offline. Send again when you’re back online.'):e.message)}finally{if(cr)cr.busy=false}}
function crClick(e){const b=e.target.closest('[data-cr]');if(!b)return;if(b.dataset.cr==='close'){$('#clear-run').close();return}crAct(b.dataset.cr)}
// While asking: Ctrl+Enter (⌘Enter) sends the changes and Esc goes back to the to-do, never out of the run
function crKey(e){if(!cr||e.altKey||e.isComposing||$('dialog[open]:not(#clear-run)'))return;
 if(cr.asking){if(e.key==='Escape'){e.preventDefault();crAct('ask-back')}else if(e.target==crBox()&&e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();crAct('ask-save')}return}
 if(e.ctrlKey||e.metaKey)return;
 if(e.target.closest?.('button,a,textarea,input,select')&&e.key==='Enter')return;
 if(!crNow()){if(e.key==='Enter'){e.preventDefault();$('#clear-run').close()}return}
 const what={Enter:'go',s:'snooze',S:'snooze',d:'done',D:'done',c:'ask',C:'ask',ArrowRight:'skip'}[e.key];if(what){e.preventDefault();crAct(what)}}
