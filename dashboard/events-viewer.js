// A lazy part (dashboard_parts.LAZY 'viewer'): the windows that show one thing, past being pushed on a phone (events-pushed.js).
// Where one opens it outside is in the ⋮ at the right of its title row (kebab, events-reply-chat.js: the reply window's and
// the message viewer's own), never as links under what it shows. Each Open in there carries its app's mark (openItem).
// A meeting's Original invite and Open in Google Calendar or Outlook (calOpenLabel) in its ⋮. The row under its details
// stays, hidden, for calendar-view.js to fill; ⋮ is drawn again each time it opens (kebab's goes as the window closes).
{const d=$('#cal-view'),orig=$('#cal-v-orig'),open=$('#cal-v-open');let shown=[];d.querySelector('.cal-v-foot').hidden=true;
 const draw=()=>lazyRun('replychat',()=>{const l=[make('button',{type:'button',role:'menuitem'},make('span',{class:'via-ico via-mail'}),t('Original invite')),!open.hidden&&openItem(open)].filter(Boolean),
  m=shown[0]?.isConnected&&shown[0].parentElement;shown=l;if(m)m.replaceChildren(...l);else kebab(d,l,b=>b.tagName==='BUTTON'&&orig.click())});
 new MutationObserver(()=>d.open&&draw()).observe(d,{attributes:true,attributeFilter:['open']});
 new MutationObserver(()=>d.open&&shown[0]?.isConnected&&draw()).observe(open,{attributes:true,attributeFilter:['href','hidden']})}
// The message viewer.
// Scrolled up to the top, it loads the older messages, as Show earlier does (showEarlier keeps what was in view).
{const d=$('#email-dialog'),c=$('#email-content');
 let was=0;d.addEventListener('scroll',()=>{const up=d.scrollTop<was;was=d.scrollTop;if(up&&was<60)c.querySelector('.convo [data-convo-earlier]:not(:disabled)')?.click()},{passive:true})}
