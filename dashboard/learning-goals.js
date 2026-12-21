let goalEdit=null,goalSeed=null;
// Experiments (todos-experiment.js), once their part is in: their option in the form, and what runs and was learned
const xpIn=()=>state.goals?.experiments&&(lazyIn('goal')||(lazyRun('goal',()=>goalDraw()),false));
const GOAL_WEIGHT={high:'Very important',medium:'Somewhat important',low:'Not very important'};
function goalsSection(){const g=state.goals;if(!g)return '';const items=g.items||[],ask=g.ask,active=items.filter(i=>i.status==='active').length;
 const area=a=>t(a==='work'?'Work':'Personal');
 // Take care of this: on a goal's editor, or on a new one (Add a goal, or a to-do's or project's Take care of this: goalSeed)
 // It follows every mail and chat account on the goal's side (Work or Personal), never the other: g.sides has one
 const handoff=i=>{const c=i?.care,seed=!i&&goalSeed,sides=g.sides||[];if(!c&&!(i?sides.includes(i.area):seed?sides.includes(seed.area):sides.length))return '';const on=c||seed;
  return html`<label>${t('Take care of this')}<select name="mode">${!c?html`<option value="">${t('Keep as a goal')}</option>`:''}<option value="finite"${c?.mode==='finite'||seed?html` selected`:''}>${t('Until the goal is met')}</option><option value="ongoing"${c?.mode==='ongoing'?html` selected`:''}>${t('Ongoing responsibility')}</option></select></label>
   <div class="goal-limits"${on?'':html` hidden`}><textarea name="limits" maxlength="300" aria-label="${t('Limits')}" placeholder="${t('Limits, budget or timing')}">${c?.limits||''}</textarea><small>${t('I can research and prepare drafts. You approve each send or booking.')}</small></div>`};
 const progress=i=>{const c=i.care;if(!c)return '';
  const paused=c.state==='paused',gone=c.state==='unavailable',ready=c.state==='ready';
  return html`<div class="goal-progress"><strong>${t(gone?'Source unavailable':paused?'Paused':ready?'Ready to verify':c.mode==='ongoing'?'Ongoing responsibility':'Working toward this goal')}</strong>
   ${c.plan?html`<span>${c.plan}</span>`:''}
   ${(c.rows||[]).map(r=>html`<details><summary>${r.text}</summary><small>${r.quote}</small></details>`)}
   ${(c.tasks||[]).map(a=>html`<a href="#card=${a.id}">${a.title}</a>`)}
   ${!paused&&!ready&&c.next?html`<small>${t('Next check: {}',new Date(c.next).toLocaleString())}</small>`:''}
   <span class="learn-acts">${gone?'':html`<button class="quiet" data-goal-op="${paused?'resume':'pause'}" data-id="${i.id}">${t(paused?'Resume':'Pause')}</button>`}<button class="quiet" data-goal-op="stop" data-id="${i.id}">${t('Stop')}</button></span></div>`};
 const form=i=>{const seed=!i&&goalSeed;return html`<div class="fact-row"><form class="fact-edit" data-goal-form="${i?i.id:'new'}"><textarea name="text" maxlength="180" aria-label="${t('Goal')}" placeholder="${t('What are you working toward?')}">${i?i.text:seed?seed.text:''}</textarea><input name="success" maxlength="240" value="${i?.success||''}"${i||seed?'':html` hidden`}${seed?html` required`:''} aria-label="${t('What would success look like?')}" placeholder="${t('What would success look like?')}">${handoff(i)}${i&&xpIn()?xpOption(i):''}<select name="area"${i?.care||seed?html` disabled`:''} aria-label="${t('Work or Personal')}">${['work','personal'].map(a=>html`<option value="${a}"${(i?i.area:seed?.area||'work')===a?html` selected`:''}>${area(a)}</option>`)}</select><span class="learn-acts">${
  i?html`<button type="button" class="quiet learn-remove" data-goal-op="remove" data-id="${i.id}">${t('Remove')}</button>`:''}<button type="button" class="quiet" data-goal-cancel>${t('Cancel')}</button><button type="submit" class="primary">${t(i?.care||seed?'Take care of this':i?'Save':'Add')}</button></span></form></div>`};
 const meta=i=>[area(i.area),i.status==='done'?t('Done {}',learnDay(new Date(i.done_at))):i.importance&&t(GOAL_WEIGHT[i.importance]),i.success&&t('Success: {}',i.success)].filter(Boolean).join(' · ');
 const row=i=>goalEdit===i.id?form(i):html`<div class="fact-row${i.status==='done'?html` goal-done`:''}" id="goal-${i.id}"><span class="grow">${i.text}<small>${meta(i)}</small>${progress(i)}${xpIn()?xpGoal(i):''}</span><span class="learn-acts">${
  i.status==='done'?html`<button type="button" class="quiet" data-goal-op="reopen" data-id="${i.id}">${t('Reopen')}</button>`:html`<button type="button" class="quiet" data-goal-edit="${i.id}" aria-label="${t('Edit: {}',i.text)}">${t('Edit')}</button><button type="button" class="quiet" data-goal-op="done" data-id="${i.id}" aria-label="${t('Done: {}',i.text)}">${t('Done')}</button>`}</span></div>`;
 const pick=(value,label)=>html`<button type="button" class="${value==='yes'?'primary':'quiet'}" data-goal-answer="${value}" data-id="${ask.id}" data-step="${ask.step}">${t(label)}</button>`;
 const question=!ask?'':ask.step==='success'?html`<div class="fact-row goal-ask"><form class="fact-edit" data-goal-success="${ask.id}"><span class="grow"><strong>${t('What would success look like?')}</strong><span class="goal-text">${ask.text}</span></span><input name="text" maxlength="240" aria-label="${t('What would success look like?')}"><span class="learn-acts"><button type="button" class="quiet" data-goal-answer="" data-id="${ask.id}" data-step="success">${t('Skip')}</button><button type="submit" class="primary">${t('Save')}</button></span></form></div>`:
  html`<div class="fact-row goal-ask"><span class="grow"><strong>${t(ask.step==='active'?'Is this something you’re actively trying to achieve?':'How important is it to you?')}</strong><span class="goal-text">${ask.text}</span>${ask.quotes?.length?html`<small>${t('From your messages')}: ${ask.quotes.map(q=>'“'+q+'”').join(' · ')}</small>`:''}</span><span class="learn-acts">${
   ask.step==='active'?[pick('no','No'),pick('yes','Yes')]:[pick('low','Not much'),pick('medium','Somewhat'),pick('high','Very')]}</span></div>`;
 const add=goalEdit==='new'?form(null):html`<button type="button" class="quiet learn-all" data-goal-edit="new">${t('Add a goal')}</button>`;
 return html`<section class="learn-group" data-group="goals" aria-labelledby="learn-goals"><div class="learn-head"><h3 id="learn-goals">${t('Goals')} <span class="count">${active}</span></h3><p>${t('What you’re working toward. It helps me see what matters most.')}</p></div><div class="list">${question}${items.map(row)}${add}</div></section>`}
const goalDraw=()=>setHTML($('#facts'),learnedList());
async function goalPost(action,args,btn){if(btn)btn.disabled=true;try{const r=await sharePost(action,args);state.goals=r.goals;goalDraw();return r}catch(err){errCaught(err);if(btn)btn.disabled=false;toast(err.message,true)}}
$('#facts').addEventListener('click',async e=>{const ed=e.target.closest('[data-goal-edit]');if(ed){goalEdit=ed.dataset.goalEdit==='new'?'new':Number(ed.dataset.goalEdit);goalDraw();$('#facts [data-goal-form] textarea')?.focus();return}
 if(e.target.closest('[data-goal-cancel]')){goalEdit=null;goalSeed=null;goalDraw();return}
 const a=e.target.closest('[data-goal-answer]');if(a){await goalPost('goal_answer',{id:Number(a.dataset.id),step:a.dataset.step,value:a.dataset.goalAnswer},a);return}
 const o=e.target.closest('[data-goal-op]');if(!o)return;const id=Number(o.dataset.id),op=o.dataset.goalOp;if(await goalPost('goal_change',{op,id},o)){if(op==='remove')goalEdit=null,goalDraw();
  if(op==='done'){toast(t('Marked done.'));const tt=$('#toast'),u=make('button',{type:'button'},t('Undo'));u.onclick=()=>{tt.classList.remove('show');goalPost('goal_change',{op:'reopen',id},u)};tt.append(' ',u);toastFor(10000)}}});
$('#facts').addEventListener('change',e=>{const f=e.target.closest('[data-goal-form]');if(!f||e.target.name!=='mode')return;
 const active=!!f.mode.value,fresh=f.dataset.goalForm==='new';f.querySelector('.goal-limits').hidden=!active;f.success.required=active;f.area.disabled=active&&(!fresh||!!goalSeed);
 if(fresh)f.success.hidden=!active;
 f.querySelector('[type=submit]').textContent=t(active?'Take care of this':f.dataset.goalForm==='new'?'Add':'Save')});
$('#facts').addEventListener('submit',async e=>{const f=e.target.closest('[data-goal-form],[data-goal-success]');if(!f)return;e.preventDefault();const save=f.querySelector('[type=submit]');
 if(f.dataset.goalSuccess){await goalPost('goal_answer',{id:Number(f.dataset.goalSuccess),step:'success',value:f.text.value.trim()},save);return}
 const text=f.text.value.trim();if(!text){f.text.focus();return}const id=f.dataset.goalForm,args={op:id==='new'?'add':'edit',text,area:f.area.value};if(id!=='new'||f.mode?.value)Object.assign(args,{id:id==='new'?null:Number(id),success:f.success.value.trim()});
 if(f.mode?.value)Object.assign(args,{op:'delegate',mode:f.mode.value,limits:f.limits.value.trim()});
 if(f.experiments)Object.assign(args,xpArgs(f));
 if(await goalPost('goal_change',args,save)){goalEdit=null;goalSeed=null;goalDraw();toast(t(id==='new'&&!args.mode?'Added.':'Saved.'))}});
// Take care of this from a to-do or a project (data-take-care): a new goal's editor with its words, handed over on
// its one button; Part of: on a to-do its plan made (data-goal-show) opens that goal's progress
function goalOpen(id,seed){if(chatId){history.pushState(null,'',location.pathname+location.search);openChatLink()}showTab('feedback','learned');if(seed){goalSeed=seed;goalEdit='new'}goalDraw();
 requestAnimationFrame(()=>{const row=seed?$('#facts [data-goal-form="new"]'):document.getElementById('goal-'+id);if(!row)return;row.scrollIntoView({block:'center'});
  if(seed){row.querySelector('[name=mode]')?.dispatchEvent(new Event('change',{bubbles:true}));row.querySelector('[name=success]')?.focus()}else{row.classList.remove('flash');void row.offsetWidth;row.classList.add('flash')}})}
