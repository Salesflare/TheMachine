// The robot as somebody who is there (robot_alive): he looks at things, and goes from one pose to the next in one movement. His face is his own: brand/robot-eyes.webp has
// his empty screen and his eyes, mouth and cheeks, cut out of his own pictures, and they move a few pixels over the screen. What he can do, how far and how long stands in
// one plain list, brand/robot-looks.json, which the watch's and the desktop app's robot follow too; here it is as the page has it (tests/test_robot_looks.py keeps them equal).
// This file uses nothing of the page, so the desktop app can have the same one. In the dashboard todos-moods.js says what he does and looks at.
// const r=robotEyes(canvas of 320 by 268 (or 240 by 228, which cuts what he holds up),'brand/'): r.pose(name), r.look(to), r.cut(), r.blink(), r.nod(), r.tap(), r.stop()
// It draws only while something moves, and nothing in a hidden page or off the screen. With reduced motion he is a still of the same pose and look.
// small, where he is 18 or 26 pixels: one sheet, and a lean for a look: degrees, how long there and back takes, how long he stays on a side (1: not at all)
// far: 1 is a clear look aside, and too much. face: its empty screen; where eyes and mouth stand in it (x, y); where the whole face does (x, y, degrees), in pixels of 240
const ROBOT_LOOKS={"far":0.5,"move":{"left":9,"right":7,"up":11,"down":8,"lean":2,"slope":1.5,"turn":2},"takes":{"eyes":1,"mouth":0.8,"cheeks":0.55},"look_ms":220,"ease":{"look":"in-out cubic","nod":"ease-in-out","hop":"ease-in-out","dip":"ease-in-out"},"blink_ms":[45,115,160],"blink_over":0.9,"blink_every":[4000,9000],"step_ms":50,"nod":{"ms":420,"turn":1.6,"down":1.5},"hop":{"ms":360,"up":6},"leap":{"picture":"robot-did","room":40,"arm":9,"ms":560,"up":25,"squash":0.05,"turn":[0.14,0.8],"arms":[0.22,0.34],"swap":0.5,"shut":[0.34,0.64],"rays":[0.76,1],"back":{"ms":420,"up":12}},"dip":{"ms":300,"squash":0.04},"search":{"ms":330,"line_ms":900,"across":[-0.9,-0.45,0,0.45,0.9],"lines":[-0.3,0,0.3]},"compare":{"ms":1100,"across":[-0.9,0.9]},
"poses":{"calm":{"picture":["mood-ways",0],"case":[116.3,82.7,0,1],"face":[0,0,0,0,0,0]},"listen":{"picture":["robot-listen",3,12,200],"way":["robot-listen",0]},"speak":{"picture":["mood-speak",3,12,100],"way":["mood-speak",0]},"think":{"picture":["work-think",0,12,200],"way":["mood-ways",3]},"read":{"picture":["work-read",0,12,200],"way":["mood-ways",6]},"type":{"picture":["work-type",0,8,100],"way":["mood-ways",9]},"compare":{"picture":["work-think",0],"way":["mood-ways",3],"face":[1,-5,-5,0,0,0]},"search":{"picture":["work-read",0],"way":["mood-ways",6],"face":[2,0,5,0,0,0]},
"needs":{"picture":["robot-needs",0],"way":["robot-ways",10],"face":[3,0,0,4.3,0.7,2.7]},"hand":{"picture":["robot-hand",0],"way":["robot-ways",10,2],"face":[3,0,0,4.3,0.7,2.7]},"sorry":{"picture":["mood-sorry",0],"way":["robot-ways",14]},"on":{"picture":["robot-did",0],"shut":3,"rays":6,"case":[120.3,59.4,18.7,0.949],"spark":[197.5,2],"feet":[[36,224],[137,221]]},"done":{"picture":["robot-did",1],"shut":4,"rays":7,"case":[113.3,67.1,-3.9,0.93],"spark":[184,-17],"feet":[[72,224],[99,224]]},"yes":{"picture":["robot-did",2],"shut":5,"rays":8,"case":[116.3,79.3,-0.9,0.967],"spark":[213,38],"feet":[[71,224],[160,218]]}},
"small":{"picture":"robot-small","across":25,"down":2,"lean":{"search":[2.5,2000,1],"compare":[4,2400,2.5]},"poses":{"calm":{"at":0},"think":{"way":1,"at":18,"many":12,"ms":200,"shut":46},"read":{"way":4,"at":30,"many":12,"ms":200,"shut":47},"type":{"way":7,"at":42,"many":4,"ms":200,"shut":48},"search":{"way":4,"at":30,"many":12,"ms":200,"shut":47},"compare":{"way":1,"at":18,"many":12,"ms":200,"shut":46},"needs":{"way":10,"at":13},"sorry":{"way":14,"at":17}}}};
const robotPics={},robotPic=src=>robotPics[src]||=(()=>{const i=new Image;i.src=src;const p=i.decode().then(()=>{p.in=i},()=>{delete robotPics[src]});return p})();
function robotEyes(canvas,at='brand/'){
 const L=ROBOT_LOOKS,P=L.poses,still=matchMedia('(prefers-reduced-motion:reduce)'),sheet=(w=240,h=228)=>Object.assign(document.createElement('canvas'),{width:w,height:h}).getContext('2d');
 const g=canvas.getContext('2d'),f=sheet(136,104),pic=n=>robotPic(at+n+'.webp'),face=pic('robot-eyes');
 // want: the pose asked for. now: the one he is in, or on his way in or out of; deep: 0 calm, then the pictures of its way, then itself. shown: what is drawn
 let want='calm',now='calm',deep=0,n=0,shown=null,x=0,y=0,from=[0,0],to=[0,0],began=0,lid=0,shut=-1e4,frame=0,timer=0,eyes=0,rest=0,seen=true,drawn='',jump=null;
 // He stands in the middle and at the bottom of the canvas; one of 320 by 268 has room for what he holds up
 const left=(canvas.width-240)/2,above=canvas.height-228,own=p=>p!=='calm'&&P[p].case;canvas.style.transformOrigin='50% 100%';
 const live=()=>seen&&!document.hidden,way=p=>P[p].way?.[2]??(P[p].way?3:0),full=()=>now!=='calm'&&deep>way(now);
 const needed=p=>[face,pic('mood-ways'),pic(P[p].picture[0]),...(P[p].way?[pic(P[p].way[0])]:[])];
 // A part of his face (its cell in the picture), moved by how much of the look it takes along: the eyes all of it, the cheeks half, as on something round
 const part=(F,cell,much,home)=>{const k=much*L.far,m=L.move;f.setTransform(1,0,0,1,0,0);f.translate(68+F[3]+home*F[1]+k*(x*(x<0?m.left:m.right)+y*m.lean),56+F[4]+home*F[2]+k*(y*(y<0?m.up:m.down)-x*m.slope));
  f.rotate((F[5]+k*x*m.turn)*Math.PI/180);f.drawImage(face.in,cell*136,0,136,104,-68,-56,136,104)};
 // Always one whole picture of him, never two through each other: an arm would be there twice
 function draw(){if(own(now)||jump)return paint(jump?0:1);const [name,i,F]=shown,key=[name,i,F&&[x.toFixed(2),y.toFixed(2),lid]].join();if(drawn===key)return;drawn=key;const img=pic(name).in,w=img.height*240/228;
  g.clearRect(0,0,canvas.width,canvas.height);g.drawImage(img,i*w,0,w,img.height,left,above,240,228);
  if(F){f.setTransform(1,0,0,1,0,0);f.globalCompositeOperation='copy';f.drawImage(face.in,F[0]*136,0,136,104,0,0,136,104);f.globalCompositeOperation='source-atop';part(F,8,L.takes.cheeks,0);part(F,7,L.takes.mouth,1);part(F,4+lid,L.takes.eyes,1);g.drawImage(f.canvas,left+48,above+28)}}
 // A pose drawn on a body of its own (the wrench, the check, the thumb up) comes with a jump: his body turns and moves from the case of the one to the case of the other, and at the top, his eyes
 // closed, the one picture goes and the other comes, with both cases on each other. Then the rays and stars. u: how far he is, 0 to 1.
 // He goes up at least as far as the foot that turns down needs, so it never goes through the floor
 const mix=(a,b,k)=>a+(b-a)*k,soft=(u,a,b)=>{const k=Math.min(1,Math.max(0,(u-a)/(b-a)));return k*k*(3-2*k)};
 function paint(u){const J=L.leap,[a,b]=jump||[now,now],back=b==='calm',at=u=>{const k=back?1-soft(1-u,...J.turn):soft(u,...J.turn);return P[a].case.map((v,i)=>mix(v,P[b].case[i],k))},C=at(u),later=u>=J.swap,p=later?b:a,X=P[p].case,eyes=jump&&u>=J.shut[0]&&u<J.shut[1],R=J.room,
   under=(p,C)=>{const X=P[p].case,t=(C[2]-X[2])*Math.PI/180;return Math.max(0,...(P[p].feet||[]).map(([x,y])=>C[1]+C[3]/X[3]*((x-X[0])*Math.sin(t)+(y-X[1])*Math.cos(t))-225))},top=at(J.swap),
   up=jump?Math.max(under(p,C),Math.max(back?J.back.up:J.up,under(a,top),under(b,top))*Math.sin(Math.PI*Math.min(1,Math.max(0,(u-.18)/.64)))):0,sheet=pic(J.picture).in;drawn='';
  const cell=(n,grow=1)=>{g.save();if(grow!==1){const[x,y]=P[p].spark;g.translate(x,y);g.scale(grow,grow);g.translate(-x,-y)}g.drawImage(sheet,n*320,0,320,268,-R,-R,320,268);g.restore()};
  g.clearRect(0,0,canvas.width,canvas.height);g.save();g.translate(left+C[0],above+C[1]-up);g.rotate((C[2]-X[2])*Math.PI/180);g.scale(C[3]/X[3],C[3]/X[3]);g.translate(-X[0],-X[1]);
  if(p==='calm'){const t=back?1-u:u;if(t<J.arms[0]){g.drawImage(pic('mood-ways').in,(eyes?2:0)*240,0,240,228,0,0,240,228)}else cell(J.arm+(t>=J.arms[1]?1:0))}
  else{cell(P[p].picture[1]);if(eyes)cell(P[p].shut);const t=later?(u-J.rays[0])/(J.rays[1]-J.rays[0]):1-u/(1-J.rays[1]+.16),grow=Math.min(1,Math.max(0,t));if(grow>0)cell(P[p].rays,later?grow+Math.sin(grow*Math.PI)*.25:grow)}
  g.restore()}
 function leap(to){const J=L.leap,back=to==='calm',ms=back?J.back.ms:J.ms,q=back?J.squash/2:J.squash;jump=[now,to,performance.now(),ms];canvas.dataset.pose='';
  canvas.getAnimations().forEach(a=>a.cancel());canvas.animate([{transform:'none'},{transform:`scale(${1+q*.7},${1-q})`,offset:.18},{transform:`scale(${1-q/4},${1+q/3})`,offset:.5},{transform:`scale(${1+q*.8},${1-q})`,offset:.82},{transform:'none'}],{duration:ms,easing:'linear'});move()}
 function go(time){frame=0;if(!shown||!live())return;
  if(jump){const u=(time-jump[2])/jump[3];if(u<1){paint(Math.max(0,u));frame=requestAnimationFrame(go);return}now=jump[1];jump=null;n=0;deep=now==='calm'?0:1;if(now==='calm')x=y=0;show(...P[now].picture.slice(0,2),P[now].face);step();return}
 const t=Math.min(1,Math.max(0,time-began)/L.look_ms),e=t<.5?4*t*t*t:1-(2-2*t)**3/2,b=time-shut,[half,open,end]=L.blink_ms;x=from[0]+(to[0]-from[0])*e;y=from[1]+(to[1]-from[1])*e;lid=b<0||b>end?0:b<half||b>open?1:2;
  draw();if(t<1||b<=end)frame=requestAnimationFrame(go)}
 const move=()=>{if(still.matches){[x,y]=to;lid=0;if(shown&&live())draw()}else frame||=requestAnimationFrame(go)};
 const show=(name,i,F)=>{shown=[name,i,F];canvas.dataset.now=name+i;canvas.dataset.pose=full()||now==='calm'?now:'';draw()};
 // A large change of look comes with a blink, as people do
 const turn=(a,b)=>{if(Math.hypot(a-to[0],b-to[1])<.15)return;const t=performance.now();from=[x,y];to=[a,b];began=t;if(Math.hypot(a-x,b-y)>L.blink_over&&t-shut>1500)shut=t+30;canvas.dataset.look=[a,b].map(v=>v.toFixed(1)).join();move()};
 // One step on the way from pose to pose: out of the one he is in by its pictures, through calm, and in by the other's. A pose that
 // moves goes on with its next picture
 function step(){clearTimeout(timer);timer=0;if(!live()||jump)return;const p=P[now],q=P[want];let wait=0;
  if(want===now){if(now!=='calm'&&!full()){deep++;wait=place()}else if(p.picture[2]&&!still.matches){n=(n+1)%p.picture[2];show(p.picture[0],p.picture[1]+n);wait=p.picture[3]}}
  else if(still.matches){now=want;deep=now==='calm'?0:way(now)+1;n=0;from=to=[0,0];x=y=0;place()}
  else if((full()||now==='calm')&&p.face&&(x||y)){if(to[0]||to[1])turn(0,0);wait=40}  // his eyes go back first
  else if(own(now)){leap(own(want)?want:'calm');return}
  else if(now==='calm'&&q.case){leap(want);return}
  else if(full()&&p.way&&q.way?.join()===p.way.join()){now=want;dip();wait=place()}
  else{if(now==='calm'||full())dip();if(now==='calm'){now=want;deep=1}else if(!--deep)now='calm';wait=place()}
  if(wait)timer=setTimeout(step,wait);else idle()}
 function place(){const p=P[now];if(now==='calm')show('mood-ways',0,p.face);else if(full()){n=0;show(p.picture[0],p.picture[1],p.face);work();return p.picture[3]||L.step_ms}else show(p.way[0],p.way[1]+deep-1);return L.step_ms}
 // At rest he blinks now and then, and nothing else runs
 function idle(){clearTimeout(rest);rest=0;if(!still.matches&&live()&&shown?.[2])rest=setTimeout(()=>{r.blink();idle()},L.blink_every[0]+Math.random()*(L.blink_every[1]-L.blink_every[0]))}
 // Searching: along the lines, a few words at a time. Comparing: left, and then right
 function work(k=0){clearTimeout(eyes);if(!full()||!live())return;const s=L.search,c=L.compare,w=s.across.length,all=w*s.lines.length;
  if(now==='search'){turn(s.across[k%w],s.lines[Math.floor(k/w)%s.lines.length]);eyes=still.matches?0:setTimeout(work,k%all===all-1?s.line_ms:s.ms,k+1)}
  else if(now==='compare'){turn(c.across[k%2],0);eyes=still.matches?0:setTimeout(work,c.ms,k+1)}}
 const wake=()=>{if(!live()){for(const t of [timer,eyes,rest])clearTimeout(t);timer=eyes=rest=0;return}if(!shown)return;move();step();work()};
 const io=new IntersectionObserver(l=>{const v=l.at(-1).isIntersecting;if(v!==seen){seen=v;wake()}});io.observe(canvas);document.addEventListener('visibilitychange',wake);still.addEventListener('change',wake);
 const swing=(to,ms,over)=>{const a=canvas.getAnimations();if(still.matches||!live()||a.length&&!over)return false;a.forEach(a=>a.cancel());canvas.animate([{transform:'none'},{transform:to},{transform:'none'}],{duration:ms,easing:'ease-in-out'});return true};
 // A small dip on his feet while his arms go to another pose
 const dip=()=>swing(`scale(${1+L.dip.squash/2},${1-L.dip.squash})`,L.dip.ms);
 const r={ready:Promise.all(needed('calm')).then(()=>{if(!face.in||!pic('mood-ways').in||shown)return;show('mood-ways',0,P.calm.face);step()}),
  // Into another pose, once its pictures are in. False: they aren't yet
  pose(name){if(!shown)return false;if(name!==want){if(!needed(name).every(p=>p.in))return false;want=name;if(!timer||now==='calm'||full())step()}return true},
  // null: the middle. {x, y} from -1 to 1; or an element or a pointer's event: toward it. False when that isn't on the screen, or he has his eyes on his work
  look(at){if(now!==want||now==='search'||now==='compare'||!P[now].face)return false;if(!at){turn(0,0);return true}if(!at.tagName&&at.clientX==null){turn(at.x,at.y);return true}
   const b=at.tagName?at.getBoundingClientRect():null,c=canvas.getBoundingClientRect(),px=b?b.left+b.width/2:at.clientX,py=b?b.top+b.height/2:at.clientY;
   if(b&&(!b.width||b.bottom<0||b.top>innerHeight))return false;const dx=px-c.left-c.width/2,dy=py-c.top-c.height*(above+84)/canvas.height,far=Math.max(Math.hypot(dx,dy),c.width*120/canvas.width);turn(dx/far,dy/far);return true},
  // They talk over him: his mouth is closed in this very frame, and the rest of the way out follows
  cut(){if(now!=='speak')return false;want='calm';deep=Math.min(deep,3);if(live()&&!still.matches){show('mood-speak',deep-1);clearTimeout(timer);timer=setTimeout(step,L.step_ms)}else step();return true},
  at:()=>full()||now==='calm'?now:'',
  blink(){if(still.matches||!live()||!shown?.[2]||performance.now()-shut<400)return;shut=performance.now();move()},
  // False while he is still moving: ask again
  nod:()=>swing(`rotate(${L.nod.turn}deg) translateY(${L.nod.down*228/canvas.height}%)`,L.nod.ms),
  tap(){r.blink();swing(`translateY(-${L.hop.up*228/canvas.height}%)`,L.hop.ms,1)},
  stop(){seen=false;wake();cancelAnimationFrame(frame);io.disconnect();document.removeEventListener('visibilitychange',wake);still.removeEventListener('change',wake)}};
 return r}
