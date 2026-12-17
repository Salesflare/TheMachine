const IB_SHOW=[['inbox','Inbox'],['me','To do'],['them','Waiting'],['snoozed','Snoozed'],['done','Done'],['all','All']];
function ibMount(v){v.classList.add('ib-mounted');setHTML(v,html`<h2 class="page-title" id="ib-head">${t('Inbox')}</h2><div class="ib-bar" id="ib-bar"></div><div id="ib-list"></div>`)}
function ibBar(){const bar=$('#ib-bar'),a=document.activeElement,had=a.closest('#ib-bar .scope-filter')&&(a.dataset.ibShow||1),f=ib.fold|=0,n=Math.max(1,3-f),more=IB_SHOW.slice(n),on=more.find(([id])=>id===ib.show),
 count=id=>['me','them','snoozed'].includes(id)?html` <small data-ib-count="${id}">${ib.counts?.[id]??''}</small>`:'',
 chip=([id,label])=>html`<button type="button" data-ib-show="${id}" aria-pressed="${ib.show===id}">${t(label)}${count(id)}</button>`;
 $('#conversations').classList.add('ib-action-list');setHTML(bar,html`<div class="scope-filter" role="group" aria-label="${t('Show')}">${IB_SHOW.slice(0,n).map(chip)}<details class="fact-menu ib-more"><summary aria-haspopup="menu"${on?html` class="ib-on">${t(on[1])}${f<3?count(on[0]):''} <span aria-hidden="true">▾</span>`:html` aria-label="${t('More')}" title="${t('More')}">${DOTS}`}</summary><div class="fact-menu-list" role="menu" aria-label="${t('More')}">${more.map(([id,label])=>html`<button type="button" role="menuitemradio" aria-checked="${ib.show===id}" data-ib-show="${id}">${t(label)}${count(id)}</button>`)}</div></details></div><div class="ib-tools">${ib.channels.length>1?html`<select class="ib-channel" aria-label="${t('Channel')}"><option value="">${t('All channels')}</option>${ib.channels.map(([v,name])=>html`<option value="${v}"${ib.channel===v?html` selected`:''}>${name}</option>`)}</select>`:''}<button type="button" class="ib-search-toggle" aria-label="${t('Search conversations')}" aria-expanded="${!!self.ibSearching?.()}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.2 15.2 4.8 4.8"/></svg></button></div>`);
 const row=bar.firstChild;if(f<3&&row.scrollWidth>row.clientWidth){ib.fold++;return ibBar()}
 if(had)(row.querySelector(`:scope>[data-ib-show="${had}"]`)||row.querySelector('summary')).focus();for(const e of [$('#conversations'),...row.children])ibSized.observe(e)}
// A narrower or wider page tries again from the start (not the bar's width: side by side, it has no box of its own), and
// so does a count that grew past the row. A scrollbar's width alone (a dialog over the page hides it) keeps the row as
// it is while it fits: folding and unfolding there changed its height and moved the list under it.
const ibSized=new ResizeObserver(()=>{const w=$('#conversations').clientWidth,row=$('#ib-bar')?.firstChild;
 if(w&&row&&(!(Math.abs(w-ib.w)<=20)||ib.fold<3&&row.scrollWidth>row.clientWidth)){ib.w=w;ib.fold=0;ibBar()}});
document.addEventListener('keydown',e=>{if(e.target.closest?.('.ib-more'))self.ibViewKey?.(e)},true);
document.addEventListener('change',e=>{if(e.target.matches('#conversations .ib-channel'))ibPick('channel',e.target.value)});
document.addEventListener('click',e=>{const chip=e.target.closest('#conversations [data-ib-show]');for(const d of document.querySelectorAll('.ib-more[open]'))if(!d.contains(e.target)||chip)d.open=false;
 if(e.target.closest('.ib-search-toggle'))lazyRun('ibsearch',()=>ibSearchToggle());
 if(chip)ibPick('show',chip.dataset.ibShow)});
