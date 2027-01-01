// The Snooze and Send later picker, loaded on demand (dashboard_parts.LAZY).
// Its styles: Snooze is a compact menu like a to-do's …: its title, then one row per time, Choose date last and alike (it
// opens the month in place). On a phone it is a bottom sheet like the … (shell-sheets.js).
document.head.append(Object.assign(document.createElement('style'),{textContent:`
#snooze-dialog [hidden]{display:none}
#snooze-dialog{width:300px;padding:14px 6px 6px}
#snooze-dialog .snooze-heading{margin:0 4px 6px;padding-left:8px}
#snooze-for{display:grid;gap:6px;justify-items:start;margin:0 12px 10px;color:var(--muted);font-size:.85rem;line-height:1.35}#snooze-for:empty{display:none}
#snooze-for>:first-child{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;overflow-wrap:anywhere}
#snooze-quick,.snooze-presets{display:flex;flex-direction:column;gap:1px}
#snooze-quick button{width:100%;min-height:0;margin:0;padding:8px 12px;border:0;border-radius:8px;background:none;box-shadow:none;color:var(--text);font:500 .92rem/1.35 var(--sans);text-align:left}
#snooze-quick button:hover{background:var(--tile)}
#snooze-calendar,#snooze-error{padding:0 8px 6px}
.snooze-time-row{display:flex;align-items:center;gap:12px;margin:12px 0 4px}
.snooze-time-row input{width:auto;flex:1;min-width:0;margin:0;background:var(--sunken)}
#snooze-error:empty{display:none}
#later-note{margin:6px 12px 10px;color:var(--muted);font-size:.8rem;line-height:1.45}
.snooze-footer{display:flex;justify-content:space-between;gap:8px;margin-top:14px}
.month-nav{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 8px}
.month-nav strong{color:var(--cream)}
.month-nav button{padding:4px 12px;background:transparent}
.month-grid{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px}
.month-grid>span{text-align:center;font:500 .75rem var(--sans);color:var(--faint);padding:4px 0}
.month-grid>button{padding:5px 0;border-radius:8px;min-width:0;min-height:36px;background:transparent;border-color:transparent;font-variant-numeric:tabular-nums}
.month-grid>button:hover{background:var(--surface-2);border-color:var(--border-strong)}
.month-grid>button.today{border-color:var(--amber)}
.month-grid>button:disabled{opacity:.28;cursor:default;background:transparent}
.month-grid>button[aria-pressed="true"]{background:var(--mint);border-color:var(--mint);color:var(--charcoal);font-weight:var(--fw-strong)}
@media(max-width:560px){
  #snooze-dialog:not(#_):not(#_){inset:auto 0 0;height:auto;max-height:min(85dvh,var(--vv-h,100dvh));padding:24px 10px calc(14px + env(safe-area-inset-bottom));border:solid var(--border);border-width:1px 0 0;border-radius:20px 20px 0 0;background:var(--surface);box-shadow:0 -10px 40px #0006;scroll-padding:0}
  #snooze-dialog:not(#_):not(#_)::backdrop{background:#0009;backdrop-filter:none}
  #snooze-dialog:not(#_):not(#_)::before{content:'';position:absolute;top:9px;left:50%;width:36px;height:4px;margin-left:-18px;border-radius:2px;background:var(--border-strong,var(--border))}
  #snooze-dialog:not(#_):not(#_) .snooze-heading{position:static;margin:0 0 4px;padding:0 0 0 14px;background:none;box-shadow:none}
  #snooze-dialog:not(#_):not(#_) #snooze-for{margin:0 14px 10px}
  #snooze-dialog:not(#_):not(#_):not(#_) #snooze-calendar>.snooze-footer{position:static;margin:14px 0 0;padding:0;background:none;box-shadow:none}
  #snooze-dialog:not(#_):not(#_) #snooze-quick button{min-height:48px;padding:12px 14px;font-size:1rem}
}
`}));
let snoozeId=null,snoozeDay=null,snoozeMonth=null,snoozePick=null;
function renderMonth(){const y=snoozeMonth.getFullYear(),m=snoozeMonth.getMonth(),today=localDay(new Date()),start=(new Date(y,m,1).getDay()+6)%7,count=new Date(y,m+1,0).getDate();$('#snooze-month').textContent=localeDate(snoozeMonth,DL,{month:'long',year:'numeric'});setHTML($('#snooze-days'),html`${['Mo','Tu','We','Th','Fr','Sa','Su'].map(d=>html`<span>${d}</span>`)}${Array.from({length:start},()=>html`<span aria-hidden="true"></span>`)}${Array.from({length:count},(_,i)=>{const d=new Date(y,m,i+1,12),value=localDay(d);return html`<button type="button" data-day="${value}" aria-label="${localeDate(d,DL,{weekday:'long',day:'numeric',month:'long',year:'numeric'})}" aria-pressed="${value===snoozeDay}" class="${value===today?'today':''}" ${value<today?html`disabled`:''}>${i+1}</button>`})}`);const earliest=new Date();$('#month-prev').disabled=y===earliest.getFullYear()&&m===earliest.getMonth();}
function snoozeStep(custom){$('#snooze-quick').hidden=custom;$('#snooze-calendar').hidden=!custom;$('#snooze-error').textContent=''}
function snoozeOpen(id,custom){snoozeId=id;const item=state.suggestions.find(s=>s.id===id);if(!item||closed(item))return false;toastNotAbout('');if(item.snooze_choices)setHTML($('.snooze-presets'),html`${[...item.snooze_choices,...item.snooze_due?[item.snooze_due]:[],...item.snooze_reply?[['reply',t('When they reply')]]:[]].map(([o,t])=>html`<button type="button" data-snooze="${o}">${t}</button>`)}`);snoozeShow(item.snoozed_until,custom,item);return true}
// The picker itself, with the to-do it is for and when that is due (item): also Send later's (todos-send-later.js), whose own step takes the time (snoozePick)
function snoozeShow(at,custom,item){setHTML($('#snooze-for'),item?html`<span translate="no">${item.title}</span>${dueChip(item)}`:'');const due=new Date(at||Date.now()+86400000);snoozeDay=localDay(due);snoozeMonth=new Date(due.getFullYear(),due.getMonth(),1);$('#snooze-time').value=state.hours?.morning||'09:00';$('#snooze-zone').textContent=t('Your time zone: {}',Intl.DateTimeFormat().resolvedOptions().timeZone);$('#snooze-error').textContent='';renderMonth();snoozeStep(custom);$('#snooze-dialog').showModal();lazyRun('keys',()=>snoozeKeyed(custom))}
// The date and time picked, as an instant; null when the time isn't filled in
function snoozeAt(){const input=$('#snooze-time');if(!input.reportValidity())return null;const selected=new Date(snoozeDay+'T'+input.value);if(localDay(selected)!==snoozeDay||selected.getHours()!==Number(input.value.slice(0,2)))throw Error('That time is skipped by the clock change. Choose another time.');return selected.toISOString()}
async function saveSnooze(option){if(snoozePick)return snoozePick(option);try{let args={suggestion_id:snoozeId,choice:'snooze',feedback:'',decision_id:crypto.randomUUID()};if(/T/.test(option))args.snoozed_until=option;else if(option)args.snooze_option=option;else if(!(args.snoozed_until=snoozeAt()))return;const {suggestion_id,...rest}=args,reply=option==='reply',said=done=>{if(reply){toastAct(t('It’ll be back here when they reply.'),null,suggestion_id);return}const until=done?.snoozed_until||args.snoozed_until,back=remindBack(until);toastAct(back.line,back.act,suggestion_id)};
 // Reachable: the dialog closes and the to-do leaves at once, the save goes behind it (decideAtOnce); a refusal brings it back with the error
 if(!reply&&atOnceOK(suggestion_id)){$('#snooze-dialog').close();try{await decideAtOnce(suggestion_id,rest,said)}catch(e){errCaught(e);toast(e.message,true)}return}
 const done=await decideOrWait(suggestion_id,[rest],'snooze');$('#snooze-dialog').close();if(done?.waiting)return;const s=state.suggestions.find(x=>x.id===suggestion_id);
 if(s&&!reply){Object.assign(s,{status:'snoozed',snoozed_until:done?.snoozed_until||args.snoozed_until});localEdits++}said(done);await refresh()}catch(e){errCaught(e);$('#snooze-error').textContent=e.message}}
// A tap beside it (on the dimmed page) closes it, as it does the …; the sheet's own padding doesn't
$('#snooze-dialog').onclick=e=>{const d=e.currentTarget,r=d.getBoundingClientRect();if(e.target===d&&(e.clientY<r.top||e.clientY>r.bottom||e.clientX<r.left||e.clientX>r.right)){d.close();return}if(e.target.dataset.snooze)saveSnooze(e.target.dataset.snooze);if(e.target.dataset.day){snoozeDay=e.target.dataset.day;renderMonth()}};
$('#month-prev').onclick=()=>{snoozeMonth=new Date(snoozeMonth.getFullYear(),snoozeMonth.getMonth()-1,1);renderMonth()};
$('#month-next').onclick=()=>{snoozeMonth=new Date(snoozeMonth.getFullYear(),snoozeMonth.getMonth()+1,1);renderMonth()};
$('#snooze-custom').onclick=()=>{snoozeStep(true);$('#snooze-days [aria-pressed="true"]')?.focus()};
$('#snooze-back').onclick=()=>{snoozeStep(false);$('#snooze-custom').focus()};
$('#snooze-save').onclick=()=>saveSnooze();
// Undo on the Snooze toast: back where it was before, as Unsnooze does (accept on a snoozed to-do), only while it's still snoozed
async function unsnooze(id){const s=state.suggestions.find(x=>x.id===id);if(s?.status!=='snoozed'&&!(s&&untilReply(s))){toast(t('It isn’t snoozed anymore.'));return}
 await decidePost(id,{choice:'accept',feedback:'',decision_id:crypto.randomUUID()});await refresh();toast(t('Back on the list.'))}
// The toast after snoozing from a notification uses the same Undo as the dialog.
function quickSnoozed(id,done){toast(remindBack(done?.snoozed_until).line);toastEl.append(' ',make('button',{type:'button','data-quick-undo':id},t('Undo')));toastFor(15000)}
$('#toast').addEventListener('click',async e=>{const b=e.target.closest('[data-quick-undo]');if(!b)return;b.disabled=true;
 try{await decidePost(b.dataset.quickUndo,{choice:'accept',feedback:'',decision_id:crypto.randomUUID()});await refresh();toast(t('Unsnoozed it'))}catch(err){errCaught(err);toast(err.message,true)}});
const todoSnoozed=(when,tomorrow)=>when?t(tomorrow?'Snoozed until tomorrow {}.':'Snoozed until {}.',when):t('Snoozed.');
// When a snooze comes back (in this device's time zone; the owner's day starts at 03:00, as Tomorrow means it) and how, said honestly: the server's channels (state.reminders: Telegram, devices with notifications)
// plus this browser's own subscription. With neither it waits here, and this device is offered notifications when it
// can have them (iPhone outside the app: Add to Home Screen first, as the device nudge says).
function remindBack(until){const r=state.reminders||{},tg=!!r.telegram,push=(r.push||0)>0||pushOn(),at=new Date(until||NaN),day=v=>new Date(v-108e5).setHours(0,0,0,0),days=Math.round((day(at)-day(Date.now()))/864e5);
 const hm=isNaN(at)?'':fmtHM(at),when=todoSnoozed(!hm||days===1?hm:(days?localeDate(at,DL,days<7?{weekday:'long'}:{day:'numeric',month:'short'})+' ':'')+hm,days===1);
 return {line:when+' '+t(tg?push?'I’ll remind you on Telegram and as a notification.':'I’ll remind you on Telegram.':push?'I’ll send you a notification.':'It’ll be back here then.'),
  act:tg||push?null:pushOK&&devicePush.perm!=='denied'?{label:'Turn on notifications',id:'push-on'}:DEV.ios&&!inApp()?{label:'Add to Home Screen',id:'install-app'}:null}}
