// The to-do app (machine/ai/apps.py APPS['todos']): list_todos, get_todo and do_todo's results as The Machine shows them,
// with the buttons controls() gives each to-do (machine/cards.py, as on Telegram), each calling the tool that does the
// same through the host (apps/bridge.js): the same checks, limits, Activity line and Undo as the AI's own call.
// Drawn with the dashboard's own html`` (escapes by construction) and t(); a title or draft can quote anyone, so text
// from a result is only ever text. After each tap it draws what the tool answered, never a guess. Send only where the
// result's _meta carries a send token (ChatGPT, which keeps _meta from its model: ai_apps.SEND_HOSTS): on the draft
// shown here, once, held for Undo as a yes by voice is. Elsewhere Review and send opens the draft in The Machine.
const I18N={lang:'en',cat:null,en:{}};
const appMain=document.getElementById('app');
const INLINE=5,SECTIONS={foryou:'For you',waiting:'Waiting on others',later:'Later',done:'Done'};
const S={view:'list',list:[],sections:{},todos:{},one:null,fromList:false,all:false,waiting:false,more:{},line:{},busy:{},tight:{},fresh:{},watch:{},refresh:false,last:null};
const unwrap=s=>String(s??'').replace(/<\/?untrusted(?:\s[^>]*)?>/g,'');
const bold=s=>html`${s.split(/\*\*([^*]+)\*\*/g).map((x,i)=>i%2?html`<strong>${x}</strong>`:x)}`;
const shownTitle=x=>codeText(unwrap(x.title));
// The state get_todo and list_todos say, as the dashboard's chip says it (todos-kit.js label and tone)
const STATE={'needs you':'pending','prepared':'prepared','preparing':'accepted','waiting on others':'accepted','snoozed':'snoozed','looks done':'completed','done':'completed','dismissed':'rejected'};
const STATE_WORDS={'preparing':'Preparing','waiting on others':'Waiting on others','looks done':'Looks done'};
const stateChip=s=>{const k=STATE[s]||s;return html`<span class="chip t-${tone(k)}">${t(STATE_WORDS[s]||label(k))}</span>`};
const fmt=(iso,o)=>{try{return new Intl.DateTimeFormat(I18N.lang,{...o,...(kit.host.timeZone?{timeZone:kit.host.timeZone}:{})}).format(new Date(iso))}catch{return iso}};
const dueText=d=>{if(!d)return '';const day=String(d).slice(0,10),today=new Date().toISOString().slice(0,10);
 return day<today?t('Overdue'):day===today?t('Due today'):t('Due {}',fmt(day+'T12:00:00',{weekday:'short',day:'numeric',month:'short'}))};
const words=r=>{const m=r?._meta?.['the-machine/app'];if(m?.i18n){I18N.lang=m.i18n.lang||'en';I18N.cat=m.i18n.cat||null;I18N.en=m.i18n.en||{};document.documentElement.lang=I18N.lang}
 if(m?.refresh)S.refresh=true;return m||{}};
const sending=id=>!!S.watch[id]||['sending','checking'].includes(todoSendPhase(S.todos[id]?.delivery));
const btnsOf=id=>{const bs=sending(id)?[]:S.todos[id]?.buttons||[],done=bs.findIndex(b=>b.kind==='done'),snooze=bs.findIndex(b=>b.kind==='snooze');
 return snooze>=0&&done>snooze?bs.map((b,i)=>i===snooze?bs[done]:i===done?bs[snooze]:b):bs};
const sendOf=id=>sending(id)?null:S.todos[id]?.send||null;
const btn=(b,id,cls='')=>{const busy=S.busy[id];
 if(b.kind==='change'||b.kind==='snooze')return html`<button type="button" class="btn${cls}" data-act="${b.kind}" data-id="${id}" aria-expanded="${S.more[id]===b.kind?'true':'false'}"${busy?raw(' disabled'):''}>${b.label}</button>`;
 if(b.kind==='review'&&sendOf(id)&&S.view!=='one')return html`<button type="button" class="btn lead${cls}" data-act="get" data-id="${id}">${reviewSend(b.label)}</button>`;  // to the draft here, where Send is
 if(b.kind==='review'&&sendOf(id))return html`<button type="button" class="btn${cls}" data-act="review" data-id="${id}" data-url="${b.url}">${t('Edit')}</button>`;
 if(b.kind==='review')return html`<button type="button" class="btn lead${cls}" data-act="review" data-id="${id}" data-url="${b.url}">${reviewSend(b.label)}</button>`;
 if(b.kind==='link')return html`<button type="button" class="btn${cls}" data-act="link" data-id="${id}" data-url="${b.url}">${b.label}</button>`;
 return html`<button type="button" class="btn${cls}" data-act="${b.kind}" data-id="${id}"${b.kind==='do'?html` title="${t(DO_TIP)}"`:''}${busy?raw(' disabled'):''}>${b.label}</button>`};
// Ask for changes: the draft's own change chips (its response_options, as the dashboard shows them), then Something
// else, which asks in the chat: what the owner types there is theirs to say, and the AI passes it on (ask_for_changes)
const changeChips=id=>html`<div class="more" role="group" aria-label="${t('Ask for changes')}">${(S.todos[id]?.changes||[]).map(c=>html`<button type="button" class="btn" data-act="change-to" data-id="${id}" data-change="${c}"${S.busy[id]?raw(' disabled'):''}>${c}</button>`)}<button type="button" class="btn" data-act="change-say" data-id="${id}"${S.busy[id]?raw(' disabled'):''}>${t('Something else')}</button></div>`;
const snoozeChips=id=>html`<div class="more" role="group" aria-label="${t('Snooze')}">${(S.todos[id]?.snooze||[]).map(c=>html`<button type="button" class="btn" data-act="snooze-at" data-id="${id}" data-option="${c.option}"${S.busy[id]?raw(' disabled'):''}>${c.label}</button>`)}</div>`;
const lineOf=id=>{const l=S.line[id],act=l?.undo?'undo':l?.check?'check':'';
 return html`<p class="line${l?.bad?' bad':''}${l?.send?' send':''}" role="${l?.bad?'alert':'status'}">${l?.text?html`<span>${l.text}</span>`:''}${act?html`<button type="button" class="btn quiet" data-act="${act}" data-id="${id}"${S.busy[id]?raw(' disabled'):''}>${act==='undo'?t('Undo'):t('Check again')}</button>`:''}</p>`};
// What a press sends besides its own arguments: the card's token for this to-do (only in _meta), so the owner's own
// presses never run into the limits set for what the AI does by itself (ai_access.PRESSABLE)
const pressOf=id=>{const c=shownCards[id];return c?.press?{press:c.press,...c.seen&&{seen:c.seen}}:{}};
const metaLine=(x,waiting)=>{const bits=[x.area==='work'?t('Work'):x.area==='personal'?t('Personal'):'',dueText(x.due),x.project?unwrap(x.project):''].filter(Boolean);
 return html`<div class="meta">${!x.status||waiting&&x.status==='waiting on others'?'':stateChip(x.status)}${bits.map(b=>html`<span>${b}</span>`)}</div>${x.status_note?html`<p class="line">${x.status_note}</p>`:''}`};

// A row: its title opens the to-do here (get_todo); its main action as on the single card, then Mark done and Snooze.
// When those don't fit on one line (a phone, longer words), the main action and More, as on the single card.
const questions=x=>(x.questions||[]).map(q=>html`<p class="text"><strong>${unwrap(q.question)}</strong></p>`);
function rowHTML(x){const id=x.id,all=btnsOf(id),lead=all.find(b=>b.kind==='do'||b.kind==='review');
 const bs=[lead,...all.filter(b=>b.kind==='done'||b.kind==='snooze')].filter(Boolean),tight=S.tight[id]&&lead&&bs.length>1;
 const shown=tight?[lead]:bs,rest=tight?bs.slice(1):[];
 return html`<li class="row" data-row="${id}"><button type="button" class="title" data-act="get" data-id="${id}" aria-label="${shownTitle(x)}"><span>${shownTitle(x)}</span><svg class="go" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5"/></svg></button>${metaLine(x,x.section==='waiting')}${questions(x)}
 ${bs.length?html`<div class="acts">${shown.map(b=>btn(b,id,b===lead?' lead':''))}${rest.length?html`<button type="button" class="btn quiet" data-act="more" data-id="${id}" aria-expanded="${S.more[id]?'true':'false'}">${t(S.more[id]?'Less':'More')}</button>`:''}</div>`:''}
 ${tight&&S.more[id]?html`<div class="more">${rest.map(b=>btn(b,id))}</div>`:''}${S.more[id]==='snooze'?snoozeChips(id):''}${lineOf(id)}</li>`}

const rowList=rows=>rows.length?html`<ul class="rows">${rows.map(rowHTML)}</ul>`:'';
function listHTML(){const full=S.all||kit.host.displayMode==='fullscreen',total=Object.values(S.sections).reduce((a,b)=>a+b,0);
 const gone=S.list.filter(x=>!Object.hasOwn(S.sections,x.section)&&S.line[x.id]&&!S.line[x.id].send),show=[];
 let left=INLINE,hidden=0;
 for(const key of [...Object.keys(SECTIONS),'']){const n=S.sections[key];if(!n)continue;
  const rows=S.list.filter(x=>x.section===key),preview=rows.slice(0,full?rows.length:left);
  left-=preview.length;hidden+=rows.length-preview.length;
  const fold=key==='waiting'&&preview.length<rows.length;
  const heading=html`${t(SECTIONS[key])} <span class="count">${n}</span>`;
  show.push(key?html`<section class="group"><h2>${fold?html`<button type="button" data-act="waiting" aria-expanded="${S.waiting}" aria-controls="waiting-more">${heading}<span class="chevron" aria-hidden="true"></span></button>`:heading}</h2>
   ${rowList(preview)}${fold?html`<div id="waiting-more"${S.waiting?'':raw(' hidden')}>${S.waiting?rowList(rows.slice(preview.length)):''}</div>`:''}</section>`:rowList(preview))}
 return html`<header class="head"><h1>${t('To-dos')}</h1><span class="count">${total}</span></header>
 ${S.list.filter(x=>S.line[x.id]?.send).map(x=>html`<div class="send-note">${lineOf(x.id)}</div>`)}
 ${show.length?show:gone.length?'':html`<p class="empty">${t('Nothing here needs you now.')}</p>`}${rowList(gone)}
 <div class="foot">${hidden?html`<button type="button" class="btn quiet" data-act="all">${t('All {}',total)}</button>`:''}
 <button type="button" class="btn quiet" data-act="open-app">${t('Open in The Machine')}</button></div>`}

function oneHTML(){const x=S.one,id=x.id,bs=btnsOf(id),d=x.draft?.kind&&x.draft,send=d&&sendOf(id),title=shownTitle(x),body=unwrap(x.text);
 const lead=send?[]:bs.filter(b=>b.kind==='do'||b.kind==='review').slice(0,2),fallback=lead.length||send?null:bs.find(b=>b.kind==='done');
 const rest=bs.filter(b=>!lead.includes(b)&&b!==fallback&&b.kind!=='link').sort((a,b)=>(b.kind==='change')-(a.kind==='change'));  // Ask for changes first in More
 return html`<article class="one">${S.fromList?html`<button type="button" class="btn quiet back" data-act="back">‹ ${t('To-dos')}</button>`:''}
 ${metaLine(x)}<h1>${title}</h1>${body&&codeText(body)!==title?html`<p class="text">${codeBlocks(body).map(p=>typeof p==='string'?inlineCode(p,bold,x=>x):p.code)}</p>`:''}
 ${questions(x)}
 ${d?html`<section class="draft${send||S.todos[id]?.whole||sending(id)?' whole':''}" aria-label="${t('Draft')}"><dl>${d.to?.length?html`<dt>${t('To')}</dt><dd>${d.to.map(unwrap).join(', ')}</dd>`:''}
  ${unwrap(d.subject)?html`<dt>${t('Subject')}</dt><dd>${unwrap(d.subject)}</dd>`:''}</dl>${d.earlier_reply?html`<small>${d.earlier_reply.link?html`<button type="button" class="btn quiet" data-act="link" data-url="${d.earlier_reply.link}">${d.earlier_reply.warning}</button>`:d.earlier_reply.warning}</small>`:''}<p>${unwrap(d.text)}</p>${send?(send.also||[]).map(a=>html`<small>${a}</small>`):''}</section>`:''}
 <div class="acts">${send?html`<button type="button" class="btn lead" data-act="send" data-id="${id}"${S.busy[id]?raw(' disabled'):''}>${send.label}</button>`:''}${lead.map((b,i)=>btn(b,id,i?'':' lead'))}${fallback?btn(fallback,id,' lead'):''}
  ${rest.length?html`<button type="button" class="btn quiet" data-act="more" data-id="${id}" aria-expanded="${S.more[id]?'true':'false'}">${t(S.more[id]?'Less':'More')}</button>`:''}
  ${lineOf(id)}<button type="button" class="btn quiet open" data-act="open-app" data-id="${id}">${t('Open in The Machine')}</button></div>
 ${S.more[id]==='change'?changeChips(id):S.more[id]?html`<div class="more">${rest.map(b=>btn(b,id))}</div>${S.more[id]==='snooze'?snoozeChips(id):''}`:''}
 </article>`}

let rendered='',pointer=null,afterDraw=null,shownSend=null,shownCards={};
appMain.addEventListener('pointerdown',e=>{if(e.isPrimary&&e.button===0&&e.target.closest('button'))pointer={id:e.pointerId}});
for(const event of ['pointerup','pointercancel','pointerout'])addEventListener(event,e=>{
 if(event==='pointerout'&&e.relatedTarget)return;
 const held=pointer;if(e.pointerId===held?.id)requestAnimationFrame(()=>{if(pointer===held)pointer=null;draw()});
},true);
function draw(focus){if(focus)afterDraw=focus;if(pointer!==null)return;
 const page=S.view==='one'&&S.one?oneHTML():listHTML(),text=String(page);
 shownSend=S.view==='one'&&S.one?.draft?.kind?sendOf(S.one.id):null;
 shownCards={...S.todos};
 if(rendered!==text){const b=document.activeElement,d=b?.dataset;
  rendered=text;setHTML(appMain,page);appMain.removeAttribute('aria-busy');
  if(d?.act&&appMain.isConnected){const same=[...appMain.querySelectorAll('button[data-act]')].find(x=>x.className===b.className&&
   ['act','id','option','change','url'].every(k=>x.dataset[k]===d[k]));same?.focus({preventScroll:true})}}
 if(fit())return draw();
 if(afterDraw){const next=afterDraw;afterDraw=null;next()?.focus({preventScroll:true})}}
// Rows whose buttons would wrap are drawn tight; checked again whenever the frame's width changes (a host sizes it late)
function fit(){if(S.view!=='list')return false;let again=false;
 for(const a of appMain.querySelectorAll('.row>.acts')){const id=a.parentNode.dataset.row,bs=[...a.children];
  if(!S.tight[id]&&bs.length>1&&bs.some(b=>b.offsetTop!==bs[0].offsetTop)){S.tight[id]=true;again=true}}
 return again}
let wide=0;new ResizeObserver(()=>{const w=appMain.clientWidth;if(w===wide)return;const grew=w>wide;wide=w;
 if(grew)S.tight={};draw()}).observe(appMain);

// What a tool answered, drawn: a list, one to-do, or a change to one already here (its new state and buttons)
function restate(d,section){const x=S.list.find(x=>x.id===d.id);if(!x)return;
 for(const k of ['status','title','due','area','project'])if(Object.hasOwn(d,k))x[k]=d[k];
 x.status_note=d.status_note;
 if(section===undefined||section===x.section)return;
 if(Object.hasOwn(S.sections,x.section))S.sections[x.section]--;
 if(Object.hasOwn(S.sections,section))S.sections[section]++;
 x.section=section}
const appMeta=r=>r?._meta?.['the-machine/app']||{};
const cardOf=id=>S.one?.id===id?S.one:S.list.find(x=>x.id===id);
const titleOf=id=>shownTitle(cardOf(id)||{});
const failed=r=>unwrap(r?.content?.[0]?.text)||t('Try again');
const rowFocus=id=>()=>appMain.querySelector('.title[data-id="'+CSS.escape(id)+'"]');
function back(id){S.view='list';S.one=null;draw(rowFocus(id))}
function update(r,id,focus){
 const m=words(r),d=r.structuredContent||{},c=m.todos?.[id];
 if(c)S.todos[id]=c;
 restate({id,...d},Object.hasOwn(S.sections,'')?'':c?.section??null);
 if(focus){S.view='one';S.one=d}
 else if(S.one?.id===id)S.one={...S.one,status_note:null,...d};
 if(d.title!=null&&S.view==='one'&&S.one?.id===id)S.one=d;
 S.fresh[id]={d,c};
 return c||{};
}
function take(r){
 const m=words(r),d=r?.structuredContent||{};
 if(Array.isArray(d.todos)){
  const snapshot=JSON.stringify(d),replay=S.snapshot===snapshot;
  if(replay&&S.fromList&&S.one)return;
  S.snapshot=snapshot;
  S.view='list';S.one=null;S.fromList=false;S.waiting=S.all=false;
  Object.assign(S.todos,m.todos);
  S.sections=m.sections?{...m.sections}:{'':d.total??d.todos.length};
  S.list=d.todos.map(x=>({...x,section:m.sections?m.todos?.[x.id]?.section:''}));
  for(const x of S.list){const f=replay&&S.fresh[x.id];if(!f)continue;
   if(f.c)S.todos[x.id]=f.c;
   restate(f.d,Object.hasOwn(S.sections,'')?'':f.c?.section??null)}
  S.last=kit.last();
 }else if(d.id&&d.title!=null){
  const id=d.id,f=S.fresh[id],snapshot=JSON.stringify(d),replay=S.detailSnapshot===snapshot;
  if(S.busy[id]||replay&&S.view==='list'&&S.last===id)return;
  S.detailSnapshot=snapshot;
  S.fromList=false;S.last=id;S.view='one';S.one=replay&&f?{...d,...f.d}:d;
  const c=replay&&f?.c||m.todos?.[id];
  if(c)S.todos[id]=c;
  restate(S.one,c?.section);
 }
 draw();wake();
}
kit.on('data',take);
kit.on('host',()=>{if(kit.host.displayMode==='fullscreen')S.all=false;if(S.list.length||S.one)draw()});

async function call(tool,args){
 try{return await kit.call(tool,args)}
 catch{return {isError:true,lost:true}}
}
let returned=0;
async function read(id,open=false){
 const token=S.refresh&&S.todos[id]?.press;
 if(document.hidden||S.busy[id]||!token&&!open)return;
 S.busy[id]=true;draw();
 let r=await call('get_todo',{id,...token&&{refresh:token}});
 if(open&&appMeta(r).reason==='refresh_expired')r=await call('get_todo',{id});
 S.busy[id]=false;
 if(r?.isError){
  const why=appMeta(r).reason;
  if(why==='todo_unavailable'||why==='refresh_expired'){
   const c={...S.todos[id],buttons:[],send:null,delivery:null};
   delete S.watch[id];S.todos[id]=c;
   if(why==='todo_unavailable'){
    const d={id,status:''};c.section=null;S.fresh[id]={d,c};
    delete S.line[id];restate(d,null);
    if(S.one?.id===id)S.one={id,title:t('No such to-do here'),link:S.one.link,status:''};
   }else note(id,t('Open the to-do again to see its current state.'));
  }else if(open)note(id,failed(r),{bad:true});
  draw();return;
 }
 if(r?.structuredContent?.id!==id){draw();return}
 const c=update(r,id,open);
 if(open){S.fromList=true;S.last=id;returned=Date.now()}
 delivery(id,c);
 draw(open?()=>appMain.querySelector('.back'):null);
 return c;
}
function note(id,text,options={},ms=0){
 const l=S.line[id]={text,...options};
 if(ms)setTimeout(()=>{if(S.line[id]===l){delete S.line[id];draw()}},ms);
}
function delivery(id,c){
 const state=c.delivery,phase=todoSendPhase(state);
 if(!phase)return;
 const send=true;
 if(phase==='sent'){
  delete S.watch[id];
  const d=S.fresh[id]?.d||{},place=c.section==='foryou'&&d.status==='needs you'?'pending':c.section;
  note(id,todoSent(place,true,d.snoozed_until&&fmt(d.snoozed_until,{weekday:'short'})),{send},todoUndoMs);
 }else if(phase==='failed'||phase==='unconfirmed'){
  delete S.watch[id];note(id,phase==='unconfirmed'?state.snooze_error:todoSendFailed(state.error?state:null),{send,bad:true});
 }else if(phase==='cancelled'){
  delete S.watch[id];note(id,t('Not sent'),{send},todoUndoMs);
 }else if(phase==='sending'||phase==='checking'){
  const until=Date.parse(c.undo_until)||0;
  if(S.refresh&&(!S.watch[id]||until>S.watch[id].until))watch(id,until||Date.now());
  if(S.watch[id]?.i>=checks.length)still(id);
  else note(id,phase==='checking'?t('Checking it went out…'):todoSending(),{send,undo:until>Date.now()});
 }
}
const checks=[400,2200,10200,32200,76200,134200];  // after the hold: cover one 120-second worker retry
const still=id=>note(id,t('It may still be on its way.'),{send:true,check:S.refresh});
function watch(id,until){
 clearTimeout(S.watch[id]?.timer);
 S.watch[id]={until,i:0};schedule(id);
 if(until>Date.now())setTimeout(()=>{if(S.watch[id]?.until===until&&S.line[id]?.undo){S.line[id].undo=false;draw()}},until-Date.now());
}
function schedule(id){
 const w=S.watch[id];if(w.timer||document.hidden)return;
 w.timer=setTimeout(async()=>{
  w.timer=0;
  if(S.watch[id]!==w||document.hidden)return;
  if(S.line[id]?.undo){S.line[id].undo=false;draw()}
  if(!S.refresh){w.i=checks.length;still(id);draw();return}
  do{w.i++}while(w.until+checks[w.i]<=Date.now());
  await read(id);
  if(S.watch[id]!==w)return;
  if(w.i<checks.length)schedule(id);
  else{still(id);draw()}
 },Math.max(0,w.until+checks[w.i]-Date.now()));
}
function wake(){
 if(document.hidden){for(const w of Object.values(S.watch)){clearTimeout(w.timer);w.timer=0}return}
 for(const [id,w] of Object.entries(S.watch))if(w.i<checks.length&&!S.busy[id])schedule(id);
 const id=S.one?.id||S.last;
 if(id&&(!S.watch[id]||S.watch[id].i>=checks.length)&&!S.busy[id]&&Date.now()-returned>=10000){returned=Date.now();read(id)}
}
document.addEventListener('visibilitychange',wake);
addEventListener('focus',wake);

const choices={do:'accept',done:'complete',dismiss:'reject',snooze:'snooze',change:'other',undo:'undo',send:'send'};
const tools={do:'do_todo',done:'mark_done',dismiss:'dismiss_todo',snooze:'snooze_todo',change:'ask_for_changes',undo:'undo_change',send:'send_draft'};
const SAID={done:'Marked it done',dismiss:'Marked it not needed',snooze:'Snoozed it'};
async function actOn(id,act,args={},shown){
 if(S.busy[id])return;
 if(act==='send'&&!shown)return;
 const prior=S.line[id],send=act==='send',choice=choices[act],title=titleOf(id),card=S.todos[id],press=pressOf(id);
 const context=text=>kit.context(text,id);
 S.busy[id]=true;S.last=id;returned=Date.now();kit.remember(id);
 if(send){
  S.todos[id]={...card,send:null,whole:true};
  note(id,todoSending(),{send:true});
  if(S.fromList&&S.one?.id===id)back(id);
 }else if(act==='change')note(id,t('Rewriting…'));
 draw();
 const r=await call(tools[act],{id,...send?{revision:shown.revision,press:shown.token}:{...args,...press,...act==='undo'&&prior?.send&&S.refresh&&{send_undo:true}}});
 S.busy[id]=false;S.more[id]=null;
 if(r?.isError||r?.structuredContent?.id!==id){
  const why=appMeta(r).reason;
  if(why==='todo_changed'||why==='send_press'||r?.lost){
   if(send&&r?.lost&&S.refresh){
    const c=await read(id);
    if(!c?.delivery&&S.line[id]?.send&&!S.line[id].bad)watch(id,Date.now());
    draw();return;
   }
   S.line[id]=null;
   if(act==='undo'&&prior?.send){delete S.watch[id]}
   const c=await read(id);
   if(act==='undo'&&prior?.send&&why==='todo_changed'&&!['sent','failed','unconfirmed','cancelled'].includes(todoSendPhase(c?.delivery))){
    note(id,t('Can’t cancel now'),{send:true,bad:true,check:true});draw();return;
   }
   if(c||why==='todo_changed'||why==='send_press'){draw();return}
  }
  if(send&&S.todos[id]?.send==null&&why!=='send_press')S.todos[id]=card;
  note(id,failed(r),{bad:true,send});draw();return;
 }
 const d=r.structuredContent,c=update(r,id),undo=!!c.undo;
 if(act==='undo'){
  delete S.watch[id];
  if(d.unsent){note(id,t('Not sent'),{send:true},todoUndoMs);context('The owner pressed Undo: “'+title+'” was not sent.')}
  else{S.line[id]=null;context('Undid the last change to “'+title+'”: it is back as it was.')}
  draw(()=>rowFocus(id)()||appMain.querySelector('.one .acts .btn,[data-act="waiting"],[data-act="all"]'));return;
 }
 if(send){
  if(c.delivery)delivery(id,c);
  else if(!S.refresh){
   const until=Date.now()+d.undo_seconds*1000;
   note(id,todoSending(),{send:true,undo:true});watch(id,until);
  }else watch(id,Date.now());
  context('The owner pressed Send on “'+title+'”. The Machine is sending it unless they press Undo.');
 }else if(act==='change'){
  note(id,t('Here is the new draft. Nothing is sent.'),{undo},todoUndoMs);
  context('The draft of to-do '+id+' was rewritten from the card. Nothing was sent; the owner reads the new draft and sends it themselves.');
 }else{
  const text=act==='snooze'?todoSnoozed(d.until&&fmt(d.until,{weekday:'short',hour:'numeric',minute:'2-digit'})):
   act==='do'&&!S.fromList&&S.view==='one'?t('The Machine is working on it. Nothing is sent until you check it.'):todoSaid(choice,c.status);
  note(id,text,{undo},todoUndoMs);
  if(S.fromList&&S.one?.id===id&&(todoLeaves(choice)||act==='do'))back(id);
  context(act==='do'?'Started “'+title+'”: The Machine is preparing it. Nothing was sent.':SAID[act]+' “'+title+'”. The owner can undo it here or in The Machine.');
 }
 draw(()=>appMain.querySelector('[data-act="undo"][data-id="'+CSS.escape(id)+'"]'));
}
appMain.addEventListener('click',async e=>{const b=e.target.closest('button[data-act]');if(!b||b.disabled)return;const id=b.dataset.id,act=b.dataset.act;
 pointer=null;
 if(act==='get')read(id,true);
 else if(act==='check')read(id);
 else if(act==='back')back(S.one.id);
 else if(act==='all'){S.all=true;kit.mode('fullscreen');draw()}
 else if(act==='waiting'){S.waiting=!S.waiting;draw()}
 else if(act==='more'){S.more[id]=S.more[id]?null:'more';draw()}
 else if(act==='snooze'){S.more[id]=S.more[id]==='snooze'?(S.view==='one'||S.tight[id]?'more':null):'snooze';draw()}
 else if(act==='snooze-at')actOn(id,'snooze',{option:b.dataset.option});
 else if(act==='do'||act==='done'||act==='dismiss'||act==='undo')actOn(id,act);
 else if(act==='send')actOn(id,act,{},shownSend);
 else if(act==='change'){S.more[id]='change';draw(()=>appMain.querySelector('[data-act="change-to"],[data-act="change-say"]'))}
 else if(act==='change-to')actOn(id,'change',{change:b.dataset.change});
 else if(act==='change-say'){S.more[id]=null;S.line[id]={text:t('Say in the chat what to change.')};draw();
  kit.context('The owner wants changes to the draft of to-do '+id+'. Ask them what to change, then call ask_for_changes with their own words.')}
 else if(act==='review'||act==='link')kit.open(b.dataset.url);
 else if(act==='open-app'){const url=(id&&S.todos[id]?.open)||S.one?.link||S.list[0]?.link?.replace(/#.*$/,'');if(url)kit.open(url)}});
