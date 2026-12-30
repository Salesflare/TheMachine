// What is on a page (pages.js, loaded with it): each kind of block as the Machine gives it, its numbers read just now.
// Where it all comes from and how fresh it is: once for the whole page, the rest on a tap
const pgLink=to=>to.startsWith('card:')?'#chat='+to.slice(5):graphHash(to);
// A page about one board says which, and can be about another
const pgPicks=n=>{const [s,...more]=n.services;return s?.service==='board'&&!more.length&&n.boards.length>1&&s},pgBoard=n=>{const s=n.lost?n.boards.length&&{id:n.lost}:pgPicks(n);return s?html`<select class="pg-days pg-board" data-pg-board="${s.id}" aria-label="${t('Board')}">${n.lost?html`<option value="" selected disabled>${t('Pick a board')}</option>`:''}${n.boards.map(b=>html`<option value="${b.id}"${b.id===s.id?html` selected`:''}>${b.id===s.id&&b.name===n.title?t('Other board'):b.name}</option>`)}</select>`:''};
function pgSources(n){const off=n.services.find(s=>s.state==='off'),again=n.gone[0];
 if(n.lost)return html`<p class="page-sub pg-off">${t('The board this page was about is gone.')}</p>`;
 if(off)return html`<p class="page-sub pg-off">${t('{} can’t be read since {}. These are its last numbers.',off.name,closeDay(off.since.slice(0,10)))} <a href="#connections">${t('Reconnect')}</a></p>`;
 if(again)return html`<p class="page-sub pg-off">${t('{} isn’t connected, so its numbers aren’t shown.',again.name)} <a href="#connect=${again.id}">${t('Connect')}</a></p>`;
 const picked=pgPicks(n),from=[...picked?[picked.first?t('Moves since {}',closeDay(picked.first)):t('No moves are kept yet')]:n.services.map(s=>s.name),...n.messages.length||n.rested?[t('Your messages')]:[]];if(!from.length)return '';
 const old=[n.read_at,...n.services.map(s=>s.updated)].filter(Boolean).sort()[0];
 return html`<details class="page-sub pg-src"><summary>${from.join(', ')}${old?html` · ${sinceTime(old)}`:''}</summary>
 <dl>${n.services.map(s=>html`<dt>${s.name}</dt><dd>${s.service==='made'?sinceTime(s.updated):s.service==='board'?html`${s.first?t('Moves since {}',closeDay(s.first)):t('No moves are kept yet')} · <a href="#graph=projects">${t('Open Projects')}</a>`:s.service==='own'?t('Read just now, on this Machine'):html`${t('Numbers from {} to {}',closeDay(s.first),closeDay(s.last))} · <a href="#connect=${s.service}">${t('Open connection')}</a>`}</dd>`)}
 ${n.messages.length?html`<dt>${t('Your messages')}</dt><dd>${n.messages.map(m=>html`<button type="button" class="link" data-pg="source" data-id="${m.id}">${m.title}</button>`)}</dd>`:''}</dl></details>`}
const pgBody=n=>html`<div class="pg-body">${n.wants?pgWants(n.wants):''}${n.blocks.map(pgCard)}${(n.missing||[]).map(x=>html`<p class="pg-wait">${t('Not found: {}',x)}</p>`)}
 <textarea class="pg-write" rows="1" data-pg-write placeholder="${n.blocks.length||n.wants?t('Write something'):t('Write here, or say below what this page should show')}" aria-label="${t('Write something')}"></textarea></div>`;
// The page's period, once for all of it; a chart given its own shows that in its head
const pgPeriod=now=>html`<select class="pg-days" data-pg-days aria-label="${t('Period')}">${PG_DAYS().some(([d])=>d===now)?'':html`<option value="${now}" selected>${pgDays(now)}</option>`}${PG_DAYS().map(([d,s])=>html`<option value="${d}"${d===now?html` selected`:''}>${s}</option>`)}</select>`;
// A block of a page that was made in one go (machine/knowledge/page_making.py): its answers, its rows, a sentence, and what to know about them
const pgMade=b=>html`${b.text?html`<p class="pg-lead">${pgCell(b.text)}</p>`:''}${b.type==='chart'?pgChart(b):b.rows.length?PG_BODY.table(b):''}${(b.small||[]).map(x=>html`<p class="pg-wait">${pgCell(x)}</p>`)}`;
function pgCard(b,i){
 if(b.soon)return html`<section class="pg-b pg-card" data-key="${b.key}"><div class="pg-h"><h3>${b.title}</h3></div><div class="pg-soon" role="img" aria-label="${t('Being filled')}"><i></i><i></i><i></i></div></section>`;
 if(b.type==='text')return html`<section class="pg-b pg-text" data-key="${b.key}"><textarea rows="1" data-pg-text aria-label="${t('Your text')}">${b.text}</textarea>${pgMenu(b,i)}</section>`;
 return html`<section class="pg-b pg-card" data-key="${b.key}"><div class="pg-h"><h3>${pgName(b)}</h3>${b.days?pgPeriod(b.days):''}${pgMenu(b,i)}</div>${pgAnswers(b)}${b.made?pgMade(b):b.type==='chart'?pgChart(b):PG_BODY[b.type](b)}</section>`}
const pgName=b=>b.title||b.name||(b.made?'':b.type==='list'?t('List'):t('Text'));
// How a number moved, in words: "down from 21.2%"; whole: "Down from 21.2% to 8.0% in 30 days"
function pgMoved(c,unit,good,whole){if(!c)return '';const [a,z,days]=c,way=z>a?'up':z<a?'down':'',from=pgNum(a,unit),to=pgNum(z,unit);
 return html`<span class="pg-way${!way||!good?'':way===good?' good':' bad'}">${way?html`<i aria-hidden="true">${way==='up'?'↑':'↓'}</i>`:''}${!way?whole?t('Unchanged at {} in {} days',to,days):t('unchanged'):whole?way==='up'?t('Up from {} to {} in {} days',from,to,days):t('Down from {} to {} in {} days',from,to,days):way==='up'?t('up from {}',from):t('down from {}',from)}</span>`}
// Dates in a cell as the app writes them, never broken over two lines
const pgDay=(d,h)=>(closeDay(d)+(h?', '+fmtHM(new Date(d+'T'+h)):'')).replace(/ /g,'\u00a0'),pgCell=c=>c.replace(/(\d{4}-\d\d-\d\d)(?:[ T]([01]\d|2[0-3]):([0-5]\d))?(?!\d)/g,(_,d,h,m)=>pgDay(d,h&&h+':'+m));
// A cell that opens what it names: a record, a to-do, or the message or meeting itself
const pgOpens=c=>c.to?html`<a href="${pgLink(c.to)}">${c.text}</a>`:html`<button type="button" class="link" data-pg="event" data-id="${c.event}" data-kind="${c.kind}">${c.text}</button>`,pgNote=b=>b.note?html`<p class="pg-wait">${b.note}</p>`:'';
// What they asked, worked out from the rows below it
const pgVal=c=>c.money!=null?moneyFull(c.money):c.text!=null?pgOpens(c):pgCell(c),pgSameRests=b=>b.made&&b.answers.length>1&&b.answers.every(a=>a.rests&&a.rests===b.answers[0].rests)?b.answers[0].rests:'',  // said once below them
 pgAnswers=b=>b.answers?html`<div class="pg-tiles pg-answer">${b.answers.map(a=>html`<div>${a.name?html`<small>${pgCell(a.name)}</small>`:''}<strong>${pgVal(a.value)}</strong>${a.shared?html`<small>${a.shared.map((s,i)=>html`${i?', ':''}${pgVal(s)}`)}${a.more?' '+t('and {} more',a.more):''}</small>`:a.rests&&!pgSameRests(b)?html`<small>${pgVal(a.rests)}</small>`:''}</div>`)}</div>${pgSameRests(b)?html`<p class="pg-wait">${pgCell(pgSameRests(b)).replace(/^./u,c=>c.toUpperCase())}</p>`:''}`:b.unanswered?html`<p class="pg-wait">${t('What you asked can’t be worked out from this.')}</p>`:'';
// How many of each, the most first: a bar per group that opens the names behind it (pgWho)
const PG_BARS=15,pgBar=(b,c,most)=>html`<details class="pg-bar" data-group="${c.key}"><summary><span>${c.name}</span><progress max="${most}" value="${c.n}" aria-hidden="true"></progress><b>${pgNum(c.n,'')}</b></summary><div class="pg-who"></div></details>`;
function pgCounts(b){const most=Math.max(1,...b.counts.map(c=>c.n)),bars=l=>l.map(c=>pgBar(b,c,most)),rest=b.counts.slice(PG_BARS);
 return html`<p class="pg-lead">${b.what}</p><div class="pg-bars">${bars(b.counts.slice(0,PG_BARS))}</div>${rest.length?html`<details class="pg-more"><summary>${t('And {} more',rest.length)}</summary><div class="pg-bars">${bars(rest)}</div></details>`:''}${pgNote(b)}`}
const pgNames=(rows,total)=>html`${rows.map(r=>html`<div>${pgOpens(r[0])}<small>${r.slice(1).filter(c=>typeof c==='string'&&c).map(pgCell).join(' · ')}</small></div>`)}${total>rows.length?html`<p class="pg-wait">${t('And {} more',total-rows.length)}</p>`:''}`;
document.addEventListener('toggle',async e=>{const d=e.target,box=d.open&&d.matches?.('.pg-bar')&&d.querySelector('.pg-who');if(!box||box.childElementCount)return;
 try{const r=await pgPost({op:'who',id:pagesShown.id,key:d.closest('[data-key]').dataset.key,group:d.dataset.group});setHTML(box,pgNames(r.rows,r.total))}catch(x){d.open=false;pgOops(x)}},true);
PG_ACT.event=el=>msgOpen({id:+el.dataset.id,kind:el.dataset.kind,title:el.textContent});
PG_ACT.whole=async el=>{const card=el.closest('[data-key]'),r=await pgPost({op:'who',id:pagesShown.id,key:card.dataset.key}),b=pgBlock(card.dataset.key);if(!b)return;b.rows=r.rows;b.more=r.total-r.rows.length;b.whole=1;pgPaint()};
const pgEnds=b=>b.ends?html`<p class="pg-wait">${t('Its last numbers are from {}.',closeDay(b.ends))}</p>`:'';
const PG_BODY={
 numbers:b=>html`<div class="pg-tiles" data-n="${b.tiles.length}">${b.tiles.map(x=>html`<div><small>${x.name}</small><strong>${pgNum(x.value,x.unit)}</strong>${pgMoved(x.change,x.unit,x.good)}${x.before==null?'':html`<small>${t('{} in the period before',x.before)}</small>`}${x.rank?html`<small>${t('No. {} of {} brands',x.rank[0],x.rank[1])}</small>`:''}</div>`)}</div>${pgEnds(b)}`,
 table:b=>b.counts?pgCounts(b):b.what&&!b.led?html`<p class="pg-lead">${b.what}</p>${PG_BODY.table({...b,led:1})}`:b.find&&!b.rows.length&&(b.wait||b.missing)?pgLooked(b):b.pipeline?pipeline(b.pipeline):!b.rows.length?html`<p class="pg-lead">${b.only?t('None'):t('None in this period')}</p>${pgNote(b)}`:html`<div class="pg-scroll"><table><thead><tr>${b.columns.map(c=>html`<th>${c}</th>`)}</tr></thead><tbody>${b.rows.map((r,i)=>html`<tr${r[0]===b.own?html` class="pg-own"`:''}>${r.map((c,j)=>html`<td>${c.money!=null||c.text?pgVal(c):Array.isArray(c)?pgMoved(c.slice(0,3),c[3],c[4]):b.find&&j?html`<button type="button" class="pg-cell" data-pg="cell" data-at="${i},${j}" aria-label="${t('Change {}',b.columns[j]+', '+pgCell(r[0]))}">${pgCell(c)}</button>`:pgCell(c)}</td>`)}</tr>`)}</tbody></table></div>${pgUnder(b)}`,
 list:b=>html`<div class="pg-items">${b.items.map((x,i)=>html`<div><input type="checkbox" data-pg-done="${i}" aria-label="${x.text}"${x.done?html` checked`:''}><textarea rows="1" data-pg-item="${i}" aria-label="${t('Item')}">${x.text}</textarea>${x.todo?html`<a href="#chat=${x.todo}">${t('In To-dos')}</a>`:''}</div>`)}
 <div><i></i><textarea rows="1" data-pg-item="${b.items.length}" placeholder="${t('Add an item')}" aria-label="${t('Add an item')}"></textarea></div></div>`};
// A table that is still to be filled, or that nothing was found for
const pgLooked=b=>b.wait?pgMaking(pagesShown)?html`<div class="pg-soon" role="img" aria-label="${t('Being filled')}"><i></i><i></i><i></i></div>`:html`<p class="pg-wait">${t('Not filled yet')}</p>`
 :html`<p class="pg-wait">${t('Nothing was found about “{}”.',b.missing)} ${b.service?html`<a href="#connect=${b.service}">${t('Connect {}',b.service_name)}</a>`:html`<button type="button" class="link" data-pg="go_on">${t('Look again')}</button>`}</p>${pgRests(b,true)}`;
// An empty page and what it waits for
const pgWants=w=>html`<div class="pg-wants"><p>${w.why==='connect'?t('Connect {} to see this. The page then fills in by itself.',w.name):w.why==='reading'?t('{} is still reading. This page fills in by itself.',w.name):w.why==='working'?t('Making the page…'):w.why==='unclear'&&w.what?w.what:t('Nothing was found about this.')}</p>
 ${w.why==='connect'?html`<button type="button" class="primary" data-pg="go" data-to="connect=${w.service}">${t('Connect {}',w.name)}</button>`:''}</div>`;
// A chart: the owner's own line and up to three they compare it with, a scale at the
// left, days below, and the day under the finger with its values in the names below. Shown as a table on request.
// A brand keeps its color whatever else is on the chart: the place it was added in while it stays
const pgHues=new Map();function pgHue(b,name){if(name===b.own)return 0;const m=pgHues.get(b.key)||new Map();pgHues.set(b.key,m);for(const k of [...m.keys()])if(!b.with.includes(k))m.delete(k);
 if(!m.has(name))m.set(name,[1,2,3].find(h=>![...m.values()].includes(h))||3);return m.get(name)}
const PG_X=raw('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg>'),PG_TICK=raw('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>');
const pgChart=b=>html`<p class="pg-lead">${pgMoved(b.change,b.unit,b.good,true)}</p>
 ${b.as==='table'?html`<div class="pg-scroll pg-tall"><table><thead><tr><th>${t('Day')}</th>${b.series.map(s=>html`<th>${s.name}</th>`)}</tr></thead><tbody>${b.days_shown.map((d,i)=>html`<tr><td>${pgDay(d)}</td>${b.series.map(s=>html`<td>${s.values[i]==null?'':pgNum(s.values[i],b.unit)}</td>`)}</tr>`).reverse()}</tbody></table></div>`:html`<div class="pg-plot" data-plot="${b.key}"></div>`}
 <div class="pg-legend">${b.series.map((s,i)=>html`<span class="pg-line s${pgHue(b,s.name)}">${b.as==='table'?'':html`<i></i>`}<span>${s.name}</span>${b.as==='table'?'':html`<b data-at="${i}"></b>`}${i&&!b.made?html`<button type="button" data-pg="without" data-brand="${s.name}" aria-label="${t('Remove {} from the chart',s.name)}">${PG_X}</button>`:''}</span>`)}
 ${b.others.length>b.with.length&&b.with.length<3?html`<details class="fact-menu pg-with"><summary>+ ${t('Compare')}</summary><div class="fact-menu-list pg-pick" role="menu">${b.others.map(o=>{const on=b.with.includes(o);
  return html`<button type="button" role="menuitemcheckbox" aria-checked="${on}" data-pg="${on?'without':'with'}" data-brand="${o}">${PG_TICK}<span>${o}</span></button>`})}</div></details>`:''}</div>
 ${b.starts?html`<p class="pg-wait">${t('Its numbers start on {}.',closeDay(b.starts))}</p>`:''}${pgEnds(b)}`;
function pgPlot(box){const b=pgBlock(box.dataset.plot),w=box.clientWidth,h=w<500?196:246;if(!b||!w)return;
 const all=b.series.flatMap(s=>s.values).filter(v=>v!=null),top=Math.max(...all),n=b.days_shown.length,unit10=10**Math.floor(Math.log10(top/3||1)),step=[1,2,2.5,5,10].map(x=>x*unit10).find(x=>x*4>=top)||top||1,ticks=[];for(let v=0;ticks.length<2||v-step<top;v+=step)ticks.push(v);
 const say=v=>v.toLocaleString(DL)+b.unit,L=14+8*Math.max(...ticks.map(v=>say(v).length)),R=8,T=18,B=24,x=i=>L+(w-L-R)*(n>1?i/(n-1):.5),y=v=>T+(h-T-B)*(1-v/ticks.at(-1)),day=i=>closeDay(b.days_shown[i]);
 const at=[0,...n>4?[Math.round((n-1)/2)]:[],n-1].filter((v,i,a)=>a.indexOf(v)===i);
 setHTML(box,html`<svg width="${w}" height="${h}" role="img" aria-label="${pgName(b)}" tabindex="0">${ticks.map(v=>html`<path d="M${L} ${y(v)}H${w-R}"/><text x="${L-8}" y="${y(v)+4}" text-anchor="end">${say(v)}</text>`)}
 ${at.map((i,k)=>html`<text x="${x(i)}" y="${h-4}" text-anchor="${n===1?'middle':k===0?'start':i===n-1?'end':'middle'}">${day(i)}</text>`)}
 ${b.series.map(s=>html`<path class="line s${pgHue(b,s.name)}" d="${s.values.map((v,i)=>v==null?'':(i&&s.values[i-1]!=null?'L':'M')+x(i)+' '+y(v)).join('')}"/>`).reverse()}
 <path class="hair"/><text class="day" y="11"></text>${b.series.map(s=>html`<circle class="s${pgHue(b,s.name)}" r="4.5"/>`)}</svg>`);
 const svg=box.firstElementChild,card=box.closest('.pg-b'),label=svg.querySelector('.day');let now=n-1;
 const show=(i,held)=>{now=Math.max(0,Math.min(n-1,i));svg.querySelector('.hair').setAttribute('d',held?`M${x(now)} ${T}V${h-B}`:'');label.textContent=held?day(now):'';label.setAttribute('x',Math.max(L+20,Math.min(w-R-20,x(now))));
  svg.querySelectorAll('circle').forEach((c,k)=>{const v=b.series[k].values[now];c.style.display=v==null?'none':'';if(v!=null){c.setAttribute('cx',x(now));c.setAttribute('cy',y(v))}});
  card.querySelectorAll('[data-at]').forEach(e=>{const v=b.series[e.dataset.at].values[now];e.textContent=v==null?'–':pgNum(v,b.unit)})};
 const near=e=>show(Math.round((e.clientX-svg.getBoundingClientRect().left-L)/(w-L-R)*(n-1)),true);
 svg.onpointerdown=svg.onpointermove=near;svg.onpointerleave=svg.onpointercancel=e=>{if(e.pointerType==='mouse')show(n-1)};svg.onfocus=()=>show(now,true);svg.onblur=()=>show(n-1);
 svg.onkeydown=e=>{const d={ArrowLeft:-1,ArrowRight:1}[e.key];if(d){e.preventDefault();show(now+d,true)}};show(n-1)}
