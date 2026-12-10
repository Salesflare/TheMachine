// An unknown person's details belong to the window that named them, including when it is modal.
let personPop;
self.cpOpen=()=>!!personPop;
function personPopover(b){
 if(personPop?.anchor===b)return personPop.close();
 personPop?.close();
 const d=b.closest('dialog'),c=b.dataset,ac=new AbortController(),on={signal:ac.signal},
  p=make('div',{class:'cp-pop',popover:'manual',role:'dialog','aria-label':c.cp}),
  todo=make('button',{type:'button'},t('New to-do')),
  close=(focus=true)=>{ac.abort();p.remove();b.ariaExpanded='false';personPop=null;if(focus&&b.isConnected)b.focus({preventScroll:true})};
 personPop={anchor:b,close};
 p.append(make('b',{translate:'no'},c.cp),c.cpAddr&&c.cpAddr!==c.cp?make('small',{translate:'no'},phoneShown(c.cpAddr)):'',todo);
 d.append(p);p.showPopover?.();b.ariaExpanded='true';
 const place=()=>{if(!b.getClientRects().length)return close(false);const r=b.getBoundingClientRect(),z=p.getBoundingClientRect(),x=p.offsetLeft-z.left,y=p.offsetTop-z.top;
  p.style.left=x+Math.max(8,Math.min(r.left,innerWidth-z.width-8))+'px';
  p.style.top=y+Math.max(8,r.bottom+6+z.height>innerHeight-8?r.top-z.height-6:r.bottom+6)+'px'};
 place();todo.focus({preventScroll:true});
 todo.onclick=()=>{close();newTodo({text:c.cpAddr&&c.cpAddr!==c.cp?c.cp+' ('+c.cpAddr+')':c.cp})};
 addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();close()}},{...on,capture:true});
 document.addEventListener('pointerdown',e=>{if(!b.contains(e.target)&&!p.contains(e.target))close(false)},on);
 addEventListener('resize',place,on);addEventListener('scroll',place,{...on,capture:true});d.addEventListener('close',()=>close(false),on);
 if(c.cpKey&&c.cpEvent)sharePost('message_person',{event:+c.cpEvent,key:c.cpKey}).then(x=>{
  if(!x.event||ac.signal.aborted)return;
  const a=make('a',{href:'#conversations/'+x.event},t('Message'));todo.before(a);place();
  a.onclick=e=>{if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();close(false);
   for(const w of document.querySelectorAll('dialog[open]'))w.close();location.hash=a.hash;
   if(!matchMedia('(min-width:900px)').matches){openTabLink();openEvent(String(x.event))}}
 }).catch(errCaught);
}

document.head.append(make('style', {}, `
.cp-pop{position:fixed;z-index:40;inset:auto;left:0;top:0;box-sizing:border-box;margin:0;width:max-content;max-width:min(280px,calc(100vw - 16px));padding:8px 0;border:1px solid var(--border);border-radius:12px;background:var(--surface);color:var(--text);box-shadow:0 6px 24px #0003;font-size:var(--fs-sm)}
.cp-pop>b,.cp-pop>small{display:block;margin:0 12px;padding:3px 0;overflow-wrap:anywhere}
.cp-pop>small{color:var(--muted)}
.cp-pop :is(a,button):not(#_){display:block;width:100%;padding:6px 12px;min-height:32px;margin:0;border:0;border-radius:0;background:none;box-shadow:none;color:inherit;font:inherit;text-align:start;text-decoration:none}
.cp-pop :is(a,button):is(:hover,:active){background:var(--c-hover)}
.cp-pop :focus-visible{outline:2px solid var(--mint);outline-offset:-2px}
`));
