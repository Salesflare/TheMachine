// Jump from a dialog by its message id. The Inbox can list a newer message of the same thread, or the row may not be
// loaded yet, so resolve the native Inbox row separately from the message the reader opens.
const ibFind=id=>request('api/inbox?event='+id).then(r=>r.row);
// Confirm the send gate for a message whose Inbox row has not been loaded yet.
async function ibReplyAt(id,row,no){const reply=row||(await ibFind(id).catch(()=>null))?.reply;if(ibHash()!==id)return;
 if(reply)return lazyPart('replywin').then(()=>openReply(id,no),e=>no(e.message));
 lazyRun('replychat',()=>msgRoute({ev:id,docked:ibHash}))}
let ibLink,ibOpening;
async function ibLinkItem(d,menu,id,o,more){
 if(more.isConnected)self.ibMenu?.(more);
 const tab=$('#tab-inbox'),v=$('#conversations');let row;
 if(tab.hidden||!v.hidden)return;
 try{row=await ibFind(id)}catch{return}
 if(!row||!menu.isConnected||!d.open||tab.hidden||!v.hidden)return;
 const h='#conversations/'+id,a=make('a',{href:backURL(h),role:'menuitem'},tab.querySelector('svg').cloneNode(true),t('Open in Inbox'));
 a.addEventListener('click',e=>{
  e.preventDefault();if(tab.hidden||!v.hidden)return;
  const from=location.hash||(d.todo?'#card='+d.todo.id:'#'+$('main>section:not([hidden])').id);
  // Drop the dialog's phone history layer. The Inbox destination is one step from the page that opened the dialog.
  history.replaceState({...history.state,layer:0,under:0},'',backURL(from));
  // Finish closing the source before the Inbox can add a close handler to the same dialog.
  d.addEventListener('close',()=>{if(location.hash!==from)return;
   ibLink={id,row};location.hash=h;history.replaceState({ibJump:d.id},'')},{once:true});d.close();
 },o);menu.prepend(a)
}

// One temporary row while the real one is off the loaded pages or outside the current filters. Leave the list and
// filters alone; as soon as a regular row for that thread appears, it takes over the selection.
function ibLinkDraw(){
 const list=$('#ib-list');if(!list)return;
 const old=$('#ib-link-row'),r=history.state?.ibJump&&ibLink?.id===ibHash()&&ibLink.row;
 if(!r){old?.remove();return}
 const native=list.querySelector(`.pager-rows [data-ib-thread="${r.thread}"] [data-ib-event]`);
 if(native){old?.remove();if(old)native.scrollIntoView({block:'nearest'})}
 else if(!old){const jump=make('div',{id:'ib-link-row'});setHTML(jump,ibRow(r));list.prepend(jump)}
 ibSel=r.thread;ibMark();return native||$('#ib-link-row [data-ib-event]')
}
async function ibLinkOpen(){
 await lazyPart('inbox');await Promise.all(['ibactions','ibsplit','pushed'].map(lazyPart));
 const id=ibHash(),kind=history.state?.ibJump,d=kind&&$('#'+kind);
 if(!id||!d||$('#conversations').hidden||ibOpening===id||d.open&&d.ibJump)return;
 ibOpening=id;
 try{
  const row=ibLink?.id===id?ibLink.row:await ibFind(id);
  if(!row||id!==ibHash()||!history.state?.ibJump||$('#conversations').hidden)return;
  if(!$(IB_IN.list))inboxView();
  ibLink={id,row};const b=ibLinkDraw(),reply=kind==='send-dialog';d.ibJump=true;
  d.addEventListener('close',()=>{d.ibJump=false;if(!ibOn&&id===ibHash())history.replaceState(null,'',backURL('#conversations'))},{once:true});
  if(ibOn)ibOpen(id,0,b,reply);else ibOpenRow(b,id,reply)
 }catch(e){errCaught(e)}finally{if(ibOpening===id)ibOpening=0}
}
new MutationObserver(()=>{if(ibLink&&lazyIn('ibsplit'))ibLinkDraw()}).observe($('#conversations'),{childList:true,subtree:true});
addEventListener('popstate',()=>{
 if(!lazyIn('ibsplit'))return;
 if(history.state?.ibJump){if(!ibOn)ibLinkOpen()}
 else for(const s of IB_DIALOGS){const d=$(s);if(d.ibJump&&d.open)d.close()}
});
addEventListener('hashchange',()=>{if(history.state?.ibJump)ibLinkOpen()});
if(history.state?.ibJump)tabDraw('conversations','iblink',ibLinkOpen);
