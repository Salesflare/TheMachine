// The Repeat box (LAZY 'repeatpick', loaded on the first tap of a repeat chip, Repeat… or Skip this one): its rhythms
// and Custom… come from todos-repeat.js, which the main script has.
// Repeat… in a to-do's … menu, or a tap on its repeat chip: a small box in the to-do, like its project's picker. While it
// repeats, Skip this one and Stop repeating are in the box too.
function repeatPick(id,anchor){const s=(state.suggestions||[]).find(x=>x.id===id);if(!s||closed(s))return;document.querySelector('.repeat-picker')?.remove();
 const r=s.repeats,base=r?.due||s.due||localDay(new Date());
 const box=document.createElement('div');box.className='project-picker repeat-picker';box.setAttribute('role','dialog');box.setAttribute('aria-label',t('Repeat'));
 setHTML(box,html`<p class="rp-head">${REPEAT_ICON}<span>${r?repeatText(r.rule,r.anchor):t('Repeat this to-do')}</span></p>${rpListHTML(base,r?.rule)}<div class="actions">${r?html`<button type="button" class="ghost" data-repeat-skip="${s.id}">${t('Skip this one')}</button><button type="button" class="ghost" data-rp-act="stop">${t('Stop repeating')}</button>`:''}<button type="button" class="quiet" data-rp-act="cancel">${t('Cancel')}</button></div>`);
 anchor.closest('details.more-actions,details.chat-menu')?.removeAttribute('open');(anchor.closest('.card')||anchor.closest('.chat-main')||document.body).appendChild(box);box.querySelector('button[aria-pressed="true"],button')?.focus();
 const set=async(repeat,anchor)=>{box.querySelectorAll('button').forEach(b=>b.disabled=true);
  try{const got=await repeatPost('card_repeat',{suggestion_id:id,repeat,...(anchor?{anchor}:{})});const x=(state.suggestions||[]).find(y=>y.id===id);if(x)x.repeats=got.repeats||undefined;box.remove();
   toast(got.repeats?repeatText(got.repeats.rule,got.repeats.anchor)+'.':t('Stopped repeating.'));if(typeof render==='function')render();refresh()}
  catch(err){errCaught(err);box.querySelectorAll('button').forEach(b=>b.disabled=false);toast(err.message,true)}};
 box.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();box.remove()}});
 box.onclick=e=>{const b=e.target.closest('[data-rp],[data-rp-act]');if(!b)return;
  if(b.dataset.rpAct==='cancel'){box.remove();return}if(b.dataset.rpAct==='stop'){set('none');return}
  if(b.dataset.rp==='custom'){repeatCustom(box,set,base);return}set(repeatOptions(base)[+b.dataset.rp][0])}}
async function repeatSkip(id,b){if(b)b.disabled=true;b?.closest('details')?.removeAttribute('open');b?.closest('.repeat-picker')?.remove();
 try{const got=await repeatPost('card_repeat_skip',{suggestion_id:id});toast(got.next?t('Skipped. The next one comes {}.',localeDate(rpDate(got.next),DL,{weekday:'short',day:'numeric',month:'short'})):t('Skipped.'));await refresh()}
 catch(err){errCaught(err);if(b)b.disabled=false;toast(err.message,true)}}
