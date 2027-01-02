// A lazy part (dashboard_parts.LAZY 'moods'): the robot's moods (robot_moods), on top of the robot at work (todos-at-work.js).
// In Talk he listens while the owner speaks, speaks while the voice does, works while the to-do it is about runs, and is calm
// otherwise: only what Talk already knows (v.speaking, v.playing). In between, for a moment: thumbs up or done (moodPose). The wrench, "on", is for
// a to-do they asked for in this talk: as it starts, and for as long as the pill under him says something it does, never beside a look-up or "Thinking".
// On a to-do he stands where the Preparing line's robot stands: "needs" beside its question, "sorry" beside why it stopped
// (data-mood, moodAt in todos-cards.js).
// From one to the next he goes through the calm pose, seven pictures of 70 ms, one picture at a time. He moves only on the
// screen; with reduced motion he is one still picture per mood. The words always say it too.
const MOOD_MS=70,moodStill=matchMedia('(prefers-reduced-motion:reduce)');
// Talk's moods: where the three pictures of the way in are, where its own pictures start, how many, and how long each stays
const MOODS={listen:['mood-listen',0,'mood-listen',3,12,200],speak:['mood-speak',0,'mood-speak',3,12,100],
 think:['mood-ways',3,'work-think',0,12,200],read:['mood-ways',6,'work-read',0,12,200],type:['mood-ways',9,'work-type',0,8,100],needs:['mood-ways',0,'mood-needs',0,1,1000],sorry:['mood-ways',0,'mood-sorry',0,1,1000],
 on:['mood-ways',0,'mood-did',0,1,250],done:['mood-ways',0,'mood-did',1,1,250],yes:['mood-ways',0,'mood-did',2,1,250]};
const moodPics={},moodPic=n=>{const p=moodPics[n];if(p)return p.in&&p;const i=moodPics[n]=new Image;i.src='brand/'+n+'.webp';i.decode().then(()=>{i.in=true;moodLook()},()=>{delete moodPics[n]})};
// deep: 0 calm, 1 to 3 on the way in, 4 in his mood
const mood={at:'calm',deep:0,frame:0,calm:0,seen:false,timer:0,box:null};
// The run the pill and he show: of the to-do that is open, or that the conversation is about now. Once they go on to something else (v.off) it is on its
// own card, and an answer that is being worked out for them always goes before it (talkSays, moodWant)
const moodRun=()=>{const s=chatOpen()||!talk.off&&poseTodo(talk.about||talk.sid);return ['starting','running'].includes(s?.preparation_status)?s:null};
// For a moment, from what Talk knows happened, never from words (v.pose): 'yes', the owner's yes was taken and its step still waits; 'done',
// what they asked for is finished. by: too late to show it after that; so: whether it is true now. ms is
// counted while he shows it, so he can after the voice's own words too. The owner speaking ends it: what comes next is about something else
const POSE_MS={yes:1500,done:2000},moodPose=(v,is,by,so=()=>true)=>{v.pose={is,by,so,ms:POSE_MS[is]+(state.robot_alive?700:0),at:Date.now()}};
const poseNow=v=>{const p=v.pose;if(p&&(p.ms<=0||Date.now()>p.by))v.pose=null;return v.pose&&p.so()&&(state.robot_alive||moodPic('mood-did'))?p.is:''};
const poseRuns=s=>[s?.preparation_status,s?.agent?.status].some(x=>x==='starting'||x==='running'),poseTodo=id=>state?.suggestions?.find(x=>x.id===id);
// What Talk did: a to-do's work that started (followed in v.begun until it ends), a yes that waits with its Undo, or something finished at once
function moodDid(v,id,act){const now=Date.now();if(act==='yes'){const x=v.sent;moodPose(v,'yes',x.until,()=>!x.undone&&!x.undoing&&Date.now()<x.until)}
 else if(act==='do_it'||act==='try_again'){(v.begun||=new Map).set(id,0)}else moodPose(v,'done',now+8e3)}
// Finished is the run's own word for it, with nothing left for the owner: not a draft that waits, a question, a stop or an error
function moodEnds(v){const now=Date.now();for(const [id,ran] of v.begun||[]){const s=poseTodo(id);if(poseRuns(s))v.begun.set(id,now);else if(ran&&s?.preparation_status!=='queued'){v.begun.delete(id);
  if(now-ran<1e4&&s?.status==='prepared'&&s.preparation_status==='done'&&outState(s)==='done'&&!s.needs_owner&&!taskActions(s).some(a=>a.revision&&!['sent','done'].includes(a.state?.status)))moodDid(v)}}}
// The pose of a step as the pill says it (todos-talk-step.js), so he and the words are never at odds
const moodStep=s=>{const x=(steps.get(s.id)||[]).at(-1);return (!x||x.does)&&talk.begun?.has(s.id)?'on':x?.look},moodSaid=()=>ts.said&&ts.kind==='step'&&ts.el.children[1].firstChild.dataset.look;
// Looks of a step that only the robot who looks at things has a picture for (robot-eyes.js); else as the one it is like
const MOOD_LIKE={search:'read',compare:'think'};
// Whether the voice sounds. Its words come before their sound, so he goes by the sound where the page can hear it (gptHear)
const moodPlays=v=>mood.eyes&&v.gpt&&v.soundAt?Date.now()-v.soundAt<400&&v.soundAt>mood.cut:v.playing;
function moodWant(){const v=talk,plays=moodPlays(v),s=plays||v.speaking&&!v.muted?0:moodRun();if(s===0&&!plays&&Date.now()-v.pose?.at>1e3)v.pose=null;const pose=poseNow(v),look=moodSaid()||(v.step?v.step.look:!v.work&&s&&moodStep(s)),want=v.state==='error'?v.setup&&v.setup.step!=='failed'?'calm':'sorry':plays?'speak':s===0||tsReady(v)?'listen':talkAsking(v)?'needs':pose?pose:v.step||v.work||s?MOODS[look]||mood.eyes&&MOOD_LIKE[look]?look:MOOD_LIKE[look]||'think':'calm';
 return want==='calm'||mood.eyes||moodPic(MOODS[want][2])?want:'calm'}
function moodDraw(){const m=MOODS[mood.at],[n,i]=!mood.deep?['mood-ways',{1:1,2:2,3:1}[mood.calm-40]||0]:mood.deep<4?[m[0],m[1]+mood.deep-1]:[m[2],m[3]+mood.frame],c=mood.box.querySelector('canvas'),p=moodPic(n);
 if(!p||c.dataset.now===n+i)return;c.dataset.now=n+i;c.dataset.mood=mood.deep?mood.at:'calm';const x=c.getContext('2d');x.clearRect(0,0,240,228);x.drawImage(p,i*240,0,240,228,0,0,240,228)}
// ---- he looks at things (robot_alive, robot-eyes.js)
// They talk over him: his mouth stops with the sound, and he looks up at them for a moment before he puts his hand behind his ear
function moodCut(){if(mood.eyes?.cut())mood.cut=Date.now()}
// What he looks at, only what is there: a part that was just added, for a moment; else the button of the draft that waits for their yes
function moodSight(){const log=mood.box.parentNode.querySelector('.chat-log'),now=Date.now(),all=[...log.querySelectorAll('.chat-result.current,.talk-record,[data-part]'),...mood.box.parentNode.querySelectorAll('.talk-about')],last=all.at(-1),key=last&&all.length+(last.dataset.about||'')+(last.querySelector('[data-smart]')?.dataset.smart||'');
 if(key!==mood.key){if(key&&mood.key!=null)Object.assign(mood,{added:last,until:now+1800});mood.key=key||''}
 if(now<mood.until&&mood.added.isConnected)return mood.added;
 return [...mood.box.parentNode.querySelectorAll('.chat-result.current button.primary,.talk-about button.primary')].findLast(b=>!b.disabled&&b.offsetWidth)}
// He nods a little on their loud words, at most every two seconds
async function moodHear(v){if(mood.hears||Date.now()-mood.nod<2000||!v.pc?.getStats)return;mood.hears=true;try{for(const s of (await v.pc.getStats()).values())if(s.type==='media-source'&&s.audioLevel>.2&&Date.now()-mood.nod>2000)if(mood.eyes?.nod())mood.nod=Date.now()}catch{}mood.hears=false}
function moodAlive(now){const v=talk,was=moodWant(),up=was==='listen'&&now-mood.cut<1100,want=up?'calm':was,e=mood.eyes;
 if(talk.pose&&mood.at===talk.pose.is&&e.at()===mood.at)talk.pose.ms-=now-mood.was;mood.was=now;if(e.pose(want))mood.at=want;
 if(want==='listen')moodHear(v);else if(up)e.look({x:0,y:-1});else if(want==='calm'||want==='needs'){const at=moodSight();if(!at||!e.look(at))e.look(null)}
 mood.timer=setTimeout(moodTick,100)}
function moodTick(){mood.timer=0;if(!mood.box?.isConnected||!mood.seen||document.hidden||!talk)return;const now=Date.now();if(mood.eyes)return moodAlive(now);if(talk.pose&&mood.deep===4&&mood.at===talk.pose.is)talk.pose.ms-=now-mood.was;mood.was=now;const want=moodWant();let ms=MOOD_MS;
 if(moodStill.matches){Object.assign(mood,{at:want,deep:want==='calm'?0:4,frame:0,calm:0});moodDraw();return}  // the next look (moodLook) sees a change
 if(mood.at!==want){mood.calm=0;if(!mood.deep||!--mood.deep)mood.at=want;if(!mood.deep&&mood.at==='calm')ms=100}
 else if(want==='calm'){mood.calm=(mood.calm+1)%44;ms=100}  // a blink every four seconds
 else if(mood.deep<4){mood.deep++;mood.frame=0}
 else mood.frame=(mood.frame+1)%MOODS[want][4];
 if(mood.deep===4)ms=MOODS[want][5];
 moodDraw();mood.timer=setTimeout(moodTick,ms)}
const moodIO=new IntersectionObserver(l=>{mood.seen=l.at(-1).isIntersecting;moodGo()});
// With robot_model he is the robot from one model (robot-model.js, a part of its own)
const moodNew=()=>!!state.robot_alive&&!!state.robot_model,moodNewIn=()=>!moodNew()||lazyIn('robotmodel')||(lazyPart('robotmodel').then(moodLook,()=>{}),false);
const moodEyes=c=>{mood.eyes?.stop();mood.eyes=c&&state.robot_alive?moodNew()?lazyIn('robotmodel')&&robotModel(c):robotEyes(c):null;Object.assign(mood,{key:null,until:0,cut:0,nod:0})};
const moodGo=()=>{if(!mood.timer)moodTick()};
function moodTalk(){const chat=state.main_chat,sec=$(chat?'#main-chat':'#talk-view');if(!sec?.firstElementChild)return;const v=talk,box=sec.querySelector('.mood-talk');
 if(!state.robot_moods||sec.hidden||!v?.main||!chat&&v.state!=='live'){box?.remove();moodEyes(null);mood.box=null;return}
 if(moodNew()?!lazyIn('talk')|!moodNewIn():!lazyIn('talk')|!moodPic('mood-ways')|!moodPic(state.robot_alive?'robot-listen':'mood-listen')|!moodPic('mood-speak'))return;if(!moodNew())for(const n in MOODS)if(/work|did/.test(MOODS[n][2]))moodPic(MOODS[n][2]);moodEnds(v);
 if(!box||box!==mood.box){const log=sec.querySelector('.chat-log'),end=talkAtEnd(log);box?.remove();const b=mood.box=document.createElement('div');b.className='mood-talk';
  setHTML(b,html`<canvas class="mood-robot ${state.robot_alive?'alive':''}" width="${state.robot_alive?320:240}" height="${state.robot_alive?268:228}" aria-hidden="true"></canvas>`);log.after(b);talkStepPaint();if(end)log.scrollTop=log.scrollHeight;
  Object.assign(mood,{at:'calm',deep:0,calm:0,seen:false});const c=b.firstElementChild;moodEyes(c);b.onclick=mood.eyes&&(e=>{const r=c.getBoundingClientRect();if(e.target===b&&e.clientX>r.left&&e.clientX<r.right)mood.eyes?.tap()});if(!mood.eyes)moodDraw();moodIO.disconnect();moodIO.observe(b.firstElementChild)}
 talkStepPaint();moodGo()}
// On the to-dos: brand/mood-s.webp has the calm pose first, then each way in; "needs" and "sorry" end in the pose that stays
const MOOD_S={think:1,read:4,search:4,type:7,needs:10,sorry:14},moodIn=(l,n=MOOD_S[l]||1)=>[n,n+1,n+2];
// The same robot small (robot_alive; 18 pixels on a to-do, 26 in a chat): one sheet, brand/robot-small.webp, and the same list (ROBOT_LOOKS.small). A look aside can't be seen there, so
// he leans: a little along the line while he searches, left and right while he compares. One clock for all of them, five times a second and never a tween (that would have the page work at every frame), so they move in step: each turn costs the page the same for one as for twenty. Only those at work and on the screen
// have a turn, and with none there is no clock. The page's own elements stay as they are (a changed one would be drawn again at every refresh): what moves is an animation of their ::before
const small={all:new Map,on:new Set,play:new WeakMap,timer:0,shut:0,next:0},smallIO=new IntersectionObserver(l=>{for(const e of l)small.on[e.isIntersecting?'add':'delete'](e.target);smallTick()});
const smallNone=()=>{if(!small.all.size)return;clearTimeout(small.timer);smallIO.disconnect();small.on.clear();for(const s of small.all.values())for(const a of Object.values(small.play.get(s.el)||{}))a.cancel?.();small.play=new WeakMap;small.all.clear()};
const smallPic=()=>moodNew()?'him-small':ROBOT_LOOKS.small.picture,smallStill=()=>moodStill.matches||moodNew()&&typeof robotLow!=='undefined'&&robotLow.on;
function smallAll(){const S=ROBOT_LOOKS.small;if(!moodPic(smallPic()))return;const now=moodAll(),step=document.querySelector('.talk-step .prep-main');if(step)now.set('talk-step',step);
 for(const [id,s] of small.all)if(now.get(id)!==s.el){smallIO.unobserve(s.el);small.on.delete(s.el);if(!now.has(id))small.all.delete(id)}
 for(const [id,el] of now){const look=el.dataset.mood||el.querySelector('[data-look]:not(img)')?.dataset.look,want=S.poses[look]?look:'think',s=small.all.get(id);
  if(!s)small.all.set(id,{el,want,is:want,deep:4,at:0});else{s.want=want;if(s.el===el)continue;if(s.seen)small.on.add(el);s.el=el}
  smallPut(small.all.get(id),performance.now());smallIO.observe(el)}
 smallTick()}
// Which of his pictures, and how far he leans, at this moment. Returns how long that stays
function smallPut(s,t){const L=ROBOT_LOOKS,S=L.small,p=S.poses[s.is],live=small.on.has(s.el)&&!smallStill()&&!document.hidden;s.seen=small.on.has(s.el);let wait=Infinity,lean=0,dip=false;
  if(!live){s.is=s.want;s.deep=4}
  else if(s.is!==s.want||s.deep<4){if(t-s.at>=L.step_ms-4){s.at=t;
    if(s.is!==s.want){const q=S.poses[s.want];if(s.deep===4)dip=true;if(s.deep===4&&q.way===p.way)s.is=s.want;else if(!s.deep){s.is=s.want;s.deep=1}else s.deep--}else s.deep++}
   if(s.is!==s.want||s.deep<4)wait=L.step_ms}
  const q=S.poses[s.is],full=s.deep===4;let n=!s.deep?0:full?q.at:q.way+s.deep-1;
  if(live&&full&&q.many){n=q.at+Math.floor(t/q.ms)%q.many;wait=Math.min(wait,q.ms-t%q.ms);if(t>=small.shut&&t<small.shut+L.blink_ms[1]){n=q.shut;wait=small.shut+L.blink_ms[1]-t}
   const w=S.lean[s.is];if(w)lean=w[0]*Math.max(-1,Math.min(1,w[2]*Math.sin(Math.floor(t/q.ms)*q.ms/w[1]*2*Math.PI)))}
  const a=small.play.get(s.el)||{},of=(k,d)=>s.el.animate(k,{pseudoElement:'::before',fill:'both',...d});small.play.set(s.el,a);
  if(!a.pic){a.pic=of({backgroundPosition:Array.from({length:S.across*S.down},(_,i)=>`${i%S.across/(S.across-1)*100}% ${Math.floor(i/S.across)/(S.down-1)*100}%`)},{duration:S.across*S.down-1});a.turn=of({transform:['rotate(-10deg)','rotate(10deg)']},{duration:20});a.pic.pause();a.turn.pause()}
  if(a.n!==n)a.pic.currentTime=a.n=n;
  if(a.lean!==lean)a.turn.currentTime=(a.lean=lean)+10;
  if(dip){a.dip?.cancel();a.dip=of({scale:['1',`${1+L.dip.squash} ${1-L.dip.squash*2}`,'1']},{duration:L.dip.ms,easing:'ease-in-out',fill:'none'})}
  return wait}
function smallTick(){clearTimeout(small.timer);small.timer=0;const t=performance.now(),[from,to]=ROBOT_LOOKS.blink_every;let wait=Infinity;if(t>small.shut+ROBOT_LOOKS.blink_ms[1])if(t>small.next){if(small.next)small.shut=t;small.next=t+from+Math.random()*(to-from)}
 for(const s of small.all.values())wait=Math.min(wait,smallPut(s,t));if(wait<Infinity)small.timer=setTimeout(smallTick,Math.max(8,wait+1))}
const moodWas=new Map,moodWays=new Map;let moodTimer=0;
const moodAll=()=>{const all=new Map;for(const el of document.querySelectorAll('#suggestions .card .prep-main,#suggestions .card [data-mood]')){const c=el.closest('.card');if(!all.has(c.id)||el.closest('.redo-box'))all.set(c.id,el)}const chat=document.querySelector('#suggestions .chat-prep .prep-main,#main-chat:not([hidden]) .chat-prep .prep-main');if(chat)all.set('chat-prep',chat);return all};
const moodPut=(el,m)=>{el.classList.toggle('mood-way',m!=null);if(m!=null)return el.style.setProperty('--m',m);el.style.removeProperty('--m');if(!el.getAttribute('style'))el.removeAttribute('style')};
function moodCards(){if(state?.robot_alive&&state.robot_moods)return smallAll();if(!state?.robot_moods||!moodPic('mood-s'))return;const all=moodAll();
 for(const [id,el] of all){const look=el.dataset.mood||el.querySelector('[data-look]:not(img)')?.dataset.look||'think',was=moodWas.get(id),r=el.getBoundingClientRect();moodWas.set(id,look);
  if(was&&was!==look&&!moodStill.matches&&!document.hidden&&r.bottom>0&&r.top<innerHeight)moodWays.set(id,[...moodIn(was).reverse(),0,...moodIn(look)]);
  const way=moodWays.get(id);if(way)moodPut(el,way[0])}
 for(const id of moodWas.keys())if(!all.has(id)){moodWas.delete(id);moodWays.delete(id)}
 if(moodWays.size)moodTimer||=setInterval(moodWalk,MOOD_MS)}
function moodWalk(){const all=moodAll();for(const [id,way] of moodWays){way.shift();const el=all.get(id);if(el)moodPut(el,way[0]);if(!way.length)moodWays.delete(id)}
 if(!moodWays.size){clearInterval(moodTimer);moodTimer=0}}
const moodMoves=()=>document.documentElement.matches('.mood-alive');
function moodLook(){const on=!!state?.robot_moods,root=document.documentElement,was=moodMoves(),alive=on&&!!state.robot_alive&&!!moodPic(smallPic())&&moodNewIn();root.classList.toggle('mood-model',moodNew());root.classList.toggle('mood-alive',alive);root.classList.toggle('mood-on',on&&!state.robot_alive&&!!moodPics['mood-s']?.in);if(alive&&!was&&typeof atWorkLook!=='undefined')atWorkLook();if(!alive)smallNone();
 if(!on){mood.box?.remove();moodEyes(null);mood.box=null;return}if(!state.robot_alive&&document.querySelector('#suggestions [data-mood]'))moodPic('mood-s');moodWatch($('#chat-log'));moodCards();if(typeof talk!=='undefined'&&!document.hidden)moodTalk()}
const moodSee=new MutationObserver(moodCards),moodSeen=new WeakSet,moodWatch=n=>{if(n&&!moodSeen.has(n)){moodSeen.add(n);moodSee.observe(n,{childList:true,subtree:true})}};moodWatch($('#suggestions'));
document.addEventListener('visibilitychange',()=>{moodGo();if(state?.robot_alive)smallTick()});
lazyPart('atwork').catch(()=>{});setInterval(()=>{if(!document.hidden)moodLook()},500);moodLook();
