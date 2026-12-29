// A lazy part (dashboard_parts.LAZY 'care'): Take care of this from a to-do's or a project's ⋯, a sheet over that page.
// It hands the whole outcome over as a goal (machine/routines/goals.py), whose progress shows on What I've learned; the owner stays where
// they were. With care_hints on it first says what will happen, What would success look like? has an example
// and the rest folds under More. A goal's own editor there (learning-goals.js) has the same fields.
function careOpen(text,area){let d=$('#goal-care');const says=state.care_hints===true;
 if(!d){d=make('dialog',{id:'goal-care','data-leave':'','aria-labelledby':'goal-care-title'});document.body.append(d);d.addEventListener('submit',careSave);
  d.addEventListener('click',e=>{if(e.target.closest('[data-care-close]'))d.close()})}
 setHTML(d,html`<form><div class="snooze-heading"><h2 id="goal-care-title">${t('Take care of this')}</h2><button type="button" data-care-close aria-label="${t('Close')}">×</button></div>${says?html`<p class="fine care-says" id="goal-care-note">${t(CARE_SAYS)}</p>`:''}
 <label>${t('Goal')}<textarea name="text" rows="2" maxlength="180" required>${text}</textarea></label>
 <label>${t('What would success look like?')}${says?html`<textarea name="success" rows="2" maxlength="240" placeholder="${t('For example: signed by both of us before March')}" required></textarea>`:html`<input name="success" maxlength="240" required>`}</label>
 ${(rest=>says?html`<details class="care-more"><summary>${t('More')}</summary><div>${rest}</div></details>`:rest)(html`<label>${t('How long')}<select name="mode"><option value="finite">${t('Until the goal is met')}</option><option value="ongoing">${t('Ongoing responsibility')}</option></select></label>
 <label>${t('Limits')}<textarea name="limits" rows="2" maxlength="300" placeholder="${t('Limits, budget or timing')}" aria-describedby="goal-care-note"></textarea></label>
 <label>${t('Work or Personal')}<select name="area" disabled><option value="${area}">${t(area==='work'?'Work':'Personal')}</option></select></label>`)}
 ${says?'':html`<p class="fine" id="goal-care-note">${t('I can research and prepare drafts. You approve each send or booking.')}</p>`}
 <div class="actions"><button type="submit" class="primary">${t('Take care of this')}</button><button type="button" class="ghost" data-care-close>${t('Cancel')}</button></div></form>`);
 d.showModal();d.querySelector('[name=success]').focus()}
async function careSave(e){e.preventDefault();const f=e.target,save=f.querySelector('.primary'),v=k=>f.elements[k].value.trim();save.disabled=true;
 try{const r=await sharePost('goal_change',{op:'delegate',id:null,text:v('text'),area:v('area'),success:v('success'),mode:v('mode'),limits:v('limits')});
  state.goals=r.goals;$('#goal-care').close();toast(t('Added to your goals.'));await refresh()}catch(err){errCaught(err);save.disabled=false;toast(err.message,true)}}
