const RX_CHOICES=[['👍','Thumbs up'],['❤️','Heart'],['😂','Laugh'],['😮','Surprised'],['😢','Sad'],['🙏','Thanks'],
 ['🙌','Raised hands'],['🎉','Celebrate'],['🔥','Fire'],['😍','Love it'],['👏','Clap'],
 ['👎','Thumbs down'],['✅','Check mark'],['🤔','Thinking (an emoji)']];
const rxLocal=new Map(),rxBusy=new Set();
// A Slack workspace's own emoji (":party-parrot:"): left for its picture where there is one (ownEmo), else its name
const rxSays=(e,pics)=>/^:[^\s:]+:$/.test(e)&&!pics?.[e.slice(1,-1)]?e.slice(1,-1):e;
function rxDetails(people,own,counts,pics){const says=e=>rxSays(e,pics);
 const shown=[...people.filter(([,e])=>e),...own.map(e=>[t('You'),e])],n=new Map(counts.map(([e,c,m])=>[e,c-(m?1:0)]));
 for(const [,e] of shown)n.set(e,(n.get(e)||0)+1);
 const all=[...n].filter(([,c])=>c>0),total=all.reduce((s,[,c])=>s+c,0);
 return total?rxBadgeHTML(shown.map(([f,e])=>sender(f)+' '+rxSays(e)).join(', '),all.map(([e,c])=>total>1?says(e)+' '+c:says(e)).join(' '),
  shown.length?shown.map(([f,e])=>html`<span translate="no">${says(e)} ${sender(f)}</span>`):all.map(([e,c])=>html`<span>${says(e)} ${c}</span>`)):''
}
function rxRender(o){const people=[...o.rx||[]].filter(([k])=>k!=='owner').map(([,v])=>v),counts=o.rxCounts||[],synced=o.rx?.get('owner'),
 mode=o.reactMode||'',own=new Set(counts.filter(([, ,m])=>m).map(([e])=>e));
 if(synced?.[1])own.add(synced[1]);
 const observed=synced?.[2]||o.rxObservedAt||'',local=mode!=='line'&&rxLocal.get(o.event_id);
 for(const r of [...o.rxSent||[]].reverse()){if(r.outcome!=='sent'||r.at<observed)continue;
  if((mode||o.rxSentMode)!=='multiple')own.clear();if(r.emoji)own.add(r.emoji);else own.delete(r.previous)}
 const selected=local&&local.at>=observed?local.own:[...own],data={people,own:selected,counts,mode,...[...selected,...counts.map(([e])=>e)].some(e=>e[0]===':')&&{pics:o.emoji}};
 return html`${rxDetails(people,selected,counts,o.emoji)}${mode&&!(mode==='mail'&&selected.length)?html`<button class="rx-open" type="button" data-rx-event="${o.event_id}" data-rx="${JSON.stringify(data)}" aria-label="${t(o.line?'More options':'React to message')}" aria-haspopup="dialog" aria-expanded="false">${mode==='line'?'⋯':'☺︎'}</button><span class="rx-error" role="status"></span>`:''}`
}
// Chat (main-chat.js): the badge on a line and the button for its box. One of The Machine's has the emojis, every one has its time, Copy (where it has words) and Delete. Also one taken back says when, or what was picked here would stay over it
function mcReact(l){const [emoji,at]=l.react||[],his=l.who==='machine';return ownEmo({event_id:'c'+l.id,emoji:l.emoji},rxRender({line:1,event_id:'c'+l.id,emoji:l.emoji,reactMode:his&&mc.d.reactions?'replace':'line',
 ...his?{rxCounts:emoji?[[emoji,1,true]]:[],rxObservedAt:at}:emoji&&{rx:new Map([['',['The Machine',emoji]]])}}))}
const rxLine=b=>b?.dataset.rxEvent[0]==='c'&&+b.dataset.rxEvent.slice(1);
const rxSaid=b=>[...mc.older,...mc.d.lines].find(l=>l.id===rxLine(b));
const rxButton=n=>n?.closest?.('.email,[data-rx-wrap]')?.querySelector(':scope>.rx-open:not([hidden])');
let rxMenu,rxAnchor,rxPress;
function rxClose(focus=false){if(!rxAnchor)return;rxAnchor.setAttribute('aria-expanded','false');if(focus)rxAnchor.focus();
 rxMenu.remove();rxAnchor=rxMenu=null}
function rxUpdate(b,data){b.dataset.rx=JSON.stringify(data);const badge=b.previousElementSibling;
 if(badge?.hasAttribute('data-rx-badge'))badge.remove();b.before(htmlNodes(rxDetails(data.people,data.own,data.counts,data.pics)))}
function rxShow(b,focus=false,more=false){
 if(rxAnchor!==b)rxClose();else rxMenu.remove();
 const data=JSON.parse(b.dataset.rx),{own}=data,all=more?RX_CHOICES:RX_CHOICES.slice(0,5),  // one of their own is always among them
  choices=[...own.filter(e=>!all.some(([x])=>x===e)).map(e=>RX_CHOICES.find(([x])=>x===e)||[e]),...all].slice(0,more?99:5),l=rxLine(b)&&rxSaid(b);
 rxAnchor=b;b.setAttribute('aria-expanded','true');
 rxMenu=make('div',{class:'rx-menu',role:'dialog','aria-label':t(l?'More options':'Message reactions'),popover:'manual'});
 setHTML(rxMenu,html`${data.mode==='line'?'':html`${choices.map(([e,label])=>html`<button type="button" data-emoji="${e}" aria-label="${label?t(label):rxSays(e)}" aria-pressed="${own.includes(e)}">${rxSays(e,data.pics)}</button>`)}
  <button type="button" data-more="${more?'':1}" aria-label="${t(more?'Fewer reactions':'More reactions')}">${more?'‹':'⋯'}</button>
  ${own.map(e=>html`<button type="button" class="rx-back" data-emoji="${e}">${t('Remove reaction')}${own.length>1?' '+rxSays(e,data.pics):''}</button>`)}`}${l?html`<div class="rx-line"><time datetime="${l.at}">${fmtHM(l.at)}</time>${l.text&&!l.sticker?html`<button type="button" data-rx-copy>${t('Copy')}</button>`:''}<button type="button" data-rx-delete>${t('Delete')}</button></div>`:''}`);
 (b.closest('dialog')||document.body).append(rxMenu);rxMenu.showPopover?.();
 const p=b.parentElement.getBoundingClientRect();if(!l||data.mode!=='line')rxMenu.style.width=Math.min(l?224:p.width,224,innerWidth-12)+'px';
 const width=rxMenu.offsetWidth,height=rxMenu.offsetHeight,left=Math.max(6,Math.min(l&&!b.closest('.you')?p.left:p.right-width,innerWidth-width-6)),above=p.top-height-4;
 // In Chat it stands below a line that has no room above it
 Object.assign(rxMenu.style,{left:left+'px',top:Math.min(innerHeight-height-6,l&&above<b.closest('.chat-log').getBoundingClientRect().top?p.bottom+4:Math.max(6,above))+'px'});
 if(focus)rxMenu.querySelector('button').focus()
}
document.addEventListener('pointerover',e=>{if(e.pointerType!=='mouse'||rxMenu?.contains(e.target))return;const b=rxButton(e.target);if(b&&!rxLine(b)&&rxAnchor!==b&&!rxBusy.has(b.dataset.rxEvent))rxShow(b)});
document.addEventListener('pointerout',e=>{if(e.pointerType!=='mouse'||!rxAnchor||rxLine(rxAnchor)||rxMenu?.contains(e.relatedTarget)||rxAnchor.parentElement?.contains(e.relatedTarget))return;
 const b=rxAnchor;setTimeout(()=>{if(rxAnchor===b&&!rxMenu?.matches(':hover,:focus-within')&&!b.parentElement?.matches(':hover'))rxClose()},140)});
// Where there is nothing to react with, a long press selects text as it always did
const rxHeld=n=>{const b=rxButton(n);return rxLine(b)&&!mc.d.reactions?null:b};
function rxTouch(e,host=e.target){if(e.pointerType==='mouse'||e.target.closest('button,a,summary'))return;const b=rxHeld(host);if(!b)return;
 rxCancel();rxPress={x:e.clientX,y:e.clientY,id:setTimeout(()=>{rxPress=null;if(b.isConnected)rxShow(b)},480)}}
function rxCancel(){clearTimeout(rxPress?.id);rxPress=null}
function rxMove(e){if(rxPress&&Math.hypot(e.clientX-rxPress.x,e.clientY-rxPress.y)>10)rxCancel()}
function rxTouchOn(doc,host){doc.addEventListener('pointerdown',e=>rxTouch(e,host));doc.addEventListener('pointermove',rxMove);
 for(const type of ['pointerup','pointercancel','scroll'])doc.addEventListener(type,rxCancel,true);
 doc.addEventListener('contextmenu',e=>{if(e.pointerType==='touch'&&rxHeld(host||e.target))e.preventDefault()})}
rxTouchOn(document);
for(const type of ['wheel','touchmove'])document.addEventListener(type,e=>{if(rxLine(rxAnchor)&&!rxMenu.contains(e.target))rxClose()},{passive:true});  // scrolled by hand, not by a new line
document.addEventListener('load',({target:f})=>{if(f.className==='email-frame'&&f.contentDocument)rxTouchOn(f.contentDocument,f)},true);
document.addEventListener('keydown',e=>{if(rxAnchor&&e.key==='Escape'){e.preventDefault();e.stopPropagation();rxClose(true)}},true);
document.addEventListener('click',async e=>{
 const open=e.target.closest('.rx-open');if(open){rxShow(open,e.detail===0);return}
 const choice=e.target.closest('.rx-menu button'),b=rxAnchor?.isConnected===false?document.querySelector(`[data-rx-event="${rxAnchor.dataset.rxEvent}"]`):rxAnchor;  // drawn again meanwhile
 if(!choice||!b){const at=rxButton(e.target),same=at&&b&&at.dataset.rxEvent===b.dataset.rxEvent,line=rxLine(at);
  // A badge in Chat, or one with a reaction of their own, opens it too. Elsewhere it still says who reacted
  if(at&&e.target.closest('[data-rx-badge]>summary')&&(line||JSON.parse(at.dataset.rx).own.length)){if(line)e.preventDefault();
   if(!same)rxShow(at,e.detail===0);else if(line||e.pointerType==='touch')rxClose();return}
  if(e.pointerType!=='touch'||!same)rxClose();
  // A click or a tap on a line in Chat opens its box
  if(line&&!same&&!e.target.closest('button,a,summary')&&!String(getSelection()))rxShow(at);return}
 if('rxCopy' in choice.dataset){const l=rxSaid(b);rxClose(e.detail===0);if(!l)return;
  try{await navigator.clipboard.writeText(plainDraft(l.text));toast(t('Copied.'))}catch(err){errCaught(err);toast(t('Couldn’t copy automatically. Select the text to copy it.'),true)}return}
 if('rxDelete' in choice.dataset){rxClose();if(e.detail===0)mcEl('#mc-input').focus();mcRemove(rxLine(b));return}
 if(choice.hasAttribute('data-more')){rxShow(b,true,!!choice.dataset.more);return}
 if(!e.isTrusted)return;
 const id=b.dataset.rxEvent,chat=rxLine(b);if(rxBusy.has(id))return;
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
