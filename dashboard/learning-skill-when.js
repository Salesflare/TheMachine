// Run when on a skill (a lazy part, dashboard_parts.LAZY 'skillwhen'): what happens or a rhythm, in the owner's words. It
// makes a routine that follows this skill (machine/app/routines.py routine_skill_when), on trial: the Routines page shows what
// would have started it and can try it on one of those messages. Nothing runs on its own before Add there.
function skillWhen(b){const row=b.closest('[data-skill]'),open=row.querySelector('.skill-when');for(const f of document.querySelectorAll('.skill-when'))f.remove();if(open)return;
 row.insertAdjacentHTML('beforeend',html`<form class="skill-when"><label>${t('Run it when…')}<input name="words" autocomplete="off" spellcheck="true" required maxlength="300" placeholder="${t('A customer reports a bug')}"></label>
  <p class="fine" role="status">${t('Or a rhythm, like every Monday at 9. You see a test first. It only reads and prepares drafts.')}</p><p class="skill-when-acts"><button class="primary">${t('Test it')}</button><button type="button" class="quiet">${t('Cancel')}</button></p></form>`);
 const f=row.querySelector('.skill-when'),go=f.querySelector('.primary'),x=f.elements.words,shut=()=>{f.remove();b.focus()};x.focus();
 f.querySelector('.quiet').onclick=shut;f.onkeydown=e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();shut()}};
 f.onsubmit=async e=>{e.preventDefault();go.disabled=true;
  try{const v=await sharePost('routine_try',{skill:b.dataset.skillWhen,words:x.value});f.remove();lazyRun('routines',()=>{routinesData=v;routinesAt=Date.now();history.replaceState(null,'',location.pathname+location.search+'#routines/'+v.made);openRoutineLink()})}
  catch(err){errCaught(err);f.querySelector('.fine').textContent=err.message;go.disabled=false}}}
