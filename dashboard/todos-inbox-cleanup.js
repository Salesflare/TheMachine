// A lazy part (dashboard_parts.LAZY 'inboxclean', which comes with 'routinetodos' for its rows' look and endings):
// Inbox Cleanup (machine/routines/inbox_cleanup.py), its one to-do and the switches on its routine's card.
//
// The to-do is grouped by what happens to the mail. Every row goes along unless Keep is on; a row's text opens its mail
// under it. One press does all of it (Clean up 14), and Undo takes that back, except an unsubscribe.
const IC={spam:['Mark as spam','Mark spam'],newsletters:['Unsubscribe','Unsubscribe from newsletters'],rollup:['Read, sum up, archive','Read, sum up, then archive'],archive:['Archive','Archive what needs no attention']};
const icPicks=new Map(),icOpen=new Set(),icTall=new Map();
const icPicksOf=s=>{const p=icPicks.get(s.id)||{};for(const i of s.cleanup.items)if(i.state==='open'&&!p[i.n])p[i.n]=i.pick||'go';icPicks.set(s.id,p);return p};
const icEnd=i=>i.state==='kept'?html`<span class="cl-end">${t('Kept')}</span>`:i.state==='done'?html`<span class="cl-end ok">${t(i.how==='archived'?'Archived':CLEAN_DONE[i.how]||'Done')}</span>`
 :i.state==='yours'&&i.how==='in_mail'?cleanupOut(i.link,'Mark as spam in Gmail','',i,'Mark as spam yourself'):i.state==='yours'?cleanupOut(i.link,'Open unsubscribe page',CLEAN_WHY[i.how],i)
 :i.state==='failed'?html`<span class="cl-end${i.how?'':html` bad`}">${t(i.how==='busy'?'Left in your inbox: something in it is open':i.how==='gone'?'Not in your inbox anymore':i.how==='touched'?'Left as it is: you moved it':'Didn’t work')}</span>`
 :i.state==='unknown'?html`<span class="cl-end">${t(i.fn==='newsletters'?'Sent, not confirmed':'Not confirmed')}</span>`:i.state==='working'?html`<span class="cl-end">${t('Working…')}</span>`:'';
function icRow(s,i,p){const key=s.id+':'+i.n,open=icOpen.has(key),kept=i.state==='open'&&p[i.n]==='keep';
 const what=html`<span class="ic-from"><b translate="no">${i.from}</b><small>${t(i.area==='work'?'Work':'Personal')}</small></span>${i.sum?.length?i.sum.map(x=>html`<span class="ic-sum" translate="no">${x}</span>`):html`<span class="cl-sub" translate="no">${i.count>1&&i.fn==='archive'?t('{} emails · {}',i.count,i.title):i.title}</span>`}${i.why?html`<span class="cl-sub cl-why">${i.why}</span>`:''}`;
 return html`<li class="cl-row ic-row${kept?html` ic-kept`:''}">${i.event?html`<button type="button" class="cl-what cl-open" data-ic-mail="${key}" aria-expanded="${open}">${what}</button>`:html`<div class="cl-what">${what}</div>`}${
  i.state==='open'&&!closed(s)?html`<button type="button" class="ic-keep" data-ic-keep="${s.id}" data-n="${i.n}" aria-pressed="${kept}" aria-label="${t('Keep {}',i.from)}">${t('Keep')}</button>`:icEnd(i)}${
  open&&i.event?html`<div class="ic-mail" data-ic-body="${i.event}" data-key="${key}"${i.fn==='spam'?html` data-local`:''} style="min-height:${icTall.get(key)||60}px"></div>`:''}</li>`}
function inboxcleanBox(s){const c=s.cleanup,p=icPicksOf(s),rows=c.items.filter(i=>i.state==='open'),open=!closed(s)&&rows.length>0,go=rows.filter(i=>p[i.n]==='go').length;
 if(icOpen.size)requestAnimationFrame(icFill);
 return html`${open?html`<p class="cl-lead">${codeText(s.body).split('\n\n')[0]}</p>`:''}${Object.keys(IC).map(fn=>{const mine=c.items.filter(i=>i.fn===fn);
   return mine.length?html`<section class="ic-group"><h4>${t(IC[fn][0])} <span>${mine.length}</span></h4><ul class="cl-list">${mine.map(i=>icRow(s,i,p))}</ul></section>`:''})}${c.more?html`<p class="fine cl-fine">${t('+{} more after these',c.more)}</p>`:''}${
  open?html`<p class="fine cl-fine">${t(rows.some(i=>i.fn==='newsletters'&&p[i.n]==='go')?'You can undo it, except an unsubscribe.':'You can undo it.')}</p>
  <p class="cl-acts"><button type="button" class="primary" data-ic-go="${s.id}">${go?t('Clean up {}',go):t('Keep all')}</button></p>`:''}${
  c.undo?html`<p class="cl-acts"><button type="button" class="ic-link" data-ic-undo="${s.id}" data-batch="${c.undo}">${t('Undo the last cleanup')}</button></p>`:''}`}
// The mail under its row, as the viewer draws it: spam without anything from outside (a picture would tell the sender it was read)
function icFill(){for(const box of document.querySelectorAll('.ic-mail:not([data-on])')){box.dataset.on='';icMail(box).catch(e=>{errCaught(e);box.style.minHeight='';setHTML(box,html`<p class="muted">${e.message}</p>`)})}}
async function icMail(box){const local='local' in box.dataset;
 const [r]=await Promise.all([request('api/originals?event='+box.dataset.icBody),...['emailframe','mailtext','mailhtml'].map(lazyPart)]),o={...r.originals[0],local};if(!r.originals[0]||!box.isConnected)return;
 const v=await emailViewFor('',o),said=String(o.body||'').trim(),m=mailMarkup(said),at=make('div');box.replaceChildren(at);
 if(local)box.prepend(make('p',{className:'fine'},t('Pictures are off.')));
 if(v.html||m)emailFrame(at,v.html?v:{html:m},o,'');else setHTML(at,mailText(said));
 new ResizeObserver(()=>{if(box.isConnected&&at.offsetHeight>30){icTall.set(box.dataset.key,Math.min(box.offsetHeight,420));box.style.minHeight=''}}).observe(at)}
const icPost=(action,args)=>request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action,args})});
async function icUndo(sid,batch){try{await icPost('inbox_undo',{suggestion_id:sid,batch});toast(t('Undone.'));await refresh()}catch(e){errCaught(e);toast(e.message,true)}}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-ic-mail],[data-ic-keep],[data-ic-go],[data-ic-undo]');if(!b)return;e.preventDefault();const d=b.dataset;
 if(d.icMail){icOpen.has(d.icMail)?icOpen.delete(d.icMail):icOpen.add(d.icMail);render();return}
 if(d.icUndo){b.disabled=true;await icUndo(d.icUndo,d.batch);b.disabled=false;return}
 const id=d.icKeep||d.icGo,s=(state.suggestions||[]).find(x=>x.id===id);if(!s?.cleanup)return;const p=icPicksOf(s);
 if(d.icKeep){p[d.n]=p[d.n]==='keep'?'go':'keep';render();return}
 b.disabled=true;const picks=Object.fromEntries(s.cleanup.items.filter(i=>i.state==='open').map(i=>[i.n,p[i.n]]));
 try{const r=await icPost('inbox_clean',{suggestion_id:id,picks});icPicks.delete(id);icOpen.clear();
  toast(r.n?t(r.unsubscribes?'Cleaning up {}. An unsubscribe can’t be undone.':'Cleaning up {}.',r.n):t('Kept.'));
  if(r.n>r.unsubscribes||Object.values(picks).includes('keep')){const u=make('button',{type:'button'},t('Undo'));u.onclick=()=>{u.disabled=true;icUndo(id,r.batch)};$('#toast').append(' ',u);toastFor(15000)}
  await refresh()}
 catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
// The routine's card (routines-page.js rtCard): a switch per function, and in one line where a mailbox can't do it
const icNote=w=>!w.not_in.length?'':w.fn==='spam'?t(w.can?'Read-only, so you mark it there yourself: {}':'Your mailbox is read-only here, so you mark it there yourself.',w.not_in.join(', ')):t(w.can?'Not in {}: read-only here.':'Not possible here: your mailbox is read-only.',w.not_in.join(', '));
const icSwitches=r=>html`<div class="ic-switches">${r.switches.map(w=>{const note=icNote(w),off=!w.can&&w.fn!=='spam';
 return html`<label><span>${t(IC[w.fn][1])}${note?html`<small>${note}</small>`:''}</span><button type="button" class="lookup-switch" role="switch" aria-checked="${w.on&&!off}" data-ic-switch="${w.fn}"${off?html` disabled`:''}></button></label>`})}</div>`;
// A Newsletter or Spam cleanup the owner had made their own: it stays, and one tap moves it to Inbox Cleanup
const icMove=r=>html`<p class="rt-what ic-move">${t('Inbox Cleanup can do this too.')} <button type="button" class="ic-link" data-ic-move="${r.id}">${t('Move it over')}</button></p>`;
document.addEventListener('click',e=>{const b=e.target.closest('[data-ic-switch],[data-ic-move]');if(!b||b.disabled)return;
 if(b.dataset.icMove){rtDo('inbox_move',{id:b.dataset.icMove},b,t('Moved to Inbox Cleanup'));return}
 rtDo('inbox_switch',{fn:b.dataset.icSwitch,on:b.getAttribute('aria-checked')!=='true'},b)});
