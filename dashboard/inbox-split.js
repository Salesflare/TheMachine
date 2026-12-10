// A lazy part (dashboard_parts.LAZY 'ibsplit'): the Inbox on a wide screen as a mail or chat app's, the list on the
// left and the open conversation on the right, each scrolling by itself (inbox-split.css). The right is the reply
// window (openReply: the conversation over its box, a chat's or a mail's) or, where nothing can answer, the message
// viewer with a line saying why (ibOpenRow, inbox-view.js), shown in place instead of over the page; opened from
// anywhere else they stay windows. A narrower screen keeps the list, and a phone the pushed screen (events-pushed.js).
// - Up and Down (or j and k) move to the next conversation and open it, Enter goes to the box (an email's Reply while its thread is read), Escape back to the list;
//   nothing is taken while typing, and an open ⋮ menu keeps its own Escape (the nearest of the menu and the pane: the
//   pane has an id, the menu none).
// - The address names the open conversation (#conversations/<message>): a reload opens it again, Back goes to the
//   one before. A tap adds a step, a key moves it.
// - What's typed stays with its conversation (todos-kept.js, as replyBox keeps it).
// - New messages come into the list on their own (inbox-fresh.js); the open one stays marked.
const IB_WIDE=matchMedia('(min-width:900px)'),IB_DIALOGS=['#send-dialog','#email-dialog'];
// ibId: the message the right was last opened on
let ibSel='',ibWant=null,ibOn=false,ibFocus=null,ibId;
const ibItems=()=>[...document.querySelectorAll(`${IB_IN.list} ${IB_IN.item}`)],ibOf=el=>el?.closest(IB_IN.item),ibKeyOf=el=>el?.dataset.ibThread||el?.querySelector('[data-ib-event]')?.dataset.ibEvent||'';
const ibShown=()=>[...document.querySelectorAll('.ib-in[open]')],ibHash=()=>+(/^#conversations\/(\d+)$/.exec(location.hash)?.[1]||0);
// opened before its row was drawn
function ibMark(){if(ibSel.startsWith('e:')){const it=ibOf(document.querySelector(`${IB_IN.list} [data-ib-event="${ibSel.slice(2)}"]`));if(it)ibSel=ibKeyOf(it)}
 for(const el of ibItems()){const on=!!ibSel&&ibKeyOf(el)===ibSel;el.classList.toggle('ib-sel',on);el.querySelector(IB_IN.row)?.toggleAttribute('aria-current',on)}}
// a window moved into the pane, shown there as part of the page; moved back before it opens as a window again
function ibPut(d){if(d.parentNode!==$('#ib-pane')){d.ibHome??=[d.parentNode,d.nextSibling];$('#ib-pane').append(d)}d.classList.add('ib-in')}
function ibPark(d){if(!d.ibHome)return;d.classList.remove('ib-in');if(d.open)d.close();const [p,n]=d.ibHome;p.insertBefore(d,n?.parentNode===p?n:null);d.ibHome=null}
for(const s of IB_DIALOGS){const d=$(s);
 // the keys stay with the list, not the box it focuses
 d.showModal=function(){if(ibWant?.[0]===this&&Date.now()-ibWant[1]<15e3){ibWant=null;ibPut(this);HTMLDialogElement.prototype.show.call(this);const f=ibFocus;ibFocus=null;
  if(f)requestAnimationFrame(()=>{if(f.isConnected&&document.activeElement?.closest('#ib-pane'))f.focus({preventScroll:true})});return}
  const was=ibOn&&this.ibHome;ibPark(this);HTMLDialogElement.prototype.showModal.call(this);
  // the pane's comes back after
  if(was)this.addEventListener('close',()=>{if(ibOn&&ibHash())ibOpen(ibHash(),0)},{once:true})};
 d.addEventListener('close',()=>{if(ibWant||d.open||!d.classList.contains('ib-in')||ibShown().some(x=>x!==d))return;
  ibSel='';ibMark();ibW();if(ibHash())history.replaceState(history.state,'',location.pathname+location.search+'#conversations')})}
// the right while nothing shows there: Pick a conversation, Loading… or why it didn't open (inbox-wait.js)
const ibW=(...a)=>lazyRun('ibwait',()=>ibWait($('#ib-pane>.ib-empty'),...a));
// id: the newest message of the row; step: 1 a tap (a step in history), 0 a key or Back (none)
function ibOpen(id,step){const row=document.querySelector(`${IB_IN.list} [data-ib-event="${id}"]`),item=ibOf(row);
 if(!id){ibSel='';ibMark();ibW();for(const d of ibShown())d.close();return}
 ibSel=item?ibKeyOf(item):'e:'+id;ibMark();item?.scrollIntoView({block:'nearest'});
 // Opened again without a tap (a late Back, the split drawn again) while the address names it and it's open: left as
 // it is, so what's open over it (Conversation info) stays. Closing and opening it again closed that too. So is one
 // still on its way (ibWant names it): Back and the Inbox shown again both open it, and the later window came in over
 // the info opened in between, and closed it. Back to another one opens that one: the address already names it.
 const h='#conversations/'+id;if(location.hash==h){if(!step&&(ibShown()[0]&&ibId==id||ibWant?.[2]==id&&Date.now()-ibWant[1]<15e3))return}else history[step?'pushState':'replaceState'](null,'',location.pathname+location.search+h);
 const reply=!item||item.querySelector('[data-ib-reply]');ibWant=[$(IB_DIALOGS[+!reply]),Date.now(),id];ibW(id,item);
 // shown, or there already (inbox-wait.js). The viewer too shows a moment later (msgRoute loads first): ibWant stays
 // till it does, or it opened as a window over the page
 const go=()=>lazyRun('ibwait',()=>ibGo(id,row,reply)),
  open=ibShown();
 // the one on the right closes first: its close event comes a moment later, and would tidy away the next one's box
 if(!open.length)return go();let n=open.length;for(const d of open){d.addEventListener('close',()=>--n||go(),{once:true});d.close()}}
// on when the Inbox is on screen and wide enough; off, the windows go back to being windows. On, the list has its own
// head, the title, where the page's head was; the page as tall as the window, from under what's above
function ibSplit(){const v=$('#conversations'),on=IB_WIDE.matches&&!v.hidden&&!!$(IB_IN.list);
 if(on&&!$('#ib-pane')){v.prepend(make('h1',{id:'ib-head'},t('Inbox')));v.append(make('div',{id:'ib-pane'},make('div',{class:'ib-empty'},t('Pick a conversation'))));ibW()}
 if(on!==ibOn){ibOn=on;v.classList.toggle('ib-split',on);document.documentElement.classList.toggle('ib-wide',on);
  if(on){const id=ibHash();if(id)ibOpen(id,0)}else for(const s of IB_DIALOGS)ibPark($(s))}
 if(on)v.style.setProperty('--ib-top',Math.max(0,v.getBoundingClientRect().top+scrollY)+'px')}
IB_WIDE.addEventListener('change',ibSplit);
// a banner or head above it grew: the split moves down, as short
new ResizeObserver(()=>ibOn&&ibSplit()).observe($('main'));
new MutationObserver(ibSplit).observe($('#conversations'),{attributes:true,attributeFilter:['hidden']});
// rows drawn: marked, the height kept
new MutationObserver(()=>{if(ibOn){ibSplit();ibMark()}}).observe($('#conversations'),{childList:true,subtree:true});
addEventListener('popstate',()=>{if(ibOn&&!$('#conversations').hidden)ibOpen(ibHash(),0)});
// a tap on a row opens it on the right
addEventListener('click',e=>{if(!ibOn)return;const b=e.target.closest(`${IB_IN.list} [data-ib-event]`);if(!b)return;
 e.stopPropagation();const row=ibOf(b).querySelector('[data-ib-event]');ibFocus=ibOf(b).querySelector(IB_IN.row);ibOpen(+row.dataset.ibEvent,1)},true);
addEventListener('keydown',e=>{if(!ibOn||$('#conversations').hidden||modalOpen()||e.ctrlKey||e.metaKey||e.altKey)return;
 const typing=e.target.closest?.('input,textarea,select,[contenteditable]'),items=ibItems(),at=items.findIndex(x=>x.classList.contains('ib-sel'));
 if(e.key==='Escape'){const row=(items[at]||items[0])?.querySelector(IB_IN.row);if(row&&e.target.closest?.('[role=menu],#ib-pane')?.id){e.preventDefault();e.stopPropagation();row.focus()}return}
 if(typing)return;
 const step={ArrowDown:1,j:1,ArrowUp:-1,k:-1}[e.key];
 if(step){const f=items.indexOf(ibOf(e.target)),from=f<0?at:f,next=items[from<0?0:Math.min(items.length-1,Math.max(0,from+step))];if(!next)return;e.preventDefault();e.stopPropagation();
  (ibFocus=next.querySelector(IB_IN.row)).focus();ibOpen(+next.querySelector('[data-ib-event]').dataset.ibEvent,0);return}
 // another row's Enter opens it (its click)
 if(e.key==='Enter'&&at>=0&&(ibOf(e.target)===items[at]||e.target===document.body)){
  const box=[...document.querySelectorAll('#ib-pane #send-body,#ib-pane #send-rich-body,#ib-pane [data-reply]')].find(x=>x.offsetParent);if(box){e.preventDefault();e.stopPropagation();box.focus()}}},true);
