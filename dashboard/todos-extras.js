// The extras over the to-dos, when more than XR_MAX of them show at once: one row that names each. A press on a name shows
// that one, All shows them all (Show less folds them again). Three or fewer show as they are. An extra is something nice to
// know or to do once: a milestone, an offer, Just done, the digest, the setup steps. What went wrong never folds: the
// notices (a limit, Needs you, offline), connecting a first mailbox, a first look that runs, follow-ups going out. An
// extra about a limit that stopped work keeps its amber dot in the row.
// A lazy part (dashboard_parts.LAZY 'extras', fetched with the page: LAZY_EARLY), so the first drawing already has the
// row. Nothing else knows of it: it follows #inbox as that is drawn, before the next paint. The extras stay where they
// are drawn, so each works as it does alone; data-extras on #inbox names the ones shown, and todos-extras.css hides the rest.
// Once the row is there it stays until none is left or the page opens again: closing one of four would otherwise open
// the three others over the to-dos.
const XR_MAX=3,xrSvg=d=>raw(`<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`),xrBox=make('div',{class:'extras',role:'group','aria-label':t('More')});
// [its name in data-extras, what finds it, its icon, its words in the row, whether it's about something that stopped]
const XR_KINDS=[
 ['nudge','#device-nudge:not([hidden])','<path d="M6.5 16.500V11a5.5 5.5 0 0 1 11 0v5.500l1.5 2H5z"/><path d="M10.2 20.500a2 2 0 0 0 3.6 0"/>',()=>t('Notifications')],
 ['setup','#setup-card:not([hidden],.mail-first,.sk-setup)','<circle cx="12" cy="12" r="8" stroke-dasharray="3 3.3"/>',()=>{const shut=new Set(state.setup_card?.dismissed||[]);
  return t(['{} step left','{} steps left'],setupRows(true).filter(r=>!r.done&&!shut.has(r.id)).slice(0,SETUP_MAX).length)}],
 ['milestone','#suggestions>.ms-card','<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.400l1.2-6L3.4 9.300l6-.7z"/>',()=>t('{} done',(+state.done_milestone?.count||0).toLocaleString(DL))],
 ['offer','#suggestions>.repeat-offer','<path d="M4 12a8 8 0 0 1 14-5.300M20 12a8 8 0 0 1-14 5.300M18 3v4h-4M6 21v-4h4"/>',()=>state.recurring_offer?t('Repeat'):state.routine_offer?.key==='spam'?t('Spam cleanup'):t('Newsletter cleanup')],
 ['kept','#suggestions>.kept-rows','<rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4 7.5 8 6 8-6"/>',e=>t(['{} unsent email','{} unsent emails'],e.children.length)],
 ['reset','#suggestions>.reset-nudge','<path d="M19 12a7 7 0 1 1-2.1-5"/><path d="M19.5 4v4h-4"/>',()=>state.reset_nudge?.setup?t('Turn on resets'):t('Use a reset'),()=>state.reset_nudge?.reached],
 ['just','#section-just-done','<path d="M5 12.500l4.5 4.500L19 7.5"/>',e=>{const n=+e.querySelector('.count')?.textContent;return t('Just done')+(n>1?' · '+n:'')}],
 ['digest','#suggestions>.ad-entry','<path d="M6 4h12v16H6zM9 9h6M9 13h6"/>',()=>t('Digest')],
 ['look','#suggestions>.first-look-note','<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>',()=>t('First look')]];
let xrOn=false,xrOpen='',xrDrawn='';  // the row is there; the extra it shows, or 'all'
function xrSync(){const box=$('#inbox'),found=box.hidden||document.body.classList.contains('chat-open')||!state?.suggestions?[]:XR_KINDS.map(k=>[k,$(k[1])]).filter(([,e])=>e);
 if(found.length>XR_MAX&&!xrOn){xrOn=true;  // what has the focus now stays in sight
  xrOpen=found.find(([,e])=>e.contains(document.activeElement))?.[0][0]||''}
 else if(!found.length&&!box.hidden&&state?.suggestions&&!document.body.classList.contains('chat-open'))xrOn=false;
 const on=xrOn&&found.length>0,all=xrOpen==='all';
 // a link to a to-do in Just done shows it
 if(on&&!all&&linkedCardId&&xrLinked!==linkedCardId){xrLinked=linkedCardId;if($(`#section-just-done~#task-${CSS.escape(linkedCardId)}`)&&!$(`.section-head~.section-head~#task-${CSS.escape(linkedCardId)}`))xrOpen='just'}
 if(on&&!all&&xrOpen&&!found.some(([k])=>k[0]===xrOpen))xrOpen='';
 const show=on?all?'all':'row '+xrOpen:'';if((box.dataset.extras||'')!==show){if(show)box.dataset.extras=show;else delete box.dataset.extras}
 const h=!on?'':all?html`<button type="button" class="xr-all" data-extra="" aria-expanded="true">${t('Show less')}${xrSvg('<path d="M5 15l7-7 7 7"/>')}</button>`.s
  :html`${found.map(([[name,,icon,words,stopped],e])=>html`<button type="button" class="xr${stopped?.()?html` xr-stopped`:''}" data-extra="${name}" aria-expanded="${xrOpen===name}">${xrSvg(icon)}<span>${words(e)}</span></button>`)}<button type="button" class="xr-all" data-extra="all" aria-expanded="false">${t('All')}${xrSvg('<path d="M5 9l7 7 7-7"/>')}</button>`.s;
 if(h!==xrDrawn){const had=xrBox.contains(document.activeElement)&&document.activeElement.dataset.extra;xrDrawn=h;setHTML(xrBox,raw(h));
  if(had!==false)(xrBox.querySelector(`[data-extra="${had}"]`)||xrBox.querySelector('.xr-all'))?.focus({preventScroll:true})}
 if(on&&xrBox.parentNode!==box)box.prepend(xrBox);else if(!on)xrBox.remove();
 // the loading outline keeps no place for a card that will be folded (setupShape)
 if(on)try{localStorage.setItem('skeleton-setup','')}catch{}}
let xrLinked=null;
xrBox.addEventListener('click',e=>{const b=e.target.closest('[data-extra]');if(!b)return;const k=b.dataset.extra;xrOpen=k===xrOpen?'':k;xrSync()});
{const seen=new MutationObserver(xrSync);seen.observe($('#inbox'),{attributes:true,attributeFilter:['hidden'],childList:true,subtree:true});seen.observe(document.body,{attributes:true,attributeFilter:['class','data-lang']})}
xrSync();
