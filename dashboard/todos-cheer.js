// A busy day's celebration (machine/store/done_tally.py picks the day, its number and the animation; todos-tally.js
// starts it as today's count reaches that number). A lazy part (dashboard_parts.LAZY 'cheer'). One short animation over
// the page, under 2 s, that never takes a tap (pointer-events: none, todos-cheer.css) and makes no sound. With reduced
// motion: the party mascot fades in and out in the corner, nothing moves. cheerPlay(name) plays one; an unknown name
// plays confetti.
const CHEER_MS=1900,CHEER_BITS=['var(--amber)','var(--mint)','var(--lavender)','var(--orange)','#ffd76b'],CHEER_GOLD=['#ffd76b','#f2b632','#ffe9a8','var(--amber)'];
const cheerR=(a,b)=>a+Math.random()*(b-a);
// A piece with its own path: --x/--y where it ends (px), --r its turn, --d its delay, --t its time
function cheerBit(layer,cls,x,y,vars,color){const i=document.createElement('i');i.className=cls;i.style.left=x+'px';i.style.top=y+'px';
 for(const[k,v]of Object.entries(vars))i.style.setProperty('--cb-'+k,v);if(color)i.style.background=i.style.color=color;layer.append(i);return i}
function cheerImg(layer,src,cls){const im=document.createElement('img');im.src='brand/'+src;im.alt='';im.className=cls;layer.append(im);return im}
const cheerBurst=(layer,x,y,n,spread,colors,cls='cb-bit')=>{for(let i=0;i<n;i++){const a=cheerR(0,Math.PI*2),d=cheerR(spread*.35,spread);
 cheerBit(layer,cls,x,y,{x:Math.cos(a)*d+'px',y:Math.sin(a)*d+cheerR(20,70)+'px',r:cheerR(-540,540)+'deg',d:cheerR(0,120)+'ms',t:cheerR(900,1400)+'ms'},colors[i%colors.length])}};
// Where the counters are, when they're on screen: some animations start from there
function cheerFrom(){const r=$('#done-tally')?.getBoundingClientRect();return r&&r.bottom>0&&r.top<innerHeight&&r.width?{x:r.left+Math.min(r.width,240)/2,y:r.top+r.height/2}:{x:innerWidth/2,y:innerHeight*.22}}
const CHEERS={
 confetti(l,w,h){const o=cheerFrom();cheerBurst(l,o.x,o.y,56,Math.min(w,h)*.42,CHEER_BITS)},
 gold(l,w,h){const o=cheerFrom();cheerBurst(l,o.x,o.y,64,Math.min(w,h)*.46,CHEER_GOLD);cheerImg(l,'party.webp','cb-mascot cb-center')},
 mascot(l,w,h){cheerImg(l,'party.webp','cb-mascot cb-corner');cheerBurst(l,w-74,h-104,18,110,CHEER_BITS)},
 wave(l){cheerImg(l,'wave.webp','cb-mascot cb-side')},
 laugh(l){cheerImg(l,'laugh.webp','cb-mascot cb-hop')},
 streamers(l,w){for(let i=0;i<16;i++)cheerBit(l,'cb-ribbon',cheerR(.04,.96)*w,-30,{y:cheerR(.55,.95)*innerHeight+'px',x:cheerR(-40,40)+'px',r:cheerR(-120,120)+'deg',d:cheerR(0,350)+'ms',t:cheerR(1100,1450)+'ms'},CHEER_BITS[i%5])},
 sparkles(l){const o=cheerFrom();for(let i=0;i<18;i++)cheerBit(l,'cb-star',o.x+cheerR(-170,170),o.y+cheerR(-40,90),{d:cheerR(0,700)+'ms',t:cheerR(600,900)+'ms',s:cheerR(.6,1.3)},CHEER_BITS[i%5])},
 check(l){const o=cheerFrom(),d=document.createElement('div');d.className='cb-check';d.style.left=o.x+'px';d.style.top=o.y+'px';
  setHTML(d,html`<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="28"/><path d="M19 33l9 9 18-20"/></svg>`);l.append(d)},
 balloons(l,w,h){for(let i=0;i<6;i++)cheerBit(l,'cb-balloon',cheerR(.1,.9)*w,h+20,{y:-cheerR(.7,1.05)*h+'px',x:cheerR(-50,50)+'px',d:cheerR(0,400)+'ms',t:cheerR(1300,1550)+'ms'},CHEER_BITS[i%5])},
 fireworks(l,w,h){for(let k=0;k<3;k++){const x=cheerR(.2,.8)*w,y=cheerR(.15,.45)*h;setTimeout(()=>cheerBurst(l,x,y,18,cheerR(70,110),CHEER_BITS,'cb-spark'),k*320)}}};
function cheerPlay(name){document.querySelector('.cheer-layer')?.remove();const l=make('div',{class:'cheer-layer','aria-hidden':'true'});document.body.append(l);
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)cheerImg(l,'party.webp','cb-mascot cb-corner cb-still');
 else (CHEERS[name]||CHEERS.confetti)(l,innerWidth,innerHeight);
 setTimeout(()=>l.remove(),CHEER_MS)}
