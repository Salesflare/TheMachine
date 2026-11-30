// A lazy part (dashboard_parts.LAZY 'phone'): the Android phone's steps under + Add and its rows on the Android card.
// connections-cards.js draws them only once this part is in (lazyIn('phone'), else lazyRun).
// Android: The Machine's own app reads the phone's notifications (machine/sources/phone_app.py), the way to connect a
// phone. In the app on the phone itself: its own screen, then Android's notification access (machinePhone.notificationAccess,
// mobile/www/inject.js). Pairing the OpenClaw app with a setup code stays the other way (data-phone-openclaw).
const appPhones=()=>(state.connectors||[]).find(c=>c.transport==='app-feed'&&c.phones?.length);
function phoneAppBody(back){const on=appPhones(),here=DEV.phoneApp&&DEV.android,can=here&&window.machinePhone?.notificationAccess;
 if(on)return html`<p class="note sent-ok">${t('Connected: {}',on.phones.map(p=>p.label).join(', '))}</p><div class="actions"><button type="button" class="primary" data-connect-card="${on.id}">${t('Open its card')}</button>${back}</div>`;
 const play=state.phone_app_store?.android,store=!DEV.phoneApp&&/^https:\/\//.test(play||'')?html`<a class="btn-link" href="${safeHref(play)}" target="_blank" rel="noopener">${t('Google Play')}</a>`:'';
 return html`<p class="muted">${!here?t('Open The Machine app on your phone and allow notification access.'):can?t('Reads the notifications on this phone.'):t('Update The Machine app, then allow notification access.')}</p><div class="actions">${can?html`<button type="button" class="primary" data-phone-access>${t('Allow notification access')}</button>`:''}${store}${back}</div><p class="fine"><button type="button" class="browser-link" data-phone-openclaw>${t('Use the OpenClaw app instead')}</button></p>`}
// The OpenClaw app's setup code, its pairing requests to approve, and how that phone is
function phoneBody(s,back){const h=[];
 if(s.code)h.push(html`<p>In the OpenClaw app on your phone, add a Gateway and scan this code, or copy it and paste it there:</p>${qrImg(s)}<div class="actions"><button type="button" data-copy-command="${s.code}">Copy code</button></div><p class="muted">It works for 10 minutes, once.</p>`);
 for(const q of s.pending||[])h.push(html`<div class="note"><p>${t('{} asks to pair with your Machine. Is that your phone? Approve only this one.',q.name||t('A phone'))}</p><button type="button" class="primary" data-phone-approve="${q.id}" data-kind="${q.kind}">Approve</button></div>`);
 const p=s.phone;if(p)h.push(html`<p class="note">${!p.connected?t('{} is paired but not connected. Open the OpenClaw app on it.',p.name):!p.notifications?t('{} is connected. Now allow notification access for OpenClaw on the phone.',p.name):t('{} is connected. Adding its notifications…',p.name)}</p>`);
 if(!h.length)h.push(html`<p class="muted">Making a setup code…</p>`);
 return html`${h}<p class="muted">Waiting for your phone. This updates by itself.</p><div class="actions">${back}</div>`}
// The Android card's phones (app-feed), each with Remove; none: where to turn it on
const phoneRows=c=>c.phones?.length?html`<ul class="crm-sync-list">${c.phones.map(p=>html`<li><b>${p.label}</b><span class="muted">${p.access_off?t('Notification access is off on this phone'):p.last_seen?htmlT('Last heard {}',time(p.last_seen,true)):t('Not heard from yet')} · <button type="button" class="browser-link" data-phone-remove="${p.id}">${t('Remove')}</button></span></li>`)}</ul>`:html`<p class="note">${t('Open The Machine app on your phone and allow notification access.')}</p>`;
const phoneRedraw=()=>{$('#connect-add').dataset.sig='';if(connectSignin)renderConnectSignin()};
document.addEventListener('click',async e=>{const b=e.target.closest('[data-phone-approve],[data-phone-openclaw],[data-phone-access],[data-phone-remove]');if(!b)return;
 // the pairing request, shown while the OpenClaw app's setup code waits: Approve, a POST from this page to the account
 if(b.dataset.phoneApprove){b.disabled=true;
  try{const r=await fetch('/_machine/connect-approve',{method:'POST',credentials:'same-origin',body:new URLSearchParams({kind:b.dataset.kind,request_id:b.dataset.phoneApprove})});if(!r.ok)throw new Error(t('That did not work. Try again.'));
   toast(t('Approved. Connecting your phone…'))}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}return}
 // the OpenClaw app instead of The Machine app: the Android tile's own way, as before the app
 if(b.hasAttribute('data-phone-openclaw')){const x=connectList?.sources.find(v=>v.name===connectSignin?.source);if(!x)return;
  if(x.signin||x.hosted_signin&&connectList.manage_url){connectSignin=signinOf({...x,phone_app:0},'intro');phoneRedraw()}else{connectSignin=null;connectStart(x.name)}return}
 if(b.hasAttribute('data-phone-access')){window.machinePhone.notificationAccess().then(r=>r?.state==='on'&&connectionsSettle(phoneRedraw),errCaught);return}
 // a phone's Remove on the Android card: its token ends, what it brought in stays
 b.disabled=true;try{await connectPost('phone_notifications_remove',{id:b.dataset.phoneRemove});toast(t('Removed'));refresh()}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
