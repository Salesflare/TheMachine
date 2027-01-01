// A lazy part (dashboard_parts.LAZY 'famwindow'): inviting one person to your Family on a hosted Machine, from a to-do's line
// (family-invite.js) or their page (graph-record.js), in the Fleet's own window (fleet-costs.js). The control plane answers
// on this very host with the owner's sign-in: /_machine/fleet (the Family, its invites and the words of the email) and
// /_machine/fleet-costs (starting one). Without a Family yet: its name first. Then the address and the email they get;
// nothing goes out before Send invite. Invited already: that invite, to email again or copy. Never a price here: they bring
// their own Machine. A control plane without this view, or someone who can't invite: the account's own step, as before.
let fwData=null;
const familyWindow=who=>lazyRun('fleetcosts',()=>fwOpen({...who,name:String(who.name||'').includes('@')?'':String(who.name||'').replace(/[<>,;"@]/g,' ').replace(/\s+/g,' ').trim()}));
const fwName=w=>w.name.split(' ')[0]||w.email,fwSame=(a,b)=>String(a||'').toLowerCase()===String(b||'').toLowerCase();
const fwFamily=()=>fwData.fleets.find(f=>f.kind==='family');
async function fwAway(w){await w.done?.()?.catch?.(()=>{});fcHopNow('family_invite','',{email:w.email,name:w.name})}
async function fwOpen(w){fwListen(fcDialog());const me=fcOpen={to:'family_invite',w},title=t('Invite to your Family');fcShell(title,html`<p class="muted">${t('Loading…')}</p>`);
 try{await fwLoad()}catch{const d=$('#fc-dialog');if(fcOpen!==me||!d.open)return;d.close();return navigator.onLine?fwAway(w):toast(t('Can’t reach your account right now.'),true)}
 if(fcOpen===me)fwDraw(w)}
async function fwLoad(){const r=await fetch('/_machine/fleet',{credentials:'same-origin',redirect:'manual'});if(!r.ok)throw Error('unavailable');fwData=await r.json();
 const f=fwFamily();if(f?!f.invite_mail||!fwData.mail:!(await fcLoad()).start?.kinds.includes('family'))throw Error('unavailable')}
function fwDraw(w){const f=fwFamily();fcShell(t('Invite to your Family'),f?fwInvite(w,f):html`<form class="fw-form" data-fw="start"><p>${t('First give your Family Fleet a name. Then you check the invite.')}</p><label class="fc-field"><span>${t('Name')}</span><input name="name" required maxlength="${fcData.start.max_name||60}" placeholder="${t('Your family’s name')}"></label><div class="actions fc-main"><button class="primary">${t('Start a Family Fleet')}</button></div></form>`);
 $('#fc-dialog .fw-form input[name=name]')?.focus()}
function fwInvite(w,f){const i=f.invites.find(x=>x.status==='open'&&fwSame(x.email,w.email)),m=f.invite_mail;
 if(f.members.some(x=>fwSame(x.email,w.email)))return html`<p>${t('{} is already in your Family.',fwName(w))}</p>`;
 if(i)return html`<p>${t('{} has an open invite.',fwName(w))}</p><p class="muted">${[i.email,t('until {}',fmtDHM(i.until,{day:'numeric',month:'short'})),i.mail==='queued'?t('email waiting to go out'):i.mail==='failed'?t('email failed'):''].filter(Boolean).join(' · ')}</p>${i.link?html`<div class="actions fc-main"><button type="button" class="primary" data-fw-again="${i.id}">${t(i.mail==='sent'?'Email again':'Email it')}</button><button type="button" data-copy-link="${i.link}">${t('Copy link')}</button></div>`:''}`;
 if(f.room===0)return html`<p>${t('Your Family is full: {} people, open invites included.',f.members.length+f.invites.filter(x=>x.status==='open').length)}</p><div class="actions fc-main"><button type="button" class="primary" data-fw-manage>${t('Members and roles')}</button></div>`;
 return html`<form class="fw-form" data-fw="invite"><label class="fc-field"><span>${t('Their email')}</span><input name="email" type="email" required maxlength="254" value="${w.email}"></label><div class="fc-field"><span>${t('The email they get')}</span><div class="fw-mail" tabindex="0" lang="en" translate="no"><strong>${m.subject}</strong>${m.lines.map(l=>html`<p>${l}</p>`)}<span class="btn">${m.button}</span>${[...m.after,m.why].map(l=>html`<p class="muted">${l}</p>`)}</div></div><div class="actions fc-main"><button class="primary">${t('Send invite')}</button></div></form>`}
// What the control plane answered: the Fleet tab's Manage shows it too
const fwGot=d=>{fwData=d;if(typeof manageSet==='function')manageSet(d);return d};
function fwListen(d){if(d.fw)return;d.fw=1;
 d.addEventListener('submit',async e=>{const form=e.target.closest('.fw-form');if(!form)return;e.preventDefault();const w=fcOpen.w,btn=form.querySelector('button.primary');
  if(form.dataset.fw==='start'){const r=await fcPost({do:'create',kind:'family',name:form.elements.name.value.trim()},btn);if(!r)return;if(r.hop)return fcHopNow(r.hop);
   d.typed=0;return fwOpen(w)}
  w.email=form.elements.email.value.trim();
  const r=await fcPost({do:'invite',fleet:fwFamily().id,emails:w.name?`${w.name} <${w.email}>`:w.email,plan:'own',mail:true},btn,'');if(!r)return;if(r.confirm)return fwAway(w);
  fwGot(r);if(r.made)w.done?.()?.then(()=>refresh(),()=>{});
  if(!r.made||fwFamily().invites.find(x=>x.status==='open'&&fwSame(x.email,w.email))?.mail!=='sent')return fwDraw(w);  // in it or invited already, or its email still to go
  d.close();toast(t('Invite sent to {}.',fwName(w)))});
 d.addEventListener('click',async e=>{const b=e.target.closest('[data-fw-again]');
  if(e.target.closest('[data-fw-manage]')){d.close();document.querySelector('nav [data-tab="fleet"]').click();await fleetShown;return showFleetPane('manage')}
  if(!b)return;const r=await fcPost({do:'invite-mail',fleet:fwFamily().id,invite:b.dataset.fwAgain},b,'');if(r){fwGot(r);d.close();toast(t('Emailed.'))}})}
