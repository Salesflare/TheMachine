// Update <skill>: its before and after first; only Update skill there changes it (send gets what was shown, `review`).
// not, no: the other button on a skill that waits (Dismiss or Decline) and what it does; without them it is Cancel.
function skillUpdateOpen(u,from,send,not='Cancel',no){const old=u?.stale?t('{} changed after this was suggested, so it can’t be applied. The next suggestion starts from the new version.',u.skill):'',d=$('#skill-update'),error=$('#skill-update-error'),ok=$('#skill-update-ok'),other=$('#skill-update-cancel');
 if(!u||old&&!no){toast(old||'That skill is gone.',true);return}
 $('#skill-update-title').textContent=t('Update {}?',u.skill);setHTML($('#skill-update-from'),html`${from}`);
 setHTML($('#skill-update-ba'),skillBeforeAfter(u));error.textContent=old;ok.hidden=!!old;other.textContent=not;
 const press=(b,fn)=>b.onclick=async()=>{b.disabled=true;try{await fn?.();d.close()}catch(err){errCaught(err);error.textContent=err.message}finally{b.disabled=false}};
 press(ok,()=>send(u.review));press(other,no);
 if(!d.open)d.showModal();
 for(const b of d.querySelectorAll('.skill-body')){const c=b.querySelector('ins,del');b.scrollTop=c?c.offsetTop-b.offsetTop-24:0}}  // each side opens at its first change
function skillUpdate(b){const id=b.dataset.skillUpdate;
 if(b.dataset.settings!==undefined)return lazyRun('skills',()=>skillRead(id));
 const s=state.suggestions.find(x=>x.id===id);
 skillUpdateOpen(s?.skill_proposal?.update,`Merges what ${s?.skill_proposal?.notes.length} notes taught. Nothing else changes.`,
  async review=>{await sharePost('decide',{suggestion_id:id,choice:'accept',feedback:'',decision_id:crypto.randomUUID(),reviewed:review});await refresh();toast('Updated '+s.skill_proposal.update.skill+'.')})}
