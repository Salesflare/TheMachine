// A lazy part (dashboard_parts.LAZY 'parts'): the rows under an answer in Chat that they can change (machine/app/answer_parts.py): meeting times,
// to-dos, a table. mcLog leaves a place for each (data-rw) and mcPaint has it drawn here, in the same element all along, so a row folds away in its place
// and the focus stays. What a row says comes ready from the Machine.
const RW_FIRST=5,RW_EASE={duration:180,easing:'cubic-bezier(.2,0,0,1)'},rwOpen={};  // {a part: {edit, all}} of this page
const RW_UP=raw('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 15.5v-11M5.5 9 10 4.5 14.5 9"/></svg>'),RW_X=raw('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="m5.5 5.5 9 9M14.5 5.5l-9 9"/></svg>');
const rwStill=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
const RW_OK=raw('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="m4.5 10.5 3.5 3.5 7.5-8"/></svg>'),RW_GO=raw('<svg class="rw-go" viewBox="0 0 20 20" aria-hidden="true"><path d="m8 5 5 5-5 5"/></svg>');
// A pick that was the last change is told and undone on its own row, when that shows
const rwHere=(p,o)=>p.picks&&p.undoes==='pick'&&!o.edit&&(o.all?p.rows:p.rows.slice(0,RW_FIRST)).some(r=>r.n===p.pick);
function rwRow(p,r,i,o){const who=r.name,off=r.gone||r.state,table=p.kind==='table',on=p.pick===r.n;
 const name=r.time?html`${r.day}, <span class="rw-when">${r.time}</span>`:r.todo?html`<a href="#chat=${r.todo}">${r.name}</a>`:p.kind==='places'&&!r.gone?html`<button type="button" class="rw-src" data-rw-see aria-pressed="${o.see===r.n}">${r.name}</button>`:r.event?html`<button type="button" class="rw-src" data-rw-open="${r.event}">${r.name}</button>`:r.name;
 const act=o.edit?html`<button type="button" class="rw-ico" data-rw-do="order" ${i?'':'disabled'} aria-label="${t('Move {} up',who)}" title="${t('Move up')}">${RW_UP}</button><button type="button" class="rw-ico" data-rw-do="remove" aria-label="${t('Remove {}',who)}" title="${t('Remove')}">${RW_X}</button>`
  :on?html`<span class="rw-on">${p.picks?html`<span>${RW_OK}${t('Picked')}</span>`:''}${rwHere(p,o)?html`<button type="button" data-rw-do="undo">${t('Undo')}</button>`:''}</span>`:off?html`<span class="rw-state">${r.state||''}</span>${r.todo?RW_GO:''}`:p.picks?html`<button type="button" class="rw-pick" data-rw-do="pick" aria-label="${t('Pick {}',who)}">${t('Pick')}</button>`:p.kind!=='places'&&(r.todo||r.event)?RW_GO:'';
 return html`<div class="rw-row${off?' off':''}${on?' on':''}${o.see===r.n?' see':''}" role="${table?'row':'listitem'}" data-n="${r.n}"><span class="rw-n" role="${table?'cell':'none'}">${r.n}</span><span class="rw-name" role="${table?'rowheader':'none'}" data-no="${r.n}" translate="no">${r.marks?shownMarks(r.marks):name}${r.line?html`<small>${r.line}</small>`:''}${p.map&&!r.gone&&(!r.at||r.about)?html`<small>${r.at?t('The pin shows the street only'):t('Not on the map')}</small>`:''}${r.quote?shownQuote(r.quote):''}${o.see===r.n&&!o.edit&&r.address?rwPlace(r):''}</span>${(r.cells||[]).map((c,j)=>html`<span class="rw-c${p.num[j]?' num':''}" role="cell" translate="no"><i aria-hidden="true">${p.cols[j+1]}</i>${c}</span>`)}<span class="rw-act" role="${table?'cell':'none'}">${act}</span></div>`}
// The place that is looked at: its way to a maps app, which tells that app where (nothing before the press does), and the message it came from
const rwMaps=a=>(/Mac|iPhone|iPad/.test(navigator.platform)?'https://maps.apple.com/?q=':'https://www.google.com/maps/search/?api=1&query=')+encodeURIComponent(a);
const rwPlace=r=>html`<span class="rw-do"><a href="${rwMaps(r.name+', '+r.address)}" target="_blank" rel="noopener noreferrer">${t('Open in Maps')}</a>${r.event?html`<button type="button" data-rw-open="${r.event}">${t('Message')}</button>`:''}</span>`;
// The map above places (answer-map.js): its room is there at once, and goes again when it can't be drawn
function rwMap(el,p,o){let box=el.querySelector('.rw-map');const wanted=p.map&&!el.noMap&&p.rows.some(r=>r.at);if(!wanted)return box?.remove();
 if(!box){box=document.createElement('div');box.className='rw-map';el.prepend(box)}lazyPart('map').then(()=>amDraw(box,p,o,n=>{o.see=n;o.all||=el.p.rows.findIndex(r=>r.n===n)>=RW_FIRST;rwDraw(el,el.p)})).catch(()=>{el.noMap=true;box.remove()})}
function rwHtml(p,o,el){const chart=p.kind==='chart',table=p.kind==='table',rows=o.all?p.rows:p.rows.slice(0,RW_FIRST);
 p.num=(p.cols||[]).slice(1).map((_,j)=>p.rows.every(r=>!r.cells[j]||/^[^\p{L}\d]{0,3}(\p{Lu}{1,3}\$? ?)?\d[^\p{L}]*(\p{L}{1,3})?$/u.test(r.cells[j])));
 return html`${p.kind==='messages'&&p.rows.length<2?'':html`<div class="rw-title"><span translate="no">${p.name}${p.about?html`<small>${p.about}</small>`:''}</span>${chart?p.spans?shownPeriod(p):'':p.kind!=='differences'&&(p.rows.length>1||o.edit)?html`<button type="button" data-rw-edit>${o.edit?t('Done'):t('Edit')}</button>`:''}</div>`}${chart?shownChart(p,el):html`<div class="rw-rows${table?' rw-t':''}" role="${table?'table':'list'}" aria-label="${p.name}" data-cols="${(p.cols||[]).length}">${table?html`<div class="rw-head" role="row"><span role="columnheader" aria-label="${t('Number')}"></span>${p.cols.map((c,j)=>html`<span role="columnheader" class="${j&&p.num[j-1]?'num':''}" translate="no">${c}</span>`)}<span role="columnheader"></span></div>`:''}${rows.map((r,i)=>rwRow(p,r,i,o))}</div>`}
 ${p.rows.length?'':html`<p class="rw-none">${t('Nothing left here.')}</p>`}`}
const rwRows=el=>[...el.querySelectorAll('.rw-row')],rwWhich=b=>b&&(b.dataset.rwDo||Object.keys(b.dataset)[0]);
// What changed last, with Undo, and the rest of the rows. The same element all along, so a screen reader says it; its height glides
function rwFoot(el,p,o){const f=el.lastChild,[says,acts]=f.children,here=rwHere(p,o),more=html`${p.undo&&!here&&p.kind!=='chart'?html`<button type="button" data-rw-do="undo">${t('Undo')}</button>`:''}<i></i>${!o.all&&p.rows.length>RW_FIRST&&p.kind!=='chart'?html`<button type="button" data-rw-all>${t('Show all {}',p.rows.length)}</button>`:''}`,was=f.offsetHeight;
 if(says.textContent!==(p.undo||''))says.textContent=p.undo||'';says.className=here||p.kind==='chart'?'rw-sr':'';if(f.key===more.s)return;const first=!f.key;f.key=more.s;setHTML(acts,more);const now=f.offsetHeight;
 if(!first&&now!==was&&!rwStill()){f.style.overflow='hidden';f.animate([{height:was+'px',minHeight:0},{height:now+'px',minHeight:0}],RW_EASE)}}
// Drawn anew with what is there now: a row that stays glides to its place, one that is back unfolds, and the focus goes to the same button, else the next row's, else Undo
function rwFill(el,p){const was=new Map(rwRows(el).map(r=>[+r.dataset.n,r.offsetTop])),a=el.contains(document.activeElement)?document.activeElement:null,which=rwWhich(a),n=+a?.closest('.rw-row')?.dataset.n,at=a?[...was.keys()].indexOf(n):-1,o=rwOpen[p.id]??={};
 const all=o.was===o.all;o.was=o.all;el.p=p;el.classList.toggle('rw-picks',!!p.picks);if(!el.firstChild)setHTML(el,html`<div></div><div class="rw-foot"><span role="status"></span><span class="rw-more"></span></div>`);if(p.kind==='places'&&!p.rows.some(r=>r.n===o.see))o.see=p.pick||p.rows[0]?.n;setHTML(el.lastChild.previousSibling,rwHtml(p,o,el));rwMap(el,p,o);rwFoot(el,p,o);const rows=rwRows(el);
 if(was.size&&!rwStill())for(const r of rows){const y=was.get(+r.dataset.n);if(y===undefined){if(all)r.animate([{height:0,paddingBlock:0,opacity:0,overflow:'hidden'},{height:r.offsetHeight+'px',opacity:1,overflow:'hidden'}],RW_EASE)}
  else if(y!==r.offsetTop)r.animate([{transform:`translateY(${y-r.offsetTop}px)`},{}],RW_EASE)}
 if(a){const row=rows.find(r=>+r.dataset.n===n)||rows[Math.min(at,rows.length-1)],sel=a.dataset.rwDo?`[data-rw-do="${which}"]`:'rwSee' in a.dataset?'[data-rw-see]':'[data-rw-edit]';
  ((at<0?el:row)?.querySelector(sel+':not([disabled])')||row?.querySelector('.rw-act button:not([disabled])')||el.querySelector('[data-rw-do="undo"],[data-rw-edit]'))?.focus({preventScroll:true})}}
// The rows that went fold away first, in their place; the rest closes up with them
function rwDraw(el,p){rwOpen[p.id]??={};const key=JSON.stringify([p,rwOpen[p.id],p.kind==='chart'&&el.clientWidth]);if(el.key===key||el.busy)return;const there=new Set(p.rows.map(r=>r.n)),gone=el.p?.id===p.id&&!rwStill()?rwRows(el).filter(r=>!there.has(+r.dataset.n)):[];el.key=key;
 if(!gone.length)return rwFill(el,p);el.busy=true;rwFoot(el,p,rwOpen[p.id]);
 Promise.allSettled(gone.map(r=>{r.style.overflow='hidden';r.style.minHeight=0;return r.animate([{height:r.offsetHeight+'px',opacity:1},{height:0,paddingBlock:0,opacity:0}],{...RW_EASE,fill:'forwards'}).finished})).then(()=>{el.busy=false;rwFill(el,p);rwPaint()})}
function rwPaint(){for(const el of document.querySelectorAll('#mc-log [data-rw]')){const p=mc.parts?.[el.dataset.rw];if(!p||el.wait)continue;el.classList.add('rw');el.isEqualNode=n=>n.dataset?.rw===el.dataset.rw;el.onclick=rwClick;el.onchange=rwClick;rwDraw(el,p)}}
async function rwClick(e){const el=this,b=e.target.closest(e.type==='change'?'select':'button'),x=b?.dataset,p=el.p,o=rwOpen[p.id];if(!b||el.wait||el.busy)return;
 // On a touch screen the first tap on a bar shows its exact amount, the next one opens the message it rests on
 const bar=b.closest('.rw-chart');if(bar&&matchMedia('(hover:none)').matches&&p.rows[[...bar.children].indexOf(b.parentNode)]?.exact&&!b.classList.contains('at')){bar.querySelector('.at')?.classList.remove('at');b.classList.add('at');return}
 if(bar&&!x.rwOpen)return;
 if(x.rwOpen)return openEvent(x.rwOpen,b.textContent);
 if('rwSee' in x){o.see=+b.closest('.rw-row').dataset.n;return rwDraw(el,p)}
 if('rwAll' in x){o.all=true;return rwDraw(el,p)}
 if('rwEdit' in x){o.edit=!o.edit;return rwDraw(el,p)}
 const n=+b.closest('.rw-row')?.dataset.n,i=p.rows.findIndex(r=>r.n===n);let rows=[...p.rows],what=x.rwDo,args=[n];if(e.type==='change'){what='period';args=[+b.value,p.last]}
 if(what==='remove')rows.splice(i,1);else if(what==='order'){rows.splice(i-1,0,...rows.splice(i,1));args=rows.map(r=>r.n)}
 el.wait=true;el.setAttribute('aria-busy','true');if(what==='remove'||what==='order')rwDraw(el,{...p,rows,undo:'\u00a0',undoes:''});else b.disabled=true;
 try{await sharePost('main_chat_part',{id:p.id,do:what,...(what==='undo'?{}:{rows:args})});if(what==='pick'||p.pick)await refresh();await mcPoll()}catch(err){errCaught(err);toast(err.message,true);el.key=''}
 el.wait=false;el.removeAttribute('aria-busy');b.disabled=false;rwPaint()}
// The parts under an answer in Chat that are looked at (machine/app/answer_shown.py), drawn by main-chat-rows.js: a chart with its period, a message
// with the words that count marked, and what changed in a text.
const SHOWN_HIGH=132;
// Which amounts show: all when there is room, else those the answer names, the highest and the last, each where it covers no other and no bar: on the
// middle of its bar, or up to its end. The others show on hover and focus, and a screen reader always has them
function shownAmounts(rows,high,slot){const wide=r=>r.cells[0].length*7.4,put=new Map(),all=rows.every(r=>wide(r)<slot);if(all)return new Map(rows.map((r,i)=>[i,'']));
 const top=high.indexOf(Math.max(...high)),last=rows.length-1,room=rows.length*slot;
 for(const i of [last,...rows.keys(),top]){if(put.has(i)||!(i===last||i===top||rows[i].said))continue;const mid=(i+.5)*slot,w=wide(rows[i]);
  for(const how of ['','end']){const to=how?mid+slot*.36+(i===last?8:0):mid+w/2,from=to-w;
   if(from>=-8&&to<=room+12&&rows.every((_,j)=>j===i||(high[j]<=high[i]+1||(j+.5)*slot+slot*.36<from-1||(j+.5)*slot-slot*.36>to+1)&&(!put.has(j)||Math.abs(high[j]-high[i])>17||put.get(j).to<=from||put.get(j).from>=to))){put.set(i,{how,from,to});break}}}
 return new Map([...put].map(([i,p])=>[i,p.how]))}
// Bars from zero. A month's name takes the room of a few bars when they are narrow, counted from where a year begins
function shownChart(p,el){const rows=p.rows.filter(r=>r.value!=null),all=rows.map(r=>r.value),low=Math.min(0,...all),of=Math.max(0,...all)-low||1,slot=((el.clientWidth||340)-36)/rows.length,name=r=>r.short||r.name,
  step=Math.ceil(Math.min(4,Math.max(...rows.map(r=>name(r).length))*9/slot)),up=v=>(Math.max(0,v)-low)/of,says=shownAmounts(rows,all.map(v=>up(v)*SHOWN_HIGH),slot),years=rows.flatMap((r,i)=>r.year?[i]:[]),first=years.at(-1)||(years.length?0:rows.length-1);
 return html`<div class="rw-chart" style="--rw-step:${step}" role="list" aria-label="${p.name}">${rows.map((r,i)=>html`<div role="listitem" class="${says.has(i)?'says '+says.get(i):i>rows.length-3?'end':slot<60&&i<2?'start':''}"><button type="button" ${r.event?raw(`data-rw-open="${+r.event}"`):r.exact?'':'disabled'} aria-label="${t('{}: {}',r.name,r.exact||r.cells[0])}"><span class="rw-plot"><i style="height:${Math.max(1,Math.abs(r.value)/of*100).toFixed(1)}%;bottom:${((Math.min(0,r.value)-low)/of*100).toFixed(1)}%"></i><b style="bottom:${(up(r.value)*100).toFixed(1)}%">${r.exact?html`<span class="rw-whole">${r.cells[0]}</span><span class="rw-exact">${r.exact}</span>`:r.cells[0]}</b></span><span class="rw-when${(i-first)%step?' off':''}">${name(r)}</span>${p.years?html`<span class="rw-year">${r.year&&!years.some(y=>y>i&&(y-i)*slot<36)?r.year:''}</span>`:''}</button></div>`)}</div>`}
const shownPeriod=p=>html`<select class="rw-span" aria-label="${t('Period')}">${p.spans.map(([n,label])=>html`<option value="${n}" ${n===p.span?'selected':''}>${label}</option>`)}</select>`;
const shownQuote=q=>html`<q>${q[0]}<mark>${q[1]}</mark>${q[2]}</q>`;
const shownMarks=m=>html`<span class="rw-marks">${m.map(([how,text])=>how==='-'?html`<del><span class="rw-sr">${t('Removed')}: </span>${text}</del>`:how==='+'?html`<ins><span class="rw-sr">${t('Added')}: </span>${text}</ins>`:text)}</span>`;
// What to connect, under an answer in Chat that needs it (machine/app/ask_connect.py), on a to-do and on a routine: one or two equal buttons and Not
// now, a line while its first messages come in, and one link once they said not now. Connect and Reconnect are Connections' own.
const acButton=(o,cls,more)=>{const c=o.do==='reconnect'&&(state.connectors||[]).find(c=>c.id===o.account),words=o.do==='reconnect'?more?t('Reconnect {}',o.label):t('Sign in again'):o.do==='on'?more?t('Turn on {}',o.label):t('Turn it on'):t('Connect {}',o.label);
 if(c){const b=needsYouReconnect({[c.hosted_signin&&state.manage_url?'hosted':'reconnect']:c,action:words});b.className=cls;b.dataset.ac=c.connect_name||o.source;return raw(b.outerHTML)}
 if(o.do==='build')return html`<button type="button" class="${cls}" data-here="source" data-here-name="${o.label}">${t('Build a connection to {}',o.label)}</button>`;
 return html`<button type="button" class="${cls}" data-ac="${o.source}" ${o.do==='on'?html`data-ac-on="${o.account}"`:html`data-connect-open="${o.source}"`}>${words}</button>`};
// On a to-do that stopped for a source (todos-cards.js connectAsk): the one button for how that source is now
function acFor(name,cls){const c=(state.connectors||[]).find(c=>c.service===name&&!c.shared_by);
 return acButton({do:c?.signals===false?'on':c?.stop_ref?'reconnect':'connect',source:name,account:c?.id,label:name==='calendar'?'Google Calendar':SERVICE_NAMES[name]||name},cls)}
function acHtml(p){if(p.reading)return html`<p class="ac-line" role="status">${t('Reading {} now. I’ll go on when it’s in.',p.offers[0].label)}</p>`;
 if(p.quiet)return html`<div class="ac-ask quiet" data-ac-id="${p.id}">${acButton(p.offers[0],'ac-link')}</div>`;
 return html`<div class="ac-ask${p.offers.length>1?' two':''}" data-ac-id="${p.id}">${p.offers.map(o=>acButton(o,'',p.offers.length>1))}<button type="button" class="ac-link" data-ac-later>${t('Not now')}</button></div>`}
// Which source they went to connect from here: once it is, Connections brings them back (chatBack)
document.addEventListener('click',async e=>{const b=e.target.closest('[data-ac],[data-ac-later]'),x=b?.dataset,box=b?.closest('.ac-ask');if(!b)return;
 if(!('acLater' in x)&&!x.acOn){if(box)sessionStorage.mcBack=JSON.stringify([x.ac,Date.now()]);return}
 e.stopPropagation();b.disabled=true;try{if(x.acOn)await sharePost('connect_abilities',{account:x.acOn,signals:true,actions:(state.connectors||[]).find(c=>c.id===x.acOn)?.actions===true});else await sharePost('main_chat_connect',{id:+box.dataset.acId,do:'later'});
  await (box?mcPoll():refresh())}catch(err){errCaught(err);toast(err.message,true)}b.disabled=false},true);
