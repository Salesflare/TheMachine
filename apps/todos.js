// The to-do app (ai_apps.py APPS['todos']): list_todos, get_todo and do_todo's results as The Machine shows them,
// with the buttons controls() gives each to-do (machine/cards.py, as on Telegram), each calling the tool that does the
// same through the host (apps/bridge.js): the same checks, limits, Activity line and Undo as the AI's own call.
// Drawn with the dashboard's own html`` (escapes by construction) and t(); a title or draft can quote anyone, so text
// from a result is only ever text. After each tap it draws what the tool answered, never a guess. Nothing here sends:
// a draft's Review and send opens it in The Machine (the seam an in-chat Send would take, with its revision).
const I18N={lang:'en',cat:null,en:{}};
const appMain=document.getElementById('app');
const INLINE=5;  // rows inline; the rest in fullscreen (All {})
const S={view:'list',list:[],total:0,todos:{},one:null,fromList:false,all:false,more:{},line:{},busy:{}};
const unwrap=s=>String(s??'').replace(/<\/?untrusted(?:\s[^>]*)?>/g,'');
// The state get_todo and list_todos say, as the dashboard's chip says it (todos-kit.js label and tone)
const STATE={'needs you':'pending','prepared':'prepared','preparing':'accepted','waiting on others':'accepted','snoozed':'snoozed','looks done':'completed','done':'completed','dismissed':'rejected'};
const STATE_WORDS={'preparing':'Preparing','waiting on others':'Waiting on others','looks done':'Looks done'};
const stateChip=s=>{const k=STATE[s]||s;return html`<span class="chip t-${tone(k)}">${t(STATE_WORDS[s]||label(k))}</span>`};
const fmt=(iso,o)=>{try{return new Intl.DateTimeFormat(I18N.lang,{...o,...(kit.host.timeZone?{timeZone:kit.host.timeZone}:{})}).format(new Date(iso))}catch{return iso}};
const dueText=d=>{if(!d)return '';const day=String(d).slice(0,10),today=new Date().toISOString().slice(0,10);
 return day<today?t('Overdue'):day===today?t('Due today'):t('Due {}',fmt(day+'T12:00:00',{weekday:'short',day:'numeric',month:'short'}))};
const words=r=>{const m=r?._meta?.['the-machine/app'];if(m?.i18n){I18N.lang=m.i18n.lang||'en';I18N.cat=m.i18n.cat||null;I18N.en=m.i18n.en||{};document.documentElement.lang=I18N.lang}
 if(m?.todos)Object.assign(S.todos,m.todos);return m||{}};
const btnsOf=id=>S.todos[id]?.buttons||[];
const btn=(b,id,cls='')=>{const busy=S.busy[id];
 if(b.kind==='review')return html`<button type="button" class="btn lead${cls}" data-act="review" data-id="${id}" data-url="${b.url}">${reviewSend(b.label)}</button>`;
 if(b.kind==='link')return html`<button type="button" class="btn${cls}" data-act="link" data-id="${id}" data-url="${b.url}">${b.label}</button>`;
 if(b.kind==='snooze')return html`<button type="button" class="btn${cls}" data-act="snooze" data-id="${id}" aria-expanded="${S.more[id]==='snooze'?'true':'false'}"${busy?raw(' disabled'):''}>${b.label}</button>`;
 return html`<button type="button" class="btn${cls}" data-act="${b.kind}" data-id="${id}"${b.kind==='do'?html` title="${t(DO_TIP)}"`:''}${busy?raw(' disabled'):''}>${b.label}</button>`};
const snoozeChips=id=>html`<div class="more" role="group" aria-label="${t('Snooze')}">${(S.todos[id]?.snooze||[]).map(c=>html`<button type="button" class="btn" data-act="snooze-at" data-id="${id}" data-option="${c.option}"${S.busy[id]?raw(' disabled'):''}>${c.label}</button>`)}</div>`;
const lineOf=id=>{const l=S.line[id];return html`<p class="line${l?.bad?' bad':''}" role="${l?.bad?'alert':'status'}">${l?.text||''}</p>`};
const metaLine=x=>{const bits=[x.area==='work'?t('Work'):x.area==='personal'?t('Personal'):'',dueText(x.due),x.project?unwrap(x.project):''].filter(Boolean);
 return html`<div class="meta">${stateChip(x.status)}${bits.map(b=>html`<span>${b}</span>`)}</div>`};

function rowHTML(x){const bs=btnsOf(x.id).filter(b=>b.kind==='done'||b.kind==='snooze');
 return html`<li class="row" data-row="${x.id}"><button type="button" class="title" data-act="get" data-id="${x.id}">${unwrap(x.title)}</button>${metaLine(x)}
 ${bs.length?html`<div class="acts">${bs.map(b=>btn(b,x.id))}</div>`:''}${S.more[x.id]==='snooze'?snoozeChips(x.id):''}${lineOf(x.id)}</li>`}

function listHTML(){const shown=S.all||kit.host.displayMode==='fullscreen'?S.list:S.list.slice(0,INLINE),rest=S.list.length-shown.length;
 return html`<header class="head"><h1>${t('To-dos')}</h1><span class="count">${S.total}</span></header>
 ${S.list.length?html`<ul class="rows">${shown.map(rowHTML)}</ul>`:html`<p class="empty">${t('Nothing here needs you now.')}</p>`}
 <div class="foot">${rest>0?html`<button type="button" class="btn quiet" data-act="all">${t('All {}',S.total)}</button>`:html`<span></span>`}
 <button type="button" class="btn quiet" data-act="open-app">${t('Open in The Machine')}</button></div>`}

function oneHTML(){const x=S.one,id=x.id,bs=btnsOf(id);
 const lead=bs.filter(b=>b.kind==='do'||b.kind==='review').slice(0,2),fallback=lead.length?null:bs.find(b=>b.kind==='done');
 const rest=bs.filter(b=>!lead.includes(b)&&b!==fallback&&b.kind!=='link');
 const d=x.draft;
 return html`<article class="one">${S.fromList?html`<button type="button" class="btn quiet back" data-act="back">‹ ${t('To-dos')}</button>`:''}
 ${metaLine(x)}<h1>${unwrap(x.title)}</h1>${x.text?html`<p class="text">${unwrap(x.text)}</p>`:''}
 ${d?html`<section class="draft" aria-label="${t('Draft')}"><dl>${d.to?.length?html`<dt>${t('To')}</dt><dd>${d.to.map(unwrap).join(', ')}</dd>`:''}
  ${unwrap(d.subject)?html`<dt>${t('Subject')}</dt><dd>${unwrap(d.subject)}</dd>`:''}</dl><p>${unwrap(d.text)}</p></section>`:''}
 ${lead.length||fallback||rest.length?html`<div class="acts">${lead.map((b,i)=>btn(b,id,i?'':' lead'))}${fallback?btn(fallback,id,' lead'):''}
  ${rest.length?html`<button type="button" class="btn quiet" data-act="more" data-id="${id}" aria-expanded="${S.more[id]?'true':'false'}">${t(S.more[id]?'Less':'More')}</button>`:''}</div>`:''}
 ${S.more[id]?html`<div class="more">${rest.map(b=>btn(b,id))}</div>${S.more[id]==='snooze'?snoozeChips(id):''}`:''}
 ${lineOf(id)}
 <div class="foot"><span></span><button type="button" class="btn quiet" data-act="open-app" data-id="${id}">${t('Open in The Machine')}</button></div></article>`}

function draw(){setHTML(appMain,S.view==='one'&&S.one?oneHTML():listHTML());appMain.removeAttribute('aria-busy')}

// What a tool answered, drawn: a list, one to-do, or a change to one already here (its new state and buttons)
function take(r){words(r);const d=r?.structuredContent||{};
 if(Array.isArray(d.todos)){S.view='list';S.list=d.todos;S.total=(d.total??d.todos.length);S.fromList=false;S.one=null}
 else if(d.id&&d.title!=null){S.one=d;S.view='one';const i=S.list.findIndex(x=>x.id===d.id);if(i>=0)S.list[i]={...S.list[i],status:d.status}}
 draw()}
kit.on('data',take);
kit.on('host',()=>{if(S.list.length||S.one)draw()});

const SAID={done:['Marked it done','done'],dismiss:['Marked it not needed','dismissed'],snooze:['Snoozed it','snoozed']};
async function change(id,act,args){S.busy[id]=true;S.line[id]=null;draw();
 let r;try{r=await kit.call(act==='do'?'do_todo':act==='done'?'mark_done':act==='dismiss'?'dismiss_todo':'snooze_todo',{id,...args})}catch(e){r={isError:true,content:[{type:'text',text:e.message}]}}
 S.busy[id]=false;S.more[id]=null;
 if(r?.isError){S.line[id]={bad:true,text:unwrap(r.content?.[0]?.text)||t('Try again')};draw();return}
 const d=r?.structuredContent||{};words(r);
 if(act==='do'){take(r);kit.context('Started “'+unwrap(d.title)+'”: The Machine is preparing it. Nothing was sent; the owner checks it in The Machine first.');return}
 const [said,status]=SAID[act],until=act==='snooze'&&d.until?fmt(d.until,{weekday:'short',hour:'numeric',minute:'2-digit'}):'';
 for(const x of [S.one,...S.list])if(x&&x.id===id)x.status=status;
 S.line[id]={text:act==='snooze'&&until?t('Snoozed until {}',until):t(STATE_WORDS[status]||label(STATE[status]))};
 const title=unwrap((S.one?.id===id?S.one:S.list.find(x=>x.id===id))?.title);
 kit.context(said+(title?' “'+title+'”':'')+(act==='snooze'&&d.until?' until '+d.until:'')+'. The owner can undo it in The Machine.');draw()}

appMain.addEventListener('click',async e=>{const b=e.target.closest('button[data-act]');if(!b||b.disabled)return;const id=b.dataset.id,act=b.dataset.act;
 if(act==='get'){S.busy[id]=true;try{const r=await kit.call('get_todo',{id});if(!r?.isError){S.fromList=true;take(r);S.fromList=true;draw()}}finally{S.busy[id]=false}}
 else if(act==='back'){S.view='list';S.one=null;draw()}
 else if(act==='all'){S.all=true;kit.mode('fullscreen');draw()}
 else if(act==='more'){S.more[id]=S.more[id]?null:'more';draw()}
 else if(act==='snooze'){S.more[id]=S.more[id]==='snooze'?(S.view==='one'?'more':null):'snooze';draw()}
 else if(act==='snooze-at')change(id,'snooze',{option:b.dataset.option});
 else if(act==='do'||act==='done'||act==='dismiss')change(id,act,{});
 else if(act==='review'||act==='link')kit.open(b.dataset.url);
 else if(act==='open-app'){const url=(id&&S.todos[id]?.open)||S.one?.link||S.list[0]?.link?.replace(/#.*$/,'');if(url)kit.open(url)}});
