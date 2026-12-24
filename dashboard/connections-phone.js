// A lazy part (dashboard_parts.LAZY 'phone'): the OpenClaw phone's steps under + Add and the phones' rows on the
// Android card. connections-cards.js draws them only once this part is in (lazyIn('phone'), else lazyRun). The Machine
// app's own pages (notifications, calls) are connections-phone-app.js.
// The OpenClaw phone's steps before its setup code
const phoneIntro=(copy,back)=>html`<p class="muted">${copy.about||''}</p><ol class="fine"><li>Install OpenClaw from Google Play on your Android phone.</li><li>Press Show a setup code. In the app, add a Gateway and scan it.</li><li>Allow notification access when the app asks.</li><li>In the app’s settings, turn on Forward Notification Events, so notifications come in as they arrive.</li></ol><div class="actions"><button type="button" class="primary" data-signin-go>Show a setup code</button>${back}</div>`;
// The OpenClaw app's setup code, its pairing requests to approve, and how that phone is
function phoneBody(s,back){const h=[];
 if(s.code)h.push(html`<p>In the OpenClaw app on your phone, add a Gateway and scan this code, or copy it and paste it there:</p>${qrImg(s)}<div class="actions"><button type="button" data-copy-command="${s.code}">Copy code</button></div><p class="muted">It works for 10 minutes, once.</p>`);
 for(const q of s.pending||[])h.push(html`<div class="note"><p>${t('{} asks to pair with your Machine. Is that your phone? Approve only this one.',q.name||t('A phone'))}</p><button type="button" class="primary" data-phone-approve="${q.id}" data-kind="${q.kind}">Approve</button></div>`);
 const p=s.phone;if(p)h.push(html`<p class="note">${!p.connected?t('{} is paired but not connected. Open the OpenClaw app on it.',p.name):!p.notifications?t('{} is connected. Now allow notification access for OpenClaw on the phone.',p.name):t('{} is connected. Adding its notifications…',p.name)}</p>`);
 if(!h.length)h.push(html`<p class="muted">Making a setup code…</p>`);
 return html`${h}<p class="muted">Waiting for your phone. This updates by itself.</p><div class="actions">${back}</div>`}
// Messenger and Instagram chats (machine/sources/phone_threads.py, behind its flag): turned on and off in the app on the phone
// itself, on its own screen, so the button says what this phone does (chatState, asked once; until then what the Machine
// last heard from it) and another phone that sends them too is named; elsewhere the card only says they come in
let chatsHere;
const phoneChats=c=>{if(!c.phone_chats)return '';const mp=window.machinePhone,app=mp?.chatAccess,me=mp?.phoneId?.(),
  sends=c.phones.filter(p=>p.chats),other=app?sends.filter(p=>p.id!==me).map(p=>p.label).join(', '):'';
 if(app&&chatsHere===undefined){chatsHere=null;mp.chatState?.().then(v=>{chatsHere=v;refresh()},errCaught)}
 const on=app&&chatsHere?chatsHere==='on':sends.some(p=>!app||p.id===me);
 return html`${on?html`<p class="note">${t('Messenger and Instagram chats come in, and answers you approve go out through their notifications.')}${app?html` <button type="button" class="browser-link" data-phone-chats="off">${t('Turn off')}</button>`:''}</p>`
  :app?html`<p class="note">${t('Read and answer Messenger and Instagram chats through their notifications.')} <button type="button" class="browser-link" data-phone-chats="on">${t('Turn on')}</button></p>`:''}${other?html`<p class="note">${t('Chats also come in from {}. Turn it off in the app there.',other)}</p>`:''}`};
document.addEventListener('click',async e=>{const b=e.target.closest('[data-phone-chats]');if(!b)return;
 b.disabled=true;const want=b.dataset.phoneChats;
 try{chatsHere=await window.machinePhone.chatAccess(want==='on');if(chatsHere===want){toast(want==='on'?t('Turned on'):t('Turned off'));refresh();setTimeout(refresh,3000)}}catch(err){errCaught(err)}b.disabled=false});
// The Android card's phones (app-feed), each with Remove; none: where to turn it on. One phone the card is named after: no name again
const phoneRows=c=>c.phones?.length?html`<ul class="crm-sync-list">${c.phones.map(p=>html`<li>${c.phones.length<2&&p.label===connTitle(c)?'':html`<b>${p.label}</b>`}<span class="muted">${p.access_off?t('Notification access is off on this phone'):p.last_seen?htmlT('Last heard {}',time(p.last_seen,true)):t('Not heard from yet')} · <button type="button" class="browser-link" data-phone-remove="${p.id}">${t('Remove')}</button></span></li>`)}</ul>${phoneChats(c)}`:html`<p class="note">${t('Open The Machine app on your phone and allow notification access.')}</p>`;
document.addEventListener('click',async e=>{const b=e.target.closest('[data-phone-approve],[data-phone-remove]');if(!b)return;
 // the pairing request, shown while the OpenClaw app's setup code waits: Approve, a POST from this page to the account
 if(b.dataset.phoneApprove){b.disabled=true;
  try{const r=await fetch('/_machine/connect-approve',{method:'POST',credentials:'same-origin',body:new URLSearchParams({kind:b.dataset.kind,request_id:b.dataset.phoneApprove})});if(!r.ok)throw new Error(t('That did not work. Try again.'));
   toast(t('Approved. Connecting your phone…'))}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}return}
 // a phone's Remove on the Android card: its token ends, what it brought in stays
 b.disabled=true;try{await connectPost('phone_notifications_remove',{id:b.dataset.phoneRemove});toast(t('Removed'));refresh()}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}});
