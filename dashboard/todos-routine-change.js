// A lazy part (dashboard_parts.LAZY 'routinetodos', with todos-cleanup.js): todos-cards.js draws it through
// lazyIn('routinetodos'), nothing until it's in.
// Also change the routine (machine/routines/changes.py): what changes in its words; saved only on Change it. On the card, and in
// its chat under the reply that made it (todos-chat-thread.js chatLog).
const routineChangeOpen=new Set(),routineChangePart=(k,w,gone)=>w?html`<p class="rt-part"><span>${k}</span>${gone?html`<del translate="no">${w}</del>`:html`<ins translate="no">${w}</ins>`}</p>`:'';
const routineChangeBlock=(s,c=s.routine_change)=>!c||closed(s)?'':routineChangeOpen.has(s.id)?html`<div class="change-editor" role="group" aria-label="${t('Change the routine {}?',c.name)}"><p>${htmlT('Change the routine {}?',html`<b translate="no">${c.name}</b>`)}</p>${routineChangePart(t('Now'),c.old,1)}${routineChangePart(t('New'),c.new)}<div class="actions"><button class="primary" data-rt-change="${s.id}" data-save="1">${t('Change it')}</button><button class="ghost" data-rt-change="${s.id}" data-save="">${t('Keep it as is')}</button></div></div>`
 :html`<button class="ghost rt-offer" data-rt-change="${s.id}">${t('Also change the routine')}</button>`;
document.addEventListener('click',async e=>{const b=e.target.closest('[data-rt-change]'),id=b?.dataset.rtChange;if(!b)return;e.preventDefault();
 if(!('save' in b.dataset)){routineChangeOpen.add(id);render();$(`[data-rt-change="${id}"][data-save="1"]`)?.focus();return}
 b.disabled=true;try{const r=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:b.dataset.save?'routine_change_save':'routine_change_keep',args:{suggestion_id:id}})});
  routineChangeOpen.delete(id);await refresh();if(b.dataset.save)toast(r.line);if(chat&&chatId===id){chat.cursor=null;chatPoll()}}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
// In the to-do's chat (todos-chat-thread.js chatLog): the same offer, under the reply of the run that made it (its
// `at`), before the owner's next message
function routineChangeRow(s,rows){const c=s.routine_change;if(!c||closed(s))return;let n=rows.findIndex(i=>i.kind==='you'&&(i.at||0)>(c.at||0));if(n<0)n=rows.length;
 const r=rows.slice(0,n).findLastIndex(i=>i.kind==='reply');if(r>=0)n=r+1;rows.splice(n,0,{kind:'rc',at:rows[n-1]?.at||c.at,html:html`<div class="chat-event chat-routine-change">${routineChangeBlock(s)}</div>`})}
// With the Routines page's own words (dashboard_parts.LAZY_WITH): a to-do's chat shows what was done to a
// routine there (machine/app/routine_chat.py routine_chat_items), from what is saved and never from the reply: its name, its rhythm, the
// next time, Open and Change. An earlier one of the same routine is one quiet line.
const crDid=i=>i.todo?{added:t('To-do repeats'),changed:t('Repeat changed'),stopped:t('Stopped repeating')}[i.did]
 :{added:t('Routine added'),changed:t('Routine changed'),paused:t('Routine paused'),resumed:t('Routine resumed'),stopped:t('Routine stopped'),running:t('Routine running now')}[i.did];
function chatRoutine(i){const r=i.routine,p=i.repeats,did=crDid(i);
 if(!r&&!p)return html`<div class="chat-event">${did} · <span translate="no">${i.name}</span></div>`;
 const when=r?rtWhen(r):[repeatText(p.rule,p.anchor),p.until?t('Until {}',rtNext(p.until)):''].filter(Boolean).join(' · ');
 return html`<div class="chat-msg them chat-routine"><div class="crt-card" role="group" aria-label="${did}"><span class="crt-ico" aria-hidden="true">${raw(REPEAT_ICON)}</span><div class="crt-text"><small>${did}</small><b translate="no">${r?r.name:i.name}</b><span>${when}</span></div><div class="crt-acts">${
  r?html`<a class="link" href="#routines/${r.id}">${t('Open')}</a><a class="link" href="#routines/${r.id}/when">${t('Change')}</a>`:p.id?html`<button type="button" class="link" data-repeat="${p.id}">${t('Change')}</button>`:''}</div></div></div>`}
// A routine asked for in a to-do's chat (machine/routines/asked.py): "Repeats weekly on Wednesday", a link to it, on a done to-do too
const routineChip=s=>(s.routines||[]).map(r=>{const n=r.rule.n||1,over=r.until&&rpDate(r.until)<new Date().setHours(0,0,0,0),text=over?t('Ended {}',rpMonthDay(rpDate(r.until))):r.trigger?t('Runs when {}',r.trigger.when):r.rule.unit==='hour'?t(['Repeats every {} hour','Repeats every {} hours'],n):repeatText(r.rule,r.anchor);
 return html`<a class="chip scope repeat" href="#routines/${r.id}" title="${t('Open the routine {}',r.name)}">${raw(REPEAT_ICON)}<span>${text}${r.state==='paused'&&!over?' · '+t('Paused'):''}</span></a>`});
