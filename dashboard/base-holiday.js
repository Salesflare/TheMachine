// The holidays (base-holiday.css): in the season by this device's clock (HOLIDAYS, shell-core.js), or with ?look=holiday
// (base-looks.js keeps it on this device; ?look=default forgets it). The greeting says Happy holidays, the wash, the
// robot's hat and the flakes come with the class. Settings, This device, Holiday look turns it off here.
// A part that loads when asked for (dashboard_parts.LAZY; shell-core.js asks for it at the start in the season).
{const root=document.documentElement,
 season=()=>{let forced=/look=holiday/.test(location.search);try{forced||=localStorage.look==='holiday'}catch{}return forced||holidaySeason()},
 on=()=>season()&&devStore.get('holiday')!=='off',
 greet=n=>n?t('Happy holidays, {}',n):t('Happy holidays'),
 tagline=window.newTagline,still=matchMedia('(prefers-reduced-motion: reduce)');
 let snow=null,greeted=false;
 // the first tagline of a visit is the greeting; a tap on the robot goes on to the usual ones
 window.newTagline=()=>{if(on()&&!greeted&&state.first_name!==undefined){greeted=true;$('#tagline').textContent=greet(state.first_name)}else tagline()};

 // The flakes: a canvas above the wash, drawn about 30 times a second while the page shows. A flake is drawn only where
 // the page shows through: at a card, a chip, a field, a picture or a line of text it fades out, as if it passed
 // behind it. [radius, opacity] for each kind, and how many fall in a square of the size given, at what speed (px/s).
 const KINDS={dark:[[320,7.6,[[2,.44],[1.5,.44],[1.8,.44],[1.4,.44]]],[260,8.7,[[1.1,.44],[1.2,.44]]]],
  light:[[320,7.6,[[2.2,.72],[1.6,.56],[2,.68],[1.4,.48],[4,.24]]],[260,8.7,[[1.2,.48],[1.6,.6],[3.5,.2]]]]},
  SOLID='img,svg,canvas,video,input,button,select,textarea,a,label,[role=tab],[role=switch]';
 const sprite=(r,dark)=>{const d=devicePixelRatio||1,s=Math.ceil((r+2)*2*d),c=document.createElement('canvas'),x=c.getContext('2d');c.width=c.height=s;x.scale(d,d);const m=r+2;
  if(dark){x.beginPath();x.arc(m,m,r,0,7);x.fillStyle='#fff';x.fill();x.lineWidth=.6;x.strokeStyle='rgba(123,133,148,.45)';x.stroke()}
  else{const g=x.createRadialGradient(m,m,0,m,m,r);g.addColorStop(.25,'rgb(140,156,178)');g.addColorStop(1,'rgba(140,156,178,0)');x.fillStyle=g;x.fillRect(0,0,m*2,m*2)}
  return c};
 // does this element draw something a flake should pass behind? (a fill, an edge, a shadow, its own text)
 let seen=new WeakMap();
 const paints=el=>{let v=seen.get(el);if(v!==undefined)return v;const c=getComputedStyle(el);
  v=el.matches(SOLID)||c.backgroundImage!=='none'||!/^rgba\(.*, 0\)$|^transparent$/.test(c.backgroundColor)||c.boxShadow!=='none'||c.backdropFilter!=='none'&&c.backdropFilter!==undefined
   ||['Top','Right','Bottom','Left'].some(s=>parseFloat(c[`border${s}Width`])>0&&c[`border${s}Style`]!=='none')||[...el.childNodes].some(n=>n.nodeType===3&&n.data.trim());
  seen.set(el,v);return v};
 const behind=(x,y)=>{for(let el=document.elementFromPoint(x,y);el&&el!==document.body&&el!==root;el=el.parentElement)if(paints(el))return true;return false};
 let ctx,W,H,list=[],raf=0,last=0,turn=0,swept=0;
 const size=()=>{const d=devicePixelRatio||1;W=innerWidth;H=innerHeight;snow.width=W*d;snow.height=H*d;ctx=snow.getContext('2d');ctx.setTransform(d,0,0,d,0,0)};
 const fill=()=>{const dark=root.dataset.theme!=='light';size();
  list=[];for(const [size,v,kinds] of KINDS[dark?'dark':'light']){const n=Math.round(W*H/size/size*kinds.length);
   for(let i=0;i<n;i++){const [r,o]=kinds[i%kinds.length];list.push({x:Math.random()*W,y:Math.random()*H,r,o,a:0,show:false,v:v*(.85+Math.random()*.3),img:sprite(r,dark)})}}};
 const tick=now=>{raf=requestAnimationFrame(tick);if(now-last<32)return;const dt=Math.min(now-last,100)/1000;last=now;
  if(now-swept>2000){seen=new WeakMap();swept=now}
  ctx.clearRect(0,0,W,H);turn=(turn+1)%3;
  list.forEach((f,i)=>{f.y+=f.v*dt;if(f.y-f.r>H){f.y=-f.r-2;f.x=Math.random()*W;f.a=0}
   // a third of the flakes look around them each time, three pixels wide of their edge
   if(i%3===turn){const m=f.r+3;f.show=!(behind(f.x,f.y)||behind(f.x-m,f.y-m)||behind(f.x+m,f.y-m)||behind(f.x-m,f.y+m)||behind(f.x+m,f.y+m))}
   f.a=Math.max(0,Math.min(f.o,f.a+(f.show?1:-1)*f.o*dt*7));
   if(f.a>0){ctx.globalAlpha=f.a;ctx.drawImage(f.img,f.x-f.r-2,f.y-f.r-2,(f.r+2)*2,(f.r+2)*2)}})};
 const run=()=>{cancelAnimationFrame(raf);raf=0;if(snow&&!document.hidden&&!still.matches){last=performance.now();raf=requestAnimationFrame(tick)}else if(snow)ctx?.clearRect(0,0,W,H)};
 const apply=()=>{const yes=on();root.classList.toggle('holiday-look',yes);self.holidayHi=yes?greet:null;
  if(yes&&!snow){snow=document.createElement('canvas');snow.className='snow';snow.setAttribute('aria-hidden','true');document.body.append(snow);fill()}
  if(!yes&&snow){snow.remove();snow=null}
  run();
  if(yes&&!greeted&&state.first_name!==undefined)window.newTagline();else if(!yes&&greeted){greeted=false;tagline()}
  const s=$('#holiday-switch');if(s)s.setAttribute('aria-checked',String(yes));try{pageHead()}catch{}};
 document.addEventListener('visibilitychange',run);still.addEventListener('change',run);
 // a phone's bar sliding away only makes the page taller: the flakes stay where they are
 addEventListener('resize',()=>{if(snow)innerWidth===W?size():fill()});
 new MutationObserver(()=>{if(snow)fill()}).observe(root,{attributes:true,attributeFilter:['data-theme']});
 const row=$('#theme-toggle')?.closest('div');
 if(season()&&row){row.after(htmlNodes(html`<div id="holiday-row"><span class="grow"><strong>${t('Holiday look')}</strong><small>${t('Snow and a hat for the robot, until early January.')}</small></span><button type="button" id="holiday-switch" class="lookup-switch" role="switch" aria-checked="false" aria-label="${t('Holiday look')}"></button></div>`));
  $('#holiday-switch').onclick=()=>{devStore.set('holiday',on()?'off':null);apply()}}
 apply()}
