// A lazy part (dashboard_parts.LAZY 'moods'): the robot's moods (robot_moods), on top of the robot at work (todos-at-work.js).
// In Talk he listens while the owner speaks, speaks while the voice does, works while a to-do Talk is about runs, and is calm
// otherwise: only what Talk already knows (v.speaking, v.playing). On a to-do he stands where the Preparing line's robot
// stands: "needs" beside its question, "sorry" beside why it stopped (data-mood, moodAt in todos-cards.js).
// From one to the next he goes through the calm pose, seven pictures of 70 ms, one picture at a time. He moves only on the
// screen; with reduced motion he is one still picture per mood. The words always say it too.
const MOOD_MS=70,moodStill=matchMedia('(prefers-reduced-motion:reduce)');
// Talk's moods: where the three pictures of the way in are, where its own pictures start, how many, and how long each stays
const MOODS={listen:['mood-listen',0,'mood-listen',3,12,200],speak:['mood-speak',0,'mood-speak',3,12,100],
 think:['mood-ways',3,'work-think',0,12,200],read:['mood-ways',6,'work-read',0,12,200],type:['mood-ways',9,'work-type',0,8,100],needs:['mood-ways',0,'mood-needs',0,1,1000],sorry:['mood-ways',0,'mood-sorry',0,1,1000]};
const moodPics={},moodPic=n=>{const p=moodPics[n];if(p)return p.in&&p;const i=moodPics[n]=new Image;i.src='brand/'+n+'.webp';i.decode().then(()=>{i.in=true;moodLook()},()=>{delete moodPics[n]})};
// deep: 0 calm, 1 to 3 on the way in, 4 in his mood
const mood={at:'calm',deep:0,frame:0,calm:0,seen:false,timer:0,box:null};
const moodRun=()=>{const v=talk,runs=x=>['starting','running'].includes(x?.preparation_status),all=state?.suggestions||[],made=talkLog.map(x=>x.made).filter(Boolean);
 return all.find(x=>x.id===v.sid&&runs(x))||all.find(x=>made.includes(x.id)&&runs(x))};
const moodStep=s=>(steps.get(s.id)||[]).slice(-1)[0]?.look;
function moodWant(){const v=talk,s=v.playing||v.speaking&&!v.muted?0:moodRun(),want=v.state==='error'?v.setup&&v.setup.step!=='failed'?'calm':'sorry':v.playing?'speak':s===0?'listen':talkAsking(v)?'needs':v.work?'think':s?MOODS[moodStep(s)]?moodStep(s):'think':'calm';
 return want==='calm'||moodPic(MOODS[want][2])?want:'calm'}
function moodDraw(){const m=MOODS[mood.at],[n,i]=!mood.deep?['mood-ways',{1:1,2:2,3:1}[mood.calm-40]||0]:mood.deep<4?[m[0],m[1]+mood.deep-1]:[m[2],m[3]+mood.frame],c=mood.box.querySelector('canvas'),p=moodPic(n);
 if(!p||c.dataset.now===n+i)return;c.dataset.now=n+i;c.dataset.mood=mood.deep?mood.at:'calm';const x=c.getContext('2d');x.clearRect(0,0,240,228);x.drawImage(p,i*240,0,240,228,0,0,240,228)}
function moodTick(){mood.timer=0;if(!mood.box?.isConnected||!mood.seen||document.hidden||!talk)return;const want=moodWant();let ms=MOOD_MS;
 if(moodStill.matches){Object.assign(mood,{at:want,deep:want==='calm'?0:4,frame:0,calm:0});moodDraw();return}  // the next look (moodLook) sees a change
 if(mood.at!==want){mood.calm=0;if(!mood.deep||!--mood.deep)mood.at=want;if(!mood.deep&&mood.at==='calm')ms=100}
 else if(want==='calm'){mood.calm=(mood.calm+1)%44;ms=100}  // a blink every four seconds
 else if(mood.deep<4){mood.deep++;mood.frame=0}
 else mood.frame=(mood.frame+1)%MOODS[want][4];
 if(mood.deep===4)ms=MOODS[want][5];
 moodDraw();mood.timer=setTimeout(moodTick,ms)}
const moodIO=new IntersectionObserver(l=>{mood.seen=l.at(-1).isIntersecting;moodGo()});
const moodGo=()=>{if(!mood.timer)moodTick()};
function moodTalk(){const chat=state.main_chat,sec=$(chat?'#main-chat':'#talk-view');if(!sec?.firstElementChild)return;const v=talk,box=sec.querySelector('.mood-talk');
 if(sec.hidden||!v?.main||!chat&&v.state!=='live'){box?.remove();mood.box=null;return}
 if(!moodPic('mood-ways')|!moodPic('mood-listen')|!moodPic('mood-speak'))return;
 if(!box||box!==mood.box){const log=sec.querySelector('.chat-log'),end=talkAtEnd(log);box?.remove();const b=mood.box=document.createElement('div');b.className='mood-talk';
  setHTML(b,html`<canvas class="mood-robot" width="240" height="228" aria-hidden="true"></canvas><ul class="steps" aria-live="polite"></ul>`);log.after(b);if(end)log.scrollTop=log.scrollHeight;
  Object.assign(mood,{at:'calm',deep:0,calm:0,seen:false});moodDraw();moodIO.disconnect();moodIO.observe(b.firstElementChild)}
 const s=moodRun(),ul=mood.box.querySelector('.steps');if(s)ul.dataset.steps=s.id;else delete ul.dataset.steps;putIfChanged(ul,htmlNodes(s?stepItems(steps.get(s.id)):html``));moodGo()}
// On the to-dos: brand/mood-s.webp has the calm pose first, then each way in; "needs" and "sorry" end in the pose that stays
const MOOD_S={think:1,read:4,type:7,needs:10,sorry:14},moodIn=(l,n=MOOD_S[l]||1)=>[n,n+1,n+2];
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
 if(!on){mood.box?.remove();mood.box=null;return}if(document.querySelector('#suggestions [data-mood]'))moodPic('mood-s');moodWatch($('#chat-log'));moodCards();if(typeof talk!=='undefined'&&!document.hidden)moodTalk()}
const moodSee=new MutationObserver(moodCards),moodSeen=new WeakSet,moodWatch=n=>{if(n&&!moodSeen.has(n)){moodSeen.add(n);moodSee.observe(n,{childList:true,subtree:true})}};moodWatch($('#suggestions'));
document.addEventListener('visibilitychange',moodGo);
lazyPart('atwork').catch(()=>{});setInterval(()=>{if(!document.hidden)moodLook()},500);moodLook();
