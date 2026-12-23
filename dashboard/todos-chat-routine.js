// A lazy part (dashboard_parts.LAZY 'chatroutine', with the Routines page's own words): a to-do's chat shows what was done to a
// routine there (machine/app/routine_chat.py routine_chat_items), from what is saved and never from the reply: its name, its rhythm, the
// next time, Open and Change. An earlier one of the same routine is one quiet line.
const crDid=i=>i.todo?{added:t('To-do repeats'),changed:t('Repeat changed'),stopped:t('Stopped repeating')}[i.did]
 :{added:t('Routine added'),changed:t('Routine changed'),paused:t('Routine paused'),resumed:t('Routine resumed'),stopped:t('Routine stopped'),running:t('Routine running now')}[i.did];
function chatRoutine(i){const r=i.routine,p=i.repeats,did=crDid(i);
 if(!r&&!p)return html`<div class="chat-event">${did} · <span translate="no">${i.name}</span></div>`;
 const when=r?rtWhen(r):[repeatText(p.rule,p.anchor),p.until?t('Until {}',rtDay(rpDate(p.until))):''].filter(Boolean).join(' · ');
 return html`<div class="chat-msg them chat-routine"><div class="cr-card" role="group" aria-label="${did}"><span class="cr-ico" aria-hidden="true">${raw(REPEAT_ICON)}</span><div class="cr-text"><small>${did}</small><b translate="no">${r?r.name:i.name}</b><span>${when}</span></div><div class="cr-acts">${
  r?html`<a class="link" href="#routines/${r.id}">${t('Open')}</a><a class="link" href="#routines/${r.id}/when">${t('Change')}</a>`:p.id?html`<button type="button" class="link" data-repeat="${p.id}">${t('Change')}</button>`:''}</div></div></div>`}
