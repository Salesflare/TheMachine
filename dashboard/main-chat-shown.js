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
 return html`<div class="rw-chart" style="--rw-step:${step}" role="list" aria-label="${p.name}">${rows.map((r,i)=>html`<div role="listitem" class="${says.has(i)?'says '+says.get(i):i>rows.length-3?'end':''}"><button type="button" ${r.event?raw(`data-rw-open="${+r.event}"`):'disabled'} aria-label="${t('{}: {}',r.name,r.cells[0])}"><span class="rw-plot"><i style="height:${Math.max(1,Math.abs(r.value)/of*100).toFixed(1)}%;bottom:${((Math.min(0,r.value)-low)/of*100).toFixed(1)}%"></i><b style="bottom:${(up(r.value)*100).toFixed(1)}%">${r.cells[0]}</b></span><span class="rw-when${(i-first)%step?' off':''}">${name(r)}</span>${p.years?html`<span class="rw-year">${r.year&&!years.some(y=>y>i&&(y-i)*slot<36)?r.year:''}</span>`:''}</button></div>`)}</div>`}
const shownPeriod=p=>html`<select class="rw-span" aria-label="${t('Period')}">${p.spans.map(([n,label])=>html`<option value="${n}" ${n===p.span?'selected':''}>${label}</option>`)}</select>`;
const shownQuote=q=>html`<q>${q[0]}<mark>${q[1]}</mark>${q[2]}</q>`;
const shownMarks=m=>html`<span class="rw-marks">${m.map(([how,text])=>how==='-'?html`<del><span class="rw-sr">${t('Removed')}: </span>${text}</del>`:how==='+'?html`<ins><span class="rw-sr">${t('Added')}: </span>${text}</ins>`:text)}</span>`;
