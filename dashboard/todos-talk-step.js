// A lazy part (dashboard_parts.LAZY 'talkstep'), loaded with 'talk' (lazyPeer): what The Machine does while an answer is awaited in a live talk, in the words
// and poses typed Chat uses (machine/turn_steps.py). Shown, never spoken. Its one place is a pill of a fixed size: under the large robot, or above Talk's bar
// where he isn't (a to-do's own Talk). The pill keeps its room for as long as Talk is open, so nothing moves when a step comes, changes or goes.
// v.step: {title, look}; v.stepAt: since when the answer is awaited
const TS_MS=450,TS_PACE=30,tsStill=matchMedia('(prefers-reduced-motion:reduce)'),ts={el:null,said:''};
// name: one of Talk's tools, 'look' (a question was handed over), 'after' (reading what came back) or '' (answered, talked over); or a step of Chat's own turn
function talkStep(v,name,args={}){if(name==='end_talk')name='';
 if(!name){v.step=null;v.stepAt=0}
 else{v.stepAt||=Date.now();v.step=name.title?name:tsWords(v,name,args)}
 if(talk===v)talkStepPaint()}
// A name stands in it only when they said it themselves, as in Chat (turn_steps.named)
function tsWords(v,name,a){const s=v.steps||{},mail=name==='filter_messages'||name==='search'&&a.kind==='message',flat=x=>String(x||'').trim().replace(/\s+/g,' ').toLowerCase();
 const who=String((mail||name==='search')&&(a.person||name==='search'&&a.words)||'').trim(),line=who&&who.length<=40&&flat(v.lastUser).includes(flat(who))&&s[mail?'named_in':'named'];
 if(line)return {title:line.replace('{}',()=>who),look:'read'};
 const [title,look]=s[name==='search'&&{message:'filter_messages',meeting:'calendar',promise:'promises'}[a.kind]||name]||s.other||[t('Thinking…'),'think'];return {title,look}}
// Chat's own turn (the voice through Codex): the Machine says its steps, looked at once a second while it answers and not after. What it returns ends that
function talkLooks(v){let on=true,was='';const look=async()=>{if(!on||talk!==v)return;
  try{const s=(await micPost('talk_alive',{id:v.id})).step;if(on&&s&&s.title!==was){was=s.title;talkStep(v,s)}}catch{}
  if(on)setTimeout(look,1000)};
 setTimeout(look,300);return ()=>{on=false}}
function talkStepPaint(){const v=talk,open=v&&!v.wear&&v.state!=='error',big=open&&v.main&&talkViewOn()&&state.robot_moods,host=open&&document.querySelector(big?'.mood-talk':'.chat-compose>.talk,.talk-foot>.talk,#talk-dock .talk');
 if(!host){ts.el?.remove();return}
 if(!ts.el)setHTML(ts.el=make('div',{class:'talk-step'}),html`<span><i></i></span><div class="ts-band"></div><small></small>`);
 const el=ts.el,[me,band,secs]=el.children;
 if(el.parentNode!==host){if(big)host.append(el);else host.prepend(el)}
 el.classList.toggle('big',!!big);me.className=big?'':'prep-main';if(!big)lazyPart('atwork').catch(()=>{});
 const live=v.state==='live'&&!v.ending,run=live&&!v.step&&big?moodRun():null,s=live&&(v.step||run&&(steps.get(run.id)||[]).at(-1)),said=s?.title||'';
 if(run)el.dataset.steps=run.id;else delete el.dataset.steps;  // its steps are read while it is on the page (shell-toast.js)
 const fresh=!el.classList.contains('on');el.classList.toggle('on',!!said);if(!said){ts.said='';return}  // it fades out with its last words in it: never an empty pill
 me.firstChild.dataset.look=s.look||'think';
 const time=v.step&&Date.now()-v.stepAt>5e3?elapsed(v.stepAt):'';if(secs.textContent!==time)secs.textContent=time;
 if(ts.said!==said){ts.said=said;tsPut(band,said,fresh)}}
// The first step is there at once. The next comes in from the right and pushes the one before out; one that is wider than the pill then goes slowly through it and back
function tsPut(band,said,fresh){const before=[...band.children],still=tsStill.matches||document.hidden;
 if(still||fresh)band.replaceChildren();else for(const x of before.slice(0,-1))x.remove();
 const n=make('span',{translate:'no'},said);n.title=said;band.append(n);if(still)return;
 const wide=band.clientWidth,over=n.offsetWidth-wide,to=x=>({transform:`translateX(${x}px)`}),move={duration:TS_MS,easing:'ease-in-out'},old=!fresh&&before.at(-1);
 if(old){const at=getComputedStyle(old).transform;old.getAnimations().forEach(x=>x.cancel());old.animate([{transform:at},to(-old.offsetWidth)],{...move,fill:'forwards'}).onfinish=()=>old.remove()}
 if(old)n.animate([to(wide),to(0)],move);
 if(over>1)n.animate([to(0),{...to(0),offset:.15},{...to(-over),offset:.85},to(-over)],{delay:TS_MS,duration:over/TS_PACE*1000/.7+1500,iterations:Infinity,direction:'alternate'})}
