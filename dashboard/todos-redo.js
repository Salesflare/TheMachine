// A lazy part (dashboard_parts.LAZY 'redo'; todos-kept-box.js fetches it as the change box is typed in, the page with
// the rest once idle): a to-do being changed (Save changes, a note in the chat: status instructions) keeps the result
// it is changing in sight, as it was. Its card is drawn as the prepared one it was (the server keeps that draft while the
// change runs), each draft folded or open as before but faded, with the live to-do's chip, line and buttons (no Send:
// only a prepared to-do has one). The change box closes: "Making your change…" and what was asked, as a line of text,
// take its place (never a box, which reads as still open), and all above it stays where it was. The new draft takes the old one's place;
// a change that fails leaves it as it was, the run's short reason over what was asked.
const redoAsked=new Map(),redoCardWas=suggestionCard;
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-choice="other"]'),v=b&&document.getElementById('feedback-'+b.dataset.id)?.value.trim();
 if(v)redoAsked.set(b.dataset.id,{v,at:Date.now()})},true);
// An answer to its question carries on the same way, said so. One with no result yet (Ask for changes on a new to-do),
// or with its change box open again, draws as any other.
suggestionCard=(s,section)=>{const live=redoCardWas(s,section);
 if(s.status!=='instructions'||closed(s)||s.send_later||changing.has(s.id)||!s.outcome&&!taskActions(s).some(a=>DRAFT_KINDS.includes(a.kind)&&draftText(a)))return live;
 const kept=redoAsked.get(s.id),asked=kept&&Date.now()-kept.at<9e5?kept.v:s.latest_feedback?.feedback||'',failed=s.preparation_status==='blocked';
 const since=['starting','running'].includes(s.preparation_status)&&s.preparation_started_at,was=htmlNodes(live).querySelector('article');
 const head=failed?preparationNote(s,'',true):html`<label>${s.preparation_status==='queued'&&holdNote(s.preparation_hold)||(s.latest_feedback?.asked?.length?'Carrying on with your answer…':'Making your change…')}${since?html` <span class="elapsed" data-since="${since}">${elapsed(since)}</span>`:''}</label>`;
 const box=htmlNodes(html`<div class="change-editor redo-box" role="status">${head}${asked?html`<p class="redo-asked" translate="no">${t('You asked: “{}”',asked)}</p>`:''}</div>`);
 return htmlEdit(redoCardWas({...s,status:'prepared',preparation_status:''},section),f=>{const a=f.querySelector('article');if(!a)return;a.dataset.status=s.status;
  for(const q of ['.card-badges','.status-line','.actions']){const mine=a.querySelector(q),theirs=was?.querySelector(q);if(mine&&theirs)mine.replaceWith(theirs);else mine?.remove()}
  for(const d of a.querySelectorAll('.draft'))if(!failed)d.style.opacity='.5';
  for(const x of a.querySelectorAll('[data-smart]'))x.remove();
  const at=a.querySelector('.actions');at?at.before(box):a.append(box)})};
if(drawnWhole&&state?.suggestions?.some(s=>s.status==='instructions'))render();
