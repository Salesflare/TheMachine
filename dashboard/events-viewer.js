// A lazy part (dashboard_parts.LAZY 'viewer'): the windows that show one thing, past being pushed on a phone (events-pushed.js).
// Where one opens it outside is in the ⋮ at the right of its title row (kebab, events-reply-chat.js: the reply window's and
// the message viewer's own), never as links under what it shows. Each Open in there carries its app's mark (openItem).
// A meeting's Original invite and Open in Google Calendar or Outlook (calOpenLabel) in its ⋮. The row under its details
// stays, hidden, for calendar-view.js to fill; ⋮ is drawn again each time it opens (kebab's goes as the window closes).
{const d=$('#cal-view'),orig=$('#cal-v-orig'),open=$('#cal-v-open');let shown=[];d.querySelector('.cal-v-foot').hidden=true;
 const draw=()=>lazyRun('replychat',()=>{const l=[Object.assign(make('button',{type:'button',role:'menuitem'},make('span',{class:'via-ico via-mail'}),t('Original invite')),{showIf:()=>!orig.hidden}),!open.hidden&&openItem(open)].filter(Boolean),
  m=shown[0]?.isConnected&&shown[0].parentElement;shown=l;if(m)m.replaceChildren(...l);else kebab(d,l,b=>b.tagName==='BUTTON'&&orig.click())});
 new MutationObserver(()=>d.open&&draw()).observe(d,{attributes:true,attributeFilter:['open']});
 new MutationObserver(()=>d.open&&shown[0]?.isConnected&&draw()).observe(open,{attributes:true,attributeFilter:['href','hidden']})}
// The message viewer.
// Its ⋮: Conversation info and Open in, the newest link in the thread.
function ciViewer(event){const d=$('#email-dialog');if(!d.open)return;
 const s={event},a=openItem([...$('#email-content').querySelectorAll('.email-open a,a.convo-source')].at(-1)),i=replyInfoItem(d);
 kebab(d,a?[i,a]:[i],b=>{if(b===i)Promise.all(['replyinfo','pushed'].map(lazyPart)).then(()=>convInfo(s,d)).catch(errCaught)},event);
 viewHead(d,i);self.ibDock?.(d,s,d);
 originals.get('event='+event)?.then(([o])=>o?.recording&&lazyRun('calconv',()=>calTalkMenu(d,event)))}
// Scrolled up to the top, it loads the older messages, as Show earlier does (showEarlier keeps what was in view).
{const d=$('#email-dialog'),c=$('#email-content');
 let was=0;d.addEventListener('scroll',()=>{const up=d.scrollTop<was;was=d.scrollTop;if(up&&was<60)c.querySelector('.convo [data-convo-earlier]:not(:disabled)')?.click()},{passive:true})}
