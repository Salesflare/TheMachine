// A lazy part (dashboard_parts.LAZY 'redo'): a to-do being changed (Save changes, a note in the chat: status
// instructions) keeps the result it is changing in sight. Its draft stays where it was, dimmed under "Making your
// change…", with no Send (only a prepared to-do has one), until the new draft takes its place; a change that fails
// leaves it as it was, under the run's short reason. suggestionCard draws the old draft and calls redoNote for the line.
// The card also keeps the height it had when Save changes was pressed (its change box closing doesn't pull the to-dos
// under it up under the pointer), for as long as the change runs: the hold goes with the new draft.
const redoHold=new Map();
document.addEventListener('click',e=>{const c=e.target.closest?.('[data-choice="other"]')?.closest('article.card[id]');
 if(c&&!c.closest('.chat-main'))redoHold.set(c.id,{h:c.getBoundingClientRect().height,at:Date.now()})},true);
// An answer to its question carries on the same way, said so. '' for one with no result yet (Ask for changes on a new
// to-do): it prepares as any other does. The clock runs from the new run's start, never an earlier run's.
function redoNote(s,smart,ask){if(closed(s)||s.send_later||!s.outcome&&!smart.some(a=>DRAFT_KINDS.includes(a.kind)&&draftText(a)))return '';
 if(s.preparation_status==='blocked')return html`<div class="redo-note">${preparationNote(s,ask,true)}</div>`;
 const k='task-'+s.id,h=redoHold.get(k),hold=h&&Date.now()-h.at<9e5?html`<style>#${CSS.escape(k)}.card{min-height:${h.h}px}</style>`:'';
 const since=['starting','running'].includes(s.preparation_status)&&s.preparation_started_at;
 return html`${hold}<p class="note redo-note busy" role="status">${s.preparation_status==='queued'&&holdNote(s.preparation_hold)||(s.latest_feedback?.asked?.length?'Carrying on with your answer…':'Making your change…')}${since?html` <span class="elapsed" data-since="${since}">${elapsed(since)}</span>`:''}</p>`}
