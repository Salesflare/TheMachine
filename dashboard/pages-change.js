// A page changed (pages.js, loaded with it): by saying it in the field at the bottom, or by hand: each block's ⋯ (its actions; dragged, it moves the block), the owner's
// own words typed in place, a cell of a table read from messages corrected, and items ticked.
PAGE_MARKS.push(['m-page','#pages:not([hidden])>.pg-say']);pageMarks();  // "Update ready" stays above the field
// The field at the bottom, with a few sentences to start from while the page is empty
const PG_SEND=raw('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>');
const pgSayForm=(n,said)=>html`<form class="pg-say" data-pg-say>${n.blocks.length||n.wants||n.work||pgBusy||pgSay||!pgStarts.length?'':html`<div class="chat-picks">${pgStarts.map(s=>html`<button type="button" class="chat-say" data-pg="start">${s}</button>`)}</div>`}
 <div class="pg-note" role="status"></div>
 <div class="chat-box"><textarea id="pg-ask" rows="1" maxlength="1000" placeholder="${n.blocks.length?t('Say what to change'):t('What should this page show?')}" aria-label="${t('Say what to change')}"${pgBusy?html` readonly`:''}>${said}</textarea>
 <button class="chat-send" aria-label="${t('Change')}" title="${t('Change')}">${PG_SEND}</button></div></form>`;
// That its numbers are still the ones it opened with (pagesDraw): it takes long, or it didn't work out
const pgBehind=()=>{const at=typeof pagesShown.first==='string'?pagesShown.first:pagesShown.first?'':new Date(pgRead).toISOString();
 return !pgOld||pgOld==='slow'&&!pagesShown.first?'':html`<div class="pg-old">${pgOld==='slow'?at?htmlT('Still reading. These numbers are from {}.',sinceTime(at)):t('Still reading the numbers…'):at?htmlT('Couldn’t read the latest numbers. These are from {}.',sinceTime(at)):t('Couldn’t read the numbers. It tries again by itself.')}</div>`};
// The line above the field: what is going on, what a change did (with Undo), or why it didn't
const pgTell=()=>{const x=pgView.querySelector('.pg-note');if(x)setHTML(x,pgBusy?html`<span class="pg-work">${pgBusy>1?t('Still working. You can go on with the page.'):pagesShown.blocks.length?t('Changing the page…'):t('Making the page…')}</span>`:html`${pgSay?html`<div>${pgSay}</div>`:''}${pgBehind()}${pgWork(pagesShown.work)}${pgOffer&&pagesShown.again?html`<small>${t('Not quite right?')} <button type="button" class="link" data-pg="remake">${t('Make it again')}</button></small>`:''}`)};
// The work on the page: what it does now, with Stop; why it waits; or what is left of it, with the way on
const pgStep=(d,fast)=>!d&&fast?pagesShown.blocks.length?t('Changing the page…'):t('Making the page…'):!d||d.do==='look'?t('Looking in your messages…'):d.do==='search'?t('Searching for “{}”…',d.what):d.do==='data'?t('Looking up what the page needs…'):d.do==='check'?t('Checking the page…'):t('Reading your messages…');
function pgWork(w){if(!w||w.quiet)return '';const act=(what,label)=>html`<button type="button" class="link" data-pg="${what}">${label}</button>`;
 const there=pagesShown.blocks.length;
 if(w.state==='part')return html`<div>${w.fast?w.why==='gone'?t('Something this page was made from is deleted.'):w.why==='limit'?t('Your AI is at its limit. Try again later.'):w.why==='stopped'?there?t('Stopped, so nothing changed.'):t('Stopped.'):there?t('That didn’t work, so nothing changed.'):t('That didn’t work out.'):w.why==='stopped'?t('Stopped. Part of the page isn’t filled.'):w.why==='failed'?t('It stopped halfway.'):t('Part of the page isn’t filled yet.')} ${act('go_on',w.why==='gone'?t('Make it again'):w.why==='failed'||w.fast&&w.why==='limit'?t('Try again'):t('Go on'))}</div>`;
 return html`<div>${w.why==='limit'?t('Your AI is at its limit. Goes on after {}.',fmtHM(new Date(w.until*1000))):html`<span class="pg-work">${w.behind?t('Waits for another page to be ready…'):pgStep(w.doing,w.fast)}</span>`} ${act('stop',t('Stop'))}</div>${w.why==='limit'?'':html`<small>${w.long?t('This one takes longer. You can leave the page and get a notification when it’s ready.'):w.fast?t('This takes about a minute. You can leave the page.'):t('This can take a few minutes. You can leave the page.')}</small>`}`}
// What a change did, in a few words, next to Undo
function pgDone(done,fresh){if(fresh&&done.some(d=>d[0]==='added'))return t('Page made');if(done.length>1)return t('{} changes made',done.length);
 const [what,x]=done[0];if(what==='period')return pgDays(x);if(what==='source')return t('Now about {}',x);const b=pgBlock(x),name=b&&pgName(b);
 return what==='added'?t('Added: {}',name):what==='removed'?t('Removed: {}',x):what==='moved'?t('Moved: {}',name):what==='renamed'?t('Renamed'):t('Changed: {}',name)}
// The one way a page changes: ops from a tap, or the owner's sentence (say). quiet: their own typing, already on screen
async function pgDo(ask,quiet){const id=pagesShown.id,empty=!pagesShown.blocks.length,r=await pgPost({op:'shape',id,...ask});
 if(pagesShown?.id!==id)return r;pgAsk++;  // a read that was under way shows the page from before this
 if(r.slow){pgSaid=ask.say;pgSay=pgFailed(t('That took too long, so nothing changed.'));pgBusy=0;pgPaint();return r}
 pagesShown=r.page;if(quiet&&!pgLate){pageHead();return r}
 const did=r.done.length&&!(ask.say&&pgMaking(r.page))?html`${pgDone(r.done,ask.say&&empty)} <button type="button" class="link" data-pg="undo">${t('Undo')}</button>`:'';
 if(ask.say){pgBusy=0;pgOffer=true;pgAsked=ask.say;if(!did&&r.cannot&&r.cannot.why!=='unclear')pgSaid=ask.say}pgSay=r.page.wants?null:did&&r.cannot?html`<div>${did}</div><div>${pgCannot(r.cannot)}</div>`:did||(r.cannot?pgCannot(r.cannot):null);pgTake(r);pgFit();
 const el=r.done.map(d=>pgView.querySelector(`[data-key="${CSS.escape(String(d[1]))}"]`)).find(Boolean);
 if(el&&!empty){el.scrollIntoView({block:'nearest'});if(ask.say){el.classList.add('flash');setTimeout(()=>el.classList.remove('flash'),1700)}}
 return r}
// Why (part of) a sentence couldn't be done, and the one thing that helps
const pgCannot=c=>c.why==='connect'?html`${t('That needs {}.',c.name)} <a href="#connect=${c.service}">${t('Connect')}</a>`
 :c.why==='reading'?t('{} is still reading. Try again when it’s done.',c.name)
 :c.why==='brand'?t('{} doesn’t follow {}. It follows {}.',c.name,c.what,c.has)
 :c.why==='many'?t('A chart compares up to {} at once.',c.what):c.why==='chat'?html`${t('This field only changes the page.')} <button type="button" class="link" data-pg="chat">${t('Open in chat')}</button>`
 :c.why==='same'?c.what?t('“{}” already shows that.',c.what):t('The page already shows that.')
 :c.why==='unsaid'?t('It wasn’t clear what to change. Name the part of the page and what it should show.')
 :c.why==='page'?html`${c.what?t('A page can’t do this: {}.',c.what):t('A page can’t do that.')} ${t('It can show numbers, charts over time, tables, lists and your own words.')}`
 :c.why==='compare'?c.what?t('{} gives only the latest numbers for “{}”, so there is no period before to compare with.',c.name,c.what):html`${t('Charts and numbers compare the first day with the last.')}${c.has.length?html` ${t('These tables compare with the period before: {}.',c.has.join(', '))}`:''}`
 :c.why==='unclear'&&c.what?c.what:c.what?t('Nothing was found about “{}”.',c.what):t('Nothing was found about that.');
// The sentence goes along to a new to-do, whose chat answers and does things: filled in there, not sent
let pgAsked='';PG_ACT.chat=()=>newTodo({text:pgAsked},true);
const pgFailed=why=>html`${why} <button type="button" class="link" data-pg="resend">${t('Try again')}</button>`;
async function pgAskSend(){const f=$('#pg-ask'),say=f.value.trim(),id=pagesShown.id;if(!say||pgBusy)return;pgBusy=1;pgSay=null;f.readOnly=true;f.blur();pgSaid=say;pgTell();pgFit();pgView.querySelector('.chat-picks')?.remove();
 const slow=setTimeout(()=>{pgBusy=2;pgTell()},6000);
 try{pgSaid='';await pgDo({say})}
 catch(e){errCaught(e);pgBusy=0;if(pagesShown?.id===id){pgSaid=say;pgSay=pgFailed(t('That didn’t work, so nothing changed.'));pgPaint()}}
 finally{clearTimeout(slow);pgBusy=0;if(pagesShown?.id===id&&$('#pg-ask')){$('#pg-ask').readOnly=false;pgTell();pgFit()}}}
// By hand
const pgMenu=(b,i)=>pagesShown.look?'':html`<details class="fact-menu pg-grip"><summary aria-label="${t('Actions for: {}',b.type==='text'?b.text.slice(0,40):pgName(b))}" title="${t('Drag to move, tap for more')}">⋯</summary><div class="fact-menu-list" role="menu">
 ${i?html`<button type="button" role="menuitem" data-pg="up">${t('Move up')}</button>`:''}${i<pagesShown.blocks.length-1?html`<button type="button" role="menuitem" data-pg="down">${t('Move down')}</button>`:''}
 ${b.type==='text'?'':html`<button type="button" role="menuitem" data-pg="name">${t('Rename')}</button>`}
 ${b.type==='chart'?html`<button type="button" role="menuitem" data-pg="as">${b.as==='table'?t('Show as a line'):t('Show as a table')}</button>${b.made?'':html`<button type="button" role="menuitem" data-pg="own">${b.days?t('Same period as the page'):t('Its own period')}</button>`}`:''}
 ${b.type==='list'&&b.items.some(x=>!x.done&&!x.todo)?html`<button type="button" role="menuitem" data-pg="todos">${t('Add open ones to To-dos')}</button>`:''}
 <button type="button" role="menuitem" class="danger" data-pg="remove">${t('Remove')}</button></div></details>`;
const PG_ON={up:(b,i)=>({op:'move',to:i-1}),down:(b,i)=>({op:'move',to:i+1}),remove:()=>({op:'remove'}),own:b=>({op:'set',days:b.days?null:pagesShown.days}),as:b=>({op:'set',as:b.as==='table'?'line':'table'}),
 with:(b,i,el)=>({op:'set',with:[...b.with,el.dataset.brand]}),without:(b,i,el)=>({op:'set',with:b.with.filter(x=>x!==el.dataset.brand)})};
async function pgTapped(a,el){const card=el.closest('[data-key]'),b=pgBlock(card.dataset.key);
 if(a==='name')return pgField(card.querySelector('h3'),b.title||(b.type==='list'?'':b.name),t('Name'),100,title=>({op:'set',key:b.key,title}));
 if(a==='cell'){const [i,j]=el.dataset.at.split(',');return pgField(el.parentNode,b.rows[i][j],b.columns[j],300,value=>({op:'set',key:b.key,cell:[b.keys[i],b.columns[j]],value}))}
 if(a==='todos'){const r=await pgPost({op:'todos',id:pagesShown.id,key:b.key});pgSay=r.made===1?t('1 to-do added'):t('{} to-dos added',r.made);pgTake(r);return pgFit()}
 return pgDo({ops:[{key:b.key,...PG_ON[a](b,pagesShown.blocks.indexOf(b),el)}]})}
// One value typed in its place: Enter or leaving keeps it, Escape doesn't
function pgField(box,was,label,most,op){const x=make('textarea',{rows:'1','aria-label':label,maxlength:String(most)});x.value=was;box.replaceChildren(x);pgFit();x.focus();x.select();let off=false;
 const end=save=>{if(off)return;off=true;const v=x.value.trim();x.blur();if(save&&v!==was)pgDo({ops:[op(v)]}).catch(e=>{pgOops(e);pgPaint()});else pgPaint()};
 x.onblur=()=>end(true);x.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();end(true)}if(e.key==='Escape')end(false)}}
// The owner's own words, saved when they leave the field. Lines that start with a dash become a list
const pgLines=s=>s.split('\n').map(x=>/^\s*(?:[-*•]|\[ ?\])\s+(.+)/.exec(x)?.[1]);
async function pgWrote(el){const v=el.value.trim(),card=el.closest('[data-key]'),b=card&&pgBlock(card.dataset.key),d=el.dataset,set=(ops,quiet)=>pgDo({ops},quiet);
 if('pgTitle' in d){if(v&&v!==pagesShown.title)await set([{op:'rename',title:v}],true);else if(!v)el.value=pagesShown.title}
 else if('pgWrite' in d){if(!v)return;el.value='';const items=pgLines(v);await set([items.every(Boolean)?{op:'add',type:'list',items}:{op:'add',type:'text',text:v}]).catch(e=>{pgView.querySelector('.pg-write').value=v;pgFit();throw e})}
 else if('pgText' in d){if(v!==b.text)await set([v?{op:'set',key:b.key,text:v}:{op:'remove',key:b.key}],!!v)}
 else if('pgItem' in d){const i=+d.pgItem,items=b.items.map(x=>({...x}));if(v===(items[i]?.text||''))return;
  if(!v)items.splice(i,1);else if(items[i])items[i].text=v;else items.push({text:v});
  await set([items.length?{op:'set',key:b.key,items}:{op:'remove',key:b.key}],!!v&&i<b.items.length)}}
let pgSaving=Promise.resolve();
document.addEventListener('focusout',e=>{if(pagesShown&&e.target.matches?.('[data-pg-title],[data-pg-write],[data-pg-text],[data-pg-item]'))pgSaving=pgWrote(e.target).catch(pgOops).then(()=>{if(pgLate)pgPaint()})});
document.addEventListener('keydown',e=>{const x=e.target;if(e.key!=='Enter'||e.isComposing||!x.dataset)return;
 if('pgTitle' in x.dataset){e.preventDefault();x.blur()}
 if('pgItem' in x.dataset){e.preventDefault();const key=x.closest('[data-key]').dataset.key,i=+x.dataset.pgItem+1;x.blur();pgSaving.then(()=>pgView.querySelector(`[data-key="${key}"] [data-pg-item="${i}"]`)?.focus())}});
// An item that is a to-do too is done there
async function pgTicked(b,i,done){const x=b.items[i];if(!x.todo)return pgDo({ops:[{op:'set',key:b.key,items:b.items.map((it,k)=>k===i?{...it,done}:it)}]},true);
 await decidePost(x.todo,{choice:done?'complete':'reopen',feedback:'',decision_id:crypto.randomUUID()});x.done=done;refresh()}
document.addEventListener('change',e=>{const x=e.target;if(pgView.hidden||!pagesShown||!x.dataset)return;const b=pgBlock(x.closest('[data-key]')?.dataset.key);
 if('pgDays' in x.dataset)pgDo({ops:[b?{op:'set',key:b.key,days:+x.value}:{op:'period',days:+x.value}]}).catch(pgOops);
 if('pgBoard' in x.dataset)pgDo({ops:[{op:'source',from:x.dataset.pgBoard,to:x.value}]}).catch(pgOops);
 if('pgDone' in x.dataset)pgTicked(b,+x.dataset.pgDone,x.checked).catch(err=>{x.checked=!x.checked;pgOops(err)})});
// Dragged by its ⋯, a block moves with the finger; a tap (under 6px) opens its menu
{let d=null;
 pgView.addEventListener('pointerdown',e=>{const s=e.target.closest('.pg-grip>summary');if(!s||e.button)return;d={y:e.clientY,id:e.pointerId,s,card:s.closest('.pg-b'),on:false}});
 addEventListener('pointermove',e=>{if(!d||e.pointerId!==d.id)return;if(!d.on){if(Math.abs(e.clientY-d.y)<6)return;d.on=true;d.s.parentNode.open=false;d.card.classList.add('drag');d.from=pagesShown.blocks.indexOf(pgBlock(d.card.dataset.key));d.s.setPointerCapture(e.pointerId)}
  const all=[...pgView.querySelectorAll('.pg-b')],mid=c=>{const r=c.getBoundingClientRect();return r.top+r.height/2};
  const past=all.filter(c=>c!==d.card&&mid(c)<e.clientY).at(-1),base=d.card.offsetTop;if(past?past.nextElementSibling!==d.card:all[0]!==d.card){past?past.after(d.card):all[0].before(d.card);d.y+=d.card.offsetTop-base}
  d.card.style.transform=`translateY(${e.clientY-d.y}px)`;if(e.clientY<80)scrollBy(0,-12);else if(e.clientY>innerHeight-150)scrollBy(0,12)});
 const up=e=>{if(!d||e.pointerId!==d.id)return;const g=d;d=null;if(!g.on)return;g.card.classList.remove('drag');g.card.style.transform='';
  g.s.addEventListener('click',c=>c.preventDefault(),{once:true,capture:true});const to=[...pgView.querySelectorAll('.pg-b')].indexOf(g.card);if(to!==g.from)pgDo({ops:[{op:'move',key:g.card.dataset.key,to}]}).catch(x=>{pgOops(x);pgPaint()})};
 addEventListener('pointerup',up);addEventListener('pointercancel',up)}
