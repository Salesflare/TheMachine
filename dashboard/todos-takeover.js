// A lazy part (dashboard_parts.LAZY 'goal'): work that keeps coming back (machine/routines/takeover_offer.py). One line under the piece that is
// ready, with its yes and no; and, drawn through goalBox, the to-do of one that paused itself.
function tkLine(s){if(closed(s)||['queued','starting','running'].includes(s.preparation_status))return '';
 return html`<div class="tk-line"><p>${s.takeover.ask}</p><button type="button" class="ghost" data-tk-yes="${s.id}">${t('Yes, each time')}</button><button type="button" class="quiet" data-tk-no="${s.id}">${t('Not interested')}</button></div>`}
// It paused itself, as it wasn't used: go on, go on with a change, or stop (machine/routines/takeover_follow.py)
function tkBox(s){return closed(s)?'':html`<div class="tk-box"><p>${s.body}</p><form class="tk-ask" data-tk-go="${s.id}"><input name="text" maxlength="600" placeholder="${t('What should change?')}" aria-label="${t('What should change?')}"><button type="submit" class="ghost">${t('Change it')}</button></form></div>`}
const tkGo=(id,what,text)=>sharePost('takeover_follow',{id,what,text}).then(()=>{toast(t(what==='stop'?'Stopped.':'I go on with these.'));return refresh()});
function tkActs(s,choices,lead){return !s.takeover_ask||closed(s)?[choices,lead]:[[['tk-on','Go on as before']],[k=>html`<button type="button" class="${k('primary','button')}" data-tk-stop="${s.id}">${t('Stop it')}</button>`]]}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-tk-yes],[data-tk-no],[data-tk-stop],[data-choice="tk-on"]');if(!b)return;e.preventDefault();e.stopImmediatePropagation();
 const d=b.dataset,yes='tkYes' in d;b.disabled=true;
 try{if(yes||'tkNo' in d){await sharePost('takeover_answer',{id:d.tkYes||d.tkNo,yes});toast(t(yes?'I get it ready each time. You send it.':'I won’t ask about this again.'));await refresh()}
  else await tkGo(d.tkStop||d.id,'tkStop' in d?'stop':'on')}
 catch(err){errCaught(err);toast(err.message,true);b.disabled=false}},true);
document.addEventListener('submit',async e=>{const f=e.target.closest('[data-tk-go]');if(!f)return;e.preventDefault();const text=f.elements.text.value.trim(),b=f.querySelector('button');if(!text)return;b.disabled=true;
 try{await tkGo(f.dataset.tkGo,'change',text)}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
