// A lazy part (dashboard_parts.LAZY 'talkstep'), loaded with 'talk' (lazyPeer): what The Machine does while an answer is awaited in a live talk, in the words
// and poses typed Chat uses (machine/turn_steps.py). Shown, never spoken. Its one place is a small desk of a fixed size under the robot, where
// Talk also says all else it has to (talkSays). It keeps its room for as long as Talk is open, so nothing moves when a line comes, changes or goes.
// v.step: {title, look}
const TS_MS=550,TS_GAP=34,tsStill=matchMedia('(prefers-reduced-motion:reduce)'),ts={el:null,said:''};
// name: one of Talk's tools, 'look' (a question was handed over), 'after' (reading what came back) or '' (answered, talked over); or a step of Chat's own turn
function talkStep(v,name,args={}){if(name==='end_talk')name='';
 v.step=!name?null:name.title?name:tsWords(v,name,args);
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
// Just connected: he can talk now. Gone as soon as anyone speaks, and not said again when the call was only away for a moment (talkReady)
const tsReady=v=>Date.now()-v.liveAt<1500&&!v.words&&!v.recent;
// What stands in the one place under him, most pressing first: a question that waits for their yes, a step, the time that is nearly up, the cost. One line, or nothing
function talkSays(v,big){const go=tsReady(v);if(go||v.state!=='live')return {title:t(go?'You can talk now':'Connecting…'),kind:'wait'};if(v.ending)return null;
 if(talkAsking(v))return {title:t(v.does?'Say yes to do it.':'Say yes to send it.'),kind:'ask'};
 const run=!v.step&&big?moodRun():null,s=v.step||run&&(steps.get(run.id)||[]).at(-1),left=v.limit-v.secs,near=v.limit-v.warn;
 // Nothing else says that the time is nearly up, so it goes before a step as the last minute begins and as it ends
 if(s&&(left>near||left>15&&left<near-6))return {title:s.title,look:run?moodStep(run):s.look,kind:'step'};
 if(left<=near)return {title:t('{} left',micClock(Math.max(0,Math.ceil(left)))),kind:'left'};
 return v.per_use&&v.secs<8?{title:t('OpenAI charges your API key per minute of talk.'),kind:'cost'}:null}
function talkStepPaint(){const v=talk,host=v&&!v.wear&&v.state!=='error'&&document.querySelector('.chat-compose>.talk,.talk-foot>.talk,#talk-dock .talk');
 if(!host){ts.el?.remove();return}
 if(!ts.el)setHTML(ts.el=make('div',{class:'talk-step'}),html`<i class="ts-rest"></i><span><i></i></span><div class="ts-band"></div><ul hidden></ul>`);
 const el=ts.el,[rest,me,band,read]=el.children,big=v.main&&talkViewOn()&&state.robot_moods,fresh=!el.classList.contains('on'),busy=host.querySelector('.talk-undo:not([hidden])'),s=busy?null:talkSays(v,big),now=Date.now();
 if(el.parentNode!==host)host.prepend(el);
 el.classList.toggle('big',!!big);el.classList.toggle('busy',!!busy);me.className=big?'':'prep-main';if(!big)lazyPart('atwork').catch(()=>{});rest.classList.toggle('alive',!!(v.playing||v.speaking&&!v.muted));
 const run=big&&moodRun();if(run)read.dataset.steps=run.id;else delete read.dataset.steps;  // its steps are read while this is on the page, and written in it, unseen (shell-toast.js)
 if(!s){el.classList.remove('on');ts.said='';return}  // it fades out with its last words in it: never an empty pill
 if(ts.said===s.title||!fresh&&s.kind==='step'&&ts.kind==='step'&&now-ts.at<1200)return;  // the next look has it, or a newer one: what goes by faster is left out
 const same=!fresh&&ts.kind===s.kind&&s.kind!=='step';Object.assign(ts,{said:s.title,kind:s.kind,at:now});el.classList.add('on');el.dataset.kind=s.kind;me.firstChild.dataset.look=s.look||'think';
 if(same)band.lastChild.textContent=s.title;else tsPut(band,s.title,fresh)}
// The first one is there at once. The next glides in from the right while the one before glides out, with air between them. One that is wider than the pill goes round through it
function tsPut(band,said,fresh){const before=[...band.children],still=tsStill.matches||document.hidden;
 if(still||fresh)band.replaceChildren();else for(const x of before.slice(0,-1))x.remove();
 const n=make('span',{translate:'no'},said);n.title=n.dataset.said=said;band.append(n);if(still)return;
 const wide=band.clientWidth,to=x=>({transform:`translateX(${x}px)`}),move={duration:TS_MS,easing:'cubic-bezier(.4,0,.2,1)'},old=!fresh&&before.at(-1);
 if(old){const at=new DOMMatrix(getComputedStyle(old).transform).e;old.getAnimations().forEach(x=>x.cancel());old.animate([{...to(at),opacity:1},{...to(at-wide-TS_GAP),opacity:0}],{...move,fill:'forwards'}).onfinish=()=>old.remove();n.animate([{...to(wide+TS_GAP),opacity:0},{...to(0),opacity:1}],move)}
 if(n.offsetWidth>wide){const round=n.offsetWidth+TS_GAP-24,ms=round/30*1000+1400;n.classList.add('round');n.animate([to(0),{...to(0),offset:1400/ms},to(-round)],{delay:old?TS_MS:0,duration:ms,iterations:Infinity})}}
// Mute and close: beside the message box, in its row; in the floating bar and Talk's own view beside or under what it says
const TALK_X=html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>`;
function talkKeysOff(but){for(const k of document.querySelectorAll('.talk-keys'))if(k!==but){k.parentNode.classList.remove('ts-box');k.remove()}}
function talkKeys(v,host){const err=v.state==='error',at=document.querySelector('.chat-compose>.talk,.talk-foot>.talk,#talk-dock .talk');let k=err?null:host.querySelector(':scope>.talk-keys');
 at?.classList.add('ts-at');at?.classList.toggle('ts-err',err);talkKeysOff(k);if(err)return;
 if(!k){k=make('span',{class:'talk-keys'});setHTML(k,html`<button type="button" class="talk-key" data-talk-mute aria-label="${t('Mute')}" title="${t('Mute')}">${raw(MIC)}</button><button type="button" class="talk-key end" data-talk-end aria-label="${t('End (a button)')}" title="${t('End (a button)')}">${TALK_X}</button>`);host.append(k)}
 host.classList.toggle('ts-box',host!==at);
 const m=k.firstChild;m.disabled=v.state!=='live';m.setAttribute('aria-pressed',!!v.muted)}
