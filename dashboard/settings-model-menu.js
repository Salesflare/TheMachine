// The model menu (LAZY 'press'): what a press on a picker opens, and what a pick saves. The pickers themselves, and the
// press that opens this, are in settings-models.js.
// In the menu only, as a second line: Ultra runs helpers alongside, so it says what it costs
const THINK_HINT={ultra:'Slower, uses more of your plan'};
function cmChoices(which,cur){if(which==='think')return (cmEntry(cur.model)?.levels||[]).map(l=>({value:l,label:thinkLevel(l),hint:THINK_HINT[l]}));
 const ms=state.chat_model?.models||[],many=new Set(ms.map(m=>m.ref.split('/')[0])).size>1,one=ref=>({value:ref,label:modelName(ref),group:many?ref.split('/')[0]:'',name:true});
 // Each provider once, its models under it, in the order the Gateway first lists each provider
 const order=[...new Set(ms.map(m=>m.ref.split('/')[0]))],sorted=[...ms].sort((a,b)=>order.indexOf(a.ref.split('/')[0])-order.indexOf(b.ref.split('/')[0]));
 return [...(cur.model&&!cmEntry(cur.model)?[{...one(cur.model),group:''}]:[]),...sorted.map(m=>one(m.ref))]}
const cmFastItem=cur=>{const ok=cmFastOk(cur.model),on=!!state.chat_model?.fast&&ok;
 return html`<div class="cm-speed" role="group" aria-label="${t('Speed')}"><button type="button" role="menuitemcheckbox" aria-checked="${on}" data-cm-fast${ok?'':html` aria-disabled="true"`}>${raw(CM_CHECK)}<span>${t('Fast')}</span><small>${t(ok?'Quicker replies, at a higher cost':'Not offered for this model')}</small></button></div>`};
async function cmFastSave(on){try{state.chat_model=await sharePost('chat_fast_set',{fast:on});cmPaint('chat')}
 catch(err){errCaught(err);toast(err.message,true);cmPaint('chat')}}
// Saves a pick: Settings' default, Help's own (for this Help chat only) or the open to-do chat's own
async function cmSave(kind,which,value){const cur=cmCurrent(kind)||{};
 const next=which==='model'?{model:value,thinking:cmNearest(cur.thinking,cmEntry(value)?.levels)}:{model:cur.model,thinking:value};
 const post=sharePost;
 try{if(kind==='help'){helpModel=next;cmPaint('help');return}
  if(kind==='default'){state.chat_model=await post('chat_model_default',next);renderChatModel();cmPaint('chat');notice(t('Saved.'));return}
  const s=chatOpen();if(!s)return;const r=await post('chat_model_set',{suggestion_id:s.id,...next});if(chat&&chatOpen()?.id===s.id)chat.model=r.model;cmPaint('chat')}
 catch(err){errCaught(err);toast(err.message,true);renderChatModel();cmPaint(kind==='help'?'help':'chat')}}
// Below when it fits there or there's fair room (it scrolls); else above, in a dialog under the dialog's title when that
// leaves fair room; else wherever there's more room
function cmPlace(m,b){m.style.cssText='';const r=b.getBoundingClientRect(),gap=6,h=m.offsetHeight,fair=Math.min(h,160),below=innerHeight-r.bottom-gap-8,above=r.top-gap-8,
  head=b.closest('dialog[open]')?.querySelector('h2,h3')?.parentElement,under=r.top-gap-Math.max(8,head?head.getBoundingClientRect().bottom+4:8),
  up=below<fair&&(under>=fair||above>below),room=!up?below:under>=fair?under:above;
 m.style.minWidth=Math.max(200,Math.round(r.width))+'px';m.style.maxHeight=Math.max(120,Math.floor(room))+'px';
 if(up)m.style.bottom=Math.round(innerHeight-r.top+gap)+'px';else m.style.top=Math.round(r.bottom+gap)+'px';
 // a picker at the right (Settings rows): the menu's right edge on the picker's, so it grows to the left and stays on screen
 m.style.left='0px';if(r.left+m.offsetWidth>innerWidth-8){m.style.left='auto';m.style.right=Math.round(Math.max(8,innerWidth-r.right))+'px'}
 else m.style.left=Math.round(Math.max(8,r.left))+'px'}
const CM_CHECK=html`<svg class="cm-check" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>`;
function cmMenuClose(focus){const m=$('#cm-menu');if(!m||m.hidden)return;if(m.hidePopover&&m.matches(':popover-open'))m.hidePopover();m.hidden=true;const o=cmOpen;cmOpen=null;if(!o)return;
 const b=o.box.querySelector(`[data-cm-pick="${o.which}"]`);b?.setAttribute('aria-expanded','false');if(focus)b?.focus({preventScroll:true})}
function cmMenuOpen(b,last){const kind=b.dataset.cmKind,which=b.dataset.cmPick,L=cmLists[kind],cur=L?{}:cmCurrent(kind)||{},sel=L?L.value():which==='model'?cur.model:cur.thinking,box=L?b.parentElement:b.closest('#chat-model,#help-model,#model-chats');
 let m=$('#cm-menu');if(!m){m=document.createElement('div');m.id='cm-menu';m.className='fact-menu-list cm-menu';m.setAttribute('role','menu');m.hidden=true;if(m.showPopover)m.popover='manual'}
 // In the trigger's dialog (outside a modal dialog nothing takes the focus), as a popover so the dialog never clips it
 const host=b.closest('dialog[open]')||document.body;if(m.parentNode!==host)host.append(m);m.setAttribute('aria-label',L?L.label:which==='model'?'Model':t('Thinking (a level)'));
 // A provider's models sit in a group under its heading, so a heading never reads as the line under the model above it
 const item=c=>html`<button type="button" role="menuitemradio" aria-checked="${c.value===sel}" data-cm-value="${c.value}"${c.name?html` translate="no"`:''}>${raw(CM_CHECK)}<span>${c.label}</span>${c.hint?html`<small>${c.hint}</small>`:''}</button>`;
 const groups=[];for(const c of L?L.choices():cmChoices(which,cur)){const g=groups.at(-1);if(g&&g.name===c.group)g.items.push(c);else groups.push({name:c.group,items:[c]})}
 setHTML(m,html`${groups.map((g,i)=>g.name?html`<div class="cm-section" role="group" aria-labelledby="cm-g-${i}"><p class="cm-group" id="cm-g-${i}" translate="no">${g.name}</p>${g.items.map(item)}</div>`:g.items.map(item))}${kind==='chat'&&which==='model'?cmFastItem(cur):''}`);
 cmOpen={box,kind,which};b.setAttribute('aria-expanded','true');m.hidden=false;if(m.showPopover&&!m.matches(':popover-open'))m.showPopover();cmPlace(m,b);
 const items=[...m.querySelectorAll('[role=menuitemradio],[role=menuitemcheckbox]')];(last?items.at(-1):items.find(i=>i.getAttribute('aria-checked')==='true')||items[0])?.focus({preventScroll:true})}
// A press on a picker: its menu, or that closes the one it has open. key: an arrow, which always opens it, ArrowUp on the
// last. A picker drawn again while this part was on its way is gone: the next press is on the new one.
function cmPress(b,key){if(!b.isConnected)return;const same=!key&&cmOpen&&cmOpen.box.contains(b)&&cmOpen.which===b.dataset.cmPick;cmMenuClose(false);if(!same)cmMenuOpen(b,key==='ArrowUp')}
document.addEventListener('click',e=>{const f=e.target.closest('#cm-menu [data-cm-fast]');if(f){e.preventDefault();if(f.getAttribute('aria-disabled')==='true')return;const on=f.getAttribute('aria-checked')!=='true';cmMenuClose(true);cmFastSave(on);return}
 const it=e.target.closest('#cm-menu [data-cm-value]');if(it){e.preventDefault();const o=cmOpen,v=it.dataset.cmValue,was=it.getAttribute('aria-checked')==='true';cmMenuClose(true);if(o&&!was)(cmLists[o.kind]?cmLists[o.kind].pick(v):cmSave(o.kind,o.which,v));return}
 if(cmOpen&&!e.target.closest('#cm-menu,[data-cm-pick]'))cmMenuClose(false)});
document.addEventListener('keydown',e=>{const m=$('#cm-menu');if(!cmOpen||!m||m.hidden||!m.contains(e.target))return;const items=[...m.querySelectorAll('[role=menuitemradio],[role=menuitemcheckbox]')],i=items.indexOf(document.activeElement);
 if(e.key==='Escape'){e.preventDefault();e.stopPropagation();cmMenuClose(true);return}
 if(e.key==='Tab'){cmMenuClose(true);return}
 const to={ArrowDown:(i+1)%items.length,ArrowUp:(i-1+items.length)%items.length,Home:0,End:items.length-1}[e.key];if(to!==undefined){e.preventDefault();items[to].focus()}},true);
addEventListener('resize',()=>cmMenuClose(false));// A thread that scrolls under the box (a reply streaming in) moves the menu along with its trigger
document.addEventListener('scroll',e=>{const m=$('#cm-menu');if(!cmOpen||!m||m.contains(e.target))return;const b=cmOpen.box.querySelector(`[data-cm-pick="${cmOpen.which}"]`);if(b?.isConnected)cmPlace(m,b);else cmMenuClose(false)},true);
