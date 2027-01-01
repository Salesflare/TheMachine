// The robot as somebody who is there (robot_alive): he looks at things, and goes from one pose to the next in one movement. His face is his own: brand/robot-eyes.webp has
// his empty screen and his eyes, mouth and cheeks, cut out of his own pictures, and they move a few pixels over the screen. What he can do, how far and how long stands in
// one plain list, brand/robot-looks.json, which the watch's and the desktop app's robot follow too; here it is as the page has it (tests/test_robot_looks.py keeps them equal).
// This file uses nothing of the page, so the desktop app can have the same one. In the dashboard todos-moods.js says what he does and looks at.
// const r=robotEyes(canvas of 240 by 228,'brand/'): r.pose(name), r.look(to), r.cut(), r.blink(), r.nod(), r.tap(), r.stop()
// It draws only while something moves, and nothing in a hidden page or off the screen. With reduced motion he is a still of the same pose and look.
// small, where he is 18 or 26 pixels: one sheet, and a lean for a look: degrees, how long there and back takes, how long he stays on a side (1: not at all)
// far: 1 is a clear look aside, and too much. face: its empty screen; where eyes and mouth stand in it (x, y); where the whole face does (x, y, degrees), in pixels of 240
const ROBOT_LOOKS={"far":0.5,"move":{"left":9,"right":7,"up":11,"down":8,"lean":2,"slope":1.5,"turn":2},"takes":{"eyes":1,"mouth":0.8,"cheeks":0.55},"look_ms":220,"ease":{"look":"in-out cubic","nod":"ease-in-out","hop":"ease-in-out","dip":"ease-in-out"},"blink_ms":[45,115,160],"blink_over":0.9,"blink_every":[4000,9000],"step_ms":50,"nod":{"ms":420,"turn":1.6,"down":1.5},"hop":{"ms":360,"up":6},"glad":{"ms":420,"up":9},"dip":{"ms":300,"squash":0.04},"search":{"ms":330,"line_ms":900,"across":[-0.9,-0.45,0,0.45,0.9],"lines":[-0.3,0,0.3]},"compare":{"ms":1100,"across":[-0.9,0.9]},
"poses":{"calm":{"picture":["mood-ways",0],"face":[0,0,0,0,0,0]},"listen":{"picture":["mood-listen",3,12,200],"way":["mood-listen",0]},"speak":{"picture":["mood-speak",3,12,100],"way":["mood-speak",0]},"think":{"picture":["work-think",0,12,200],"way":["mood-ways",3]},"read":{"picture":["work-read",0,12,200],"way":["mood-ways",6]},"type":{"picture":["work-type",0,8,100],"way":["mood-ways",9]},"compare":{"picture":["work-think",0],"way":["mood-ways",3],"face":[1,-5,-5,0,0,0]},"search":{"picture":["work-read",0],"way":["mood-ways",6],"face":[2,0,5,0,0,0]},
"needs":{"picture":["mood-needs",0],"way":["mood-s",10],"face":[3,0,0,4.3,0.7,2.7]},"hand":{"picture":["robot-hand",0],"way":["mood-s",10,2],"face":[3,0,0,4.3,0.7,2.7]},"sorry":{"picture":["mood-sorry",0],"way":["mood-s",14]},"on":{"picture":["mood-did",0],"way":["mood-did",3,2]},"done":{"picture":["mood-did",1],"way":["mood-did",3,2],"glad":true},"yes":{"picture":["mood-did",2],"way":["mood-did",3,2],"glad":true}},
"small":{"picture":"robot-small","across":25,"down":2,"lean":{"search":[2.5,2000,1],"compare":[4,2400,2.5]},"poses":{"calm":{"at":0},"think":{"way":1,"at":18,"many":12,"ms":200,"shut":46},"read":{"way":4,"at":30,"many":12,"ms":200,"shut":47},"type":{"way":7,"at":42,"many":4,"ms":200,"shut":48},"search":{"way":4,"at":30,"many":12,"ms":200,"shut":47},"compare":{"way":1,"at":18,"many":12,"ms":200,"shut":46},"needs":{"way":10,"at":13},"sorry":{"way":14,"at":17}}}};
const robotPics={},robotPic=src=>robotPics[src]||=(()=>{const i=new Image;i.src=src;const p=i.decode().then(()=>{p.in=i},()=>{delete robotPics[src]});return p})();
function robotEyes(canvas,at='brand/'){
 const L=ROBOT_LOOKS,P=L.poses,still=matchMedia('(prefers-reduced-motion:reduce)'),sheet=(w=240,h=228)=>Object.assign(document.createElement('canvas'),{width:w,height:h}).getContext('2d');
 const g=canvas.getContext('2d'),f=sheet(136,104),pic=n=>robotPic(at+n+'.webp'),face=pic('robot-eyes');
 // want: the pose asked for. now: the one he is in, or on his way in or out of; deep: 0 calm, then the pictures of its way, then itself. shown: what is drawn
 let want='calm',now='calm',deep=0,n=0,shown=null,x=0,y=0,from=[0,0],to=[0,0],began=0,lid=0,shut=-1e4,frame=0,timer=0,eyes=0,rest=0,seen=true,drawn='';
 const live=()=>seen&&!document.hidden,way=p=>P[p].way?.[2]??(P[p].way?3:0),full=()=>now!=='calm'&&deep>way(now);
 const needed=p=>[face,pic('mood-ways'),pic(P[p].picture[0]),...(P[p].way?[pic(P[p].way[0])]:[])];
 // A part of his face (its cell in the picture), moved by how much of the look it takes along: the eyes all of it, the cheeks half, as on something round
 const part=(F,cell,much,home)=>{const k=much*L.far,m=L.move;f.setTransform(1,0,0,1,0,0);f.translate(68+F[3]+home*F[1]+k*(x*(x<0?m.left:m.right)+y*m.lean),56+F[4]+home*F[2]+k*(y*(y<0?m.up:m.down)-x*m.slope));
  f.rotate((F[5]+k*x*m.turn)*Math.PI/180);f.drawImage(face.in,cell*136,0,136,104,-68,-56,136,104)};
 // Always one whole picture of him, never two through each other: an arm would be there twice
 function draw(){const [name,i,F]=shown,key=[name,i,F&&[x.toFixed(2),y.toFixed(2),lid]].join();if(drawn===key)return;drawn=key;const img=pic(name).in,w=img.height*240/228;
  g.clearRect(0,0,240,228);g.drawImage(img,i*w,0,w,img.height,0,0,240,228);
  if(F){f.setTransform(1,0,0,1,0,0);f.globalCompositeOperation='copy';f.drawImage(face.in,F[0]*136,0,136,104,0,0,136,104);f.globalCompositeOperation='source-atop';part(F,8,L.takes.cheeks,0);part(F,7,L.takes.mouth,1);part(F,4+lid,L.takes.eyes,1);g.drawImage(f.canvas,48,28)}}
 function go(time){frame=0;if(!shown||!live())return;const t=Math.min(1,Math.max(0,time-began)/L.look_ms),e=t<.5?4*t*t*t:1-(2-2*t)**3/2,b=time-shut,[half,open,end]=L.blink_ms;x=from[0]+(to[0]-from[0])*e;y=from[1]+(to[1]-from[1])*e;lid=b<0||b>end?0:b<half||b>open?1:2;
  draw();if(t<1||b<=end)frame=requestAnimationFrame(go)}
 const move=()=>{if(still.matches){[x,y]=to;lid=0;if(shown&&live())draw()}else frame||=requestAnimationFrame(go)};
 const show=(name,i,F)=>{shown=[name,i,F];canvas.dataset.now=name+i;canvas.dataset.pose=full()||now==='calm'?now:'';draw()};
 // A large change of look comes with a blink, as people do
 const turn=(a,b)=>{if(Math.hypot(a-to[0],b-to[1])<.15)return;const t=performance.now();from=[x,y];to=[a,b];began=t;if(Math.hypot(a-x,b-y)>L.blink_over&&t-shut>1500)shut=t+30;canvas.dataset.look=[a,b].map(v=>v.toFixed(1)).join();move()};
 // One step on the way from pose to pose: out of the one he is in by its pictures, through calm, and in by the other's. A pose that
 // moves goes on with its next picture
 function step(){clearTimeout(timer);timer=0;if(!live())return;const p=P[now],q=P[want];let wait=0;
  if(want===now){if(now!=='calm'&&!full()){deep++;wait=place()}else if(p.picture[2]&&!still.matches){n=(n+1)%p.picture[2];show(p.picture[0],p.picture[1]+n);wait=p.picture[3]}}
  else if(still.matches){now=want;deep=now==='calm'?0:way(now)+1;n=0;from=to=[0,0];x=y=0;place()}
  else if((full()||now==='calm')&&p.face&&(x||y)){if(to[0]||to[1])turn(0,0);wait=40}  // his eyes go back first
  else if(full()&&p.way&&q.way?.join()===p.way.join()){now=want;if(!q.glad)dip();wait=place()}
  else{if(now==='calm'||full())dip();if(now==='calm'){now=want;deep=1}else if(!--deep)now='calm';wait=place()}
  if(wait)timer=setTimeout(step,wait);else idle()}
 function place(){const p=P[now];if(now==='calm')show('mood-ways',0,p.face);else if(full()){n=0;if(p.glad&&deep-1===way(now))glad();show(p.picture[0],p.picture[1],p.face);work();return p.picture[3]||L.step_ms}else show(p.way[0],p.way[1]+deep-1);return L.step_ms}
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
 // Glad: a small jump off his feet, and down again with a little give
 const glad=()=>{const a=canvas.getAnimations();if(still.matches||!live())return;a.forEach(a=>a.cancel());canvas.animate([{transform:'none'},{transform:`translateY(-${L.glad.up}%)`,offset:.45},{transform:'translateY(1.5%) scale(1.03,.96)',offset:.8},{transform:'none'}],{duration:L.glad.ms,easing:'ease-in-out'})};
 const dip=()=>swing(`translateY(${L.dip.squash*50}%) scale(${1+L.dip.squash/2},${1-L.dip.squash})`,L.dip.ms);
 const r={ready:Promise.all(needed('calm')).then(()=>{if(!face.in||!pic('mood-ways').in||shown)return;show('mood-ways',0,P.calm.face);step()}),
  // Into another pose, once its pictures are in. False: they aren't yet
  pose(name){if(!shown)return false;if(name!==want){if(!needed(name).every(p=>p.in))return false;want=name;if(!timer||now==='calm'||full())step()}return true},
  // null: the middle. {x, y} from -1 to 1; or an element or a pointer's event: toward it. False when that isn't on the screen, or he has his eyes on his work
  look(at){if(now!==want||now==='search'||now==='compare'||!P[now].face)return false;if(!at){turn(0,0);return true}if(!at.tagName&&at.clientX==null){turn(at.x,at.y);return true}
   const b=at.tagName?at.getBoundingClientRect():null,c=canvas.getBoundingClientRect(),px=b?b.left+b.width/2:at.clientX,py=b?b.top+b.height/2:at.clientY;
   if(b&&(!b.width||b.bottom<0||b.top>innerHeight))return false;const dx=px-c.left-c.width/2,dy=py-c.top-c.height*.37,far=Math.max(Math.hypot(dx,dy),c.width/2);turn(dx/far,dy/far);return true},
  // They talk over him: his mouth is closed in this very frame, and the rest of the way out follows
  cut(){if(now!=='speak')return false;want='calm';deep=Math.min(deep,3);if(live()&&!still.matches){show('mood-speak',deep-1);clearTimeout(timer);timer=setTimeout(step,L.step_ms)}else step();return true},
  at:()=>full()||now==='calm'?now:'',
  blink(){if(still.matches||!live()||!shown?.[2]||performance.now()-shut<400)return;shut=performance.now();move()},
  // False while he is still moving: ask again
  nod:()=>swing(`rotate(${L.nod.turn}deg) translateY(${L.nod.down}%)`,L.nod.ms),
  tap(){r.blink();swing(`translateY(-${L.hop.up}%)`,L.hop.ms,1)},
  stop(){seen=false;wake();cancelAnimationFrame(frame);io.disconnect();document.removeEventListener('visibilitychange',wake);still.removeEventListener('change',wake)}};
 return r}
