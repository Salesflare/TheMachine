// A lazy part (dashboard_parts.LAZY 'atwork'): the robot at work (robot_at_work). A running to-do's step says what he does
// (its look: machine/browser.py AT_WORK); the pictures are CSS (todos-at-work.css). He moves only while one of him is on
// the screen, and shows once his pictures are in, so a step never changes him to an empty place.
const atWork={root:document.documentElement,seen:new Set,big:false,small:false,watch:new Set};
const atWorkLoad=names=>Promise.all(names.map(n=>{const i=new Image;i.src='brand/work-'+n+'.webp';return i.decode()}));
const atWorkGo=()=>atWork.root.classList.toggle('aw-go',atWork.seen.size>0&&!document.hidden);
const atWorkIO=new IntersectionObserver(list=>{for(const e of list)atWork.seen[e.isIntersecting?'add':'delete'](e.target);atWorkGo()});
// With robot_alive todos-moods.js moves him, from a sheet of its own (moodMoves): he waits for that one
function atWorkLook(){const on=!!state?.robot_at_work,alive=state?.robot_moods&&state.robot_alive,now=on?new Set(document.querySelectorAll('.prep-main,.aw-robot')):new Set;
 for(const x of atWork.watch)if(!now.has(x)){atWorkIO.unobserve(x);atWork.watch.delete(x);atWork.seen.delete(x)}
 for(const x of now)if(!atWork.watch.has(x)){atWork.watch.add(x);atWorkIO.observe(x)}
 if(!on)atWork.root.classList.remove('aw-on');
 else if(alive){lazyPart('moods').catch(()=>{});atWork.root.classList.toggle('aw-on',typeof moodMoves!=='undefined'&&moodMoves())}
 else if(!atWork.small&&document.querySelector('.prep-main,#main-chat .chat-log')){atWork.small=true;atWorkLoad(['think-s','read-s','type-s']).then(()=>atWork.small='in',()=>{atWork.small=false})}
 if(on&&!alive&&atWork.small==='in')atWork.root.classList.add('aw-on');
 if(typeof talk!=='undefined'&&talk?.main&&!document.hidden)atWorkTalk();atWorkGo()}
// With robot_moods, todos-moods.js draws Talk's robot instead. In Talk he shows while the to-do it is about runs, or one it asked for just now (talkMachine), with that run's step
function atWorkTalk(){if(state?.robot_moods||state?.main_chat){$('.aw-talk')?.remove();return}const sec=$('#talk-view');if(!sec?.firstElementChild)return;const v=talk;let box=sec.querySelector('.aw-talk');
 const runs=x=>['starting','running'].includes(x?.preparation_status),all=state?.suggestions||[],made=talkLog.filter(x=>x.made).map(x=>x.made);
 const s=!sec.hidden&&state?.robot_at_work&&v?.main&&v.state==='live'&&(all.find(x=>x.id===v.sid&&runs(x))||all.find(x=>made.includes(x.id)&&runs(x)));
 if(!s){box?.remove();return}
 if(!atWork.big){atWork.big=true;atWorkLoad(['think','read','type']).then(()=>{atWork.big='in';atWorkTalk()},()=>{atWork.big=false})}
 if(atWork.big!=='in')return;
 const log=sec.querySelector('.talk-log'),end=talkAtEnd(log);
 if(box?.dataset.id!==s.id){box?.remove();box=document.createElement('div');box.className='aw-talk';box.dataset.id=s.id;setHTML(box,html`<div class="aw-robot" aria-hidden="true"></div><ul class="steps" data-steps="${s.id}" aria-live="polite"></ul>`);log.after(box);if(end)log.scrollTop=log.scrollHeight}
 putIfChanged(box.querySelector('.steps'),htmlNodes(stepItems(steps.get(s.id))))}
document.addEventListener('visibilitychange',atWorkGo);
lazyPart('touch').catch(()=>{});setInterval(()=>{if(!document.hidden)atWorkLook()},500);atWorkLook();
