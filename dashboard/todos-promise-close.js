// Done or Not needed on a promise (its ⋯ on To-dos' Promises, a Graph record or tab), with Undo in the toast: it opens
// the promise again with the note it had (promise_reopen). One that is a to-do has its to-do's own Undo. A lazy part
// (group promiseclose), off the dashboard's first load.
async function promiseClose(b){b.disabled=true;const m=b.closest('details');if(m)m.open=false
 try{const r=await sharePost('promise_close',{id:Number(b.dataset.promise),status:b.dataset.close});toast(b.dataset.close==='kept'?t('Marked done.'):t('Closed: not happening.'))
  if(r&&!r.card){const u=make('button',{type:'button'},'Undo');u.onclick=()=>sharePost('promise_reopen',{id:r.id,note:r.note_before??null}).then(()=>{toast(t('Open again.'));refresh()},err=>toast(err.message,true))
   $('#toast').append(' ',u);clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('#toast').classList.remove('show'),15000)}
  refresh()}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}}
