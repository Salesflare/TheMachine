// A lazy part (dashboard_parts.LAZY 'clearrun', with todos-clear.css's dialog rules): Go through's dialog, one to-do
// at a time. todos-clear.js draws the header's Go through and opens this through lazyRun('clearrun').
let cr=null;  // {ids, at, sent, left (ids done with here, not sent), started, busy, asking}
function crDialog(){let d=$('#clear-run');if(d)return d;d=make('dialog',{id:'clear-run',class:'clear-run','aria-label':t('Go through'),tabindex:'-1'});document.body.append(d);
 d.addEventListener('close',()=>{cr=null;document.body.append(crToast);d.replaceChildren();render()});
 d.addEventListener('click',crUndo,true);d.addEventListener('click',crClick);d.addEventListener('keydown',crKey);return d}
// The page's toast sits in the dialog while it is open, so its Undo can be seen and pressed over it (outside, the modal
// dialog covers it). Undo on a to-do marked done here reopens it the same way and brings the run back to it.
// On a phone it sits at the top, beside the count (todos-clear.css), off the run's buttons.
// todos-clear.css holds Go through's dialog (its comments would ship, so they are here). A key badge and its label line
// up on what is drawn, not on the font's line spacing: the label (a span) and the key are trimmed to cap height and
// baseline (text-box), both in the app's own font (a computer's fallback fonts would each sit differently), and the
// arrow is drawn. Boxes and text baselines land on whole pixels, so heights are picked for that: the 43px button and
// 19px badge are odd (a centered box stays on a whole pixel), and 15px labels and 12px keys then put their baseline
// there too. On touch
// the next to-do's buttons land under the finger, so no hover look carries over from the tap (hover:none).
const crToast=$('#toast'),crPut=(d,h)=>{setHTML(d,h);d.append(crToast)};
async function crUndo(e){const id=e.target.closest('[data-undo]')?.dataset.undo,i=cr?cr.ids.indexOf(id):-1;if(i<0)return;e.stopPropagation();
 try{await saveDecision(id,'undo');await refresh()}catch(err){toast(err.message,true)}if(cr){cr.left=cr.left.filter(x=>x!==id);cr.at=Math.min(cr.at,i);crDraw()}}
function openClearRun(key){const ids=crFuv?crList(crFuv,key).map(s=>s.id):[];if(!ids.length)return;cr={ids,at:0,sent:0,left:[],started:Date.now()};const d=crDialog();crDraw();if(!d.open)d.showModal();d.focus()}
const crNow=()=>{while(cr&&cr.at<cr.ids.length&&!crKind(state.suggestions.find(s=>s.id===cr.ids[cr.at])))cr.at++;return cr&&state.suggestions.find(s=>s.id===cr.ids[cr.at])};
const crClock=ms=>{const s=Math.round(ms/1000);return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
function crDraw(error=''){const d=crDialog(),s=crNow();
 if(!s){const took=crClock(Date.now()-cr.started);
  // cleared: only the ones that closed. Do it and Ask for changes start a preparation, and a snooze brings it back
  const left=cr.left.map(id=>state.suggestions.find(x=>x.id===id)).filter(Boolean),done=left.filter(closed).length,n=left.filter(x=>TODO.PREPARING.includes(x.status)).length,prep=n?t(['{} to-do is being prepared.','{} to-dos are being prepared.'],n):'';
  crPut(d,html`<div class="cr-end"><p class="cr-done">${cr.sent?t(['{} reply out in {}','{} replies out in {}'],cr.sent,took):done?t(['{} to-do cleared in {}','{} to-dos cleared in {}'],done,took):prep||t('Nothing cleared.')}</p>${prep&&(cr.sent||done)?html`<p>${prep}</p>`:''}<button type="button" class="primary" data-cr="close">${t('Back to the list')}</button></div>`);
  d.querySelector('[data-cr="close"]').focus();return}
 const kind=crKind(s),a=kind==='do'?null:crDraft(s),left=cr.ids.length;
 const go=t(kind==='do'?doVerb(s):CR_MSG.includes(a.kind)?'Send':sendLabel(a));
 const k=(l,v)=>html`<span>${l}</span><kbd class="cr-key" aria-hidden="true">${v}</kbd>`;
 crPut(d,html`<div class="cr-top"><span class="cr-pos">${t('{} of {}',cr.at+1,left)}</span><button type="button" class="cr-x" data-cr="close" aria-label="${t('Close')}">×</button></div>
 <div class="cr-main"><h2 class="cr-title" translate="no">${s.title}</h2>${a?html`${a.still_owed&&s.needs_owner?html`<p class="draft-why">${s.needs_owner}</p>`:''}<div class="cr-draft">${draftBox(s,a,'')}</div>`:html`<div class="cr-body" translate="no">${format(bodyAfterTitle(s.title,s.body))}</div>`}</div>
 ${cr.asking?html`<div class="cr-ask"><textarea id="cr-ask" spellcheck="true" autocapitalize="sentences" data-keep="ask|${s.id}|" rows="3" placeholder="${t('Tell me what to change (Ctrl+Enter saves)')}" aria-label="${t('Ask for changes')}"></textarea><div class="cr-acts"><button type="button" class="primary" data-cr="ask-save">${t('Send changes')}</button><button type="button" data-cr="ask-back">${t('Back')}</button></div></div>`:''}
 <p class="cr-error" role="alert">${error}</p>
 <div class="cr-acts"${cr.asking?html` hidden`:''}><button type="button" class="primary" data-cr="go" data-id="${s.id}" data-rev="${a?.revision||''}"${a?'':html` title="${t(DO_TIP)}"`}>${k(go,'Enter')}</button><button type="button" data-cr="ask"><span>${t('Ask for changes')}</span></button><button type="button" data-cr="done">${k(t('Done'),'D')}</button><button type="button" data-cr="snooze">${k(t('Snooze'),'S')}</button><button type="button" data-cr="skip">${k(t('Skip'),html`<svg viewBox="0 0 8 8"><path d="M0 4h7M4 1l3 3-3 3"/></svg>`)}</button></div>`);
 d.querySelector('.cr-main').scrollTop=0;if(cr.asking)$('#cr-ask').focus();else d.focus()}
function crAfter(dialog,id,sent){$(dialog).addEventListener('close',async()=>{if(!cr)return;await refresh().catch(()=>{});
 if(crKind(state.suggestions.find(s=>s.id===id))){crDraw();return}sent?cr.sent++:cr.left.push(id);cr.at++;crDraw()},{once:true})}
async function crAct(what){if(!cr||cr.busy)return;const s=crNow();if(!s)return;const id=s.id,kind=crKind(s);
 if(what==='skip'){cr.at++;crDraw();return}
 if(what==='snooze'){openSnooze(id);crAfter('#snooze-dialog',id,false);return}
 if(what==='ask'){cr.asking=true;crDraw();return}
 if(what==='ask-back'){cr.asking=false;crDraw();return}
 const run=async(f,sent)=>{cr.busy=true;try{await f();cr.asking=false;sent?cr.sent++:cr.left.push(id);cr.at++;await refresh().catch(()=>{});crDraw()}catch(e){errCaught(e);crDraw(e.offline&&!e.slow?t('Offline. Send again when you’re back online.'):e.message)}finally{if(cr)cr.busy=false}};
 if(what==='ask-save'){const text=$('#cr-ask')?.value.trim();if(!text){$('#cr-ask')?.focus();return}return run(()=>saveDecision(id,'other',text),false)}
 // Mark done: the card's own path (saveDecision), its toast with Undo shows over this dialog
 if(what==='done')return run(()=>saveDecision(id,'complete'),false);
 if(what!=='go')return;
 if(kind==='do')return run(()=>saveDecision(id,'accept'),false);
 // Only the draft on screen goes
 const shown=$('#clear-run [data-cr="go"]')?.dataset.rev,a=crDraft(s),box=$('#clear-run .draft[data-rev]');
 if(!shown||a?.revision!==shown||(box&&box.dataset.rev!==shown)){crDraw(t('That draft changed. Review the current result.'));return}
 if(kind==='dialog'){openSend(id,shown);crAfter('#send-dialog',id,true);return}
 return run(()=>sendConfirmed(id,shown,a.kind),true)}
function crClick(e){const b=e.target.closest('[data-cr]');if(!b)return;if(b.dataset.cr==='close'){$('#clear-run').close();return}crAct(b.dataset.cr)}
function crKey(e){if(!cr||e.altKey||e.isComposing||[...document.querySelectorAll('dialog[open]')].some(x=>x.id!=='clear-run'))return;
 if(e.target.id==='cr-ask'){if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();crAct('ask-save')}return}
 if(e.ctrlKey||e.metaKey)return;
 if(e.target.closest?.('button,a,textarea,input,select')&&e.key==='Enter')return;
 if(!crNow()){if(e.key==='Enter'){e.preventDefault();$('#clear-run').close()}return}
 const what={Enter:'go',s:'snooze',S:'snooze',d:'done',D:'done',ArrowRight:'skip'}[e.key];if(what){e.preventDefault();crAct(what)}}
