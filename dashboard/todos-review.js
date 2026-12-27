// Ask to review (machine/fleet/reviews.py): the owner asks one person in the matching Fleet (Work to-dos to the Work Fleet,
// Personal ones to the Family) to look at this to-do's draft or result. The reviewer gets a to-do of their own to
// approve, comment on, edit or decline. Their changes come back as tracked changes the owner accepts (all, some) or
// ignores; accepting only changes the draft. Sending stays the owner's own tap on Send. Nothing here sends anything.
const reviewing=new Map(),reviewViews=new Map(),reviewDrafts=new Map();
// Offered where a Fleet of this to-do's side (Work, or the Family for Personal) carries reviews and has someone in it. A briefing is the owner's alone.
const canReview=s=>!closed(s)&&!s.area_open&&!s.briefing&&s.status!=='snoozed'&&!!state?.fleet?.on&&(state.fleet.reviews||[]).includes(s.scope==='work'?'work':'personal')&&!s.review?.open&&!s.review_in&&!reviewing.has(s.id);
const reviewMore=s=>canReview(s)?html`<button type="button" class="ghost" data-review-ask="${s.id}">${t('Ask to review')}</button>`:'';
const reviewChip=(v,n,d)=>d.dropped?.includes(n)?'':html`<span class="agent-get"><i class="via-ico via-${v.kind==='email'?'mail':'chat'}" aria-hidden="true"></i><span class="agent-get-label">${v.label}</span><button type="button" class="chip-x" data-review-drop="${n}" aria-label="${t('Leave out {}',v.label)}" title="${t('Leave out')}">×</button></span>`;
// The picker: who (one person), what goes (the draft or the to-do's text, shown as it is), its sources as chips, a note.
function reviewEditor(s){const d=reviewing.get(s.id);if(!d||closed(s))return'';const id=s.id;
 const who=d.fleets.flatMap(f=>f.members.map(m=>[f.id+'|'+m.member_id,d.fleets.length>1?`${m.name} (${f.name})`:m.name,m.name]));
 const pick=who.length<=4?html`<span class="agent-switch" role="radiogroup" aria-label="${t('Ask to review')}">${who.map(([v,n])=>html`<label><input type="radio" name="to" value="${v}"${d.to===v?html` checked`:''}><span class="sg">${n}</span></label>`)}</span>`
  :html`<select name="to" class="review-pick" aria-label="${t('Ask to review')}">${who.map(([v,n])=>html`<option value="${v}"${d.to===v?html` selected`:''}>${n}</option>`)}</select>`;
 const name=firstName((who.find(([v])=>v===d.to)||[])[2]||'');
 const chips=orEmpty(html`${(d.sources||[]).map((v,n)=>reviewChip(v,n,d))}`);
 const what=d.what==='draft'?html`<div class="review-what"><p class="review-label">${t('Your draft')}</p>${d.subject?html`<p class="review-subject" translate="no">${d.subject}</p>`:''}<div class="review-text" translate="no">${d.body}</div></div>`
  :html`<div class="review-what"><p class="review-label">${t('This to-do')}</p><div class="review-text" translate="no">${d.body}</div></div>`;
 return html`<form class="review-form agent-sheet" data-card="${id}"><div class="agent-sheet-head"><span class="agent-sheet-title">${t('Ask to review')}</span>${pick}</div>${what}
 ${chips?html`<div class="agent-gets" aria-label="${t('Goes along')}">${chips}</div>`:''}
 <textarea name="note" data-keep="rev|${id}" class="agent-note" spellcheck="true" autocapitalize="sentences" rows="1" maxlength="300" placeholder="${t('Add a note for {}',name||t('them'))}" aria-label="${t('Add a note for {}',name||t('them'))}">${d.note||''}</textarea>
 <p class="agent-what">${t('Only this to-do goes. {} can suggest changes; nothing is sent until you send it.',name||t('They'))}</p>
 <div class="agent-sheet-foot"><button type="button" class="ghost" data-review-cancel="${id}">${t('Cancel')}</button><button class="primary">${t('Ask')}</button></div></form>`}
const reviewWords=w=>html`${w.map(([k,x])=>k==='='?x:k==='-'?html`<del>${x}</del>`:html`<ins>${x}</ins>`)}`;
// The owner's tracked changes: who and when, their comment, each change with a box (all ticked), then Accept or Ignore.
// The owner's tracked changes: who and when (the header folds it away), their comment, each change with a box (all
// ticked; an unticked one is dimmed). Accept all and Ignore; Accept selected only while some, not all, are ticked.
function reviewChanges(s,v){const who=firstName(v.name),off=v.off||[],some=off.length>0&&off.length<v.hunks.length;
 const rows=html`${v.hunks.map(h=>{const on=!off.includes(h.id);return html`<li class="review-hunk${on?'':html` off`}"><label><input type="checkbox" name="pick" value="${h.id}"${on?html` checked`:''}><span class="review-diff" translate="no">${h.field==='subject'?html`<span class="review-field">${t('Subject')}</span> `:''}${reviewWords(h.words)}</span></label></li>`})}`;
 return html`<form class="review-changes" data-card="${s.id}" aria-label="${t('{}’s changes',who)}"><button type="button" class="review-by" data-review-hide="${s.id}" aria-expanded="true">${t('{}’s changes',who)} · ${time(v.at,true)}</button>
 ${v.changed_since?html`<p class="note">${t('The draft changed since. Changes go in where they still fit.')}</p>`:''}<ul class="review-hunks">${rows}</ul>
 <p class="muted review-after">${t('Accepting changes the draft only. Send it yourself after.')}</p>
 <div class="actions">${some?html`<button class="primary" data-review-apply="some">${t('Accept selected')}</button><button class="ghost" data-review-apply="all">${t('Accept all')}</button>`:html`<button class="primary" data-review-apply="all">${t('Accept all')}</button>`}<button class="ghost" data-review-apply="ignore">${t('Ignore')}</button></div></form>`}
// On the owner's to-do: how the review goes, the reviewer's comment, and Withdraw or See changes.
function reviewOwner(s){const r=s.review;if(!r)return'';const pending=r.stage==='changes'&&!r.decided&&r.changes>0;
 const comment=r.comment?html`<blockquote class="review-comment" translate="no">${r.comment}</blockquote>`:'';
 const tools=closed(s)?'':r.open?html`<button type="button" class="link" data-review-withdraw="${s.id}">${t('Withdraw')}</button>`:pending&&!reviewViews.has(s.id)?html`<button type="button" class="link" data-review-see="${s.id}">${t('See changes')}</button>`:'';
 return html`<p class="note fleet review-line${r.open||pending?'':html` handled`}" role="status">${r.line}${tools?html` · ${tools}`:''}</p>${comment}${pending&&reviewViews.has(s.id)&&!closed(s)?reviewChanges(s,reviewViews.get(s.id)):''}`}
// On the reviewer's review to-do: what they were sent, editable in place, a comment, and Approve / Send changes / Decline.
function reviewIn(s){const r=s.review_in;if(!r||!r.open||closed(s))return'';const who=firstName(r.from);  // their note is in the to-do's text
 const d=reviewDrafts.get(s.id)||{},subject=d.subject??r.subject??'',body=d.body??r.body,changed=(r.what==='draft'&&subject!==(r.subject||''))||body!==r.body;
 return html`<form class="review-in agent-sheet" data-card="${s.id}"><div class="agent-sheet-head"><span class="agent-sheet-title">${r.what==='draft'?t('{}’s draft',who):t('{}’s to-do',who)}</span>${changed?html`<span class="chip review-edited">${t('Edited')}</span>`:''}</div>
 ${r.what==='draft'?html`<input name="subject" data-keep="rev|${s.id}|${r.id}s" class="review-subject-in" maxlength="300" value="${subject}" aria-label="${t('Subject')}" translate="no">`:''}
 <textarea name="body" data-keep="rev|${s.id}|${r.id}b" class="review-body-in" spellcheck="true" autocapitalize="sentences" rows="6" maxlength="8000" aria-label="${t('Edit the text')}" translate="no">${body}</textarea>
 <textarea name="comment" data-keep="rev|${s.id}|${r.id}c" class="agent-note" spellcheck="true" autocapitalize="sentences" rows="1" maxlength="1000" placeholder="${t('Add a comment for {}',who)}" aria-label="${t('Add a comment for {}',who)}">${d.comment||''}</textarea>
 <p class="agent-what">${t('Edits go back to {} as suggestions. Nothing is sent from here.',who)}</p>
 <div class="agent-sheet-foot"><button type="button" class="quiet" data-review-reply="declined">${t('Decline')}</button>${changed?html`<button class="primary" data-review-reply="changes">${t('Send changes')}</button>`:html`<button type="button" class="ghost" data-review-reply="commented">${t('Send comment')}</button><button class="primary" data-review-reply="approved">${t('Approve')}</button>`}</div></form>`}
const reviewBlock=s=>html`${reviewOwner(s)}${reviewIn(s)}`;
// A review to-do that is still open keeps its own buttons (above); the card's usual ones would do nothing useful there.
const reviewHolds=s=>!!(s.review_in?.open&&!closed(s));
$('#suggestions').addEventListener('click',async e=>{
 const c=e.target.closest('[data-review-cancel]');if(c){reviewing.delete(c.dataset.reviewCancel);render();return}
 const h=e.target.closest('[data-review-hide]');if(h){reviewViews.delete(h.dataset.reviewHide);render();return}
 const drop=e.target.closest('[data-review-drop]'),dd=drop&&reviewing.get(drop.closest('form').dataset.card);
 if(dd){dd.dropped=[...(dd.dropped||[]),+drop.dataset.reviewDrop];render();return}
 const ask=e.target.closest('[data-review-ask]');
 if(ask){ask.disabled=true;ask.closest('details')?.removeAttribute('open');
  try{const d=await fleetPost('fleet_review_options',{suggestion_id:ask.dataset.reviewAsk});const f=d.fleets[0],m=f?.members[0];
   reviewing.set(d.suggestion_id,{...d,to:m?f.id+'|'+m.member_id:''});render()}catch(err){errCaught(err);ask.disabled=false;toast(err.message,true)}return}
 const w=e.target.closest('[data-review-withdraw]');
 if(w){w.disabled=true;try{await fleetPost('fleet_review_withdraw',{suggestion_id:w.dataset.reviewWithdraw});toast(t('Review request withdrawn.'));await refresh()}catch(err){errCaught(err);w.disabled=false;toast(err.message,true)}return}
 const see=e.target.closest('[data-review-see]');
 if(see){see.disabled=true;try{reviewViews.set(see.dataset.reviewSee,await fleetPost('fleet_review_view',{suggestion_id:see.dataset.reviewSee}));render()}catch(err){errCaught(err);see.disabled=false;toast(err.message,true)}return}
 const ap=e.target.closest('[data-review-apply]');
 if(ap){e.preventDefault();const form=ap.closest('form'),id=form.dataset.card,how=ap.dataset.reviewApply;
  const picks=how==='some'?[...form.querySelectorAll('input[name=pick]:checked')].map(x=>x.value):how;
  if(Array.isArray(picks)&&!picks.length){toast(t('Pick a change first.'));return}
  ap.disabled=true;try{const r=await fleetPost('fleet_review_apply',{suggestion_id:id,picks});reviewViews.delete(id);
   toast(how==='ignore'?t('Changes ignored.'):r.missed?t('Accepted {} changes. {} no longer fit.',r.applied,r.missed):t('Accepted. Read the draft, then send it yourself.'));await refresh()}catch(err){errCaught(err);ap.disabled=false;toast(err.message,true)}return}
 const rp=e.target.closest('[data-review-reply]');
 if(rp){e.preventDefault();const form=rp.closest('form'),id=form.dataset.card,stage=rp.dataset.reviewReply;
  const args={suggestion_id:id,stage,comment:form.elements.comment.value.trim(),body:form.elements.body.value,...(form.elements.subject?{subject:form.elements.subject.value}:{})};
  rp.disabled=true;try{await fleetPost('fleet_review_reply',args);reviewDrafts.delete(id);self.keptBoxGone?.('rev|'+id);toast(stage==='declined'?t('Declined.'):t('Sent back. Nothing else goes anywhere.'));await refresh()}catch(err){errCaught(err);rp.disabled=false;toast(err.message,true)}}});
$('#suggestions').addEventListener('change',e=>{const box=e.target.closest?.('.review-changes input[name=pick]');if(!box)return;
 const v=reviewViews.get(box.closest('form').dataset.card);if(!v)return;const off=new Set(v.off||[]);box.checked?off.delete(box.value):off.add(box.value);v.off=[...off];const id=box.closest('form').dataset.card,val=box.value;render();
 document.querySelector(`.review-changes[data-card="${CSS.escape(id)}"] input[value="${CSS.escape(val)}"]`)?.focus()});
$('#suggestions').addEventListener('input',e=>{const f=e.target.closest('.review-form');const d=f&&reviewing.get(f.dataset.card);
 if(d){const moved=d.to!==f.elements.to.value;Object.assign(d,{to:f.elements.to.value,note:f.elements.note.value});if(moved)render();return}
 const r=e.target.closest('.review-in');if(!r)return;const id=r.dataset.card,had=reviewDrafts.get(id)||{};
 const s=(state?.suggestions||[]).find(x=>x.id===id),was=s?.review_in;if(!was)return;
 const now={subject:r.elements.subject?r.elements.subject.value:undefined,body:r.elements.body.value,comment:r.elements.comment.value};reviewDrafts.set(id,now);
 const edited=x=>(was.what==='draft'&&(x.subject??was.subject??'')!==(was.subject||''))||(x.body??was.body)!==was.body;
 if(edited(had)!==edited(now)){const at=e.target,pos=at.selectionStart;render();const back=document.querySelector(`.review-in[data-card="${CSS.escape(id)}"] [name="${at.name}"]`);if(back){back.focus();try{back.setSelectionRange(pos,pos)}catch{}}}});
$('#suggestions').addEventListener('submit',async e=>{const f=e.target;if(f.classList.contains('review-in')||f.classList.contains('review-changes')){e.preventDefault();return}
 if(!f.classList.contains('review-form'))return;e.preventDefault();const d=reviewing.get(f.dataset.card)||{},[fleet,member_id]=f.elements.to.value.split('|');
 const btn=f.querySelector('button.primary');btn.disabled=true;
 try{await fleetPost('fleet_review_ask',{suggestion_id:f.dataset.card,fleet,member_id,note:f.elements.note.value.trim(),sources:(d.sources||[]).map((_,n)=>n).filter(n=>!d.dropped?.includes(n))});
  reviewing.delete(f.dataset.card);self.keptBoxGone?.('rev|'+f.dataset.card);toast(t('Asked for a review. The to-do shows how it goes.'));await refresh()}catch(err){errCaught(err);btn.disabled=false;toast(err.message,true)}});
