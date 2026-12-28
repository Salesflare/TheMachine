// A promise's ⋯ (To-dos' Promises, a Graph record or tab): a lazy part (group promiseclose), off the dashboard's first
// load. Done or Not needed, with Undo in the toast: it opens the promise again with the note it had (promise_reopen).
// One that is a to-do has its to-do's own Undo.
async function promiseClose(b){b.disabled=true;const m=b.closest('details');if(m)m.open=false
 try{const r=await sharePost('promise_close',{id:Number(b.dataset.promise),status:b.dataset.close});toast(b.dataset.close==='kept'?t('Marked done.'):t('Closed: not happening.'))
  if(r&&!r.card){const u=make('button',{type:'button'},'Undo');u.onclick=()=>sharePost('promise_reopen',{id:r.id,note:r.note_before??null}).then(()=>{toast(t('Open again.'));refresh()},err=>toast(err.message,true))
   $('#toast').append(' ',u);toastFor(15000)}
  refresh()}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}}
// Put back on one a second look set aside (promise_look.py): open again, for good
async function promiseBack(b){b.disabled=true;const m=b.closest('details');if(m)m.open=false;try{await sharePost('promise_reopen',{id:Number(b.dataset.promiseBack)});toast(t('Open again.'));refresh()}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}}
// Do it (the owner's promise) or Nudge (theirs) in a promise's ⋯: its to-do now, prepared (a nudge: a short follow-up
// to send), or the one it has already. Do it, and either on a promise that is a to-do already ("Open its to-do"), open
// that to-do's chat. A new Nudge stays on the list, so the owner goes on through their promises: a toast says it is on its
// way, with Open to-do. Nothing sends from here: the draft waits on the to-do (promise_todo_action).
// One ask per promise at a time (promiseAsking, in todos-learned.js: the list's drawing reads it too).
function promiseToast(text,card){toast(text);if(!card)return;const el=$('#toast');el.append(' ',make('button',{type:'button','data-toast-open':card},t('Open to-do')));el.dataset.about=card;toastFor(8000)}
async function promiseTodo(b){const id=Number(b.dataset.promiseTodo),stay=b.hasAttribute('data-promise-stay');
 if(promiseAsking.has(id))return;promiseAsking.add(id);b.disabled=true;const m=b.closest('details');if(m)m.open=false;
 try{const r=await sharePost('promise_todo',{id});
  if(stay){await refresh();promiseToast(r.existing?t('It’s a to-do already.'):t('Drafting a nudge for you to send.'),r.card)}
  else{if(!r.existing)toast(t('Preparing it as a to-do.'));await refresh();if(r.card)chatGo(r.card)}}
 catch(err){errCaught(err);toast(err.message,true)}finally{promiseAsking.delete(id);b.disabled=false;document.querySelectorAll(`[data-promise-todo="${id}"]`).forEach(x=>x.disabled=false)}}
