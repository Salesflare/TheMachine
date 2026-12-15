// A lazy part (dashboard_parts.LAZY 'ibviews', loaded with 'ibactions'): the Inbox's row of views.
// Inbox, To do and Waiting are chips; the other views sit behind a ⋯ pill, a menu (a fact-menu, as a card's or a
// person's ⋯). A row still too short tries Waiting there too, then the channel on a line of its own, then both, then
// To do there too, and last the pill without its count (ib.fold).
// The pill names the view picked from it.
const IB_SHOW=[['inbox','Inbox'],['me','To do'],['them','Waiting'],['snoozed','Snoozed'],['done','Done'],['all','All']];
function ibBar(){const bar=$('#ib-bar'),a=document.activeElement,had=bar.contains(a)&&!a.matches('select')&&(a.dataset.ibShow||1),f=ib.fold|=0,n=[3,2,3,2,1,1][f],more=IB_SHOW.slice(n),on=more.find(([id])=>id===ib.show),
 count=id=>['me','them','snoozed'].includes(id)?html` <small data-ib-count="${id}">${ib.counts?.[id]??''}</small>`:'',
 chip=([id,label])=>html`<button type="button" data-ib-show="${id}" aria-pressed="${ib.show===id}">${t(label)}${count(id)}</button>`;
 $('#conversations').classList.add('ib-action-list');bar.classList.toggle('ib-wrap',f>1);setHTML(bar,html`<div class="scope-filter" role="group" aria-label="${t('Show')}">${IB_SHOW.slice(0,n).map(chip)}<details class="fact-menu ib-more"><summary aria-haspopup="menu"${on?html` class="ib-on">${t(on[1])}${f<5?count(on[0]):''} <span aria-hidden="true">▾</span>`:html` aria-label="${t('More')}" title="${t('More')}">${DOTS}`}</summary><div class="fact-menu-list" role="menu" aria-label="${t('More')}">${more.map(([id,label])=>html`<button type="button" role="menuitemradio" aria-checked="${ib.show===id}" data-ib-show="${id}">${t(label)}${count(id)}</button>`)}</div></details></div>${ib.channels.length>1?html`<select class="ib-channel" aria-label="${t('Channel')}"><option value="">${t('All channels')}</option>${ib.channels.map(([v,name])=>html`<option value="${v}"${ib.channel===v?html` selected`:''}>${name}</option>`)}</select>`:''}`);
 const row=bar.firstChild;if(f<5&&row.scrollWidth>row.clientWidth){ib.fold++;return ibBar()}
 if(had)(row.querySelector(`:scope>[data-ib-show="${had}"]`)||row.querySelector('summary')).focus();for(const e of [$('#conversations'),...row.children])ibSized.observe(e)}
// A narrower or wider page tries again from the start (not the bar's width: side by side, it has no box of its own), and
// so does a count that grew past the row. A scrollbar's width alone (a dialog over the page hides it) keeps the row as
// it is while it fits: folding and unfolding there changed its height and moved the list under it.
const ibSized=new ResizeObserver(()=>{const w=$('#conversations').clientWidth,row=$('#ib-bar')?.firstChild;
 if(w&&row&&(!(Math.abs(w-ib.w)<=20)||ib.fold<5&&row.scrollWidth>row.clientWidth)){ib.w=w;ib.fold=0;ibBar()}});
// The menu by keyboard: arrows (on the pill too, which opens it), Home and End; Escape, Tab or a click outside closes it
// and Escape gives the pill its focus back. Opened, the picked view (or the first) has the focus. Before the list's own
// arrows (inbox-split.js, which loads after this part).
document.addEventListener('toggle',e=>{const d=e.target;if(d.matches?.('.ib-more')&&d.open)(d.querySelector('[aria-checked=true]')||d.querySelector('[role=menuitemradio]')).focus()},true);
addEventListener('keydown',e=>{const d=e.target.closest?.('.ib-more');if(!d)return;const k=e.key,s=d.firstChild;
 if(k==='Escape'||k==='Tab'){if(d.open){if(k==='Escape'){e.preventDefault();e.stopImmediatePropagation()}d.open=false;if(k==='Escape')s.focus()}return}
 const items=[...d.querySelectorAll('[role=menuitemradio]')],i=items.indexOf(e.target),to={ArrowDown:i+1,ArrowUp:i<0?-1:i-1,Home:0,End:-1}[k];
 if(to==null)return;e.preventDefault();e.stopImmediatePropagation();if(!d.open){d.open=true;if(k!=='ArrowUp')return}items.at(to%items.length).focus()},true);
document.addEventListener('change',e=>{if(e.target.matches('#conversations .ib-channel'))ibPick('channel',e.target.value)});
document.addEventListener('click',e=>{const chip=e.target.closest('#conversations [data-ib-show]');for(const d of document.querySelectorAll('.ib-more[open]'))if(!d.contains(e.target)||chip)d.open=false;
 if(chip)ibPick('show',chip.dataset.ibShow)});
