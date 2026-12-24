// A lazy part (dashboard_parts.LAZY 'phoneapp'): the pages of The Machine app's own phone connections under + Add.
// connections-cards.js draws them only once this part is in (lazyIn('phoneapp'), else lazyRun).
// Android notifications: The Machine's own app reads the phone's notifications (machine/sources/phone_app.py), the way
// to connect a phone. In the app on the phone itself: its own screen, then Android's notification access
// (machinePhone.notificationAccess, mobile/www/inject.js). Pairing the OpenClaw app with a setup code stays the other
// way (data-phone-openclaw, its steps in connections-phone.js).
// Android calls (android_calls, connect.py PHONE_CALLS): their own connection with their own page, the app's calls
// screen, then Android's call log question (machinePhone.callAccess), never chained on to notification access.
// Each page is Connected by its own state: on the phone, what the phone says (noteState, callState: asked when the page
// shows and again when the app comes back to the front); elsewhere, notifications by a phone the Machine has whose
// access isn't off (access_off, as on its card and in Needs you), calls by the phones that say they send them now (calls, phone_calls.sending).
const appRedraw=()=>{$('#connect-add').dataset.sig='';if(connectSignin)renderConnectSignin()};
const appOn={};let appWoke=0;
function phoneAppBody(back,s){const calls=s.source==='android_calls',k=calls?'callState':'noteState',here=DEV.phoneApp&&DEV.android,mp=window.machinePhone,
  can=here&&mp?.[calls?'callAccess':'notificationAccess'],own=can&&mp[k],app=appPhones(),
  ps=app?.phones.filter(p=>own||(calls?p.calls:p.last_seen&&!p.access_off))||[];
 if(own&&appOn[k]===undefined){appOn[k]=null;mp[k]().then(v=>{appOn[k]=v;appRedraw()},errCaught)}
 // on, but nothing from a phone yet (its card's phone_waiting), or no phone the Machine has (removed there: the phone
 // still holds its old token until its next upload): waiting, not Connected, with Try again (the app's yes again: a
 // new token once the old one ended, and an upload soon)
 const wait=own&&appOn[k]==='on'&&!calls&&(!app||app.phone_waiting);
 if(!wait&&(own?appOn[k]==='on'&&(calls||app):ps.length))return html`<p class="note sent-ok">${t('Connected: {}',ps.map(p=>p.label).join(', ')||s.label)}</p><div class="actions">${app?html`<button type="button" class="primary" data-connect-card="${app.id}">${t('Open its card')}</button>`:''}${back}</div>`;
 const play=state.phone_app_store?.android,store=!DEV.phoneApp&&/^https:\/\//.test(play||'')?html`<a class="btn-link" href="${safeHref(play)}" target="_blank" rel="noopener">${t('Google Play')}</a>`:'';
 return calls?html`<p class="muted">${!here?t('Open The Machine app on your phone and allow call log access.'):can?t('Reads the calls on this phone.'):t('Update The Machine app, then allow call log access.')}</p><div class="actions">${can?html`<button type="button" class="primary" data-phone-access="calls">${t('Allow call log access')}</button>`:''}${store}${back}</div>`
  :html`<p class="muted">${wait?t('Waiting for the phone'):!here?t('Open The Machine app on your phone and allow notification access.'):can?t('Reads the notifications on this phone.'):t('Update The Machine app, then allow notification access.')}</p><div class="actions">${can?html`<button type="button" class="primary" data-phone-access>${wait?t('Try again'):t('Allow notification access')}</button>`:''}${store}${back}</div>${connectList?.sources.find(v=>v.name===s.source)?.phone_app==='only'?'':html`<p class="fine"><button type="button" class="browser-link" data-phone-openclaw>${t('Use the OpenClaw app instead')}</button></p>`}`}
// Back in front (from Android's settings, or the app reopened): each page asks the phone again
const appWake=()=>{if(document.hidden||!connectSignin?.phoneApp||Date.now()-appWoke<2000)return;appWoke=Date.now();for(const k in appOn)delete appOn[k];appRedraw()};
document.addEventListener('visibilitychange',appWake);addEventListener('focus',appWake);
document.addEventListener('click',e=>{const b=e.target.closest('[data-phone-openclaw],[data-phone-access]');if(!b)return;
 // the OpenClaw app instead of The Machine app: the Android tile's own way, as before the app
 if(b.hasAttribute('data-phone-openclaw')){const x=connectList?.sources.find(v=>v.name===connectSignin?.source);if(!x)return;
  if(x.signin||x.hosted_signin&&connectList.manage_url){connectSignin=signinOf({...x,phone_app:0},'intro');appRedraw()}else{connectSignin=null;connectStart(x.name)}return}
 // Back from the app's screens and Android's: on, the page reads the Machine again until it shows; else what to do
 // next, and blocked (Android won't ask again) opens the app's page in Android's settings
 const calls=!!b.dataset.phoneAccess,mp=window.machinePhone;
 mp[calls?'callAccess':'notificationAccess']().then(r=>{const s=r?.state;appOn[calls?'callState':'noteState']=s==='on'?s:'off';
  if(s==='on'){$('#toast').classList.remove('show');return connectionsSettle(appRedraw,1)}if(s==='blocked')mp.settings();appRedraw();toast(t('Not on yet. Try again, or allow it in Android settings.'))},errCaught)});
