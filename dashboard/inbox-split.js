// A lazy part (dashboard_parts.LAZY 'ibsplit'): the Inbox on a wide screen as a mail or chat app's, the list on the
// left and the open conversation on the right, each scrolling by itself (inbox-split.css). The right is the reply
// window (openReply: the conversation over its box, a chat's or a mail's) or, where nothing can answer, the message
// viewer, shown in place instead of over the page; opened from anywhere else they stay windows. A narrower screen
// keeps the list, and a phone the pushed screen (events-pushed.js).
// - Up and Down (or j and k) move to the next conversation and open it, Enter goes to the box (an email's Reply while its thread is read), Escape back to the list;
//   nothing is taken while typing.
// - The address names the open conversation (#conversations/<message>): a reload opens it again, Back goes to the
//   one before. A tap adds a step, a key moves it.
// - What's typed stays with its conversation (todos-kept.js, as replyBox keeps it).
// - New messages come into the list every half minute; the open one stays marked and the list where it was.
const IB_WIDE=matchMedia('(min-width:900px)'),IB_DIALOGS=['#send-dialog','#email-dialog'];
let ibSel='',ibWant=null,ibOn=false,ibFocus=null;
const ibItems=()=>[...document.querySelectorAll(`${IB_IN.list} ${IB_IN.item}`)],ibOf=el=>el?.closest(`${IB_IN.item}`),ibKeyOf=el=>el?.dataset.ibThread||el?.querySelector('[data-ib-event]')?.dataset.ibEvent||'';
const ibHash=()=>+(/^#conversations\/(\d+)$/.exec(location.hash)?.[1]||0);
function ibMark(){if(ibSel.startsWith('e:')){const it=ibOf(document.querySelector(`${IB_IN.list} [data-ib-event="${ibSel.slice(2)}"]`));if(it)ibSel=ibKeyOf(it)}  // opened before its row was drawn
 for(const el of ibItems()){const on=!!ibSel&&ibKeyOf(el)===ibSel;el.classList.toggle('ib-sel',on);el.querySelector(`${IB_IN.row}`)?.toggleAttribute('aria-current',on)}}
// a window moved into the pane, shown there as part of the page; moved back before it opens as a window again
function ibPut(d){if(d.parentNode!==$('#ib-pane')){d.ibHome??=[d.parentNode,d.nextSibling];$('#ib-pane').append(d)}d.classList.add('ib-in')}
function ibPark(d){if(!d.ibHome)return;d.classList.remove('ib-in');if(d.open)d.close();const [p,n]=d.ibHome;p.insertBefore(d,n?.parentNode===p?n:null);d.ibHome=null}
for(const s of IB_DIALOGS){const d=$(s);
 d.showModal=function(){if(ibWant?.[0]===this&&Date.now()-ibWant[1]<15000){ibWant=null;ibPut(this);HTMLDialogElement.prototype.show.call(this);const f=ibFocus;ibFocus=null;  // the keys stay with the list, not the box it focuses
  if(f)requestAnimationFrame(()=>{if(f.isConnected&&document.activeElement?.closest('#ib-pane'))f.focus({preventScroll:true})});return}
  const was=ibOn&&this.ibHome;ibPark(this);HTMLDialogElement.prototype.showModal.call(this);
  if(was)this.addEventListener('close',()=>{if(ibOn&&ibHash())ibOpen(ibHash(),0)},{once:true})};  // the pane's comes back after
 d.addEventListener('close',()=>{if(ibWant||d.open||!d.classList.contains('ib-in')||IB_DIALOGS.some(x=>$(x)!==d&&$(x).open&&$(x).classList.contains('ib-in')))return;
  ibSel='';ibMark();if(ibHash())history.replaceState(history.state,'',location.pathname+location.search+'#conversations')})}
// id: the newest message of the row; step: 1 a tap (a step in history), 0 a key or Back (none)
function ibOpen(id,step){const row=id&&document.querySelector(`${IB_IN.list} [data-ib-event="${id}"]`),item=ibOf(row);
 if(!id){ibSel='';ibMark();for(const s of IB_DIALOGS)if($(s).classList.contains('ib-in')&&$(s).open)$(s).close();return}
 ibSel=item?ibKeyOf(item):'e:'+id;ibMark();item?.scrollIntoView({block:'nearest'});
 const h='#conversations/'+id;if(location.hash!==h)history[step?'pushState':'replaceState'](null,'',location.pathname+location.search+h);
 const reply=!item||item.querySelector('[data-ib-reply]');ibWant=[$(reply?'#send-dialog':'#email-dialog'),Date.now()];
 const go=()=>{if(ibHash()!==+id)return;if(reply)lazyRun('replywin',()=>openReply(+id));else{openEvent(String(id),row.querySelector(`${IB_IN.what}`)?.textContent.trim()||'');ibWant=null}},  // shown, or there already
  open=IB_DIALOGS.map($).filter(d=>d.open&&d.classList.contains('ib-in'));
 // the one on the right closes first: its close event comes a moment later, and would tidy away the next one's box
 if(!open.length)return go();let n=open.length;for(const d of open){d.addEventListener('close',()=>--n||go(),{once:true});d.close()}}
// on when the Inbox is on screen and wide enough; off, the windows go back to being windows
function ibSplit(){const v=$('#conversations'),on=IB_WIDE.matches&&!v.hidden&&!!$(`${IB_IN.list}`);
 if(on&&!$('#ib-pane'))v.append(make('div',{id:'ib-pane'},make('p',{class:'ib-empty'},t('Pick a conversation'))));
 if(on)v.style.setProperty('--ib-top',Math.max(0,v.getBoundingClientRect().top+scrollY)+'px');
 if(on===ibOn)return;ibOn=on;v.classList.toggle('ib-split',on);document.body.classList.toggle('ib-wide',on);
 if(on){const id=ibHash();if(id)ibOpen(id,0)}else for(const s of IB_DIALOGS)ibPark($(s))}
IB_WIDE.addEventListener('change',ibSplit);addEventListener('resize',()=>ibOn&&ibSplit());
new MutationObserver(ibSplit).observe($('#conversations'),{attributes:true,attributeFilter:['hidden']});
new MutationObserver(()=>{if(ibOn){ibSplit();ibMark()}}).observe($('#conversations'),{childList:true,subtree:true});  // rows drawn: marked, the height kept
addEventListener('popstate',()=>{if(ibOn&&!$('#conversations').hidden)ibOpen(ibHash(),0)});
// a tap on a row or its Reply opens it on the right
addEventListener('click',e=>{if(!ibOn)return;const b=e.target.closest(`${IB_IN.list} [data-ib-event],${IB_IN.list} [data-ib-reply]`);if(!b)return;
 e.stopPropagation();const row=ibOf(b).querySelector('[data-ib-event]');ibFocus=ibOf(b).querySelector(`${IB_IN.row}`);ibOpen(+row.dataset.ibEvent,1)},true);
addEventListener('keydown',e=>{if(!ibOn||$('#conversations').hidden||document.querySelector('dialog:modal')||e.ctrlKey||e.metaKey||e.altKey)return;
 const typing=e.target.closest?.('input,textarea,select,[contenteditable]'),items=ibItems(),at=items.findIndex(x=>x.classList.contains('ib-sel'));
 if(e.key==='Escape'){const row=items[at]?.querySelector(`${IB_IN.row}`)||items[0]?.querySelector(`${IB_IN.row}`);if(row&&e.target.closest?.('#ib-pane')){e.preventDefault();e.stopPropagation();row.focus()}return}
 if(typing)return;
 const step={ArrowDown:1,j:1,ArrowUp:-1,k:-1}[e.key];
 if(step){const f=items.indexOf(ibOf(e.target)),from=f<0?at:f,next=items[from<0?0:Math.min(items.length-1,Math.max(0,from+step))];if(!next)return;e.preventDefault();e.stopPropagation();
  (ibFocus=next.querySelector(`${IB_IN.row}`)).focus();ibOpen(+next.querySelector('[data-ib-event]').dataset.ibEvent,0);return}
 if(e.key==='Enter'&&at>=0&&(e.target.closest?.(`${IB_IN.list}`)||e.target===document.body)){
  const box=[...document.querySelectorAll('#ib-pane #send-body,#ib-pane #send-rich-body,#ib-pane [data-reply]')].find(x=>x.offsetParent);if(box){e.preventDefault();e.stopPropagation();box.focus()}}},true);
// New messages: the first page again, merged in front; the rows in view stay where they are
setInterval(async()=>{if(!ibOn||document.hidden)return;const key=ibKey(),p=pagers.get(key),rows=$(`${IB_IN.list} .pager-rows`);if(!p||p.busy||!rows)return;
 let r;try{r=await ibLoad('0')}catch{return}if(ibKey()!==key||!ibOn)return;
 const k=x=>x.thread||x.id,fresh=new Set(r.items.map(k)),items=[...r.items,...p.items.filter(x=>!fresh.has(k(x)))];
 if(JSON.stringify(items.slice(0,r.items.length))===JSON.stringify(p.items.slice(0,r.items.length)))return;
 const box=$(`${IB_IN.list}`),top=box.getBoundingClientRect().top,anchor=ibItems().find(x=>x.getBoundingClientRect().bottom>top),was=anchor&&[ibKeyOf(anchor),anchor.getBoundingClientRect().top];
 p.items=items;p.html=html`${items.map(x=>p.row(x))}`;setHTML(rows,p.html);ibMark();
 const now=was&&ibItems().find(x=>ibKeyOf(x)===was[0]);if(now)box.scrollTop+=now.getBoundingClientRect().top-was[1]},30000);
