// The robot as somebody who is there (robot_alive): he looks at things, and goes from one pose to the next in one movement. His face is his own: brand/robot-eyes.webp has
// his empty screen and his eyes, mouth and cheeks, cut out of his own pictures, and they move a few pixels over the screen. What he can do, how far and how long stands in
// one plain list, brand/robot-looks.json, which the watch's and the desktop app's robot follow too; here it is as the page has it (tests/test_robot_looks.py keeps them equal).
// This file uses nothing of the page, so the desktop app can have the same one. In the dashboard todos-moods.js says what he does and looks at.
// const r=robotEyes(canvas of 240 by 228,'brand/'): r.pose(name), r.look(to), r.cut(), r.blink(), r.nod(), r.tap(), r.stop()
// It draws only while something moves, and nothing in a hidden page or off the screen. With reduced motion he is a still of the same pose and look.
// far: 1 is a clear look aside, and too much. face: its empty screen; where eyes and mouth stand in it (x, y); where the whole face does (x, y, degrees), in pixels of 240
const ROBOT_LOOKS={"far":0.5,"move":{"left":9,"right":7,"up":11,"down":8,"lean":2,"slope":1.5,"turn":2},"takes":{"eyes":1,"mouth":0.8,"cheeks":0.55},"look_ms":220,"ease":{"look":"in-out cubic","fade":"linear","nod":"ease-in-out","hop":"ease-in-out"},"blink_ms":[45,115,160],"blink_over":0.9,"blink_every":[4000,9000],"step_ms":70,"fade_ms":200,"nod":{"ms":420,"turn":1.6,"down":1.5},"hop":{"ms":360,"up":6},"search":{"ms":330,"line_ms":900,"across":[-0.9,-0.45,0,0.45,0.9],"lines":[-0.3,0,0.3]},"compare":{"ms":1100,"across":[-0.9,0.9]},
"poses":{"calm":{"picture":["mood-ways",0],"face":[0,0,0,0,0,0]},"listen":{"picture":["mood-listen",3,12,200],"way":["mood-listen",0]},"speak":{"picture":["mood-speak",3,12,100],"way":["mood-speak",0]},"think":{"picture":["work-think",0,12,200],"way":["mood-ways",3]},"read":{"picture":["work-read",0,12,200],"way":["mood-ways",6]},"type":{"picture":["work-type",0,8,100],"way":["mood-ways",9]},"compare":{"picture":["work-think",0],"way":["mood-ways",3],"face":[1,-5,-5,0,0,0]},"search":{"picture":["work-read",0],"way":["mood-ways",6],"face":[2,0,5,0,0,0]},
"needs":{"picture":["mood-needs",0],"way":["mood-s",10],"face":[3,0,0,4.3,0.7,2.7]},"hand":{"picture":["robot-hand",0],"way":["mood-s",10,2],"face":[3,0,0,4.3,0.7,2.7]},"sorry":{"picture":["mood-sorry",0],"way":["mood-s",14]},"on":{"picture":["mood-did",0]},"done":{"picture":["mood-did",1]},"yes":{"picture":["mood-did",2]}}};
const robotPics={},robotPic=src=>robotPics[src]||=(()=>{const i=new Image;i.src=src;const p=i.decode().then(()=>{p.in=i},()=>{delete robotPics[src]});return p})();
function robotEyes(canvas,at='brand/'){
 const L=ROBOT_LOOKS,P=L.poses,still=matchMedia('(prefers-reduced-motion:reduce)'),sheet=(w=240,h=228)=>Object.assign(document.createElement('canvas'),{width:w,height:h}).getContext('2d');
 const g=canvas.getContext('2d'),was=sheet(),next=sheet(),f=sheet(136,104),pic=n=>robotPic(at+n+'.webp'),face=pic('robot-eyes');
 // want: the pose asked for. now: the one he is in, or on his way in or out of; deep: 0 calm, then the pictures of its way, then itself. shown: what is drawn
 let want='calm',now='calm',deep=0,n=0,shown=null,x=0,y=0,from=[0,0],to=[0,0],began=0,lid=0,shut=-1e4,frame=0,timer=0,eyes=0,rest=0,seen=true,drawn='',fade=0,fading=0;
 const live=()=>seen&&!document.hidden,way=p=>P[p].way?.[2]??(P[p].way?3:0),full=()=>now!=='calm'&&deep>way(now);
 const needed=p=>[face,pic('mood-ways'),pic(P[p].picture[0]),...(P[p].way?[pic(P[p].way[0])]:[])];
 // A part of his face (its cell in the picture), moved by how much of the look it takes along: the eyes all of it, the cheeks half, as on something round
 const part=(F,cell,much,home)=>{const k=much*L.far,m=L.move;f.setTransform(1,0,0,1,0,0);f.translate(68+F[3]+home*F[1]+k*(x*(x<0?m.left:m.right)+y*m.lean),56+F[4]+home*F[2]+k*(y*(y<0?m.up:m.down)-x*m.slope));
  f.rotate((F[5]+k*x*m.turn)*Math.PI/180);f.drawImage(face.in,cell*136,0,136,104,-68,-56,136,104)};
 function draw(time){const [name,i,F]=shown,p=fading?Math.min(1,Math.max(0,(time-fade)/fading)):1,key=[name,i,F&&[x.toFixed(2),y.toFixed(2),lid],p].join();if(drawn===key)return;drawn=key;const img=pic(name).in,w=img.height*240/228;
  next.clearRect(0,0,240,228);next.drawImage(img,i*w,0,w,img.height,0,0,240,228);
  if(F){f.setTransform(1,0,0,1,0,0);f.globalCompositeOperation='copy';f.drawImage(face.in,F[0]*136,0,136,104,0,0,136,104);f.globalCompositeOperation='source-atop';part(F,8,L.takes.cheeks,0);part(F,7,L.takes.mouth,1);part(F,4+lid,L.takes.eyes,1);next.drawImage(f.canvas,48,28)}
  // From the picture before to this one, each for its share: nothing gets lighter or see-through on the way
  g.clearRect(0,0,240,228);if(p<1){g.globalAlpha=1-p;g.drawImage(was.canvas,0,0);g.globalCompositeOperation='lighter';g.globalAlpha=p}else fading=0;g.drawImage(next.canvas,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over'}
 function go(time){frame=0;if(!shown||!live())return;const t=Math.min(1,Math.max(0,time-began)/L.look_ms),e=t<.5?4*t*t*t:1-(2-2*t)**3/2,b=time-shut,[half,open,end]=L.blink_ms;x=from[0]+(to[0]-from[0])*e;y=from[1]+(to[1]-from[1])*e;lid=b<0||b>end?0:b<half||b>open?1:2;
  draw(time);if(t<1||b<=end||fading)frame=requestAnimationFrame(go)}
 const move=()=>{if(still.matches){[x,y]=to;lid=fading=0;if(shown&&live())draw(0)}else frame||=requestAnimationFrame(go)};
 // Another picture of him, from the one that stands there in ms; 0: at once
 function show(name,i,F,ms){was.clearRect(0,0,240,228);was.drawImage(canvas,0,0);fading=still.matches||!shown?0:ms;fade=performance.now();shown=[name,i,F];canvas.dataset.now=name+i;canvas.dataset.pose=full()||now==='calm'?now:'';if(fading)move();else draw(fade)}
 // A large change of look comes with a blink, as people do
 const turn=(a,b)=>{if(Math.hypot(a-to[0],b-to[1])<.15)return;const t=performance.now();from=[x,y];to=[a,b];began=t;if(Math.hypot(a-x,b-y)>L.blink_over&&t-shut>1500)shut=t+30;canvas.dataset.look=[a,b].map(v=>v.toFixed(1)).join();move()};
 // One step on the way from pose to pose: out of the one he is in by its pictures, through calm, and in by the other's. A pose that moves goes on with its next picture
 function step(){clearTimeout(timer);timer=0;if(!live())return;const p=P[now],ms=L.step_ms;let wait=0;
  const out=way(now)?ms:L.fade_ms;
  if(want!==now&&P[want].way&&P[want].way?.join()===p.way?.join()&&full()){if(to[0]||to[1])turn(0,0);now=want;n=0;const q=P[now].picture;show(q[0],q[1],P[now].face,L.fade_ms);wait=q[3]||0}
  else if(want!==now){
   if(still.matches){now=want;deep=now==='calm'?0:way(now)+1;n=0;from=to=[0,0];x=y=0}
   else if(now!=='calm'&&full()&&p.face&&(x||y)){if(to[0]||to[1])turn(0,0);timer=setTimeout(step,40);return}  // his eyes go back first
   else if(now==='calm'||!deep){if(x||y){if(to[0]||to[1])turn(0,0);timer=setTimeout(step,40);return}now=want;deep=now==='calm'?0:1;n=0}
   else if(!--deep)now='calm';
   if(still.matches){const q=P[now];show(q.picture[0],q.picture[1],q.face,0);work();return}
   wait=place(now==='calm'?out:ms)}
  else if(now!=='calm'&&!full()){deep++;wait=place(ms)}
  else if(p.picture[2]&&!still.matches){n=(n+1)%p.picture[2];show(p.picture[0],p.picture[1]+n,null,0);wait=p.picture[3]}
  if(wait)timer=setTimeout(step,wait);else idle()}
 function place(ms){const p=P[now];if(now!=='calm'&&!way(now))ms=L.fade_ms;if(now==='calm')show('mood-ways',0,P.calm.face,ms);else if(full()){n=0;show(p.picture[0],p.picture[1],p.face,ms);work()}else show(p.way[0],p.way[1]+deep-1,null,ms);return ms}
 // At rest he blinks now and then, and nothing else runs
 function idle(){clearTimeout(rest);rest=0;if(!still.matches&&live()&&shown?.[2])rest=setTimeout(()=>{r.blink();idle()},L.blink_every[0]+Math.random()*(L.blink_every[1]-L.blink_every[0]))}
 // Searching: along the lines, a few words at a time. Comparing: left, and then right
 function work(k=0){clearTimeout(eyes);if(!full()||!live())return;const s=L.search,c=L.compare,w=s.across.length,all=w*s.lines.length;
  if(now==='search'){turn(s.across[k%w],s.lines[Math.floor(k/w)%s.lines.length]);eyes=still.matches?0:setTimeout(work,k%all===all-1?s.line_ms:s.ms,k+1)}
  else if(now==='compare'){turn(c.across[k%2],0);eyes=still.matches?0:setTimeout(work,c.ms,k+1)}}
 const wake=()=>{if(!live()){for(const t of [timer,eyes,rest])clearTimeout(t);timer=eyes=rest=0;return}if(!shown)return;move();step();work()};
 const io=new IntersectionObserver(l=>{const v=l.at(-1).isIntersecting;if(v!==seen){seen=v;wake()}});io.observe(canvas);document.addEventListener('visibilitychange',wake);still.addEventListener('change',wake);
 const swing=(to,ms)=>{if(!still.matches&&live()&&!canvas.getAnimations().length)canvas.animate([{transform:'none'},{transform:to},{transform:'none'}],{duration:ms,easing:'ease-in-out'})};
 const r={ready:Promise.all(needed('calm')).then(()=>{if(!face.in||!pic('mood-ways').in||shown)return;show('mood-ways',0,P.calm.face,0);step()}),
  // Into another pose, once its pictures are in. False: they aren't yet
  pose(name){if(!shown)return false;if(name!==want){if(!needed(name).every(p=>p.in))return false;want=name;if(!timer||now==='calm'||full())step()}return true},
  // null: the middle. {x, y} from -1 to 1; or an element or a pointer's event: toward it. False when that isn't on the screen, or he has his eyes on his work
  look(at){if(now!==want||now==='search'||now==='compare'||!P[now].face)return false;if(!at){turn(0,0);return true}if(!at.tagName&&at.clientX==null){turn(at.x,at.y);return true}
   const b=at.tagName?at.getBoundingClientRect():null,c=canvas.getBoundingClientRect(),px=b?b.left+b.width/2:at.clientX,py=b?b.top+b.height/2:at.clientY;
   if(b&&(!b.width||b.bottom<0||b.top>innerHeight))return false;const dx=px-c.left-c.width/2,dy=py-c.top-c.height*.37,far=Math.max(Math.hypot(dx,dy),c.width/2);turn(dx/far,dy/far);return true},
  // They talk over him: his mouth is closed in this very frame, and the rest of the way out follows
  cut(){if(now!=='speak')return false;want='calm';deep=Math.min(deep,3);if(live()&&!still.matches){show('mood-speak',deep-1,null,0);clearTimeout(timer);timer=setTimeout(step,L.step_ms)}else step();return true},
  at:()=>full()||now==='calm'?now:'',
  blink(){if(still.matches||!live()||!shown?.[2]||performance.now()-shut<400)return;shut=performance.now();move()},
  nod:()=>swing(`rotate(${L.nod.turn}deg) translateY(${L.nod.down}%)`,L.nod.ms),
  tap(){r.blink();swing(`translateY(-${L.hop.up}%)`,L.hop.ms)},
  stop(){seen=false;wake();cancelAnimationFrame(frame);io.disconnect();document.removeEventListener('visibilitychange',wake);still.removeEventListener('change',wake)}};
 return r}
