// A lazy part (dashboard_parts.LAZY 'goal'): a goal proposal's to-do (machine/routines/goals.py make_todos), through lazyIn('goal') in
// todos-cards.js, in the card's own styles. The goal's words and quotes, read live; then its step now: Yes, Edit (its
// words, then Yes) or Not a goal; how important it is; what success would look like. Each answer is goal_answer, as on
// What I've learned; once the questions are over the to-do closes by itself.
let goalTodoEdit=null;  // the to-do whose goal's words are being edited
function goalBox(s){if(s.takeover_ask)return tkBox(s);if(s.experiment)return xpBox(s,s.experiment);const g=s.goal,b=(v,label,cls='ghost')=>html`<button type="button" class="${cls}" data-gt="${s.id}" data-gt-v="${v}">${t(label)}</button>`,
 form=(input,skip)=>html`<form data-gt-form="${s.id}"${skip?html` data-gt-success`:''}>${input}<div class="actions">${skip?b('','Skip'):html`<button type="button" class="ghost" data-gt-cancel>${t('Cancel')}</button>`}<button type="submit" class="primary">${t('Save')}</button></div></form>`;
 if(closed(s)||!g.step||!['proposed','active'].includes(g.status))return ['active','done'].includes(g.status)?html`<p class="note">${t('Added to your goals.')}</p>`:'';
 const head=html`<p><strong translate="no">${g.text}</strong></p>`;
 if(g.step==='active'&&goalTodoEdit===s.id)return html`${form(html`<input style="width:100%" name="text" maxlength="180" value="${g.text}" aria-label="${t('Goal')}">`)}`;
 if(g.step==='active')return html`${head}${g.quotes?.length?html`<p class="note" translate="no">${t('From your messages: {}',g.quotes.map(q=>'“'+q+'”').join(' · '))}</p>`:''}<div class="actions">${b('yes','Yes','primary')}<button type="button" class="ghost" data-gt-edit="${s.id}">${t('Edit')}</button>${b('no','Not a goal')}</div>`;
 if(g.step==='importance')return html`${head}<p>${t('How important is it to you?')}</p><div class="actions">${b('low','Not much')}${b('medium','Somewhat')}${b('high','Very')}</div>`;
 return html`${head}${form(html`<input style="width:100%" name="text" maxlength="240" placeholder="${t('What would success look like?')}" aria-label="${t('What would success look like?')}">`,1)}`}
async function goalTodoPost(s,value,btn,text){if(btn)btn.disabled=true;const args={id:s.goal.id,step:s.goal.step,value};if(text)args.text=text;
 try{const r=await sharePost('goal_answer',args);state.goals=r.goals;goalTodoEdit=null;await refresh()}catch(err){errCaught(err);if(btn)btn.disabled=false;toast(err.message,true)}}
const goalTodo=el=>(state.suggestions||[]).find(x=>x.id===el.dataset.gt||x.id===el.dataset.gtEdit||x.id===el.dataset.gtForm);
document.addEventListener('click',e=>{const ed=e.target.closest('[data-gt-edit]');if(ed){goalTodoEdit=ed.dataset.gtEdit;render();document.querySelector(`[data-gt-form="${ed.dataset.gtEdit}"] input`)?.focus();return}
 if(e.target.closest('[data-gt-cancel]')){goalTodoEdit=null;render();return}
 const b=e.target.closest('[data-gt]'),s=b&&goalTodo(b);if(s?.goal)goalTodoPost(s,b.dataset.gtV,b)});
document.addEventListener('submit',e=>{const f=e.target.closest('[data-gt-form]'),s=f&&goalTodo(f);if(!s?.goal)return;e.preventDefault();const text=f.text.value.trim(),save=f.querySelector('[type=submit]');
 if('gtSuccess' in f.dataset)goalTodoPost(s,text,save);else if(text)goalTodoPost(s,'yes',save,text);else f.text.focus()});
// A lazy part (dashboard_parts.LAZY 'goal'): work that keeps coming back (machine/routines/takeover_offer.py). One line under the piece that is
// ready, with its yes and no; and, drawn through goalBox, the to-do of one that paused itself.
function tkLine(s){if(closed(s)||['queued','starting','running'].includes(s.preparation_status))return '';
 return html`<div class="tk-line"><p>${s.takeover.ask}</p><button type="button" data-tk-yes="${s.id}">${t('Yes, each time')}</button><button type="button" class="quiet" data-tk-no="${s.id}">${t('Not interested')}</button></div>`}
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
