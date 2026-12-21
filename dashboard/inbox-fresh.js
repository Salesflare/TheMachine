// A lazy part (dashboard_parts.LAZY 'ibfresh', loaded by inboxView): the Inbox stays live, as a mail app's list does.
// New messages come in on their own: every 30 s while the Inbox is in view (and at once when a check ends or the page
// is back in view) the first page loads again and is merged in front. Scrolled down the list, the rows in view stay
// where they are; at the top, the new ones show. No "Checked …" line or Check now of its own: messages arrive within
// seconds, and the To-dos page head keeps Check now.
let ibFreshAt=0,ibFreshBusy=false,ibWasBusy=false,ibFreshGen=0;
// A row changed here (Done, Snooze, Undo, inbox-actions.js ibSave): the list loads again in place. A load already on its
// way began before the change, so its rows are dropped and it loads once more.
function ibFreshNow(){ibFreshGen++;ibFresh()}
// The still open reply window puts the owner's words in the row until the next refresh.
function ibSent(id,body){if(self.ibSearching?.())return;const c=document.querySelector(`#conversations [data-ib-event="${id}"]`)?.children;
 if(!c?.[3])return;
 const before=c[2].textContent,at=c[3].textContent,line=t('You: {}',chatEmoji(body)),time=fmtHM(new Date());
 c[2].textContent=line;c[3].textContent=time;
 return ()=>{if(c[2].textContent===line&&c[3].textContent===time){c[2].textContent=before;c[3].textContent=at}}}
// The scroller the list moves in: the list itself side by side (inbox-split.js), the page otherwise
const ibScroller=el=>{for(let e=el;e&&e!==document.body;e=e.parentElement){const o=getComputedStyle(e).overflowY;if(/auto|scroll/.test(o)&&e.scrollHeight>e.clientHeight)return e}return document.scrollingElement};
async function ibFresh(){const v=$('#conversations');if(self.ibSearching?.()||ibFreshBusy||!v||v.hidden||document.hidden)return;
 const key=ibKey(),p=pagers.get(key),rows=v.querySelector(`${IB_IN.list} .pager-rows`);if(!p||p.busy||!rows)return;
 ibFreshBusy=true;ibFreshAt=Date.now();const gen=ibFreshGen;let r,items;try{r=await ibLoad('0');items=[...r.items];
  while(r.next&&items.length<p.items.length&&ibKey()===key&&rows.isConnected){r=await ibLoad(r.next);items.push(...r.items)}
 }catch{return}finally{ibFreshBusy=false}
 if(gen!==ibFreshGen)return ibFresh();
 items=items.filter(x=>!self.ibBusy?.[x.id]);
 if(self.ibSearching?.()||ibKey()!==key||v.hidden||!rows.isConnected||p.busy||JSON.stringify(items)===JSON.stringify(p.items)&&p.next===r.next)return;
 const sc=ibScroller(rows),list=[...rows.querySelectorAll(IB_IN.item)],top=Math.max(0,sc===document.scrollingElement?0:sc.getBoundingClientRect().top),
  anchor=sc.scrollTop>0&&list.find(x=>x.getBoundingClientRect().bottom>top),was=anchor&&[anchor.dataset.ibThread,anchor.getBoundingClientRect().top];
 p.items=items;p.next=r.next;p.html=html`${items.map(x=>p.row(x))}`;setHTML(rows,p.html);pagerFootPaint(rows.parentElement,p);
 const now=was&&[...rows.querySelectorAll(IB_IN.item)].find(x=>x.dataset.ibThread===was[0]);if(now)sc.scrollTop+=now.getBoundingClientRect().top-was[1]}
// Every few seconds: the list every 30 s, and right after a check ends
setInterval(()=>{const v=$('#conversations');if(!v||v.hidden||document.hidden)return;const busy=checkBusy();
 if(ibWasBusy&&!busy||Date.now()-ibFreshAt>=30000)ibFresh();ibWasBusy=busy},3000);
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&Date.now()-ibFreshAt>=10000)ibFresh()});
// Back to the Inbox from a page opened there (a person's): the list as it was left (only the tab's own tap loads it anew,
// shell-page-head.js), scrolled where it was, the conversation open again (inbox-split.js), anything new merged in front.
// The place is the list's own scroll side by side, the page's otherwise.
let ibPlace=[],ibBack=0;
document.addEventListener('scroll',()=>{const l=$('#ib-list');if(l&&!$('#conversations').hidden)ibPlace=[ibKey(),l.scrollTop,scrollY]},true);
addEventListener('popstate',()=>{ibBack=$('#conversations').hidden&&/^#conversations\b/.test(location.hash)});
function ibFreshStart(){ibFreshAt=ibFreshAt||Date.now();const [k,top,y]=ibPlace;if(ibBack&&k===ibKey()){$('#ib-list').scrollTop=top;scrollTo(0,y)}ibBack=0;ibFresh()}

document.addEventListener('toggle',e=>{const d=e.target;if(d.matches?.('.ib-more')&&d.open)(d.querySelector('[aria-checked=true]')||d.querySelector('[role=menuitemradio]')).focus()},true);
self.ibViewKey=e=>{const d=e.target.closest('.ib-more'),k=e.key,s=d.firstChild;
 if(k==='Escape'||k==='Tab'){if(d.open){if(k==='Escape'){e.preventDefault();e.stopPropagation()}d.open=false;if(k==='Escape')s.focus()}return}
 const items=[...d.querySelectorAll('[role=menuitemradio]')],i=items.indexOf(e.target),to={ArrowDown:i+1,ArrowUp:i<0?-1:i-1,Home:0,End:-1}[k];
 if(to==null)return;e.preventDefault();e.stopPropagation();if(!d.open){d.open=true;if(k!=='ArrowUp')return}items.at(to%items.length).focus()};
