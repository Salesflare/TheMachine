// A lazy part (dashboard_parts.LAZY 'rtmore'), drawn by routines-page.js once lazyIn('rtmore'): a routine that runs when
// something happens (machine/routines/triggers.py): its runs a day and Change when's Runs a day; and Stay in touch's Someone else.
// A trigger routine's runs a day (routine_triggers.cap_of; 0: no limit), and once they are used up today, the messages
// left out since and a way to raise it (Change when, its Runs a day)
const rtCap=r=>{const g=r.trigger;if(!g)return'';if(g.full==null)return html`<p class="rt-cap">${g.cap?t('Up to {} runs a day',g.cap):t('No daily limit')}</p>`;
 return html`<p class="rt-cap rt-full"><span>${g.spent?t('Paused for today: its daily usage budget is used up'):t('Paused for today: {} runs reached',g.cap)}${g.full?' · '+t('{} messages left out',g.full):''}</span>${g.spent?'':html` <button type="button" class="link" data-rt-do="cap">${t('Raise the limit')}</button>`}</p>`};
// Try it: a real run on one past message its test against history found, shown and never kept (routines.try_on)
const rtTryOn=({id,test:x})=>html`<button type="button" class="ghost rt-on" data-rt-on="${x.next}"${x.state==='running'?html` disabled`:''}>${t(!x.on?'Try it on the latest one':x.on.id===x.next?'Try it again':'Try it on the next one')}</button>`;
$('#routines-view').addEventListener('click',e=>{const b=e.target.closest('[data-rt-on]');if(b)rtDo('routine_try',{id:b.closest('[data-rt]').dataset.rt,on:+b.dataset.rtOn},b)});
const rtCapPick=g=>{const caps=[20,50,100,0];if(!caps.includes(g.cap))caps.splice(caps.findIndex(c=>!c||c>g.cap),0,g.cap);
 return html`<label class="rt-cap-pick"><span>${t('Runs a day')}</span><select name="cap">${caps.map(c=>html`<option value="${c}"${c===g.cap?html` selected`:''}>${c?String(c):t('No limit')}</option>`)}</select></label>`};
// Someone else: the same people the server lets in (stay_in_touch.pickable): never Work, a colleague or a teammate's,
// nor someone only seen, as the suggested. The list is filled in place (rtFindPaint), so the field, and a phone's
// keyboard, stay while results come. Enter adds the top one (the one coming, while it looks), Esc closes.
// rtFind: {q, hits, seq, wait (a look still coming), enter, timer}
const rtFindKeep=ppl=>n=>n.kind==='person'&&n.side!=='work'&&!n.colleague&&!n.owner&&!n.seen_only&&!ppl.some(p=>p.id===n.id);
const rtTouchOf=()=>(routinesData?.routines||[]).find(x=>x.template==='touch')?.touch||{};
function rtFindOpen(open){rtFind=open?{q:'',hits:null,seq:0,enter:false}:null;routinesRender();
 if(open){const i=$('#rt-touch-find input');i?.focus({preventScroll:true});rtFindShow()}else $('#routines-view [data-touch-find]')?.focus({preventScroll:true})}
function rtFindPaint(){const ul=$('#rt-touch-hits'),f=rtFind;if(!ul||!f)return;setHTML(ul,f.q.length>=2&&f.hits?pickerFindRows(f.hits,t('No one outside work by that name')):'');rtFindShow()}
// On a phone the keyboard covers the page's lower part and the top bar its top: the field and its results move into
// what is left, the field first when they don't all fit
function rtFindShow(){const box=$('#rt-touch-find'),vv=window.visualViewport;if(!box||!vv)return;const r=box.getBoundingClientRect(),bottom=vv.offsetTop+vv.height-8;
 let top=vv.offsetTop;for(let e=document.elementFromPoint(r.left+r.width/2,top+1);e&&e!==document.body;e=e.parentElement){const p=getComputedStyle(e).position;if(p==='fixed'||p==='sticky'){top=Math.max(top,e.getBoundingClientRect().bottom);break}}
 top+=8;const d=r.top<top?r.top-top:r.bottom>bottom?Math.min(r.bottom-bottom,r.top-top):0;if(d)(rtScroller($('#routines-view'))||window).scrollBy(0,d)}
window.visualViewport?.addEventListener('resize',()=>{if(rtFind)rtFindShow()});
function rtFindType(q){const f=rtFind;if(!f)return;f.q=q.trim();clearTimeout(f.timer);f.seq++;f.enter=false;if(f.q.length<2){f.hits=null;f.wait=false;rtFindPaint();return}
 f.wait=true;f.timer=setTimeout(async()=>{const seq=f.seq,want=f.q;let hits=[];try{hits=await pickerFind(want,rtFindKeep(rtTouchOf().people||[]))}catch(e){if(seq===f.seq)errCaught(e)}
  if(rtFind!==f||seq!==f.seq)return;f.hits=hits;f.wait=false;rtFindPaint();if(f.enter){f.enter=false;rtFindPick(0)}},200)}
function rtFindPick(i){const h=rtFind?.hits?.[i],b=$(`#rt-touch-hits [data-hit="${i}"]`);if(!h||!b)return;rtTouchSet({add:h.id},b).then(ok=>{if(ok)$('#routines-view [data-touch-find]')?.focus({preventScroll:true})})}
$('#routines-view').addEventListener('input',e=>{if(e.target.closest('#rt-touch-find'))rtFindType(e.target.value)});
$('#routines-view').addEventListener('keydown',e=>{if(!e.target.closest('#rt-touch-find')||e.isComposing||e.keyCode===229)return;
 if(e.key==='Escape'){e.preventDefault();e.stopPropagation();rtFindOpen(false);return}
 if(e.key!=='Enter')return;e.preventDefault();const f=rtFind;if(!f||f.q.length<2)return;if(f.wait)f.enter=true;else rtFindPick(0)});
// What Spam cleanup moved to spam by itself (machine/routines/spam_auto.py), newest first: tap one to read it, without its images from
// the web, as on the to-do; Not spam puts it back in the inbox, and its sender is never moved again
const rtMoved=r=>html`<details class="rt-earlier rt-moved"><summary>${t('Moved to spam')} · ${r.moved.filter(x=>!x.back).length}</summary><ul>${r.moved.map(x=>html`<li><button type="button" class="rt-moved-what" data-rt-moved="${x.event}"><b translate="no">${x.from}</b><span translate="no">${x.title}</span><small>${x.why} · ${localeDate(x.at,DL,{day:'numeric',month:'short'})}</small></button>${x.back?html`<span class="rt-moved-back">${t('In your inbox')}</span>`:html`<button type="button" class="ghost" data-rt-notspam="${x.event}">${t('Not spam')}</button>`}</li>`)}</ul></details>`;
$('#routines-view').addEventListener('click',e=>{const o=e.target.closest('[data-rt-moved]'),b=e.target.closest('[data-rt-notspam]');
 if(o)openEvent(+o.dataset.rtMoved,o.querySelector('span').textContent||o.querySelector('b').textContent,{local:true,read:o.parentNode.querySelector('[data-rt-notspam]')?'spam':true});
 else if(b)rtDo('spam_back',{event:+b.dataset.rtNotspam},b,t('Back in your inbox'))});
// The same in the mail opened from there, its main button (emailOpen)
$('#email-content').addEventListener('click',async e=>{const b=e.target.closest('[data-rt-notspam]');if(b&&await rtDo('spam_back',{event:+b.dataset.rtNotspam},b))$('#email-dialog').close(),toast(t('Back in your inbox'))});
