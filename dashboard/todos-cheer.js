// A busy day's celebration (machine/store/done_tally.py picks the day, its number and the animation; todos-tally.js
// starts it as today's count reaches that number). A lazy part (dashboard_parts.LAZY 'cheer'). The layer never takes a
// tap. With reduced motion the same shapes make a still emblem. An unknown name plays confetti.
const CHEER_MS=1580,CHEER_BITS={light:['#cb7800','#2d922f','#8c57e6','#f05251','#e84fa1','#1187db'],dark:['#ffd76b','#bccba8','#c7b5e2','#eca45b','#f3f0e8']};
const cheerR=(a,b)=>a+Math.random()*(b-a);
function cheerPlace(l,el,o){el.style.left=o.x+'px';el.style.top=o.y+'px';l.append(el)}
// A piece's end position and rotation, start delay, running time, and size multiplier.
function cheerBit(l,o,cls,color,x=0,y=0,r=0,d=0,t=1560-d,s=1){const el=make('i',{class:cls}),st=el.style;
 st.color=color;for(const[k,v]of Object.entries({'--cb-x':x+'px','--cb-y':y+'px','--cb-r':r+'deg','--cb-d':d+'ms','--cb-t':t+'ms','--cb-s':s}))st.setProperty(k,v);cheerPlace(l,el,o)}
function cheerBurst(l,o,n,spread,c){for(let i=0;i<n;i++){const a=(i+Math.random())/n*Math.PI*2,d=cheerR(spread*.4,spread);
 cheerBit(l,o,'cb-bit',c[i%c.length],Math.cos(a)*d,Math.sin(a)*d*.75+cheerR(24,64),cheerR(-540,540),cheerR(0,35),cheerR(1450,1525))}}
function cheerOrbit(l,o,cls,c,n,spread,y,sweep=0,delay=0){for(let i=0;i<n;i++){const a=(i+.25)/n*Math.PI*2,r=cheerR(.58,1)*spread;
 cheerBit(l,o,cls,c[i%c.length],sweep+Math.cos(a)*r,y+Math.sin(a)*r*.65,a*180/Math.PI,delay+i%4*30,1470-delay,cheerR(.72,1.25))}}
function cheerFrom(last){const r=$('#done-tally [data-dt="week"]')?.getBoundingClientRect(),y=r?.top+r?.height/2;
 if(r?.width&&y>0&&y<innerHeight)return{x:r.left+r.width/2,y};
 const [b,at]=last||[];if(b?.width&&b.bottom>0&&b.top<innerHeight&&performance.now()-at<2500)
  return{x:b.left+b.width/2,y:(Math.max(0,b.top)+Math.min(innerHeight,b.bottom))/2};
 return{x:innerWidth/2,y:innerHeight*.22}}
function cheerMascot(l,o,cls,src=cls.slice(3)){cheerPlace(l,make('img',{src:'brand/'+src+'.webp',alt:'',class:'cb-mascot '+cls}),o)}
function cheerCheck(l,o){const d=make('div',{class:'cb-check'});
 setHTML(d,html`<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="28"/><path d="M19 33l9 9 18-20"/></svg>`);cheerPlace(l,d,o)}
function cheerPose(l,o,c,pose,cls,n,y){for(let i=0;i<n;i++){const side=i%2?1:-1;
 cheerBit(l,o,cls,c[i%c.length],side*(68+i*12),y+i*3,side*(24+i*2),i*22)}cheerMascot(l,o,pose)}
const CHEERS={__proto__:null,
 confetti(l,o,s,c){cheerBurst(l,o,76,s*.55,c)},
 mascot(l,o,s,c){cheerBurst(l,o,32,Math.min(158,s*.4),c);cheerMascot(l,o,'cb-pop','party')},
 gold(l,o,s,c){cheerOrbit(l,o,'cb-gold',[c[0]],14,s*.33,12);cheerBit(l,o,'cb-medal',c[0],0,-8)},
 wave(l,o,s,c){cheerPose(l,o,c,'cb-wave','cb-hello',6,-20)},
 laugh(l,o,s,c){cheerPose(l,o,c,'cb-laugh','cb-ha',8,24)},
 streamers(l,o,s,c){for(let i=0;i<16;i++)cheerBit(l,o,'cb-ribbon',c[i%c.length],(i-7.5)*s*.069,cheerR(90,220),cheerR(-150,150),i%5*18,1480)},
 sparkles(l,o,s,c){cheerOrbit(l,o,'cb-star',c,22,s*.37,16)},
 check(l,o){cheerCheck(l,o)},
 balloons(l,o,s,c){for(let i=0;i<7;i++){const x=(i-3)*s*.105,y=Math.min(o.y,165)-70+45*Math.cos(i*2);
  cheerBit(l,o,'cb-balloon',c[i%c.length],x,-y,(i-3)*6,i*18,1450)}},
 fireworks(l,o,s,c){cheerOrbit(l,o,'cb-spark',[c[0],c[3]],18,s*.22,-24,-s*.15);
  cheerOrbit(l,o,'cb-spark',[c[2],c[4]],18,s*.23,38,s*.18,155)}};
function cheerPlay(name,last){$('.cheer-layer')?.remove();const l=make('div',{class:'cheer-layer','aria-hidden':'true'}),o=cheerFrom(last);document.body.append(l);
 const draw=CHEERS[name]||CHEERS.confetti,still=tallyStill();
 l.classList.toggle('cb-still',still);
 if(still&&(draw===CHEERS.confetti||name==='mascot'))cheerCheck(l,o);
 else draw(l,o,Math.min(innerWidth,innerHeight),CHEER_BITS[document.documentElement.dataset.theme]||CHEER_BITS.light);
 setTimeout(()=>l.remove(),CHEER_MS)}
