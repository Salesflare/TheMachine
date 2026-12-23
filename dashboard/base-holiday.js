// The holidays (base-holiday.css): in the season by this device's clock (HOLIDAYS, shell-core.js), or with ?look=holiday
// (base-looks.js keeps it on this device; ?look=default forgets it). The greeting says Happy holidays, the wash, the
// robot's hat and the flakes come with the class. Settings, This device, Holiday look turns it off here.
// A part that loads when asked for (dashboard_parts.LAZY; shell-core.js asks for it at the start in the season).
// It starts once the script it came in has run: inline (tests, the demo) it comes before what it uses.
setTimeout(()=>{const root=document.documentElement,
 season=()=>{let forced=/look=holiday/.test(location.search);try{forced||=localStorage.look==='holiday'}catch{}return forced||holidaySeason()},
 on=()=>season()&&devStore.get('holiday')!=='off',
 greet=n=>n?t('Happy holidays, {}',n):t('Happy holidays'),
 tagline=window.newTagline,still=matchMedia('(prefers-reduced-motion: reduce)');
 let snow=null,greeted=false;
 // the first tagline of a visit is the greeting; a tap on the robot goes on to the usual ones
 window.newTagline=()=>{if(on()&&!greeted&&state.first_name!==undefined){greeted=true;$('#tagline').textContent=greet(state.first_name)}else tagline()};

 // The flakes: a canvas above the wash, drawn 12 times a second; they hang still while the page is at
 // rest (shell-tabs.js). A flake is drawn only where the page shows through: at a card, a chip, a field, a picture or a line of text it fades out, as if it passed
 // behind it. [radius, opacity] for each kind, and how many fall in a square of the size given, at what speed (px/s).
 const KINDS={dark:[[320,7.6,[[2,.44],[1.5,.44],[1.8,.44],[1.4,.44]]],[260,8.7,[[1.1,.44],[1.2,.44]]]],
  light:[[320,7.6,[[2.2,.72],[1.6,.56],[2,.68],[1.4,.48],[4,.24]]],[260,8.7,[[1.2,.48],[1.6,.6],[3.5,.2]]]]},
  SOLID='img,svg,canvas,video,input,button,select,textarea,a,label,[role=tab],[role=switch]';
 const dpr=()=>Math.min(devicePixelRatio||1,2),sprite=(r,dark)=>{const d=dpr(),s=Math.ceil((r+2)*2*d),c=document.createElement('canvas'),x=c.getContext('2d');c.width=c.height=s;x.scale(d,d);const m=r+2;
  if(dark){x.beginPath();x.arc(m,m,r,0,7);x.fillStyle='#fff';x.fill();x.lineWidth=.6;x.strokeStyle='rgba(123,133,148,.45)';x.stroke()}
  else{const g=x.createRadialGradient(m,m,0,m,m,r);g.addColorStop(.25,'rgb(140,156,178)');g.addColorStop(1,'rgba(140,156,178,0)');x.fillStyle=g;x.fillRect(0,0,m*2,m*2)}
  return c};
 // does this element draw something a flake should pass behind? (a fill, an edge, a shadow, its own text; not while unseen)
 const paints=(el,c)=>c.visibility!=='hidden'&&(el.matches(SOLID)||c.backgroundImage!=='none'||!/^rgba\(.*, 0\)$|^transparent$/.test(c.backgroundColor)||c.boxShadow!=='none'||c.backdropFilter!=='none'&&c.backdropFilter!==undefined
   ||[c.borderTopWidth,c.borderRightWidth,c.borderBottomWidth,c.borderLeftWidth].some(parseFloat)||[...el.childNodes].some(n=>n.nodeType===3&&n.data.trim()));
 // where the page draws something: the boxes of the elements that paint, gathered again only after the page changes (a
 // blink or a running clock doesn't count), a picture or font comes in, it is resized or it stops scrolling (asking the
 // page what is at each point costs far more on a phone). Only what shows:
 // a closed <details> still lays out its rows (a folded Promises list filled the screen below it on a phone), and a
 // list that scrolls or clips shows its rows only inside its own box.
 let boxes=null;
 const gather=()=>{boxes=[];const all={left:0,top:0,right:W,bottom:H},walk=(el,clip)=>{for(const c of el.children){if(c===snow)continue;const s=getComputedStyle(c);
   if(s.display==='contents'){walk(c,clip);continue}
   if(c.checkVisibility?.({opacityProperty:true})===false)continue;
   const b=c.getBoundingClientRect(),k=s.position==='fixed'?all:clip,shut=s.overflow!=='visible',
    r={left:Math.max(b.left,k.left),top:Math.max(b.top,k.top),right:Math.min(b.right,k.right),bottom:Math.min(b.bottom,k.bottom)};
   if(r.left>=r.right||r.top>=r.bottom){if(shut||b.bottom<0||b.top>H||b.right<0||b.left>W)continue}else if(paints(c,s))boxes.push(r);walk(c,shut?r:k)}};
  walk(document.body,all)};
 const behind=(x,y)=>boxes.some(r=>x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom);
 const clear=f=>{const m=f.r+3;return!(behind(f.x,f.y)||behind(f.x-m,f.y-m)||behind(f.x+m,f.y-m)||behind(f.x-m,f.y+m)||behind(f.x+m,f.y+m))};
 // (at rest: one still picture of the page as it is now)
 const moved=()=>{stale=true;if(root.hasAttribute('data-rest')){clearTimeout(soon);soon=setTimeout(run,300)}};
 new MutationObserver(rs=>{if(rs.some(r=>r.target!==snow&&!r.target.matches?.('img,.elapsed')))moved()}).observe(document.body,{subtree:true,childList:true,attributes:true,characterData:true});
 document.addEventListener('load',moved,true);document.fonts?.addEventListener?.('loadingdone',moved);
 let ctx,W,H,list=[],timer=0,soon=0,last=0,moving=0,got=0,stale=false;
 const size=()=>{const d=dpr();W=innerWidth;H=innerHeight;snow.width=W*d;snow.height=H*d;ctx=snow.getContext('2d');ctx.setTransform(d,0,0,d,0,0)};
 const fill=()=>{const dark=root.dataset.theme!=='light';size();
  list=[];for(const [size,v,kinds] of KINDS[dark?'dark':'light']){const n=Math.round(W*H/size/size*kinds.length);
   for(let i=0;i<n;i++){const [r,o]=kinds[i%kinds.length];list.push({x:Math.random()*W,y:Math.random()*H,r,o,a:0,show:false,v:v*(.85+Math.random()*.3),img:sprite(r,dark)})}}};
 const tick=step=>{const now=performance.now(),dt=step||Math.min(now-last,200)/1000;last=now;
  if(!boxes||stale&&now-got>500){gather();stale=false;got=now}
  // only where a flake was: a whole phone-sized canvas each time costs more than all the rest
  for(const f of list)if(f.at){ctx.clearRect(f.at[0],f.at[1],f.at[2],f.at[2]);f.at=null}
  list.forEach(f=>{f.y+=f.v*dt;if(f.y-f.r>H){f.y=-f.r-2;f.x=Math.random()*W;f.a=0}
   // each flake looks around it, three pixels wide of its edge
   f.show=clear(f);
   f.a=Math.max(0,Math.min(f.o,f.a+(f.show?1:-1)*f.o*dt*7));
   if(f.a>0){const w=(f.r+2)*2;f.at=[Math.floor(f.x-f.r-3),Math.floor(f.y-f.r-3),Math.ceil(w+2)];ctx.globalAlpha=f.a;ctx.drawImage(f.img,f.x-f.r-2,f.y-f.r-2,w,w)}})};
 // while the page scrolls the flakes step aside, and come back where the page shows through once it stops
 addEventListener('scroll',()=>{if(!snow)return;boxes=null;clearTimeout(moving);snow.classList.add('moving');clearInterval(timer);
  moving=setTimeout(()=>{moving=0;if(!snow)return;gather();for(const f of list){f.show=clear(f);if(!f.show)f.a=0}snow.classList.remove('moving');run()},300)},{capture:true,passive:true});
 const run=()=>{clearInterval(timer);if(!snow||moving)return;if(still.matches)ctx.clearRect(0,0,W,H);else if(root.hasAttribute('data-rest')){boxes=null;tick(.15)}else{last=performance.now();timer=setInterval(()=>tick(),80)}};
 const apply=flip=>{const yes=on();root.classList.toggle('holiday-look',yes);self.holidayHi=yes?greet:null;
  if(yes&&!snow){snow=document.createElement('canvas');snow.className='snow';snow.setAttribute('aria-hidden','true');document.body.append(snow);fill()}
  if(!yes&&snow){snow.remove();snow=null}
  run();
  if(yes&&!greeted&&state.first_name!==undefined)window.newTagline();else if(!yes&&greeted){greeted=false;tagline()}
  const s=$('#holiday-switch');if(s)s.setAttribute('aria-checked',String(yes));// the head again only once it has been drawn (the status is in), or when the switch is used
  if(flip||state.first_name!==undefined)try{pageHead()}catch{}};
 addEventListener('rest',run);still.addEventListener('change',run);
 // a phone's bar sliding away only makes the page taller: the flakes stay where they are
 addEventListener('resize',()=>{if(!snow)return;innerWidth===W?size():fill();moved()});
 new MutationObserver(()=>{if(snow){fill();run()}}).observe(root,{attributes:true,attributeFilter:['data-theme']});
 const row=$('#theme-toggle')?.closest('div');
 if(season()&&row){row.after(htmlNodes(html`<div id="holiday-row"><span class="grow"><strong>${t('Holiday look')}</strong><small>${t('Snow and a hat for the robot, until early January.')}</small></span><button type="button" id="holiday-switch" class="lookup-switch" role="switch" aria-checked="false" aria-label="${t('Holiday look')}"></button></div>`));
  $('#holiday-switch').onclick=()=>{devStore.set('holiday',on()?'off':null);apply(true)}}
 apply()})
