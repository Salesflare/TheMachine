// A busy day's celebration (machine/store/done_tally.py picks the day, its number and the animation; todos-tally.js
// starts it as today's count reaches that number). A lazy part (dashboard_parts.LAZY 'cheer'). The layer never takes a
// tap. With reduced motion only a still check shows. An unknown name plays confetti.
const CHEER_MS=1580,CHEER_BITS={light:['#cb7800','#2d922f','#8c57e6','#f05251','#e84fa1','#1187db'],dark:['#ffd76b','#bccba8','#c7b5e2','#eca45b','#f3f0e8']};
const cheerR=(a,b)=>a+Math.random()*(b-a);
// A piece with its own path: --x/--y where it ends (px), --r its turn, --d its delay, --t its time
function cheerBit(layer,cls,x,y,vars,color){const i=document.createElement('i');i.className=cls;i.style.left=x+'px';i.style.top=y+'px';
 for(const[k,v]of Object.entries(vars))i.style.setProperty('--cb-'+k,v);if(color)i.style.background=i.style.color=color;layer.append(i);return i}
function cheerImg(layer,src,cls){const im=document.createElement('img');im.src='brand/'+src;im.alt='';im.className=cls;layer.append(im);return im}
const cheerBurst=(l,o,n,spread,colors,cls='cb-bit',delay=0)=>{for(let i=0;i<n;i++){const a=(i+Math.random())/n*Math.PI*2,d=cheerR(spread*.4,spread);
 cheerBit(l,cls,o.x,o.y,{x:Math.cos(a)*d+'px',y:Math.sin(a)*d*.75+cheerR(24,64)+'px',r:cheerR(-540,540)+'deg',d:delay+cheerR(0,35)+'ms',t:cheerR(1450,1525)-delay+'ms'},colors[i%colors.length])}};
function cheerFrom(last){const r=$('#done-tally [data-dt="week"]')?.getBoundingClientRect(),y=r?.top+r?.height/2;
 if(r?.width&&y>0&&y<innerHeight)return{x:r.left+r.width/2,y};
 const [b,at]=last||[];if(b?.width&&b.bottom>0&&b.top<innerHeight&&performance.now()-at<2500)
  return{x:b.left+b.width/2,y:(Math.max(0,b.top)+Math.min(innerHeight,b.bottom))/2};
 return{x:innerWidth/2,y:innerHeight*.22}}
function cheerMascot(l,o){const m=cheerImg(l,'party.webp','cb-mascot cb-pop');m.style.left=o.x+'px';m.style.top=o.y+'px'}
function cheerCheck(l,o,still=false){const d=document.createElement('div');d.className=still?'cb-check cb-still':'cb-check';d.style.left=o.x+'px';d.style.top=o.y+'px';
 setHTML(d,html`<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="28"/><path d="M19 33l9 9 18-20"/></svg>`);l.append(d)}
const CHEERS={
 confetti(l,o,s,c){cheerBurst(l,o,76,s*.55,c)},
 gold(l,o,s,c){cheerBurst(l,o,82,s*.6,[c[0],c[3],c[4]]);cheerMascot(l,o)},
 mascot(l,o,s,c){cheerBurst(l,o,32,Math.min(158,s*.4),c);cheerMascot(l,o)},
 wave(l){cheerImg(l,'wave.webp','cb-mascot cb-side')},
 laugh(l){cheerImg(l,'laugh.webp','cb-mascot cb-hop')},
 streamers(l,o,s,c){for(let i=0;i<16;i++)cheerBit(l,'cb-ribbon',cheerR(.04,.96)*innerWidth,-30,{y:cheerR(.55,.95)*innerHeight+'px',x:cheerR(-40,40)+'px',r:cheerR(-120,120)+'deg',d:cheerR(0,220)+'ms',t:cheerR(1050,1340)+'ms'},c[i%c.length])},
 sparkles(l,o,s,c){for(let i=0;i<18;i++)cheerBit(l,'cb-star',o.x+cheerR(-170,170),o.y+cheerR(-40,90),{d:cheerR(0,650)+'ms',t:cheerR(600,900)+'ms',s:cheerR(.6,1.3)},c[i%c.length])},
 check(l,o){cheerCheck(l,o)},
 balloons(l,o,s,c){for(let i=0;i<6;i++)cheerBit(l,'cb-balloon',cheerR(.1,.9)*innerWidth,innerHeight+20,{y:-cheerR(.7,1.05)*innerHeight+'px',x:cheerR(-50,50)+'px',d:cheerR(0,220)+'ms',t:cheerR(1150,1340)+'ms'},c[i%c.length])},
 fireworks(l,o,s,c){[0,48,-48].forEach((x,k)=>cheerBurst(l,{x:o.x+x,y:o.y-k*16},22,140,c,'cb-spark',k*170))}};
function cheerPlay(name,last){$('.cheer-layer')?.remove();const l=make('div',{class:'cheer-layer','aria-hidden':'true'}),o=cheerFrom(last);document.body.append(l);
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)cheerCheck(l,o,true);
 else (CHEERS[name]||CHEERS.confetti)(l,o,Math.min(innerWidth,innerHeight),CHEER_BITS[document.documentElement.dataset.theme]);
 setTimeout(()=>l.remove(),CHEER_MS)}
