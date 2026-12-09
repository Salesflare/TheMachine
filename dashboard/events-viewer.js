// A lazy part (dashboard_parts.LAZY 'viewer'): the windows that show one thing, past being pushed on a phone (events-pushed.js).
// Where one opens it outside (Open in Google Calendar ↗, Open in Gmail ↗, an event's Original invite) is in a ⋮ menu at
// the right of its title row, as a to-do's chat has its own (.chat-menu), never as links under what it shows.
// headMenu(d,items): d's menu holds items, and only them (drawn again, what it shows now); none, no ⋮. A tap on one
// closes the menu, as a click outside or Escape does (shell-page-head.js, todos-cards.js).
function headMenu(d,items){let m=d.querySelector('.head-menu');
 if(!m){m=make('details',{class:'chat-menu more-actions head-menu'});
  setHTML(m,html`<summary aria-label="${t('More actions')}" title="${t('More actions')}"></summary><div class="chat-menu-list more-menu" role="group"></div>`);
  d.querySelector('.snooze-heading>button:last-child').before(m);m.lastChild.onclick=()=>{m.open=false}}  // (no return value: false would cancel the tap)
 m.lastChild.replaceChildren(...items);m.hidden=!items.length}
{const f=$('#cal-view .cal-v-foot');$('#cal-v-orig').classList.add('read-original');headMenu($('#cal-view'),[...f.children]);f.remove()}  // the invite: a mail's mark
// The message viewer. Its one Open in goes to the ⋮ (several messages opened together keep one each, under each).
// A chat opens on its newest message, as a chat app does: the end of its conversation at the bottom, just above Reply, also
// an Intercom conversation, opened as a whole with no one message marked. One opened from a timeline that's further
// up stays in the middle, as emailOpen puts it (events-email-frame.js).
// Scrolled up to the top, it loads the older messages, as Show earlier does (showEarlier keeps what was in view).
{const d=$('#email-dialog'),c=$('#email-content'),top=()=>d.querySelector('.snooze-heading').getBoundingClientRect().bottom;
 new MutationObserver(r=>{const l=c.querySelectorAll('.email-open>.read-original,.convo-source');if(l.length==1||r.some(x=>x.target==c))headMenu(d,l.length==1?[...l]:[]);for(const p of c.querySelectorAll('.email-open:empty'))p.hidden=true}).observe(c,{childList:true,subtree:true});
 new MutationObserver(()=>{const main=[...c.querySelectorAll('.convo-main,.convo-from')].at(-1),thread=main?.closest('.convo')||c.querySelector('.convo');if(!thread)return;
  const bar=c.querySelector('.ed-actions');d.scrollTop+=thread.getBoundingClientRect().bottom-(bar||d).getBoundingClientRect()[bar?'top':'bottom'];
  if(main?.getBoundingClientRect().bottom<top()+40)main.scrollIntoView({block:'center'})}).observe(c,{childList:true});
 let was=0;d.addEventListener('scroll',()=>{const up=d.scrollTop<was;was=d.scrollTop;if(up&&was<60)c.querySelector('.convo [data-convo-earlier]:not(:disabled)')?.click()},{passive:true})}
