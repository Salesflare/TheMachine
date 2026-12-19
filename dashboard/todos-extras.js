// The extras over the to-dos, when more than XR_MAX of them show at once: one row that names them, those that need the
// owner most first, on two lines at most (one on a computer when they fit). A press on a name shows that one; All, with
// how many there are, at the right end of the last line, shows them all, also those whose name didn't fit (Show less
// folds them again). Three or fewer show as they are. An extra is something nice to know or to do once: a milestone, an
// offer, Just done, the digest, the setup steps. What went wrong never folds: the notices (a limit, Needs you, offline),
// connecting a first mailbox, a first look that runs, follow-ups going out. An extra about a limit that stopped work
// keeps its amber dot in the row.
// A lazy part (dashboard_parts.LAZY 'extras', fetched with the page: LAZY_EARLY), so the first drawing already has the
// row. Nothing else knows of it: it follows #inbox as that is drawn, before the next paint. The extras stay where they
// are drawn, so each works as it does alone; data-extras on #inbox ("row" and the one shown, or "all") names the ones
// shown, and todos-extras.css hides the rest.
// Once the row is there it stays until none is left or the page opens again: closing one of four would otherwise open
// the three others over the to-dos.
const XR_MAX=3,xrSvg=d=>raw(`<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`),xrBox=make('div',{class:'xr-row',role:'group','aria-label':t('More')}),xrDown=xrSvg('<path d="M5 9l7 7 7-7"/>');
// In the order they come in the row: an email left unsent, notifications, setup, then as they are drawn; a limit that
// stopped work comes second (xrSync).
// [its name in data-extras, what finds it, its icon, its words in the row, whether it's about something that stopped]. Two are
// found by a button in them (xrSync goes up to the extra itself): older browsers have no :has() in scripts
const XR_KINDS=[
 ['kept','#suggestions>div>p>[data-kept-go]','<rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4 7.5 8 6 8-6"/>',e=>t(['{} unsent email','{} unsent emails'],e.children.length)],
 ['nudge','#device-nudge:not([hidden])','<path d="M6.5 16.5V11a5.5 5.5 0 0 1 11 0v5.5l1.5 2H5z"/><path d="M10.2 20.5a2 2 0 0 0 3.6 0"/>',()=>t('Notifications')],
 ['setup','#setup-card:not([hidden],[class*=sf-],.sk-setup)','<circle cx="12" cy="12" r="8" stroke-dasharray="3 3.3"/>',()=>{const shut=new Set(state.setup_card?.dismissed||[]);
  return t(['{} step left','{} steps left'],setupRows(true).filter(r=>!r.done&&!shut.has(r.id)).slice(0,SETUP_MAX).length)}],
 ['milestone','#suggestions>#milestone','<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',()=>t('{} done',(+state.done_milestone?.count||0).toLocaleString(DL))],
 ['offer','#suggestions>.repeat-offer','<path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3M18 3v4h-4M6 21v-4h4"/>',()=>state.recurring_offer?t('Repeat'):state.routine_offer?.key==='spam'?t('Spam cleanup'):state.routine_offer?.key==='revisit'?t('What changed?'):t('Newsletter cleanup')],
 ['reset','[data-reset-nudge-x]','<path d="M19 12a7 7 0 1 1-2.1-5"/><path d="M19.5 4v4h-4"/>',()=>state.reset_nudge?.setup?t('Turn on resets'):t('Use a reset'),()=>state.reset_nudge?.reached],
 ['just','#section-just-done','<path d="M5 12.5l4.5 4.5L19 7.5"/>',e=>{const n=+e.querySelector('.count')?.textContent;return t('Just done')+(n>1?' · '+n:'')}],
 ['digest','#suggestions>.ad-entry','<path d="M6 4h12v16H6zM9 9h6M9 13h6"/>',()=>t('Digest')],
 ['look','#suggestions>.first-look-note','<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>',()=>t('First look')]];
// the row is there; the extra it shows, or 'all'. A stopped one comes right after an unsent email (the found ones' third)
let xrOn=false,xrOpen='',xrDrawn='',xrLinked;
function xrSync(){const box=$('#inbox'),away=box.hidden||document.body.classList.contains('chat-open')||!state?.suggestions,found=away?[]:XR_KINDS.map((k,i)=>[k,$(k[1])?.closest('#suggestions>*,[id]'),k[4]?.()?.5:i]).filter(([,e])=>e).sort((a,b)=>a[2]-b[2]);
 // what has the focus as the row comes stays in sight
 if(found.length>XR_MAX&&!xrOn){xrOn=true;
  xrOpen=found.find(([,e])=>e.contains(document.activeElement))?.[0][0]||''}
 else if(!found.length&&!away)xrOn=false;
 const on=xrOn&&found.length,all=xrOpen==='all';
 // a link to a to-do in Just done shows it
 if(on&&!all&&linkedCardId&&xrLinked!==linkedCardId){xrLinked=linkedCardId;if($(`#section-just-done~#task-${CSS.escape(linkedCardId)}`)&&!$(`.section-head~.section-head~#task-${CSS.escape(linkedCardId)}`))xrOpen='just'}
 if(on&&!all&&xrOpen&&!found.some(([k])=>k[0]===xrOpen))xrOpen='';
 box.dataset.extras=on?all?'all':'row '+xrOpen:'';
 const h=!on?'':all?html`<button type="button" class="xr-all" data-extra="" aria-expanded="true">${t('Show less')}${xrDown}</button>`.s
  :html`${found.map(([[name,,icon,words,stopped],e])=>html`<button type="button" class="xr${stopped?.()?html` xr-stopped`:''}" data-extra="${name}" aria-expanded="${xrOpen===name}">${xrSvg(icon)}<span>${words(e)}</span></button>`)}<button type="button" class="xr-all" data-extra="all" aria-expanded="false">${t('All')}&nbsp;${found.length}${xrDown}</button>`.s;
 if(!on)xrBox.remove();else if(!xrBox.parentNode)box.prepend(xrBox);
 if(h!==xrDrawn){const had=xrBox.contains(document.activeElement)&&document.activeElement.dataset.extra;xrDrawn=h;setHTML(xrBox,raw(h));xrFit();
  if(had!==false)(xrBox.querySelector(`[data-extra="${had}"]:not([hidden])`)||xrBox.querySelector('.xr-all'))?.focus({preventScroll:true})}
 // the loading outline keeps no place for a card that will be folded (setupShape)
 if(on)try{localStorage.setItem('skeleton-setup','')}catch{}}
// The names in their order as long as All stays on the second line at most, and the open one; the rest wait under All. A
// stopped one comes second, so it keeps its dot in sight. Again when the row's size changes: a narrower page, the fonts come
function xrFit(){const all=xrBox.lastChild,names=xrBox.querySelectorAll('.xr');let full;for(const n of names)n.hidden=n.dataset.extra!==xrOpen;
 for(const n of names)if(n.hidden&&!full)n.hidden=full=(n.hidden=0,all.offsetTop-xrBox.offsetTop>2*all.offsetHeight)}
new ResizeObserver(()=>requestAnimationFrame(xrFit)).observe(xrBox);
xrBox.onclick=e=>{const k=e.target.closest('[data-extra]')?.dataset.extra;if(k!=null){xrOpen=k===xrOpen?'':k;xrSync()}};
{const seen=new MutationObserver(xrSync);seen.observe($('#inbox'),{attributes:true,attributeFilter:['hidden'],childList:true,subtree:true});seen.observe(document.body,{attributes:true,attributeFilter:['class','data-lang']})}
xrSync();
