// A lazy part (dashboard_parts.LAZY 'phoneapp'): the pages of The Machine app's own phone connections under + Add.
// connections-cards.js draws them only once this part is in (lazyIn('phoneapp'), else lazyRun).
// Android notifications: The Machine's own app reads the phone's notifications (machine/sources/phone_app.py), the way
// to connect a phone. In the app on the phone itself: its own screen, then Android's notification access
// (machinePhone.notificationAccess, mobile/www/inject.js). Pairing the OpenClaw app with a setup code stays the other
// way (data-phone-openclaw, its steps in connections-phone.js).
// Android calls (android_calls, connect.py PHONE_CALLS): their own connection with their own page, the app's calls
// screen, then Android's call log question (machinePhone.callAccess), never chained on to notification access. Whether
// they are on only the phone knows (callState, asked once the page shows there).
const appPhones=()=>(state.connectors||[]).find(c=>c.transport==='app-feed'&&c.phones?.length);
const appRedraw=()=>{$('#connect-add').dataset.sig='';if(connectSignin)renderConnectSignin()};
let callsOn;
function phoneAppBody(back,s){const calls=s.source==='android_calls',here=DEV.phoneApp&&DEV.android,mp=window.machinePhone,can=here&&mp?.[calls?'callAccess':'notificationAccess'],on=appPhones();
 if(calls&&can&&callsOn===undefined){callsOn=null;mp.callState().then(v=>{callsOn=v;appRedraw()},errCaught)}
 if(calls?callsOn==='on':on)return html`<p class="note sent-ok">${t('Connected: {}',calls?s.label:on.phones.map(p=>p.label).join(', '))}</p><div class="actions">${on?html`<button type="button" class="primary" data-connect-card="${on.id}">${t('Open its card')}</button>`:''}${back}</div>`;
 const play=state.phone_app_store?.android,store=!DEV.phoneApp&&/^https:\/\//.test(play||'')?html`<a class="btn-link" href="${safeHref(play)}" target="_blank" rel="noopener">${t('Google Play')}</a>`:'';
 return calls?html`<p class="muted">${!here?t('Open The Machine app on your phone and allow call log access.'):can?t('Reads the calls on this phone.'):t('Update The Machine app, then allow call log access.')}</p><div class="actions">${can?html`<button type="button" class="primary" data-phone-access="calls">${t('Allow call log access')}</button>`:''}${store}${back}</div>`
  :html`<p class="muted">${!here?t('Open The Machine app on your phone and allow notification access.'):can?t('Reads the notifications on this phone.'):t('Update The Machine app, then allow notification access.')}</p><div class="actions">${can?html`<button type="button" class="primary" data-phone-access>${t('Allow notification access')}</button>`:''}${store}${back}</div><p class="fine"><button type="button" class="browser-link" data-phone-openclaw>${t('Use the OpenClaw app instead')}</button></p>`}
document.addEventListener('click',e=>{const b=e.target.closest('[data-phone-openclaw],[data-phone-access]');if(!b)return;
 // the OpenClaw app instead of The Machine app: the Android tile's own way, as before the app
 if(b.hasAttribute('data-phone-openclaw')){const x=connectList?.sources.find(v=>v.name===connectSignin?.source);if(!x)return;
  if(x.signin||x.hosted_signin&&connectList.manage_url){connectSignin=signinOf({...x,phone_app:0},'intro');appRedraw()}else{connectSignin=null;connectStart(x.name)}return}
 // Back from the app's screens and Android's: on, the page reads the Machine (or the phone) again until it shows; else
 // what to do next, and blocked (Android won't ask again) opens the app's page in Android's settings
 const calls=!!b.dataset.phoneAccess,mp=window.machinePhone;
 mp[calls?'callAccess':'notificationAccess']().then(r=>{const s=r?.state;if(calls)callsOn=s==='on'?s:undefined;
  if(s==='on')return connectionsSettle(appRedraw);if(s==='blocked')mp.settings();toast(t('Not on yet. Try again, or allow it in Android settings.'))},errCaught)});
