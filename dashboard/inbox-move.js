// A lazy part (dashboard_parts.LAZY 'ibmove'): Move to Work or Move to Personal in an open Inbox conversation's ⋮
// menu (machine/store/inbox_areas.py). The owner's word on where it shows, kept; its to-dos and what the team sees stay
// as they are. ibHeader loads it as the conversation opens; the ⋮ may come after, so each menu drawn while it's open
// gets the item. Off the Work or Personal list it moved out of, the conversation closes and the list loads again.
function ibMove(d,id){const add=menu=>{if(!menu||menu.querySelector('[data-ib-move]'))return;
  const r=pagers.get(ibKey())?.items.find(x=>x.id===id)||self.ibSearchRow?.(id);if(!r?.area)return;
  const to=r.area==='work'?'personal':'work',b=replyMenuButton(t(to==='work'?'Move to Work':'Move to Personal'),replyDial('M8 12h8m-3-3 3 3-3 3'));
  b.dataset.ibMove=to;
  b.addEventListener('click',e=>{e.stopPropagation();d.kebabShow?.(false);
   ibPost(id,'area',{area:to}).then(x=>{r.area=to;b.remove();toast(x.line);if(ibArea()&&ibArea()!==to){d.close();pagerDrop('inbox');inboxView()}}).catch(e=>toast(e.message,true))});
  menu.append(b)},
 seek=()=>add(d.querySelector(':scope>.reply-menu')),watch=new MutationObserver(seek);
 seek();watch.observe(d,{childList:true});d.addEventListener('close',()=>watch.disconnect(),{once:true})}
