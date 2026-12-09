// A lazy part (dashboard_parts.LAZY 'viewer'): the windows that show one thing, past being pushed on a phone (events-pushed.js).
// Where one opens it outside is in the ⋮ at the right of its title row (kebab, events-reply-chat.js: the reply window's and
// the message viewer's own), never as links under what it shows. Each Open in there carries its app's mark, the link's own.
const kebabMarks=d=>new MutationObserver(()=>{for(const i of d.querySelectorAll('a[role=menuitem]'))if(!i.querySelector('.via-ico')){
 const v=[...[...d.querySelectorAll('a[class*="via-"]:not([role])')].find(x=>x.href===i.href)?.classList||[]].find(c=>c.startsWith('via-'));
 if(v){const m=make('span',{class:'via-ico kebab-mark'});m.classList.add(v);i.prepend(m)}}}).observe(d,{childList:true,subtree:true});
for(const id of ['email-dialog','cal-view'])kebabMarks($('#'+id));
// A meeting's Original invite and Open in Google Calendar or Outlook (calOpenLabel) in its ⋮. The row under its details
// stays, hidden, for calendar-view.js to fill; ⋮ is drawn again each time it opens (kebab's goes as the window closes).
{const d=$('#cal-view'),orig=$('#cal-v-orig'),open=$('#cal-v-open');let shown=[];d.querySelector('.cal-v-foot').hidden=true;
 const draw=()=>lazyRun('replychat',()=>{const l=[make('button',{type:'button',role:'menuitem'},make('span',{class:'via-ico kebab-mark via-mail'}),t('Original invite')),!open.hidden&&openItem(open)].filter(Boolean),
  m=shown[0]?.isConnected&&shown[0].parentElement;shown=l;if(m)m.replaceChildren(...l);else kebab(d,l,b=>b.tagName==='BUTTON'&&orig.click())});
 new MutationObserver(()=>d.open&&draw()).observe(d,{attributes:true,attributeFilter:['open']});
 new MutationObserver(()=>d.open&&shown[0]?.isConnected&&draw()).observe(open,{attributes:true,attributeFilter:['href','hidden']})}
// The message viewer.
// A chat opens on its newest message, as a chat app does: the end of its conversation at the bottom, just above Reply, also
// an Intercom conversation, opened as a whole with no one message marked. One opened from a timeline that's further
// up stays in the middle, as emailOpen puts it (events-email-frame.js).
// Scrolled up to the top, it loads the older messages, as Show earlier does (showEarlier keeps what was in view).
{const d=$('#email-dialog'),c=$('#email-content'),top=()=>d.querySelector('.snooze-heading').getBoundingClientRect().bottom;
 new MutationObserver(()=>{const main=[...c.querySelectorAll('.convo-main,.convo-from')].at(-1),thread=main?.closest('.convo')||c.querySelector('.convo');if(!thread)return;
  const bar=c.querySelector('.ed-actions');d.scrollTop+=thread.getBoundingClientRect().bottom-(bar||d).getBoundingClientRect()[bar?'top':'bottom'];
  if(main?.getBoundingClientRect().bottom<top()+40)main.scrollIntoView({block:'center'})}).observe(c,{childList:true});
 let was=0;d.addEventListener('scroll',()=>{const up=d.scrollTop<was;was=d.scrollTop;if(up&&was<60)c.querySelector('.convo [data-convo-earlier]:not(:disabled)')?.click()},{passive:true})}
