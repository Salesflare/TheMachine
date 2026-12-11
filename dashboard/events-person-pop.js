// An unknown person's details belong to the window that named them, including when it is modal.
let personPop;
self.cpOpen=()=>!!personPop;
const cpIcon=path=>htmlNodes(html`<svg viewBox="0 0 16 16" aria-hidden="true"><path d="${path}"/></svg>`);
function personPopover(b,d,keys,dock){
 if(personPop?.anchor===b)return personPop.close();
 personPop?.close();
 const c=b.dataset,ac=new AbortController(),on={signal:ac.signal},
  p=make('div',{class:'cp-pop',popover:'manual',role:'dialog','aria-label':c.cp}),
  addr=c.cpAddr!==c.cp&&c.cpAddr,
  todo=make('button',{type:'button'},cpIcon('M8 3v10M3 8h10'),t('New to-do')),
  close=(focus=true)=>{ac.abort();p.remove();b.ariaExpanded='false';personPop=null;if(focus&&b.isConnected)b.focus({preventScroll:true})};
 personPop={anchor:b,close};
 p.append(make('div',{translate:'no'},make('b',{},c.cp),addr&&make('small',{},phoneShown(addr))),make('hr'),todo);
 (dock||d).append(p);p.showPopover?.({source:b});b.ariaExpanded='true';
 const v=visualViewport,editor=dock?null:d.querySelector('#send-editor'),fields=dock?null:d.querySelector('.send-top');
 // The composer is the lower edge of the reading area. If neither side fits the entire menu, let it scroll.
 const place=()=>{if(!b.getClientRects().length)return close(false);
  const r=b.getBoundingClientRect(),left=v.offsetLeft+8,top=v.offsetTop+8,
   composer=fields?.checkVisibility()?fields:editor,
   bottom=Math.min(top+v.height-16,composer?.checkVisibility()?composer.getBoundingClientRect().top-8:Infinity),
   below=Math.max(top,r.bottom+6),above=Math.min(bottom,r.top-6),s=p.style;
  if(bottom<=top)return close(false);
  s.maxWidth=Math.min(280,v.width-16)+'px';s.maxHeight='none';
  const z=p.getBoundingClientRect(),down=z.height<=bottom-below||bottom-below>=above-top;
  s.maxHeight=Math.max(0,down?bottom-below:above-top)+'px';
  s.left=Math.max(left,Math.min(r.left,left+v.width-16-z.width))+'px';
  s.top=(down?below:Math.max(top,above-z.height))+'px'};
 const focus=a=>a.focus({preventScroll:true});
 place();if(ac.signal.aborted)return;if(keys)focus(todo);
 todo.onclick=()=>{close();newTodo({text:addr?c.cp+' ('+addr+')':c.cp})};
 addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();close()}},{...on,capture:true});
 document.addEventListener('pointerdown',e=>{if(!b.contains(e.target)&&!p.contains(e.target))close(false)},on);
 v.addEventListener('resize',place,on);v.addEventListener('scroll',place,on);
 addEventListener('scroll',e=>{if(e.target!==p)place()},{...on,capture:true});d.addEventListener('close',()=>close(false),on);
 if(c.cpKey&&c.cpEvent)sharePost('message_person',{event:+c.cpEvent,key:c.cpKey}).then(x=>{
  if(!x.event||ac.signal.aborted)return;
  const a=make('a',{href:'#conversations/'+x.event},cpIcon('M3 3h10q1 0 1 1v6q0 1-1 1H8l-3 2v-2H3q-1 0-1-1V4q0-1 1-1Z'),t('Message'));
  todo.before(a);place();if(keys&&focusVisible(todo))focus(a);
  a.onclick=e=>{if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();close(false);
   for(const w of document.querySelectorAll('dialog[open]'))w.close();location.hash=a.hash;
   if(!matchMedia('(min-width:900px)').matches){openTabLink();openEvent(String(x.event))}}
 }).catch(errCaught);
}

document.head.append(make('style', {}, `
.cp-pop{inset:auto;left:0;top:0;margin:0;width:max-content;overflow:auto;overscroll-behavior:contain;color:var(--text)}
.cp-pop>div{padding:6px 14px;font:400 .9rem/1.4 var(--sans);overflow-wrap:anywhere}
.cp-pop small{display:block;margin-top:2px}
.cp-pop>hr{margin:3px 0;border:0;border-top:1px solid var(--border)}
.cp-pop>:is(a,button){white-space:normal;overflow-wrap:anywhere}
/* Center the bubble next to the label's descender. */
.cp-pop>a>svg{translate:0 1px}
`));
