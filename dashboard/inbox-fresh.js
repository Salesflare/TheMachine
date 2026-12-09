// A lazy part (dashboard_parts.LAZY 'ibfresh', loaded by inboxView): the Inbox stays live, as a mail app's list does.
// - New messages come in on their own: every 30 s while the Inbox is in view (and at once when a check ends or the
//   page is back in view) the first page loads again and is merged in front. Scrolled down the list, the rows in view
//   stay where they are; at the top, the new ones show.
// - A small line in the bar says when the channels were last read ("Checked 2 minutes ago"), with Check now: it reads
//   every channel right away (check_now.py, the To-dos page's own button, todos-check.js); "Checking…" while it runs.
let ibFreshAt=0,ibFreshBusy=false,ibWasBusy=false;
// When the channels were last read: the newest read of any channel that brings messages in
const ibReadAt=()=>{const at=(state?.connectors||[]).filter(c=>c.service!=='gateway'&&c.signals!==false&&c.last_success).map(c=>Date.parse(c.last_success)).filter(x=>x>0);return at.length?new Date(Math.max(...at)).toISOString():''};
function ibFreshLine(){const bar=$(IB_IN.bar);if(!bar||readsNothing())return;let box=bar.querySelector('.ib-fresh');
 if(!box){box=make('div',{class:'ib-fresh'});bar.append(box)}
 const busy=checkBusy(),at=ibReadAt(),said=busy?t('Checking…'):at?t('Checked {}',ago(at)):'';
 if(box.dataset.said===said+busy)return;box.dataset.said=said+busy;
 setHTML(box,html`<small role="status">${said}</small>${busy?'':checkButton()}`)}
// The scroller the list moves in: the list itself side by side (inbox-split.js), the page otherwise
const ibScroller=el=>{for(let e=el;e&&e!==document.body;e=e.parentElement){const o=getComputedStyle(e).overflowY;if(/auto|scroll/.test(o)&&e.scrollHeight>e.clientHeight)return e}return document.scrollingElement};
async function ibFresh(){const v=$('#conversations');if(ibFreshBusy||!v||v.hidden||document.hidden)return;
 const key=ibKey(),p=pagers.get(key),rows=v.querySelector(`${IB_IN.list} .pager-rows`);if(!p||p.busy||!rows)return;
 ibFreshBusy=true;ibFreshAt=Date.now();let r;try{r=await ibLoad('0')}catch{return}finally{ibFreshBusy=false}
 if(ibKey()!==key||v.hidden||!rows.isConnected)return;
 const k=x=>x.thread||x.id,fresh=new Set(r.items.map(k)),items=[...r.items,...p.items.filter(x=>!fresh.has(k(x)))];
 if(JSON.stringify(items.slice(0,r.items.length))===JSON.stringify(p.items.slice(0,r.items.length)))return;
 const sc=ibScroller(rows),list=[...rows.querySelectorAll(IB_IN.item)],top=Math.max(0,sc===document.scrollingElement?0:sc.getBoundingClientRect().top),
  anchor=sc.scrollTop>0&&list.find(x=>x.getBoundingClientRect().bottom>top),was=anchor&&[anchor.dataset.ibThread,anchor.getBoundingClientRect().top];
 p.items=items;p.html=html`${items.map(x=>p.row(x))}`;setHTML(rows,p.html);
 const now=was&&[...rows.querySelectorAll(IB_IN.item)].find(x=>x.dataset.ibThread===was[0]);if(now)sc.scrollTop+=now.getBoundingClientRect().top-was[1]}
// Every few seconds: the line follows the check; the list every 30 s, and right after a check ends
setInterval(()=>{const v=$('#conversations');if(!v||v.hidden||document.hidden)return;ibFreshLine();const busy=checkBusy();
 if(ibWasBusy&&!busy||Date.now()-ibFreshAt>=30000)ibFresh();ibWasBusy=busy},3000);
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&Date.now()-ibFreshAt>=10000)ibFresh()});
// the press itself: what it reads shows at once ("Checking…"), as the To-dos head's does
document.addEventListener('click',e=>{if(e.target.closest(IB_IN.bar+' [data-check-now]'))setTimeout(ibFreshLine)});
function ibFreshStart(){ibFreshAt=ibFreshAt||Date.now();ibFreshLine()}
