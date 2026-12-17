// Update <skill>: its before and after first; only Update skill there changes it (reviewed names what was shown).
let skillUpdating=null;
function skillUpdateOpen(u,from,send){if(!u){toast('That skill is gone.',true);return}if(u.stale){toast(`${u.skill} changed after this was suggested.`,true);return}
 skillUpdating={review:u.review,skill:u.skill,send};$('#skill-update-title').textContent=t('Update {}?',u.skill);$('#skill-update-from').textContent=from;
 setHTML($('#skill-update-ba'),skillBeforeAfter(u));$('#skill-update-error').textContent='';$('#skill-update-ok').disabled=false;
 if(!$('#skill-update').open)$('#skill-update').showModal();
 for(const b of $('#skill-update-ba').querySelectorAll('.skill-body')){const c=b.querySelector('ins,del');b.scrollTop=c?Math.max(0,c.offsetTop-b.offsetTop-24):0}}  // each side opens at its first change
function skillUpdate(b){const id=b.dataset.skillUpdate;
 if(b.dataset.settings!==undefined){const s=state.skills?.skills.find(x=>x.id===id);skillUpdateOpen(s?.update,'Your Machine rewrote it with what it learned. Nothing else changes.',async review=>{await lazyPart('settings');await skillAct('skill_decide',{id,choice:'approve',reviewed:review})});return}
 const s=state.suggestions.find(x=>x.id===id);
 skillUpdateOpen(s?.skill_proposal?.update,`Merges what ${s?.skill_proposal?.notes.length} notes taught. Nothing else changes.`,
  async review=>{await sharePost('decide',{suggestion_id:id,choice:'accept',feedback:'',decision_id:crypto.randomUUID(),reviewed:review});await refresh()})}
{$('#skill-update-cancel').onclick=()=>$('#skill-update').close();
 $('#skill-update-ok').onclick=async()=>{const u=skillUpdating;if(!u)return;const ok=$('#skill-update-ok');ok.disabled=true;
  try{await u.send(u.review);$('#skill-update').close();skillUpdating=null;toast('Updated '+u.skill+'.')}
  catch(err){errCaught(err);ok.disabled=false;$('#skill-update-error').textContent=err.message}}}
