// A lazy part (dashboard_parts.LAZY 'touch'): on a touch screen small controls get 44px to press, their looks unchanged
// (shell-touch.css; docs/design.md, Phone header bars). It loads once the page is quiet, and with the Inbox. Not an m- class: those say
// what the page shows and stand on <html> and <body> alike; this says what the screen is, once.
if(matchMedia('(pointer:coarse)').matches)document.documentElement.classList.add('on-touch');
// Also here because it can wait until the page is quiet: the mascot's blink and small moves.
// The mascot blinks now and then: its closed-eyes frame for 150ms every 4 to 9 seconds, sometimes twice. Every robot
// image whose pose has one blinks (SHUT; data-blink names it for the image's first pose), also one drawn later or that
// changes pose (the all-clear robot follows the check): the frame is looked up at each blink. Sleepy and the other moods
// have none (their eyes are shut already, or the face is the point).
// Each mascot (sidebar, phone top bar, over the cards, the empty states) on its own timer, never two at once. Not with reduced motion, at rest (shell-tabs.js), while busy (refreshing) or mid-move (a hop, glance or wave below).
(()=>{const still=matchMedia('(prefers-reduced-motion: reduce)'),seen=new Map(),ready=new Map();let until=0;
 const SHUT={'brand/avatar.png':'brand/avatar-blink.png','brand/wave.webp':'brand/wave-blink.webp','brand/wave-look.webp':'brand/wave-blink.webp'};
 const off=()=>still.matches||atRest();
 // busy, or out of sight (a closed drawer)
 const busy=el=>{if(el.classList.contains('busy')||el.matches('.m-hop,.m-look,.m-wave')||el.closest('[data-blink-off]'))return true;const r=el.getBoundingClientRect();return !r.width||r.bottom<=0||r.top>=innerHeight||r.right<=0||r.left>=innerWidth};
 // A frame is used once it has loaded (no empty flash); one that can't load is left out
 const load=src=>{if(!ready.has(src)){ready.set(src,false);const im=new Image();im.src=src;im.decode().then(()=>ready.set(src,true),()=>ready.set(src,null))}return ready.get(src)===true};
 const frameOf=(el,s,src)=>src===s.first&&el.dataset.blink||SHUT[src]||'';
 // Eyes open again only if the closed frame still shows (a redraw or a pose swap in between keeps what is there)
 const shut=(el,on)=>{const s=seen.get(el),src=el.getAttribute('src');
  if(on){const f=frameOf(el,s,src);if(!f||!load(f))return false;s.open=src;s.shut=f;el.setAttribute('src',f)}
  else if(s.shut&&src===s.shut)el.setAttribute('src',s.open);
  el.classList.toggle('blinking',on);return true};
 const plan=(el,first)=>{const s=seen.get(el);clearTimeout(s.t);if(!el.isConnected){seen.delete(el);return}if(!off())s.t=setTimeout(()=>blink(el),first?1500+Math.random()*6000:4000+Math.random()*5000)};
 const blink=el=>{if(!el.isConnected){seen.delete(el);return}const s=seen.get(el),now=performance.now();
  // never two at once
  if(now<until+600){s.t=setTimeout(()=>blink(el),until+600-now+Math.random()*900);return}
  if(off()||busy(el)||!shut(el,true)){plan(el);return}
  const twice=Math.random()<.2;until=now+(twice?430:150);
  s.t=setTimeout(()=>{shut(el,false);if(!twice||off())return plan(el);s.t=setTimeout(()=>{if(off()||busy(el)||!shut(el,true))return plan(el);s.t=setTimeout(()=>{shut(el,false);plan(el)},150)},130)},150)};
 const add=el=>{if(seen.has(el))return;const src=el.getAttribute('src');seen.set(el,{first:src,open:src,shut:'',t:0});const f=frameOf(el,seen.get(el),src);if(f)load(f);plan(el,true)};
 const all=()=>{for(const [el,s] of seen){if(off()){clearTimeout(s.t);if(el.isConnected)shut(el,false)}else plan(el,true)}};
 addEventListener('rest',all);still.addEventListener('change',all);
 // Any robot image: one in another pose now may change into one with a frame later
 const scan=()=>document.querySelectorAll('img[data-blink],img[src^="brand/"]:not([src^="brand/app-icon"])').forEach(add);
 let queued=false;scan();new MutationObserver(()=>{if(!queued){queued=true;queueMicrotask(()=>{queued=false;scan()})}}).observe(document.body,{childList:true,subtree:true})})();
// The mascot while it works (data-look, data-hand: the first look, setting up) does one small thing every 15 to 30 seconds,
// never the same twice in a row: a hop, a glance aside (eyes and a slight tilt) or a wave (the hand's lines move, a little
// rock). One timer for the page, so a list redrawn under it does not reset it. Not with reduced motion, in a hidden tab or
// out of sight; never mid-blink.
(()=>{const still=matchMedia('(prefers-reduced-motion: reduce)'),ready=new Map();let last='',t=0,queued=false;
 // A frame that can't load (a page without it) leaves that move out, without asking for it again
 const load=src=>{if(ready.has(src))return ready.get(src);ready.set(src,false);const im=new Image();im.src=src;im.decode().then(()=>ready.set(src,true),()=>ready.set(src,null));return false};
 const pick=()=>[...document.querySelectorAll('img[data-look][data-hand]')].find(el=>{const r=el.getBoundingClientRect();return r.width&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth});
 // A frame goes back only if it is still showing (a redraw or a blink in between keeps what is there)
 const frame=(el,from,to)=>{if(el.isConnected&&el.getAttribute('src')===from)el.setAttribute('src',to)};
 const move=(el,kind)=>{const open=el.getAttribute('src');if(el.classList.contains('blinking')||open.includes('-blink'))return false;
  if(kind==='hop'){el.classList.add('m-hop');setTimeout(()=>el.classList.remove('m-hop'),650);return true}
  // its frame loads first; the move comes a moment later
  const src=el.dataset[kind==='look'?'look':'hand'];if(!load(src))return false;
  if(kind==='look'){frame(el,open,src);el.classList.add('m-look');setTimeout(()=>{el.classList.remove('m-look');frame(el,src,open)},1100);return true}
  el.classList.add('m-wave');frame(el,open,src);setTimeout(()=>frame(el,open,src),440);for(const ms of [220,660])setTimeout(()=>frame(el,src,open),ms);
  setTimeout(()=>el.classList.remove('m-wave'),900);return true};
 const plan=ms=>{clearTimeout(t);t=setTimeout(tick,ms)};
 // none in sight: the next redraw wakes it
 const tick=()=>{t=0;if(still.matches||document.hidden)return;const el=pick();if(!el)return;
  const kinds=['hop','look','wave'].filter(k=>k!==last&&(k==='hop'||ready.get(el.dataset[k==='look'?'look':'hand'])!==null)),kind=kinds[Math.random()*kinds.length|0];
  if(!kind){last='';return plan(15000)}if(!move(el,kind))return plan(2500);last=kind;plan(15000+Math.random()*15000)};
 const wake=()=>{if(t||still.matches||document.hidden)return;const el=pick();if(!el)return;load(el.dataset.look);load(el.dataset.hand);plan(6000+Math.random()*6000)};
 const reset=()=>{clearTimeout(t);t=0;wake()};
 document.addEventListener('visibilitychange',reset);still.addEventListener('change',reset);
 new MutationObserver(()=>{if(!t&&!queued){queued=true;queueMicrotask(()=>{queued=false;wake()})}}).observe(document.body,{childList:true,subtree:true});wake()})();
