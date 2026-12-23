// A lazy part (dashboard_parts.LAZY 'chatroutine', with the Routines page's own words): a to-do's chat shows what was done to a
// routine there (machine/app/routine_chat.py routine_chat_items), from what is saved and never from the reply: its name, its rhythm, the
// next time, Open and Change. An earlier one of the same routine is one quiet line.
const CR_DID={added:'Routine added',changed:'Routine changed',paused:'Routine paused',resumed:'Routine resumed',stopped:'Routine stopped',running:'Routine running now'};
const CR_TODO={added:'To-do repeats',changed:'Repeat changed',stopped:'Stopped repeating'};
function chatRoutine(i){const r=i.routine,p=i.repeats,did=t((i.todo?CR_TODO:CR_DID)[i.did]);
 if(!r&&!p)return html`<div class="chat-event">${did} · <span translate="no">${i.name}</span></div>`;
 const when=r?rtWhen(r):[repeatText(p.rule,p.anchor),p.until?t('Until {}',rtDay(rpDate(p.until))):''].filter(Boolean).join(' · ');
 return html`<div class="chat-msg them chat-routine"><div class="cr-card" role="group" aria-label="${did}"><span class="cr-ico" aria-hidden="true">${raw(REPEAT_ICON)}</span><div class="cr-text"><small>${did}</small><b translate="no">${r?r.name:i.name}</b><span>${when}</span></div><div class="cr-acts">${
  r?html`<a class="link" href="#routines/${r.id}">${t('Open')}</a><a class="link" href="#routines/${r.id}/when">${t('Change')}</a>`:p.id?html`<button type="button" class="link" data-repeat="${p.id}">${t('Change')}</button>`:''}</div></div></div>`}
