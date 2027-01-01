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
const POSE_MS={yes:1500,done:2000},moodPose=(v,is,by,so=()=>true)=>{v.pose={is,by,so,ms:POSE_MS[is],at:Date.now()}};
const poseNow=v=>{const p=v.pose;if(p&&(p.ms<=0||Date.now()>p.by))v.pose=null;return v.pose&&p.so()&&moodPic('mood-did')?p.is:''};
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
async function moodHear(v){if(mood.hears||Date.now()-mood.nod<2000||!v.pc?.getStats)return;mood.hears=true;try{for(const s of (await v.pc.getStats()).values())if(s.type==='media-source'&&s.audioLevel>.2&&Date.now()-mood.nod>2000){mood.nod=Date.now();mood.eyes?.nod()}}catch{}mood.hears=false}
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
const moodEyes=c=>{mood.eyes?.stop();mood.eyes=c&&state.robot_alive?robotEyes(c):null;Object.assign(mood,{key:null,until:0,cut:0,nod:0})};
const moodGo=()=>{if(!mood.timer)moodTick()};
function moodTalk(){const chat=state.main_chat,sec=$(chat?'#main-chat':'#talk-view');if(!sec?.firstElementChild)return;const v=talk,box=sec.querySelector('.mood-talk');
 if(!state.robot_moods||sec.hidden||!v?.main||!chat&&v.state!=='live'){box?.remove();moodEyes(null);mood.box=null;return}
 if(!lazyIn('talk')|!moodPic('mood-ways')|!moodPic('mood-listen')|!moodPic('mood-speak'))return;for(const n in MOODS)if(/work|did/.test(MOODS[n][2]))moodPic(MOODS[n][2]);moodEnds(v);
 if(!box||box!==mood.box){const log=sec.querySelector('.chat-log'),end=talkAtEnd(log);box?.remove();const b=mood.box=document.createElement('div');b.className='mood-talk';
  setHTML(b,html`<canvas class="mood-robot" width="240" height="228" aria-hidden="true"></canvas>`);log.after(b);talkStepPaint();if(end)log.scrollTop=log.scrollHeight;
  Object.assign(mood,{at:'calm',deep:0,calm:0,seen:false});const c=b.firstElementChild;moodEyes(c);if(mood.eyes)c.onclick=()=>mood.eyes?.tap();else moodDraw();moodIO.disconnect();moodIO.observe(b.firstElementChild)}
 talkStepPaint();moodGo()}
// On the to-dos: brand/mood-s.webp has the calm pose first, then each way in; "needs" and "sorry" end in the pose that stays
const MOOD_S={think:1,read:4,search:4,type:7,needs:10,sorry:14},moodIn=(l,n=MOOD_S[l]||1)=>[n,n+1,n+2];
const moodWas=new Map,moodWays=new Map;let moodTimer=0;
const moodAll=()=>{const all=new Map;for(const el of document.querySelectorAll('#suggestions .card .prep-main,#suggestions .card [data-mood]')){const c=el.closest('.card');if(!all.has(c.id)||el.closest('.redo-box'))all.set(c.id,el)}const chat=document.querySelector('#suggestions .chat-prep .prep-main,#main-chat:not([hidden]) .chat-prep .prep-main');if(chat)all.set('chat-prep',chat);return all};
const moodPut=(el,m)=>{el.classList.toggle('mood-way',m!=null);if(m!=null)return el.style.setProperty('--m',m);el.style.removeProperty('--m');if(!el.getAttribute('style'))el.removeAttribute('style')};
function moodCards(){if(!state?.robot_moods||!moodPic('mood-s'))return;const all=moodAll();
 for(const [id,el] of all){const look=el.dataset.mood||el.querySelector('[data-look]')?.dataset.look||'think',was=moodWas.get(id),r=el.getBoundingClientRect();moodWas.set(id,look);
  if(was&&was!==look&&!moodStill.matches&&!document.hidden&&r.bottom>0&&r.top<innerHeight)moodWays.set(id,[...moodIn(was).reverse(),0,...moodIn(look)]);
  const way=moodWays.get(id);if(way)moodPut(el,way[0])}
 for(const id of moodWas.keys())if(!all.has(id)){moodWas.delete(id);moodWays.delete(id)}
 if(moodWays.size)moodTimer||=setInterval(moodWalk,MOOD_MS)}
function moodWalk(){const all=moodAll();for(const [id,way] of moodWays){way.shift();const el=all.get(id);if(el)moodPut(el,way[0]);if(!way.length)moodWays.delete(id)}
 if(!moodWays.size){clearInterval(moodTimer);moodTimer=0}}
function moodLook(){const on=!!state?.robot_moods;document.documentElement.classList.toggle('mood-on',on&&!!moodPics['mood-s']?.in);
 if(!on){mood.box?.remove();moodEyes(null);mood.box=null;return}if(document.querySelector('#suggestions [data-mood]'))moodPic('mood-s');moodWatch($('#chat-log'));moodCards();if(typeof talk!=='undefined'&&!document.hidden)moodTalk()}
const moodSee=new MutationObserver(moodCards),moodSeen=new WeakSet,moodWatch=n=>{if(n&&!moodSeen.has(n)){moodSeen.add(n);moodSee.observe(n,{childList:true,subtree:true})}};moodWatch($('#suggestions'));
document.addEventListener('visibilitychange',moodGo);
lazyPart('atwork').catch(()=>{});setInterval(()=>{if(!document.hidden)moodLook()},500);moodLook();
