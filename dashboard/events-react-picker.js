const RX_CHOICES=[['👍','Thumbs up'],['❤️','Heart'],['😂','Laugh'],['😮','Surprised'],['😢','Sad'],['🙏','Thanks'],
 ['🙌','Raised hands'],['🎉','Celebrate'],['🔥','Fire'],['😍','Love it'],['👏','Clap'],
 ['👎','Thumbs down'],['✅','Check mark'],['🤔','Thinking (an emoji)']];
const rxLocal=new Map(),rxBusy=new Set();
function rxDetails(people,own,counts){
 const shown=[...people.filter(([,e])=>e),...own.map(e=>[t('You'),e])],n=new Map(counts.map(([e,c,m])=>[e,c-(m?1:0)]));
 for(const [,e] of shown)n.set(e,(n.get(e)||0)+1);
 const all=[...n].filter(([,c])=>c>0),total=all.reduce((s,[,c])=>s+c,0);
 return total?rxBadgeHTML(shown.map(([f,e])=>sender(f)+' '+e).join(', '),all.map(([e,c])=>total>1?e+' '+c:e).join(' '),
  shown.length?shown.map(([f,e])=>html`<span translate="no">${e} ${sender(f)}</span>`):all.map(([e,c])=>html`<span>${e} ${c}</span>`)):''
}
function rxRender(o){const people=[...o.rx||[]].filter(([k])=>k!=='owner').map(([,v])=>v),counts=o.rxCounts||[],synced=o.rx?.get('owner'),
 mode=o.reactMode||'',own=new Set(counts.filter(([, ,m])=>m).map(([e])=>e));
 if(synced?.[1])own.add(synced[1]);
 const observed=synced?.[2]||o.rxObservedAt||'',local=rxLocal.get(o.event_id);
 for(const r of [...o.rxSent||[]].reverse()){if(r.outcome!=='sent'||r.at<observed)continue;
  if((mode||o.rxSentMode)!=='multiple')own.clear();if(r.emoji)own.add(r.emoji);else own.delete(r.previous)}
 const selected=local&&local.at>=observed?local.own:[...own],data={people,own:selected,counts,mode};
 return html`${rxDetails(people,selected,counts)}${mode&&!(mode==='mail'&&selected.length)?html`<button class="rx-open" type="button" data-rx-event="${o.event_id}" data-rx="${JSON.stringify(data)}" aria-label="${t('React to message')}" aria-haspopup="dialog" aria-expanded="false">☺︎</button><span class="rx-error" role="status"></span>`:''}`
}
// Chat (main-chat.js): the owner's reaction on a line of The Machine's, with the button for it, and The Machine's on one of theirs
function mcReact(l){const [emoji,at]=l.react||[];return l.who==='machine'?rxRender({event_id:'c'+l.id,reactMode:'replace',rxCounts:emoji?[[emoji,1,true]]:[],rxObservedAt:at}):emoji?rxDetails([['The Machine',emoji]],[],[]):''}
const rxButton=n=>n?.closest?.('.email,[data-rx-wrap]')?.querySelector(':scope>.rx-open:not([hidden])');
let rxMenu,rxAnchor,rxPress;
function rxClose(focus=false){if(!rxAnchor)return;rxAnchor.setAttribute('aria-expanded','false');if(focus)rxAnchor.focus();
 rxMenu.remove();rxAnchor=rxMenu=null}
function rxUpdate(b,data){b.dataset.rx=JSON.stringify(data);const badge=b.previousElementSibling;
 if(badge?.hasAttribute('data-rx-badge'))badge.remove();b.before(htmlNodes(rxDetails(data.people,data.own,data.counts)))}
function rxShow(b,focus=false,more=false){
 if(rxAnchor!==b)rxClose();else rxMenu.remove();
 const data=JSON.parse(b.dataset.rx),mine=data.own.filter(e=>!RX_CHOICES.some(([x])=>x===e)).map(e=>[e,'Remove reaction']),
  choices=more?[...mine,...RX_CHOICES]:[...mine,...RX_CHOICES].slice(0,5);
 rxAnchor=b;b.setAttribute('aria-expanded','true');
 rxMenu=make('div',{class:'rx-menu',role:'dialog','aria-label':t('Message reactions'),popover:'manual'});
 setHTML(rxMenu,html`${choices.map(([e,label])=>html`<button type="button" data-emoji="${e}" aria-label="${t(label)}" aria-pressed="${data.own.includes(e)}">${e}</button>`)}
  <button type="button" data-more aria-label="${t(more?'Fewer reactions':'More reactions')}">${more?'‹':'⋯'}</button>`);
 (b.closest('dialog')||document.body).append(rxMenu);rxMenu.showPopover?.();
 const p=b.parentElement.getBoundingClientRect(),width=Math.min(p.width,224,innerWidth-12);
 const left=Math.max(6,Math.min(b.closest('.chat-msg')?p.left:p.right-width,innerWidth-width-6));
 Object.assign(rxMenu.style,{width:width+'px',left:left+'px',top:Math.min(innerHeight-rxMenu.offsetHeight-6,Math.max(6,p.top-rxMenu.offsetHeight-4))+'px'});
 if(focus)rxMenu.firstElementChild.focus()
}
document.addEventListener('pointerover',e=>{if(e.pointerType!=='mouse'||rxMenu?.contains(e.target))return;const b=rxButton(e.target);if(b&&rxAnchor!==b&&!rxBusy.has(b.dataset.rxEvent))rxShow(b)});
document.addEventListener('pointerout',e=>{if(e.pointerType!=='mouse'||!rxAnchor||rxMenu?.contains(e.relatedTarget)||rxAnchor.parentElement?.contains(e.relatedTarget))return;
 const b=rxAnchor;setTimeout(()=>{if(rxAnchor===b&&!rxMenu?.matches(':hover,:focus-within')&&!b.parentElement?.matches(':hover'))rxClose()},140)});
function rxTouch(e,host=e.target){if(e.pointerType==='mouse'||e.target.closest('button,a,summary'))return;const b=rxButton(host);if(!b)return;
 rxCancel();rxPress={x:e.clientX,y:e.clientY,id:setTimeout(()=>{rxPress=null;if(b.isConnected)rxShow(b)},480)}}
function rxCancel(){clearTimeout(rxPress?.id);rxPress=null}
function rxMove(e){if(rxPress&&Math.hypot(e.clientX-rxPress.x,e.clientY-rxPress.y)>10)rxCancel()}
function rxTouchOn(doc,host){doc.addEventListener('pointerdown',e=>rxTouch(e,host));doc.addEventListener('pointermove',rxMove);
 for(const type of ['pointerup','pointercancel','scroll'])doc.addEventListener(type,rxCancel,true);
 doc.addEventListener('contextmenu',e=>{if(e.pointerType==='touch'&&rxButton(host||e.target))e.preventDefault()})}
rxTouchOn(document);
document.addEventListener('load',({target:f})=>{if(f.className==='email-frame'&&f.contentDocument)rxTouchOn(f.contentDocument,f)},true);
document.addEventListener('keydown',e=>{if(rxAnchor&&e.key==='Escape'){e.preventDefault();e.stopPropagation();rxClose(true)}},true);
document.addEventListener('click',async e=>{
 const open=e.target.closest('.rx-open');if(open){rxShow(open,e.detail===0);return}
 const choice=e.target.closest('.rx-menu button'),b=rxAnchor?.isConnected===false?document.querySelector(`[data-rx-event="${rxAnchor.dataset.rxEvent}"]`):rxAnchor;  // drawn again meanwhile
 if(!choice||!b){if(e.pointerType!=='touch'||rxButton(e.target)!==b)rxClose();return}
 if(choice.hasAttribute('data-more')){rxShow(b,true,rxMenu.querySelectorAll('[data-emoji]').length<10);return}
 if(!e.isTrusted)return;
 const id=b.dataset.rxEvent,chat=id[0]==='c'&&+id.slice(1);if(rxBusy.has(id))return;
 const data=JSON.parse(b.dataset.rx),before=[...data.own],pick=choice.dataset.emoji,
  previous=data.own.includes(pick)?pick:data.mode==='replace'?data.own[0]||'':'',emoji=previous===pick?'':pick;
 if(data.mode==='mail'&&!emoji)return;
 const status=b.nextElementSibling;status.textContent='';rxBusy.add(id);rxClose(e.detail===0);
 data.own=data.mode==='multiple'?before.filter(x=>x!==previous):[];if(emoji)data.own.push(emoji);
 const state=(at=new Date().toISOString())=>{rxLocal.set(chat?id:+id,{own:data.own,at});if(rxLocal.size>100)rxLocal.delete(rxLocal.keys().next().value);
  for(const n of document.querySelectorAll('[data-rx-event="'+id+'"]'))rxUpdate(n,data)};
 state();
 try{const {at}=await(chat?sharePost('main_chat_react',{id:chat,emoji}):sharePost('message_react',{event:+id,emoji,previous}));state(at);if(chat)mcPoll();if(data.mode==='mail')b.hidden=true}
 catch(error){data.own=before;state();status.textContent=error.message||t('Couldn’t change the reaction.')}
 finally{rxBusy.delete(id)}
},true);
