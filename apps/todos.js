// The to-do app (ai_apps.py APPS['todos']): list_todos, get_todo and do_todo's results as The Machine shows them,
// with the buttons controls() gives each to-do (machine/cards.py, as on Telegram), each calling the tool that does the
// same through the host (apps/bridge.js): the same checks, limits, Activity line and Undo as the AI's own call.
// Drawn with the dashboard's own html`` (escapes by construction) and t(); a title or draft can quote anyone, so text
// from a result is only ever text. After each tap it draws what the tool answered, never a guess. Send only where the
// result's _meta carries a send token (ChatGPT, which keeps _meta from its model: ai_apps.SEND_HOSTS): on the draft
// shown here, once, held for Undo as a yes by voice is. Elsewhere Review and send opens the draft in The Machine.
const I18N={lang:'en',cat:null,en:{}};
const appMain=document.getElementById('app');
const INLINE=5,SECTIONS={foryou:'For you',waiting:'Waiting on others',later:'Later',done:'Done'};
const S={view:'list',list:[],sections:{},todos:{},one:null,fromList:false,all:false,waiting:false,more:{},line:{},busy:{},tight:{}};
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
 if(m?.todos)Object.assign(S.todos,m.todos);return m||{}};
const btnsOf=id=>{const bs=S.todos[id]?.buttons||[],done=bs.findIndex(b=>b.kind==='done'),snooze=bs.findIndex(b=>b.kind==='snooze');
 return snooze>=0&&done>snooze?bs.map((b,i)=>i===snooze?bs[done]:i===done?bs[snooze]:b):bs};
const sendOf=id=>S.todos[id]?.send||null;
const btn=(b,id,cls='')=>{const busy=S.busy[id];
 if(b.kind==='change')return html`<button type="button" class="btn${cls}" data-act="change" data-id="${id}" aria-expanded="${S.more[id]==='change'?'true':'false'}"${busy?raw(' disabled'):''}>${b.label}</button>`;
 if(b.kind==='review'&&sendOf(id)&&S.view!=='one')return html`<button type="button" class="btn lead${cls}" data-act="get" data-id="${id}">${reviewSend(b.label)}</button>`;  // to the draft here, where Send is
 if(b.kind==='review'&&sendOf(id))return html`<button type="button" class="btn${cls}" data-act="review" data-id="${id}" data-url="${b.url}">${t('Edit')}</button>`;
 if(b.kind==='review')return html`<button type="button" class="btn lead${cls}" data-act="review" data-id="${id}" data-url="${b.url}">${reviewSend(b.label)}</button>`;
 if(b.kind==='link')return html`<button type="button" class="btn${cls}" data-act="link" data-id="${id}" data-url="${b.url}">${b.label}</button>`;
 if(b.kind==='snooze')return html`<button type="button" class="btn${cls}" data-act="snooze" data-id="${id}" aria-expanded="${S.more[id]==='snooze'?'true':'false'}"${busy?raw(' disabled'):''}>${b.label}</button>`;
 return html`<button type="button" class="btn${cls}" data-act="${b.kind}" data-id="${id}"${b.kind==='do'?html` title="${t(DO_TIP)}"`:''}${busy?raw(' disabled'):''}>${b.label}</button>`};
// Ask for changes: the draft's own change chips (its response_options, as the dashboard shows them), then Something
// else, which asks in the chat: what the owner types there is theirs to say, and the AI passes it on (ask_for_changes)
const changeChips=id=>html`<div class="more" role="group" aria-label="${t('Ask for changes')}">${(S.todos[id]?.changes||[]).map(c=>html`<button type="button" class="btn" data-act="change-to" data-id="${id}" data-change="${c}"${S.busy[id]?raw(' disabled'):''}>${c}</button>`)}<button type="button" class="btn" data-act="change-say" data-id="${id}"${S.busy[id]?raw(' disabled'):''}>${t('Something else')}</button></div>`;
const snoozeChips=id=>html`<div class="more" role="group" aria-label="${t('Snooze')}">${(S.todos[id]?.snooze||[]).map(c=>html`<button type="button" class="btn" data-act="snooze-at" data-id="${id}" data-option="${c.option}"${S.busy[id]?raw(' disabled'):''}>${c.label}</button>`)}</div>`;
const lineOf=id=>{const l=S.line[id];return html`<p class="line${l?.bad?' bad':''}" role="${l?.bad?'alert':'status'}">${l?.text?html`<span>${l.text}</span>`:''}${l?.undo?html`<button type="button" class="btn quiet undo" data-act="undo" data-id="${id}"${S.busy[id]?raw(' disabled'):''}>${t('Undo')}</button>`:''}</p>`};
// What a press sends besides its own arguments: the card's token for this to-do (only in _meta), so the owner's own
// presses never run into the limits set for what the AI does by itself (ai_access.PRESSABLE)
const pressOf=id=>S.todos[id]?.press?{press:S.todos[id].press}:{};
const metaLine=(x,waiting)=>{const bits=[x.area==='work'?t('Work'):x.area==='personal'?t('Personal'):'',dueText(x.due),x.project?unwrap(x.project):''].filter(Boolean);
 return html`<div class="meta">${waiting&&x.status==='waiting on others'?'':stateChip(x.status)}${bits.map(b=>html`<span>${b}</span>`)}</div>`};

// A row: its title opens the to-do here (get_todo); its main action as on the single card, then Mark done and Snooze.
// When those don't fit on one line (a phone, longer words), the main action and More, as on the single card.
function rowHTML(x){const id=x.id,all=btnsOf(id),lead=all.find(b=>b.kind==='do'||b.kind==='review');
 const bs=[lead,...all.filter(b=>b.kind==='done'||b.kind==='snooze')].filter(Boolean),tight=S.tight[id]&&lead&&bs.length>1;
 const shown=tight?[lead]:bs,rest=tight?bs.slice(1):[];
 return html`<li class="row" data-row="${id}"><button type="button" class="title" data-act="get" data-id="${id}" aria-label="${shownTitle(x)}"><span>${shownTitle(x)}</span><svg class="go" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5"/></svg></button>${metaLine(x,x.section==='waiting')}
 ${bs.length?html`<div class="acts">${shown.map(b=>btn(b,id,b===lead?' lead':''))}${rest.length?html`<button type="button" class="btn quiet" data-act="more" data-id="${id}" aria-expanded="${S.more[id]?'true':'false'}">${t(S.more[id]?'Less':'More')}</button>`:''}</div>`:''}
 ${tight&&S.more[id]?html`<div class="more">${rest.map(b=>btn(b,id))}</div>`:''}${S.more[id]==='snooze'?snoozeChips(id):''}${lineOf(id)}</li>`}

const rowList=rows=>rows.length?html`<ul class="rows">${rows.map(rowHTML)}</ul>`:'';
function listHTML(){const full=S.all||kit.host.displayMode==='fullscreen',total=Object.values(S.sections).reduce((a,b)=>a+b,0);
 const gone=S.list.filter(x=>!Object.hasOwn(S.sections,x.section)&&S.line[x.id]),show=[];
 let left=INLINE,hidden=0;
 for(const key of [...Object.keys(SECTIONS),'']){const n=S.sections[key];if(!n)continue;
  const rows=S.list.filter(x=>x.section===key),preview=rows.slice(0,full?rows.length:left);
  left-=preview.length;hidden+=rows.length-preview.length;
  const fold=key==='waiting'&&preview.length<rows.length;
  const heading=html`${t(SECTIONS[key])} <span class="count">${n}</span>`;
  show.push(key?html`<section class="group"><h2>${fold?html`<button type="button" data-act="waiting" aria-expanded="${S.waiting}" aria-controls="waiting-more">${heading}<span class="chevron" aria-hidden="true"></span></button>`:heading}</h2>
   ${rowList(preview)}${fold?html`<div id="waiting-more"${S.waiting?'':raw(' hidden')}>${S.waiting?rowList(rows.slice(preview.length)):''}</div>`:''}</section>`:rowList(preview))}
 return html`<header class="head"><h1>${t('To-dos')}</h1><span class="count">${total}</span></header>
 ${show.length?show:gone.length?'':html`<p class="empty">${t('Nothing here needs you now.')}</p>`}${rowList(gone)}
 <div class="foot">${hidden?html`<button type="button" class="btn quiet" data-act="all">${t('All {}',total)}</button>`:''}
 <button type="button" class="btn quiet" data-act="open-app">${t('Open in The Machine')}</button></div>`}

function oneHTML(){const x=S.one,id=x.id,bs=btnsOf(id),d=x.draft,send=d&&sendOf(id),title=shownTitle(x),body=unwrap(x.text);
 const lead=send?[]:bs.filter(b=>b.kind==='do'||b.kind==='review').slice(0,2),fallback=lead.length||send?null:bs.find(b=>b.kind==='done');
 const rest=bs.filter(b=>!lead.includes(b)&&b!==fallback&&b.kind!=='link').sort((a,b)=>(b.kind==='change')-(a.kind==='change'));  // Ask for changes first in More
 return html`<article class="one">${S.fromList?html`<button type="button" class="btn quiet back" data-act="back">‹ ${t('To-dos')}</button>`:''}
 ${metaLine(x)}<h1>${title}</h1>${body&&codeText(body)!==title?html`<p class="text">${codeBlocks(body).map(p=>typeof p==='string'?inlineCode(p,bold,x=>x):p.code)}</p>`:''}
 ${d?html`<section class="draft${send?' whole':''}" aria-label="${t('Draft')}"><dl>${d.to?.length?html`<dt>${t('To')}</dt><dd>${d.to.map(unwrap).join(', ')}</dd>`:''}
  ${unwrap(d.subject)?html`<dt>${t('Subject')}</dt><dd>${unwrap(d.subject)}</dd>`:''}</dl><p>${unwrap(d.text)}</p>${send?(send.also||[]).map(a=>html`<small>${a}</small>`):''}</section>`:''}
 <div class="acts">${send?html`<button type="button" class="btn lead" data-act="send" data-id="${id}"${S.busy[id]?raw(' disabled'):''}>${send.label}</button>`:''}${lead.map((b,i)=>btn(b,id,i?'':' lead'))}${fallback?btn(fallback,id,' lead'):''}
  ${rest.length?html`<button type="button" class="btn quiet" data-act="more" data-id="${id}" aria-expanded="${S.more[id]?'true':'false'}">${t(S.more[id]?'Less':'More')}</button>`:''}
  ${lineOf(id)}<button type="button" class="btn quiet open" data-act="open-app" data-id="${id}">${t('Open in The Machine')}</button></div>
 ${S.more[id]==='change'?changeChips(id):S.more[id]?html`<div class="more">${rest.map(b=>btn(b,id))}</div>${S.more[id]==='snooze'?snoozeChips(id):''}`:''}
 </article>`}

let rendered='',pointer=null,afterDraw=null,shownSend=null;  // shownSend: the revision and token of the draft on screen
appMain.addEventListener('pointerdown',e=>{if(e.isPrimary&&e.button===0&&e.target.closest('button'))pointer={id:e.pointerId}});
for(const event of ['pointerup','pointercancel','pointerout'])addEventListener(event,e=>{
 if(event==='pointerout'&&e.relatedTarget)return;
 const held=pointer;if(e.pointerId===held?.id)requestAnimationFrame(()=>{if(pointer===held)pointer=null;draw()});
},true);
function draw(focus){if(focus)afterDraw=focus;if(pointer!==null)return;
 const page=S.view==='one'&&S.one?oneHTML():listHTML(),text=String(page);
 shownSend=S.view==='one'&&S.one?.draft?sendOf(S.one.id):null;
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
 x.status=d.status??x.status;
 if(section===undefined||section===x.section)return;
 if(Object.hasOwn(S.sections,x.section))S.sections[x.section]--;
 if(Object.hasOwn(S.sections,section))S.sections[section]++;
 x.section=section}
function take(r){const m=words(r),d=r?.structuredContent||{};
 if(Array.isArray(d.todos)){S.view='list';S.sections=m.sections?{...m.sections}:{'':d.total??d.todos.length};
  S.list=d.todos.map(x=>({...x,section:m.sections?m.todos?.[x.id]?.section:''}));S.fromList=false;S.one=null;S.waiting=S.all=false;S.line={}}
 else if(d.id&&d.title!=null){S.one=d;S.view='one';restate(d,Object.hasOwn(S.sections,'')?undefined:m.todos?.[d.id]?.section)}
 draw()}
kit.on('data',take);
kit.on('host',()=>{if(kit.host.displayMode==='fullscreen')S.all=false;if(S.list.length||S.one)draw()});

const SAID={done:'Marked it done',dismiss:'Marked it not needed',snooze:'Snoozed it'};
const failed=r=>unwrap(r?.content?.[0]?.text)||t('Try again');
const titleOf=id=>shownTitle((S.one?.id===id?S.one:S.list.find(x=>x.id===id))||{});
async function call(tool,args){try{return await kit.call(tool,args)}catch(e){return {isError:true,content:[{type:'text',text:e.message}]}}}
async function change(id,act,args){S.busy[id]=true;S.line[id]=null;draw();
 const r=await call(act==='do'?'do_todo':act==='done'?'mark_done':act==='dismiss'?'dismiss_todo':'snooze_todo',{id,...args,...pressOf(id)});
 S.busy[id]=false;S.more[id]=null;
 if(r?.isError){S.line[id]={bad:true,text:failed(r)};draw();return}
 const d=r?.structuredContent||{},card=words(r).todos?.[id],undo=!!card?.undo;
 if(act==='do'){S.line[id]={text:t('The Machine is working on it. Nothing is sent until you check it.'),undo};take(r);kit.context('Started “'+unwrap(d.title)+'”: The Machine is preparing it. Nothing was sent; the owner checks it in The Machine first.');return}
 const until=act==='snooze'&&d.until?fmt(d.until,{weekday:'short',hour:'numeric',minute:'2-digit'}):'';
 if(S.one?.id===id)S.one.status=d.status;
 restate(d,card?.section??null);
 S.line[id]={text:act==='snooze'&&until?t('Snoozed until {}',until):'',undo};
 const title=titleOf(id);
 kit.context(SAID[act]+(title?' “'+title+'”':'')+(act==='snooze'&&d.until?' until '+d.until:'')+'. The owner can undo it here or in The Machine.');
 draw(()=>appMain.querySelector(`[data-act="undo"][data-id="${CSS.escape(id)}"]`))}
// Send on the draft shown: its token (only in _meta, once), then Undo while it waits, as a yes by voice has
async function send(id,s){if(!s)return;S.busy[id]=true;S.line[id]=null;draw();
 const r=await call('send_draft',{id,revision:s.revision,press:s.token});S.busy[id]=false;S.more[id]=null;
 if(S.todos[id]?.send===s)S.todos[id].send=null;  // spent: a new look at the draft brings a new one
 if(r?.isError){S.line[id]={bad:true,text:failed(r)};draw();return}
 const d=r?.structuredContent||{},m=words(r).todos?.[id]||{};
 S.line[id]={text:t('Sending…'),undo:true};const title=titleOf(id);draw();
 kit.context('The owner pressed Send on the card: “'+title+'” goes out in '+(d.undo_seconds||10)+' seconds unless they press Undo.');
 const until=m.undo_until?Date.parse(m.undo_until):Date.now()+(d.undo_seconds||10)*1000;
 setTimeout(()=>{if(S.line[id]?.undo&&S.line[id]?.text===t('Sending…')){S.line[id]={text:t('On its way')};draw()}},Math.max(0,until-Date.now())+300)}
// A change chip: The Machine rewrites the draft's words (ask_for_changes) and the card shows the new one, for the
// owner's Send; Undo puts the old one back. The chat hears only that it happened, never a chip's words as the owner's
async function askChange(id,said){S.busy[id]=true;S.line[id]={text:t('Rewriting…')};draw();
 const r=await call('ask_for_changes',{id,change:said,...pressOf(id)});S.busy[id]=false;S.more[id]=null;
 if(r?.isError){S.line[id]={bad:true,text:failed(r)};draw();return}
 const undo=!!words(r).todos?.[id]?.undo;take(r);S.line[id]={text:t('Here is the new draft. Nothing is sent.'),undo};draw();
 kit.context('The draft of to-do '+id+' was rewritten from the card. Nothing was sent; the owner reads the new draft and sends it themselves.')}
// Undo on the card: this connection's own last change to the to-do goes back (undo_change, Undo in Activity's checks)
async function undo(id){S.busy[id]=true;draw();
 const r=await call('undo_change',{id,...pressOf(id)});S.busy[id]=false;
 if(r?.isError){S.line[id]={bad:true,text:failed(r)};draw();return}
 const d=r?.structuredContent||{},card=words(r).todos?.[id];
 if(d.unsent){S.line[id]={text:t('Not sent')};kit.context('The owner pressed Undo: “'+titleOf(id)+'” was not sent.');draw();return}
 restate(d,card?.section??(Object.hasOwn(S.sections,'')?'':undefined));
 if(S.one?.id===id)S.one={...S.one,...d};
 S.line[id]=null;const title=titleOf(id);
 kit.context('Undid the last change'+(title?' to “'+title+'”':'')+': it is back as it was.');draw(()=>appMain.querySelector(`.title[data-id="${CSS.escape(id)}"]`)||appMain.querySelector('.one .acts .btn,[data-act="waiting"],[data-act="all"]'))}

appMain.addEventListener('click',async e=>{const b=e.target.closest('button[data-act]');if(!b||b.disabled)return;const id=b.dataset.id,act=b.dataset.act;
 pointer=null;
 if(act==='get'){S.busy[id]=true;try{const r=await kit.call('get_todo',{id});S.busy[id]=false;if(!r?.isError){S.fromList=true;take(r);draw(()=>appMain.querySelector('.back'))}else{S.line[id]={bad:true,text:unwrap(r.content?.[0]?.text)||t('Try again')};draw()}}finally{S.busy[id]=false}}
 else if(act==='back'){const from=S.one?.id;S.view='list';S.one=null;draw(()=>appMain.querySelector(`.title[data-id="${CSS.escape(from||'')}"]`))}
 else if(act==='all'){S.all=true;kit.mode('fullscreen');draw()}
 else if(act==='waiting'){S.waiting=!S.waiting;draw()}
 else if(act==='more'){S.more[id]=S.more[id]?null:'more';draw()}
 else if(act==='snooze'){S.more[id]=S.more[id]==='snooze'?(S.view==='one'||S.tight[id]?'more':null):'snooze';draw()}
 else if(act==='snooze-at')change(id,'snooze',{option:b.dataset.option});
 else if(act==='do'||act==='done'||act==='dismiss')change(id,act,{});
 else if(act==='undo')undo(id);
 else if(act==='send')send(id,shownSend);
 else if(act==='change'){S.more[id]='change';draw(()=>appMain.querySelector('[data-act="change-to"],[data-act="change-say"]'))}
 else if(act==='change-to')askChange(id,b.dataset.change);
 else if(act==='change-say'){S.more[id]=null;S.line[id]={text:t('Say in the chat what to change.')};draw();
  kit.context('The owner wants changes to the draft of to-do '+id+'. Ask them what to change, then call ask_for_changes with their own words.')}
 else if(act==='review'||act==='link')kit.open(b.dataset.url);
 else if(act==='open-app'){const url=(id&&S.todos[id]?.open)||S.one?.link||S.list[0]?.link?.replace(/#.*$/,'');if(url)kit.open(url)}});
