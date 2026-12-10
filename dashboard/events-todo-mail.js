// A lazy part (dashboard_parts.LAZY 'mailtodo', loaded by todoOpen in events-todo-open.js): an email thread opened from a
// to-do in the reply window (gmThread, events-reply-gmail.js, draws it, and again as it unfolds or the compose goes):
// the message it answers, the to-do's main one (open, its body's data-ev), under a "This to-do" line (todoLine), and
// the window opens with that line's top under the head, as the thread opens on its newest, and stays so as the mails
// above and in it take their size, until the person scrolls, types or taps (the thread's own fit gives way to it).
function todoMail(w,ev){const ro=new ResizeObserver(()=>at()),o=new MutationObserver(()=>mark()),
  card=()=>w.querySelector(`[data-ev="${ev}"]`)?.parentElement,
  mark=()=>{const c=card(),p=c?.previousElementSibling;if(c&&!p?.hasAttribute('data-todo'))c.before(todoLine())},
  at=()=>{const p=card()?.previousElementSibling;if(p)w.scrollTop+=p.getBoundingClientRect().top-w.querySelector('.snooze-heading').getBoundingClientRect().bottom-8},
  stop=()=>{ro.disconnect();for(const e of['wheel','keydown','pointerdown'])w.removeEventListener(e,stop)};
 w.dispatchEvent(new Event('wheel'));mark();at();
 for(const c of w.children)ro.observe(c);for(const e of['wheel','keydown','pointerdown'])w.addEventListener(e,stop);
 o.observe(w,{childList:true,subtree:true});w.addEventListener('close',()=>{o.disconnect();stop()},{once:true})}
