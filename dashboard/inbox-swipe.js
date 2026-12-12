// A lazy part (dashboard_parts.LAZY 'ibswipe', loaded by inboxView): an Inbox row swiped with a finger, as Gmail's and
// Apple Mail's phone apps have it. Right is Mark done (a check on green), left is Snooze (a clock on amber), or
// Unsnooze and Reopen where that's the row's own button (inbox-actions.js ibButtons): a row's swipes are its buttons.
// The color and icon show as the row slides; past the commit point (IB_SWIPE.commit of the row's width) the icon
// grows, the phone ticks once (navigator.vibrate: the app shell has no haptics of its own), and letting go slides the
// row out and runs it. Short of it, the row springs back; a fast fling commits too. Snooze opens the Later picker,
// and the row comes back when it's closed without a pick. Done and Snooze keep their Undo toast (ibSave).
// - A scroll stays a scroll: the row moves only once the finger clearly goes sideways (ibSwipeLock), and the list's
//   touch-action (pan-y) leaves the up and down to the browser.
// - A swipe from the screen's edge is the phone's Back, not the row's.
// - A tap opens the conversation as before; the click that ends a swipe opens nothing.
// - A mouse keeps the hover buttons, a keyboard the focus buttons. Reduced motion: no slide, just the result.
// @swipe-rules: the pure part tests/test_inbox_swipe.mjs runs
const IB_SWIPE={lock:10,ratio:1.5,commit:.38,edge:24,fling:.6,flingMin:32};
// 'x' once the move is clearly sideways, 'y' once it's a scroll, null while it could still be either
function ibSwipeLock(dx,dy){const ax=Math.abs(dx),ay=Math.abs(dy);if(ax>IB_SWIPE.lock&&ax>ay*IB_SWIPE.ratio)return 'x';return ay>IB_SWIPE.lock||ax>IB_SWIPE.lock?'y':null}
// past the commit point, either way
const ibSwipeArmed=(dx,width)=>Math.abs(dx)>=width*IB_SWIPE.commit;
// let go: 'right', 'left' or null (spring back). vx: px per ms over the last moments; a fling the way it moved commits
function ibSwipeEnd(dx,width,vx=0){const dir=dx>0?'right':'left';if(!dx)return null;if(ibSwipeArmed(dx,width))return dir;
 return Math.abs(vx)>=IB_SWIPE.fling&&Math.sign(vx)===Math.sign(dx)&&Math.abs(dx)>=IB_SWIPE.flingMin?dir:null}
// a press this close to either side of the screen is the phone's own Back gesture (and on the left the side menu's
// own swipe, shell-tabs.js, which starts within 24 px)
const ibSwipeEdge=(x,width)=>x<IB_SWIPE.edge||x>width-IB_SWIPE.edge;
// @end-swipe-rules
// what each way does on this row: its own buttons
const IB_SWIPE_KIND={done:'done',snooze:'snooze',reopen:'back'};
function ibSwipeActs(item){const b=[...item.querySelectorAll(':scope>.ib-actions [data-ib-act]')],done=b.find(x=>x.dataset.ibAct==='done');
 return {right:done,left:b.find(x=>x!==done)}}
const ibStill=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
let ibSw=null,ibSwipeSkip=-1e9;
const ibSwRow=el=>el.closest(`${IB_IN.list} ${IB_IN.item}`);
// the button's icon; the check's ink sits half a unit high in its box (y 6 to 17), so it moves down to the middle
function ibSwipeIcon(b){const i=b.querySelector('svg').cloneNode(true);if(b.dataset.ibAct==='done')i.setAttribute('viewBox','0 -.5 24 24');return i}
function ibSwipeDraw(s,dx){const {item,acts,width}=s,dir=dx>0?'right':'left',act=acts[dir];
 // no action that way: a little give, nothing more
 if(!act)dx=Math.sign(dx)*Math.min(Math.abs(dx)/4,24);
 s.dx=dx;item.style.setProperty('--ib-dx',dx+'px');
 if(s.dir!==dir){s.dir=dir;const bg=s.bg;bg.dataset.side=dir;bg.dataset.kind=act?IB_SWIPE_KIND[act.dataset.ibAct]:'';bg.replaceChildren(...act?[ibSwipeIcon(act)]:[])}
 const armed=!!act&&ibSwipeArmed(dx,width);
 if(armed!==s.armed){s.armed=armed;item.classList.toggle('ib-swipe-go',armed);if(armed)navigator.vibrate?.(10)}}
function ibSwipeStart(s){s.on=true;const {item}=s;item.dataset.ibSwipe='';item.classList.add('ib-swiping');
 s.bg=make('div',{class:'ib-swipe-bg','aria-hidden':'true'});item.prepend(s.bg);
 try{item.setPointerCapture(s.pointer)}catch{}}
// the row back where it was, sliding there unless motion is reduced
function ibSwipeBack(item){if(!item.isConnected)return;const done=()=>{item.classList.remove('ib-swiping','ib-swipe-go','ib-swipe-out','ib-swipe-back');
 item.style.removeProperty('--ib-dx');item.querySelector(':scope>.ib-swipe-bg')?.remove();delete item.dataset.ibSwipe};
 if(ibStill())return done();item.classList.add('ib-swipe-back');item.style.setProperty('--ib-dx','0px');
 item.addEventListener('transitionend',done,{once:true});setTimeout(done,320)}
async function ibSwipeCommit(s,dir){const {item,acts}=s,b=acts[dir];if(!b)return ibSwipeBack(item);
 item.classList.add('ib-swipe-out','ib-swipe-go');item.style.setProperty('--ib-dx',(dir==='right'?1:-1)*s.width+'px');
 const id=+b.dataset.ibId,act=b.dataset.ibAct;
 if(act==='snooze')return ibSnooze(id,()=>ibSwipeBack(item));
 await ibSave(id,act);ibSwipeBack(item)}
// a new press is a new start: only the click that ends a swipe opens nothing
document.addEventListener('pointerdown',e=>{ibSwipeSkip=-1e9;if(e.pointerType==='mouse'||!e.isPrimary||ibSw)return;const item=ibSwRow(e.target);
 if(!item||item.dataset.ibSwipe!==undefined||e.target.closest('.ib-actions')||ibSwipeEdge(e.clientX,innerWidth))return;
 const acts=ibSwipeActs(item);if(!acts.right&&!acts.left)return;
 ibSw={item,acts,pointer:e.pointerId,x:e.clientX,y:e.clientY,width:item.getBoundingClientRect().width,on:false,dx:0,moves:[[e.timeStamp,e.clientX]]}});
document.addEventListener('pointermove',e=>{const s=ibSw;if(!s||e.pointerId!==s.pointer)return;const dx=e.clientX-s.x,dy=e.clientY-s.y;
 if(!s.on){const lock=ibSwipeLock(dx,dy);if(lock==='y'){ibSw=null;return}if(!lock)return;ibSwipeStart(s)}
 s.moves.push([e.timeStamp,e.clientX]);while(s.moves.length>2&&e.timeStamp-s.moves[0][0]>100)s.moves.shift();
 ibSwipeDraw(s,dx)});
document.addEventListener('pointerup',e=>{const s=ibSw;if(!s||e.pointerId!==s.pointer)return;ibSw=null;if(!s.on)return;
 // the click this release makes opens nothing
 ibSwipeSkip=performance.now();
 const [t0,x0]=s.moves[0],vx=e.timeStamp>t0?(e.clientX-x0)/(e.timeStamp-t0):0,dir=ibSwipeEnd(s.dx,s.width,vx);
 if(dir&&s.acts[dir])ibSwipeCommit(s,dir).catch(errCaught);else ibSwipeBack(s.item)});
document.addEventListener('pointercancel',e=>{const s=ibSw;if(!s||e.pointerId!==s.pointer)return;ibSw=null;if(s.on)ibSwipeBack(s.item)});
// (a moved finger makes no click in today's browsers; this is for one that does)
document.addEventListener('touchend',e=>{if(performance.now()-ibSwipeSkip<600&&e.cancelable)e.preventDefault()},{passive:false});
addEventListener('click',e=>{if(performance.now()-ibSwipeSkip<600&&ibSwRow(e.target)){e.preventDefault();e.stopImmediatePropagation();ibSwipeSkip=-1e9}},true);
