// A lazy part (dashboard_parts.LAZY 'faminvite'): asked for by a to-do that carries the line, and by Settings for its switch.
// Inviting family at the right moment (machine/fleet/family_invites.py): a quiet line on a family to-do with someone not in the
// owner's Family yet. Invite opens the app's own window on a hosted Machine (family-invite-window.js), the account page's
// prefilled invite form in a new tab on a self-hosted one; the owner sends it there. Not now hides it for 90 days.
// Settings, Fleet: Suggest inviting family turns these off.
const familyInviteGo=(s,f)=>state.manage_url?html`<button type="button" class="link" data-family-invite="open" data-card="${s.id}">${t('Invite')}</button>`
 :html`<a class="link" href="${safeHref(f.url)}" target="_blank" rel="noopener" data-family-invite="open" data-card="${s.id}">${t('Invite')}</a>`;
const familyInviteNote=s=>{const f=!closed(s)&&s.family_invite;if(!f)return '';
 return html`<div class="note family-invite">${f.question} ${f.line} ${familyInviteGo(s,f)} <button type="button" class="link" data-family-invite="later" data-card="${s.id}">${t('Not now')}</button></div>`};
const familyInviteMark=(card,what)=>request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'family_invite',args:{suggestion_id:card,do:what}})});
document.addEventListener('click',async e=>{const b=e.target.closest('[data-family-invite]');if(!b)return;const later=b.dataset.familyInvite==='later',card=b.dataset.card;
 // A hosted Machine: the window; marked as used once the invite went out, so closing it keeps the line
 if(!later&&state.manage_url){const f=state.suggestions.find(x=>x.id===card)?.family_invite;if(f)lazyOpen('famwindow',()=>familyWindow({email:f.email,name:f.name,done:()=>familyInviteMark(card,'open')}));return}
 if(later){if(await goneNow(s=>goneFrom(s.suggestions?.find(x=>x.id===card),'family_invite'),()=>familyInviteMark(card,'later'))){toast(t('Hidden for 90 days.'));refresh()}return}
 // The link opens the account page in a new tab by itself (no popup to block); this only marks it as used.
 try{await familyInviteMark(card,'open');await refresh()}catch(err){errCaught(err);toast(err.message,true)}});
function familyInviteSwitch(){const b=$('#family-invite-switch');if(!b)return;b.setAttribute('aria-checked',String(state.fleet?.family_invites!==false))}
$('#family-invite-switch').onclick=async e=>{const b=e.currentTarget,on=b.getAttribute('aria-checked')!=='true';b.disabled=true;
 try{const r=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'family_invite_setting',args:{on}})});if(state.fleet)state.fleet.family_invites=r.on;familyInviteSwitch();notice(t(r.on?'Family invites are suggested.':'Family invites are no longer suggested.'))}catch(err){errCaught(err);notice(err.message)}finally{b.disabled=false}};
