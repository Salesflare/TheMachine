// A to-do's project and area pickers, and Move with its Undo (LAZY 'press'): their chips, rows and presses are in
// todos-cards.js.
async function cardProjectPick(id,anchor){const inChat=!!anchor.closest('.chat-main');let names=[];try{const r=await request('api/graph?view=projects');names=r.projects||[]}catch(e){errCaught(e);toast(e.message,true);return}
 // The chat or card may have been drawn again while the projects came: the picker goes where its button is now
 if(!anchor.isConnected)anchor=(inChat?document.querySelector(`.chat-layout[data-chat="${CSS.escape(id)}"]`):document.getElementById('task-'+id))?.querySelector('[data-card-project]')||anchor;
 const s=(state.suggestions||[]).find(x=>x.id===id)||{},cur=s.project_node?.node_id||'';document.querySelector('.project-picker')?.remove();
 const box=document.createElement('div');box.className='project-picker';box.setAttribute('role','dialog');box.setAttribute('aria-label','Project for this to-do');
 setHTML(box,html`<label>Project <select>${cur?'':html`<option value="" selected>Choose a project</option>`}${names.map(p=>html`<option value="${p.id}"${p.id===cur?html` selected`:''}>${p.name}</option>`)}</select></label>${cur?html`<a class="pp-open" href="${graphHash(cur)}">${t('Open project')} ›</a>`:''}<div class="actions"><button type="button" class="primary" data-pp="save" disabled>Save</button>${cur?html`<button type="button" class="ghost" data-pp="none">No project</button>`:''}<button type="button" class="quiet" data-pp="cancel">Cancel</button></div>`);
 anchor.closest('details.more-actions,details.chat-menu')?.removeAttribute('open');(anchor.closest('.card')||anchor.closest('.chat-main')||document.body).appendChild(box);const sel=box.querySelector('select');sel.focus();sel.onchange=()=>box.querySelector('[data-pp]').disabled=sel.value===cur;
 box.onclick=async e=>{const b=e.target.closest('[data-pp]');if(!b)return;const k=b.dataset.pp;if(k==='cancel'){box.remove();return}
  const v=k==='none'?'':sel.value;b.disabled=true;
  try{const r=await sharePost('card_project',{suggestion_id:id,project:v});
   const t=(state.suggestions||[]).find(x=>x.id===id);if(t){t.project_node=r.project;t.project=r.project?.name||null}box.remove();toast(r.project?'On '+r.project.name+'.':'Off its project.');if(typeof render==='function')render()}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}}}
const movedText=id=>id==='personal'?t('Moved to Personal'):manyWork()?t('Moved to Work at {}',areaOrg(id)):t('Moved to Work');
async function cardMove(id,area,b,undo){if(b)b.disabled=true;
 try{const r=await sharePost('card_move',{suggestion_id:id,decision_id:crypto.randomUUID(),...(undo?{undo}:{area})});
  document.querySelector('.area-picker')?.remove();await refresh();if(typeof chatId!=='undefined'&&chatId===id&&typeof chatPoll==='function')chatPoll();
  if(undo){toast(t('Undone.'));return}
  // one that asked for it carries on by itself: Preparing shows on it
  toast(movedText(r.area));
  toastEl.append(' ',make('button',{type:'button','data-move-undo':r.decision_id,'data-id':id},t('Undo')));toastFor(15000)}
 catch(err){errCaught(err);toast(err.message,true)}finally{if(b)b.disabled=false}}
function cardAreaPick(id,anchor){const s=(state.suggestions||[]).find(x=>x.id===id)||{},to=moveTargets(s);document.querySelector('.area-picker')?.remove();if(!to.length)return;
 const pick=[s.preparation_move_to,s.area_hint,to.length===1&&to[0].id].find(x=>x&&to.some(a=>a.id===x))||'';
 const box=document.createElement('div');box.className='project-picker area-picker';box.setAttribute('role','dialog');box.setAttribute('aria-label',t('Area for this to-do'));
 setHTML(box,html`<label>${t('Move to')} <select>${pick?'':html`<option value="" disabled selected>${t('Choose…')}</option>`}${to.map(a=>html`<option value="${a.id}"${a.id===pick?html` selected`:''}>${areaName(a.id)}</option>`)}</select></label><div class="actions"><button type="button" class="primary" data-ap="move"${pick?'':html` disabled`}>${t('Move')}</button><button type="button" class="quiet" data-ap="cancel">${t('Cancel')}</button></div>`);
 anchor.closest('details.more-actions,details.chat-menu')?.removeAttribute('open');(anchor.closest('.card')||anchor.closest('.chat-main')||document.body).appendChild(box);
 const sel=box.querySelector('select');sel.focus();sel.onchange=()=>{box.querySelector('[data-ap="move"]').disabled=!sel.value};
 box.onclick=e=>{const b=e.target.closest('[data-ap]');if(!b)return;if(b.dataset.ap==='cancel'){box.remove();return}if(sel.value)cardMove(id,sel.value,b)}}
