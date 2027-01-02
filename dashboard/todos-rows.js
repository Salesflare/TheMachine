// Merge offer on an owner's card: the review thought it is the same as another card. Only the owner's tap merges.
function mergeOther(s){if(s.origin!=='owner'||!s.merge_offer||closed(s))return null;try{const o=JSON.parse(s.merge_offer);return o.kept?null:(state.suggestions||[]).find(x=>x.id===o.card_id&&!closed(x))||null}catch{return null}}
const stillLine=s=>stillAsks(s)?lazyIn('older')?stillNeeded(s):(lazyRun('older',render),''):'';
// Already did this (Fleet.handled_round, family.DONE): someone in the Family closed as done a to-do from the same email or
// bill. One quiet line, who and when, never more; nothing closes by itself. Done is this to-do's own Mark done; Still needed
// keeps it and the line goes (family_still_needed).
const doneBy=s=>{if(closed(s)||!s.done_elsewhere)return null;try{const d=JSON.parse(s.done_elsewhere);return d&&!d.kept&&d.at?d:null}catch{return null}};
function doneElsewhere(s){const d=doneBy(s);if(!d)return '';const day=localeDate(new Date(d.at),DL,{weekday:'short',day:'numeric',month:'short'});
 return html`<div class="done-elsewhere"><span>${d.name?t('{} did this · {}',d.name,day):t('Someone in your Family did this · {}',day)}</span><span class="still-acts"><button type="button" class="ghost" data-id="${s.id}" data-choice="complete">${t('Done')}</button><button type="button" class="quiet" data-done-keep="${s.id}">${t('Still needed')}</button></span></div>`}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-done-keep]');if(!b)return;e.preventDefault();const id=b.dataset.doneKeep;
 if(await goneNow(s=>goneFrom(s.suggestions?.find(x=>x.id===id),'done_elsewhere'),()=>sharePost('family_still_needed',{suggestion_id:id}))){toast(t('Kept'));refresh()}});
// Coming back later (render): a heading per day they come back, then the ones Still needed? set aside
const backDay=s=>{if(setAside(s))return t('Still needed?');const d=new Date(s.snoozed_until),next=new Date();next.setDate(next.getDate()+1);return localDay(d)===localDay(new Date())?'Today':localDay(d)===localDay(next)?'Tomorrow':localeDate(d,DL,{weekday:'long',day:'numeric',month:'short'})};
const laterCards=items=>html`${items.map((s,i)=>html`${i===0||backDay(s)!==backDay(items[i-1])?html`<h3 class="day-head">${backDay(s)}</h3>`:''}${suggestionCard(s,'Later')}`)}`;
function mergeOffer(s){const o=mergeOther(s);return o?html`<div class="merge-offer"><span>Looks like the same as “${o.title}”. Merge?</span><button type="button" class="ghost" data-merge="yes" data-card="${s.id}">Merge</button><button type="button" class="quiet" data-merge="no" data-card="${s.id}">Keep both</button></div>`:''}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-merge]');if(!b)return;e.preventDefault();const id=b.dataset.card,merge=b.dataset.merge==='yes';
 if(!merge){if(await goneNow(s=>goneFrom(s.suggestions?.find(x=>x.id===id),'merge_offer'),()=>sharePost('card_merge',{suggestion_id:id,merge,decision_id:crypto.randomUUID()}))){toast(t('Kept both'));refresh()}return}
 b.disabled=true;try{const r=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'card_merge',args:{suggestion_id:id,merge,decision_id:crypto.randomUUID()}})});
  toast('Merged.');if(chatId===id&&r?.merged)chatGo(r.id);await refresh()}catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});

// Rename: the owner's title is kept over the generated one, on every surface. A field opens over the title in the
// sidebar (the ⋯ on hover, a double click, a right click, a long press on a phone), the chat's header (a click, or
// Rename in its menu) and the card (a click or tap on its title; E). Enter saves, Esc cancels,
// empty puts the old title back. Saved at once on screen; the chat gets a quiet "Renamed" line.
const fine=()=>matchMedia('(hover:hover) and (pointer:fine)').matches;
const ROWS='#side-cards a[href^="#chat="],.chat-side a[href^="#chat="]';
const rowId=a=>a?.getAttribute('href')?.slice(6)||'';
const cardOf=id=>(state.suggestions||[]).find(s=>s.id===id);
let renaming=null;
function renameClose(){document.querySelector('.rename-box')?.remove();renaming=null}
// The field lies on the title and stays there while the page scrolls (a phone's keyboard opening scrolls it too): its
// first line on the title's, in the same type and width so the text breaks where the title's does, never smaller than the
// title it covers, and growing down over the card with what is typed, so nothing under it moves.
function renamePlace(){if(!renaming)return;let el=renaming.el;if(!el?.isConnected)el=renaming.el=titleEl(renaming.id,renaming.prefer);
 const t=document.createRange();if(el)t.selectNodeContents(el);const q=t.getClientRects()[0];if(!q)return;
 const b=renaming.box,i=b.firstChild,of=el.closest('h3')||el,r=of.getBoundingClientRect(),c=getComputedStyle(of),n=parseFloat,pad=n(c.paddingLeft),lh=Math.min(n(c.lineHeight),n(c.fontSize)*1.5);
 for(const k of ['fontSize','fontWeight','letterSpacing'])i.style[k]=c[k];
 b.style.left=r.left+pad-9+'px';b.style.width=r.width-pad*2+18+'px';i.style.lineHeight=lh+'px';i.style.height=0;i.style.height=Math.max(t.getBoundingClientRect().height+6,i.scrollHeight+3)+'px';
 b.style.top=Math.max(8,Math.min(q.top-Math.floor((lh-q.height)/2)-3,innerHeight-b.offsetHeight-8))+'px'}
function renameAt(id,prefer,el=titleEl(id,prefer)){const s=cardOf(id);if(!s||!el)return;renameClose();rowMenuClose();
 const r=el.getBoundingClientRect();if(r.top<64||r.bottom>innerHeight-64)el.scrollIntoView({block:'center'});
 const box=document.createElement('div');box.className='rename-box';
 setHTML(box,html`<textarea maxlength="200" enterkeyhint="done" aria-label="To-do title"></textarea>${s.title_suggested?html`<button type="button" class="rename-reset">Reset to suggested title</button>`:''}`);
 document.body.append(box);const input=box.firstChild;input.value=s.title;renaming={id,box,el,prefer};renamePlace();input.focus();input.select();
 // One paragraph: a pasted line break is a space, and a phone keyboard's own Enter saves
 input.oninput=()=>{const p=input.selectionEnd;if(input.value.includes('\n')){input.value=input.value.replace(/\n/g,' ');input.setSelectionRange(p,p)}renamePlace()};
 input.addEventListener('beforeinput',e=>{if(e.inputType==='insertLineBreak'){e.preventDefault();finish(true)}});
 let done=false;const finish=(save,reset=false)=>{if(done)return;done=true;const v=input.value;renameClose();if(save)renameSave(id,v,reset)};
 input.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();finish(true)}else if(e.key==='Escape'){e.preventDefault();e.stopPropagation();finish(false)}});
 input.addEventListener('blur',()=>setTimeout(()=>{if(!done&&!box.contains(document.activeElement))finish(true)},0));
 const reset=box.querySelector('.rename-reset');if(reset){reset.addEventListener('mousedown',e=>e.preventDefault());reset.onclick=()=>finish(true,true)}}
async function renameSave(id,value,reset=false){const s=cardOf(id);if(!s)return;const title=value.replace(/\s+/g,' ').trim().slice(0,200),before={title:s.title,title_suggested:s.title_suggested};
 if(!reset&&(!title||title===s.title))return; // empty puts the old title back
 if(reset){if(!s.title_suggested)return;Object.assign(s,{title:s.title_suggested,title_suggested:null})}
 else Object.assign(s,{title,title_suggested:title===(s.title_suggested??null)?null:s.title_suggested??before.title});
 localEdits++;render();
 try{await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'card_rename',args:{suggestion_id:id,title:reset?null:title,reset,decision_id:crypto.randomUUID()}})});
  await refresh();if(chatId===id)chatPoll()}
 catch(e){errCaught(e);Object.assign(s,before);localEdits++;render();toast(e.message||'Couldn’t rename the to-do',true)}}
// Where the title of card id is on screen now: the chat header, the card's heading, or its sidebar row.
const shownEl=sel=>[...document.querySelectorAll(sel)].find(n=>n.getClientRects().length)||null;
function titleEl(id,prefer){const css=CSS.escape(id);return(prefer==='row'?shownEl(`#side-cards a[href="#chat=${css}"],.chat-side a[href="#chat=${css}"]`):null)
 ||(chatId===id?document.querySelector('.chat-title'):null)||document.querySelector(`#task-${css} h3 .title-link,#task-${css} h3`)||document.querySelector(`#side-cards a[href="#chat=${css}"]`)}
// The ⋯ on a sidebar row (on hover), and its small menu (also on a right click or a long press).
const rowMore=document.createElement('button');rowMore.type='button';rowMore.className='row-more';rowMore.hidden=true;rowMore.setAttribute('aria-label','More for this to-do');rowMore.title='More';setHTML(rowMore,raw(DOTS));document.body.append(rowMore);
let rowHover=null;
document.addEventListener('mouseover',e=>{if(e.target.closest('.row-more'))return;const a=e.target.closest(ROWS);if(a===rowHover)return;rowHover=a;
 if(!a||!fine()){rowMore.hidden=true;return}const r=a.getBoundingClientRect();Object.assign(rowMore.style,{left:r.right-28+'px',top:r.top+(r.height-24)/2+'px'});rowMore.dataset.id=rowId(a);rowMore.hidden=false});
document.addEventListener('scroll',()=>{rowMore.hidden=true;rowHover=null;rowMenuClose();renamePlace()},true);addEventListener('resize',()=>renamePlace());
function rowMenuClose(){document.querySelector('.row-menu')?.remove()}
// The to-do's own Mark done, Snooze and Not needed, as its buttons name them, with their Undo. Not needed skips the optional why.
const ROW_ACTS=['complete','snooze','reject'];
function rowActs(id){const s=cardOf(id);if(!s||closed(s))return [];const t=document.createElement('template');setHTML(t,suggestionCard(s,'Chat'));
 const found=new Map();for(const b of t.content.querySelectorAll('article>.actions [data-choice]')){const c=b.dataset.choice;if(ROW_ACTS.includes(c)&&!found.has(c))found.set(c,(b.dataset.full||b.textContent).trim())}
 return ROW_ACTS.filter(c=>found.get(c)).map(c=>[c,found.get(c)])}
// Opened from the keyboard: focus goes back to the list after.
let rowMenuKeys=null;
// Below the point; with no room there, above (up), so the row stays in sight.
function rowMenu(id,x,y,keys=null,up=y){rowMenuClose();rowMenuKeys=keys;rowMenuGen++;const m=document.createElement('div');m.className='row-menu';m.setAttribute('role','menu');m.setAttribute('aria-label',cardOf(id)?.title||'');const acts=rowActs(id);
 setHTML(m,html`<button type="button" role="menuitem" data-row-rename="${id}">Rename</button><button type="button" role="menuitem" data-row-open="${id}">Open</button>${acts.length?html`<hr role="separator">${acts.map(([c,label])=>html`<button type="button" role="menuitem" data-row-act="${c}" data-card="${id}">${label}</button>`)}`:''}`);document.body.append(m);
 const r=m.getBoundingClientRect();Object.assign(m.style,{left:Math.max(8,Math.min(x,innerWidth-r.width-8))+'px',top:Math.max(8,y+r.height>innerHeight-8?Math.min(up,innerHeight-8)-r.height:y)+'px'});m.querySelector('button').focus()}
// Focus to the row, or (it left the list) the next or previous one. Once more after the list redraws, unless the
// keyboard went on meanwhile (a menu opened again, focus left the list): a late refocus never takes focus back.
let rowMenuGen=0;
function rowRefocus(id){const k=rowMenuKeys;rowMenuKeys=null;if(!k)return;const gen=rowMenuGen,go=()=>{const rows=[...document.querySelectorAll('#side-cards a[href^="#chat="]')];
 (rows.find(a=>rowId(a)===id)||rows.find(a=>rowId(a)===k.next)||rows.find(a=>rowId(a)===k.prev))?.focus()};go();
 requestAnimationFrame(()=>setTimeout(()=>{const f=document.activeElement;if(gen===rowMenuGen&&(!f||f===document.body||f.closest('#side-cards')))go()},50))}
const rowKeys=a=>{const rows=[...document.querySelectorAll('#side-cards a[href^="#chat="]')],i=rows.indexOf(a);return {next:rowId(rows[i+1]),prev:rowId(rows[i-1])}};
async function rowAct(choice,id){const k=rowMenuKeys;rowMenuClose();
 if(choice==='snooze'){rowMenuKeys=null;openSnooze(id,false,()=>{if(k)$('#snooze-dialog').addEventListener('close',()=>{rowMenuKeys=k;rowRefocus(id)},{once:true})});return}
 try{const go=saveDecision(id,choice,'');rowMenuKeys=k;rowRefocus(id);await go}catch(err){errCaught(err);toast(err.message,true)}}
rowMore.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();const r=rowMore.getBoundingClientRect();rowMenu(rowMore.dataset.id,r.left,r.bottom+4,null,r.top-4)});
document.addEventListener('click',e=>{const rn=e.target.closest('[data-row-rename]'),op=e.target.closest('[data-row-open]'),act=e.target.closest('.row-menu [data-row-act]');
 if(rn){e.preventDefault();const id=rn.dataset.rowRename;rowMenuKeys=null;rowMenuClose();renameAt(id,'row');return}
 if(op){e.preventDefault();rowMenuKeys=null;rowMenuClose();chatGo(op.dataset.rowOpen);return}
 if(act){e.preventDefault();rowAct(act.dataset.rowAct,act.dataset.card);return}
 if(!e.target.closest('.row-menu'))rowMenuClose()});
// Arrows, Home and End move; Esc or Tab closes.
document.addEventListener('keydown',e=>{const m=document.querySelector('.row-menu');if(!m)return;
 if(e.key==='Escape'){const id=m.querySelector('[data-row-open]')?.dataset.rowOpen;rowMenuClose();e.stopPropagation();e.preventDefault();rowRefocus(id);return}
 if(e.key==='Tab'){rowMenuKeys=null;rowMenuClose();return}
 const items=[...m.querySelectorAll('button')],i=items.indexOf(document.activeElement),to={ArrowDown:i+1,ArrowUp:i-1,Home:0,End:items.length-1}[e.key];
 if(to===undefined)return;e.preventDefault();e.stopPropagation();items[(to+items.length)%items.length]?.focus()},true);
document.addEventListener('contextmenu',e=>{const a=e.target.closest(ROWS);if(!a)return;e.preventDefault();
 // From the keyboard (no right button, no finger): under the row
 const r=a.getBoundingClientRect();e.button!==2&&e.pointerType!=='touch'?rowMenu(rowId(a),r.left+16,r.bottom+4,rowKeys(a),r.top-4):rowMenu(rowId(a),e.clientX,e.clientY)});
document.addEventListener('dblclick',e=>{const a=e.target.closest(ROWS);if(!a)return;e.preventDefault();const id=rowId(a);requestAnimationFrame(()=>renameAt(id,'row'))});
// A long press on a row on a phone opens the same menu; the tap that ends it doesn't open the card.
{let timer=null,pressed=false,start=null;
 document.addEventListener('touchstart',e=>{const a=e.target.closest(ROWS);if(!a||e.touches.length!==1)return;pressed=false;const t=e.touches[0];start=[t.clientX,t.clientY];
  clearTimeout(timer);timer=setTimeout(()=>{pressed=true;navigator.vibrate?.(10);{const r=a.getBoundingClientRect();rowMenu(rowId(a),start[0],r.bottom+4,null,r.top-4)}},500)},{passive:true});
 document.addEventListener('touchmove',e=>{if(timer&&start&&Math.hypot(e.touches[0].clientX-start[0],e.touches[0].clientY-start[1])>8){clearTimeout(timer);timer=null}},{passive:true});
 // Nor does it pick from the menu under the finger
 document.addEventListener('touchend',()=>{clearTimeout(timer);timer=null;if(pressed)setTimeout(()=>{pressed=false},400)},{passive:true});
 document.addEventListener('click',e=>{if(pressed&&(e.target.closest(ROWS)||e.target.closest('.row-menu'))){e.preventDefault();e.stopImmediatePropagation();pressed=false}},true)}
// Rename in the chat header's menu; a click on the chat's title; a click or tap on a to-do's title (Ctrl or Cmd click
// still opens its chat in a new tab, and Chat › on its last row opens it here).
document.addEventListener('click',e=>{const b=e.target.closest('[data-rename]');if(b){e.preventDefault();e.stopPropagation();b.closest('details')?.removeAttribute('open');const id=b.dataset.rename;requestAnimationFrame(()=>renameAt(id));return}
 const ct=e.target.closest('.chat-title');if(ct&&chatId){e.preventDefault();renameAt(chatId);return}
 const tl=e.target.closest('.card h3 .title-link');if(tl&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey){const id=tl.closest('article')?.id.replace(/^task-/,'');if(cardOf(id)){e.preventDefault();e.stopPropagation();renameAt(id,0,tl)}}},true);
document.addEventListener('mouseover',e=>{const t=e.target.closest('.card h3 .title-link');if(t&&fine())t.title='Click to rename'});
