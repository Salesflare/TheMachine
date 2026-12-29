// A lazy part (dashboard_parts.LAZY 'settings'): Settings, Notifications and Model's panel, drawn once Settings is in.
// Settings, Notifications (machine/notify.py): each kind by channel, this device, the digest time and quiet hours. The app
// icon's badge is the To-dos count (appBadge in shell-render.js). While this page is in front of them, it tells the Machine so no
// push goes out (a heartbeat a minute; the Machine forgets it after two).
// Off on this device, and a test, from their buttons (settings-device.js)
async function pushDisable(){try{const reg=await navigator.serviceWorker.register('sw.js'),sub=await reg.pushManager.getSubscription();if(sub){await pushPost('push_unsubscribe',sub);await sub.unsubscribe()}
 devicePush.sub=null;devStore.set('push-off','1');deskSay();toast('Notifications off')}catch(e){errCaught(e);toast(e.message,true)}finally{deviceRender()}}
async function sendPushTest(args,done='Test sent. It shows up in a moment.'){
 try{await notifyPost('push_test',args);toast(done);return true}
 // A rejected app test can mean the relay dropped this phone. Refresh to show Turn on again.
 catch(e){errCaught(e);toast(e.message,true);if(args.app_device&&e.status===400)await refresh();return false}}
async function pushTest(done){if(!pushOn()){toast('Turn on notifications first.');return false}
 return sendPushTest({endpoint:devicePush.sub.endpoint},done)}
const NOTIFY_KINDS=[['todo','New to-dos','Only what can’t wait: due today, a reply, urgent'],['result','Results and questions','A reply ready to send, a sign-in, a Fleet question'],
 ['reminder','Reminders','Snoozes and waits coming back'],['digest','Morning digest','Meetings, what’s due, what came in overnight'],['evening','Evening digest','']];
// Push by kind of device (notify.DEVICES): Phone is the mobile app and a phone's browser, Desktop the desktop app and a
// computer's browser. A kind with no device yet (device_kinds) shows its switches dimmed, with None yet over them.
const NOTIFY_COLS={phone:'Phone (a device)',desktop:'Desktop',telegram:'Telegram',email:'Email'};
const notifyNone=(n,c)=>n.device_kinds?.[c]===0;
const notifyHM=t=>{try{return fmtHM('2000-01-01T'+t).replace(' ','\u00a0')}catch{return t}};
// When the morning digest goes (notify.digest_time): its own time, but never before 5 minutes after the morning's
// snoozes come back (Snoozes land at), unless that falls past midnight or outside the hours
const digestTime=(own,h)=>{const m=/^(\d{2}):(\d{2})$/.exec(h?.morning||'');if(!m)return own;const x=+m[1]*60+ +m[2]+5;if(x>=1440)return own;
 const later=String(Math.floor(x/60)).padStart(2,'0')+':'+String(x%60).padStart(2,'0'),s=h.start,e=h.end;if(later<=own)return own;
 if(s&&e&&s!==e&&!(s<e?s<=later&&later<e:later>=s||later<e))return own;return later};
// Weekly recap (machine/app/recap_settings.py): weekly_recap in config.json, one switch for the recap wherever it comes
const RECAP_DAYS=['Mondays after {}','Tuesdays after {}','Wednesdays after {}','Thursdays after {}','Fridays after {}','Saturdays after {}','Sundays after {}'];
const recapRow=(r,cols)=>!r?'':html`<div class="notify-row" role="row"><span role="rowheader"><strong>Weekly recap</strong><small><span>${t(RECAP_DAYS[(r.weekday||5)-1]||RECAP_DAYS[4],notifyHM(r.at||'16:00'))}</span><span aria-hidden="true">\u00a0· </span><a class="learn" href="${HELP}weekly-recap" target="_blank" rel="noopener">Learn more</a></small></span>${(cols.includes('email')?cols:['']).map(c=>c&&c!=='email'?html`<span class="notify-cell" role="cell"></span>`:html`<span class="notify-cell" role="cell"${c?'':html` style="grid-column:2/-1"`}>${r.saveable?html`<button type="button" class="lookup-switch" role="switch" aria-checked="${!!r.on}" aria-label="Weekly recap" data-recap-switch></button>`:html`<span class="notify-na">${r.on?'On':'Off'}</span>`}</span>`)}</div>`;
function renderNotify(){const n=state?.notify,box=$('#settings-notify');
 if(!box||!n){if(box)box.hidden=true;return}box.hidden=false;
 const cols=['phone','desktop',...(n.telegram?['telegram']:[]),...(n.email?['email']:[])],grid=$('#notify-grid');
 grid.style.setProperty('--notify-cols',cols.length-1);
 // the digest row's line: its time (set in Work hours below) and Preview, shown on the page, nothing sent
 const h=state.hours||{},own=h.digest_at||n.digest_at||'08:30',at=digestTime(own,h),digest=html`<span>${at===own?t('Work days at {}',notifyHM(at)):t('Work days at {}, after snoozes land',notifyHM(at))}</span><span aria-hidden="true">\u00a0· </span><button type="button" class="notify-link" data-notify-preview>${$('#notify-preview').hidden?'Preview':'Hide preview'}</button>`;
 // Under the Morning digest, where it is there (flag morning_story): the digest told as a story, one switch
 const story=typeof n.story!=='boolean'?'':html`<div class="notify-row notify-under" role="row"><span role="rowheader"><strong>${t('Write it as a story')}</strong><small>${t('To read or listen to, with the list under it.')}</small></span><span class="notify-cell" role="cell" style="grid-column:2/-1"><button type="button" class="lookup-switch" role="switch" aria-checked="${n.story}" aria-label="${t('Write it as a story')}" data-notify-kind="digest" data-notify-channel="story"></button></span></div>`;
 const cell=(kind,label,ch)=>{const p=n.prefs[kind]||{};if(!(ch in p))return html`<span class="notify-cell" role="cell"><span class="notify-na">–</span></span>`;
  return html`<span class="notify-cell" role="cell"${kind==='result'&&ch==='email'?html` id="notify-result-email"`:''}><button type="button" class="lookup-switch" role="switch" aria-checked="${!!p[ch]&&!notifyNone(n,ch)}" aria-label="${label+': '+t(NOTIFY_COLS[ch])}" data-notify-kind="${kind}" data-notify-channel="${ch}"${notifyNone(n,ch)?html` disabled`:''}></button></span>`};
 putHTML(grid,html`<div class="notify-row" role="row"><span role="columnheader"></span>${cols.map(c=>html`<span class="notify-col${notifyNone(n,c)?' notify-none':''}" role="columnheader">${t(NOTIFY_COLS[c])}${notifyNone(n,c)?html`<small>None yet</small>`:''}</span>`)}</div>${
  NOTIFY_KINDS.map(([k,label,hint])=>html`<div class="notify-row" role="row"><span role="rowheader"><strong>${label}</strong><small>${k==='digest'?digest:k==='evening'?t('Work days at {}',notifyHM(h.evening_time||'')):hint}</small></span>${cols.map(c=>cell(k,label,c))}</div>${k==='digest'?story:''}`)}${recapRow(n.weekly_recap,cols)}`);
 // In the mobile app this device is the phone: its own push (www/inject.js keeps the id app_push_register gave it),
 // not the web's, which a WebView doesn't have. It turns on with the phone's notifications for the app.
 const phone=phoneAppPush(),mine=phone&&(n.app_devices||[]).find(p=>p.id===phone.id);
 const on=phone?!!mine:pushOn(),can=!phone&&pushOK&&devicePush.perm!=='denied';
 // The app: Turn on asks the phone; once it won't ask again, Open settings (the app's page there). An app from before: a line
 const app=phone&&n.app_push_ready?(!window.machinePhone?(mine?'':'old'):phonePush==='blocked'?'blocked':mine&&phonePush!=='prompt'?'':'off'):'';
 const device=phone?(app==='blocked'?'Notifications are off for The Machine.':app==='off'?'Push is off here.':mine?'Push is on here.':!n.app_push_ready?'Notifications in the app need The Machine Network. The app works without them.':'To get notifications, allow them for The Machine in the phone’s settings.')
  :desktopApp?'Choose in the app’s Settings: the robot or notifications.':on?'Push is on here.':!can?'This browser can’t show push here.':n.push_devices?t(['Push is off here, on for {} other device.','Push is off here, on for {} other devices.'],n.push_devices):'Push is off here.';
 // Phones with the mobile app (machine/notify.py, app_push): each with Remove, which stops its notifications
 const phones=(n.app_devices||[]).filter(p=>p!==mine).map(p=>html`<div><span class="grow"><strong>${p.label}</strong><small>Phone with the app</small></span><button type="button" data-app-remove="${p.id}">Remove</button></div>`);
 // A phone whose notifications stopped by themselves (notify.app_devices_gone): since when, and how to get them back
 const gone=(n.gone_devices||[]).map(p=>html`<div><span class="grow"><strong>${p.label||t('A phone’s browser')}</strong><small>${t(p.platform==='web'?'Notifications stopped on {}. Open the dashboard on that phone, then turn them on here.':'Notifications stopped on {}. Open The Machine app on that phone and allow them again.',localeDate(p.gone_at,DL,{day:'numeric',month:'short'}))}</small></span><button type="button" data-app-remove="${p.id}">${t('Remove')}</button></div>`);
 // Which column this device is: the apps by what they are, a browser by its User-Agent as the Machine reads it
 // (desk.computer 'other', notify.device_kind)
 const kind=phone||!desktopApp&&/Android|iPhone|iPad|iPod|Mobi/.test(navigator.userAgent)?'Phone':'Desktop';
 putHTML($('#notify-more'),html`<div><span class="grow"><strong>This device</strong><small><span>${kind}</span><span aria-hidden="true"> · </span><span>${device}</span></small></span>${mine&&!app?html`<button type="button" class="ghost" data-app-test="${mine.id}">Send a test</button>`:''}${!on&&can?html`<button type="button" data-device="push-on">Turn on</button>`:''}${app==='blocked'?html`<button type="button" data-app-settings>Open settings</button>`:app==='off'?html`<button type="button" data-app-on>Turn on</button>`:''}</div>${phones}${gone}`);if(n.telegram_own||$('#telegram-own'))lazyRun('telegramown',()=>telegramOwnDraw());settingsMailShow()}
$('#settings-notify').addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;
 const d=b.dataset,out=$('#notify-preview');
 if('appSettings' in d){window.machinePhone?.settings().catch(()=>{});return}
 if('notifyPreview' in d&&!out.hidden){out.hidden=true;renderNotify();return}
 b.disabled=true;
 try{const on=b.getAttribute('aria-checked')!=='true';
  if('recapSwitch' in d)state.notify.weekly_recap=await notifyPost('recap_set',{on});
  else if(d.notifyKind)state.notify=await notifyPost('notify_set',{kind:d.notifyKind,channel:d.notifyChannel,on});
  else if(d.appTest){await sendPushTest({app_device:d.appTest});return}
  else if('appOn' in d){await appPushOn();return}
  else if(d.appRemove){await notifyPost('app_push_unregister',{id:d.appRemove});
   const n=state.notify;if((n.gone_devices||[]).some(p=>p.id===d.appRemove))n.gone_devices=n.gone_devices.filter(p=>p.id!==d.appRemove);else{n.app_devices=(n.app_devices||[]).filter(p=>p.id!==d.appRemove);n.push_devices=Math.max(0,(n.push_devices||1)-1)}toast('Removed')}
  else if(d.device){try{await deviceRun(d.device)}finally{renderNotify()}return}
  else if('notifyPreview' in d){const r=await notifyPost('notify_preview');out.textContent=r.empty?'Nothing for a digest right now.':r.text;out.hidden=false;
   // Keep the opened preview in view, even in a short window.
   renderNotify();out.scrollIntoView({block:'nearest'});return}
  else return;
  renderNotify()}catch(err){errCaught(err);toast(err.message,true)}finally{b.disabled=false}});
// Settings, Model: the model, its plan's usage and resets (renderModelUsage in settings-models.js draws it once Settings is in).
// Included AI (provider `included`): its month's usage is the account's, drawn above by settings-ai-source.js
// A line of parts: the dot before one that starts a new line is out of sight (.dot-line, settings-ai.css)
const dotLine=parts=>html`<small class="dot-line">${parts.filter(Boolean).map((p,i)=>html`<span>${i?raw('<i> · </i>'):''}${p}</span>`)}</small>`;
// Work that kept failing in our own engine, so OpenClaw does it for a day (machine/engine/steps_back.py)
const steppedBack=()=>state.stepped_back?.length?html`<div><span class="grow"><strong>${t('OpenClaw does some work for now')}</strong>${dotLine(state.stepped_back.map(kind=>t({preparation:'To-dos and their chats',review:'Reading new messages',routine:'Routines',profile:'Learning about you',skills:'Find my skills'}[kind])))}<small>${t('It failed here twice in a row. The Machine tries again within a day, or with its next update.')}</small></span></div>`:'';
function renderModelPanel(){const m=state.model_status,box=$('#settings-model');if(!box)return;box.hidden=!m&&!state.own_ai&&!state.chat_model?.models?.length;if(!m||typeof aiSourceOther==='function'&&aiSourceOther()){$('#model-panel').replaceChildren();return}const now=Date.now()/1000,bg=state.chat_model?.background||m.model;
 // A row per model at work, with what it does: drafts prepared ahead on a model of their own (models.job_model:
 // Included AI's second one, or the owner's job_models) get their own row, its source only on the same provider
 const own=m.provider==='mistral',inc=m.provider==='included',dr=state.chat_model?.drafts,two=dr&&dr!==bg,src=[...m.chatgpt?[t('Signed in with ChatGPT'),{kept:t('Kept signed in by The Machine'),down:t('Sign-in service not running'),failing:t('Renewing the sign-in keeps failing')}[state.sign_in_service?.state]]:[m.claude_plan?t('Uses your Claude plan'):own?t('Uses your Mistral API key'):inc?t('Included AI'):state.own_ai?.keys.find(k=>k.provider===m.provider)?.name||m.provider],m.plan?t('{} plan',cap(m.plan)):''],
  head=html`<div><span class="grow"><strong title="${bg||''}">${modelName(bg)||'Model unknown'}</strong>${dotLine([two?t('Reading and to-dos'):t('Reading, to-dos and drafts'),...src])}${m.instead?html`<small>${t('Your plan doesn’t have it, so {} does the work.',modelName(m.instead))}</small>`:''}${typeof aiSourceAgain==='function'?aiSourceAgain():''}</span><small class="model-checked" title="${m.checked_at?fmtDHM(m.checked_at,{day:'numeric',month:'short'}):''}">${t('Updated {}',ago(m.checked_at))}</small></div>${two?html`<div><span class="grow"><strong title="${dr}">${modelName(dr)}</strong>${dotLine([t('Drafts'),...dr.split('/')[0]==(bg+'').split('/')[0]?src:[]])}</span></div>`:''}`;
 const bars=orEmpty(html`${(m.windows||[]).filter(w=>!(w.reset&&w.reset<now)).map(w=>html`<div class="usage${w.used>=100?html` full`:''}"><span>${t('{}: {}% used',windowLabel(w.label),+w.used|0)}${w.reset?' · '+t('resets in {}',untilText(w.reset)):''}</span><progress max="100" value="${+w.used|0}">${+w.used|0}%</progress></div>`)}`)||html`<p class="muted">No usage windows reported yet.</p>`;
 const r=m.resets,expiry=r?.credits?.find(c=>c.expires)?.expires;
 // Resets this computer can't count (no Codex CLI signed in to the same account): no "unknown" count, only the way to
 // ChatGPT's usage page (a team plan's resets are under its workspace there), or on a hosted Machine to its setup
 // page's Codex sign-in (reset_setup).
 const team=/team|business|enterprise|edu/i.test(m.plan||''),resets=r?html`<div class="mp-resets"><span class="grow"><strong>${t('Resets available: {}',r.available)}</strong><small>${r.available?t('A reset starts your ChatGPT usage limits over.')+(expiry?' '+t('The first one expires {}.',localeDate(new Date(expiry*1000),DL,{month:'short',day:'numeric',year:'numeric'})):''):t('Your plan has no usage limit resets right now.')}</small></span>${resetAction(m)}</div>`
  :m.usage_page?html`<div class="mp-resets"><span class="grow"><strong>Usage limit resets</strong><small>${t(m.reset_setup?'Sign in to Codex on your Machine to see and use them here.':team?'ChatGPT shows them under your team workspace.':'ChatGPT shows them.')}</small></span>${resetAction(m)}</div>`:'';
 // A personal plan that trains on chats by default (machine/ai_training.py): one quiet line to the provider's own
 // switch, and Done, which hides it for good. Nothing for any other plan, a key or an unknown plan.
 const tr=state.ai_training,train=tr?.state==='todo'&&safeURL(tr.url)?html`<div class="ai-train"><a href="${safeURL(tr.url)}" target="_blank" rel="noopener">${t('Turn off training with your data')} ↗</a><button type="button" class="link" data-ai-train-done="${tr.provider}">${t('Done')}</button></div>`:'';
 const less=m.claude_plan||own||inc,lim=html`${typeof aiSrc==='object'&&aiSrc.said?'':limitNote(m,!!resets)}${less&&!m.windows?.length?'':bars}`;
 setHTML($('#model-panel'),html`<div class="list settings-list">${head}${lim.s&&html`<div><span class="grow">${lim}</span></div>`}${steppedBack()}${less?'':resets}${state.model_trials?lazyIn('modeltrials')?state.model_trials.map(trialRow):void lazyRun('modeltrials',renderModelPanel)||'':''}${train}</div>`)}
