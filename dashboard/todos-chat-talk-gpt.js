// Talk on GPT-Live (machine/gpt_live.py): what differs from the Realtime voice. The service made the session, with its
// instructions and tools, so this page only listens to its events and runs the tools (talkTool, as always). Both sides
// can speak at once and nothing says a reply is over: what each says comes in pieces with a start and an end on the
// session's own clock, and is put together into lines here. talk_live.live_answer judges a spoken yes by that clock.
const GPT_LINE=1200,GPT_REST=900;  // ms: a longer pause on its clock starts a new line; this long without a piece ends one
// The words a listener makes while the other talks: they never stop a draft being read out
const GPT_HMS=new Set(talkWords(`ok okay oke yes yep yeah right ja genau oui daccord si va bene sim да ага угу はい うん ええ 네 예 응 好 好的 对 是 是的 嗯 m mm mmm mhm hm hmm uh ah oh`));
const gptSend=(v,m)=>{if(v.dc?.readyState==='open')v.dc.send(JSON.stringify(m))};
// The offer goes with this page's network addresses in it: there is one request, and nothing to add later
const gptGathered=pc=>pc.iceGatheringState==='complete'?0:new Promise(ok=>{pc.addEventListener?.('icegatheringstatechange',()=>pc.iceGatheringState==='complete'&&ok());setTimeout(ok,1500)});
// It couldn't start (no key, no answer, a backend it refuses): the Realtime session instead, on the same microphone
function gptBack(v){if(talk!==v||!v.gpt)return;if(v.words){talkLost(v);return}v.gpt=false;v.bye=null;if(v.main){v.sid=null;if(talkLog.at(-1)?.about)talkLog.pop()}v.state='start';clearInterval(v.tick);clearTimeout(v.late);const pc=v.pc,id=v.id;v.pc=v.dc=null;v.audio?.remove();
 try{pc?.close()}catch{}micPost('talk_end',{id}).catch(()=>{}).then(()=>{if(talk===v)talkConnect(v,true)})}
// Closing: the session is told, so nothing goes on being paid for, and the connection stays just long enough for that
function gptBye(v){const {pc,dc}=v;gptSend(v,{type:'session.close'});v.pc=v.dc=null;setTimeout(()=>{try{dc.close()}catch{}try{pc.close()}catch{}},400)}
function gptEvent(v,e){const now=Date.now();
 if(e.type==='session.started'){clearTimeout(v.late);talkReady(v)}
 else if(e.type==='session.input_transcript.delta'){v.heardAt=now;gptWords(v,'user',e)}
 else if(e.type==='session.output_transcript.delta'){v.voiceAt=now;if(v.ending)v.byeHeard=true;gptWords(v,'assistant',e)}
 else if(e.type==='session.delegation.created'){v.work=now;if(v.asked&&v.askClock!=null&&!v.reading&&!v.judging)v.judging=gptJudge(v)}
 else if(e.type==='response.event'){const r=e.event||{};
  if(r.type==='response.created')v.called=false;
  else if(r.type==='response.output_item.done'&&r.item?.type==='function_call'){v.called=true;const i=r.item;i.spoke=v.spoke;v.running=(v.running||Promise.resolve()).then(async()=>{await gptSettle(v);return talkTool(v,i)})}
  else if(/^response\.(completed|failed|incomplete)$/.test(r.type)&&!v.called){v.work=0;v.judging=null}}
 else if(e.type==='session.closed'){if(v.ending)talkEnd();else talkLost(v)}
 else if(e.type==='error'){console.warn('Talk:',e.error?.code||e.error?.type||'error');if(v.state!=='live'||e.error?.code==='responses_validation_failed')gptBack(v)}
 gptState(v);talkDue(v,false)}
// Who is speaking now, for the notes that wait for a pause and the goodbye (talkTellNext, talkDue)
function gptState(v){const now=Date.now();v.speaking=now-(v.heardAt||0)<GPT_REST;v.playing=now-(v.voiceAt||0)<GPT_REST;
 v.responding=v.playing||!v.ending&&(!!v.reading||!!v.work||!!v.asked&&now-v.askedAt<15000)}
function gptWords(v,role,e){const text=String(e.delta||''),from=e.start_ms|0,to=e.end_ms|0;if(!text)return;v.words=true;
 v.clock=Math.max(v.clock||0,to);const open=v.open||={};
 if(open[role]&&from-open[role].to>GPT_LINE)gptLine(v,role);
 const other=role==='user'?'assistant':'user';if(!open[role]&&open[other]&&from>=open[other].to)gptLine(v,other);  // the other side is done
 const l=open[role]||={text:'',from:role==='user'&&gptOver(v)?Math.min(from,(v.saidTo||from)-1):from};l.text+=text;l.to=Math.max(l.to||0,to);l.at=Date.now();
 if(role==='assistant'){v.saidTo=to;v.readOut+=text;if(!text.trim())return;v.wordsAt=Date.now();if(v.askClock!=null&&from>=v.askClock)v.askText+=to-from;if(v.hush==='off'&&from>=v.heardTo)v.fresh||=Date.now();return}
 v.heardTo=to;const words=talkWords(l.text);
 if(words.some(w=>!GPT_HMS.has(w))){v.spoke=(v.spoke||0)+1;v.reading=null;if(v.hush||gptSounds(v)){v.hush='off';v.fresh=0;v.audio.muted=true}}  // talked over: the rest isn't read
 else if(words.length&&v.hush==='low')gptLoud(v)}
// Talked over, the voice has to be gone at once, but its sound runs up to 2 seconds behind its words. So the page goes by
// what it hears: someone speaking over the voice for a quarter of a second makes it softer (gptVoiced), words make it silent
// until it has something new to say, and with no words it is back half a second later. A noise does nothing. What the owner starts to say while the
// voice still sounds was said over it, whatever the session's clock says (v.overAt; its text comes about a second later): never a yes to its question.
const GPT_MIC=.06,gptSounds=v=>Date.now()-(v.soundAt||0)<150;
// The voice can also make sound that is no words at all, now and then (docs/talk-live.md). Its text always comes before the
// sound, so a stretch that starts without any is silenced until words have come. And the words after it sound later than
// their text says: a question counts as heard only once at least half of it has sounded (gptUnheard).
const gptUnheard=v=>v.askClock!=null&&!!v.soundAt&&(!v.askText||v.askSound<v.askText/2);
// Said over the voice, as far as this page can tell. A slow page reads the levels too rarely to know (v.blind): then
// anything said within 2.5 seconds of the voice's last sound counts as over it, so the question is asked again.
const gptOver=v=>{const now=Date.now();return now-(v.overAt||0)<2500||gptUnheard(v)||!!v.soundAt&&now-v.soundAt<2500&&(now-(v.blind||0)<2500||now-v.readAt>300)};
function gptLoud(v){v.hush='';v.fresh=0;if(v.audio.muted)v.audio.volume=1;v.audio.muted=false}
// The microphone, mostly 120 to 500 Hz: no output of its own, and nothing where a page can't set the volume (iPhone and iPad)
function gptEar(v){v.audio.volume=.9;if(v.audio.volume===1)return;v.audio.volume=1;
 try{const ac=v.ac=new AudioContext({sinkId:{type:'none'}}),band=ac.createBiquadFilter(),an=ac.createAnalyser();band.type='bandpass';band.frequency.value=250;band.Q.value=.7;an.fftSize=4096;
  ac.createMediaStreamSource(v.stream).connect(band).connect(an);v.an=an;v.floor=.002}catch{}}
// Does the owner speak? Counted twice per reading, over 31 ms each: clearly louder than the room has been (v.floor: down at
// once, up slowly) and repeating itself 75 to 350 times a second, as speech does. Keys, a door, a cough, a cup or a car
// don't, or not for long. Returns whether there was voice; v.voiced has how much of it there was lately, in ms.
function gptVoiced(v,gap){const an=v.an;if(!an)return false;const all=new Float32Array(an.fftSize),step=Math.max(1,Math.round(an.context.sampleRate/8e3)),rate=an.context.sampleRate/step,size=Math.round(rate*.031),high=Math.floor(rate/350),low=Math.floor(rate/75);
 let any=false;an.getFloatTimeDomainData(all);
 for(const end of [all.length-Math.round(rate*.03)*step,all.length]){const x=[];let sum=0,turns=0,best=0;
  for(let i=Math.max(0,end-size*step);i<end;i+=step){if(x.length&&all[i]<0!==x.at(-1)<0)turns++;x.push(all[i]);sum+=all[i]*all[i]}
  const level=Math.sqrt(sum/x.length);
  if(level>Math.max(.01,v.floor*4)&&turns*rate/x.length<1800)for(let l=high;l<=low;l++){let ab=0,aa=0,bb=0;for(let i=low;i<x.length;i++){ab+=x[i]*x[i-l];aa+=x[i]*x[i];bb+=x[i-l]*x[i-l]}best=Math.max(best,ab/Math.sqrt(aa*bb||1))}
  const yes=best>.8,ms=Math.min(gap,90)/2;any||=yes;v.voiced=yes?Math.min(300,(v.voiced||0)+ms):Math.max(0,(v.voiced||0)-gap/6);
  v.floor+=(level-v.floor)*(level<v.floor?.2:yes?.001:.01)}
 return any}
async function gptHear(v){if(talk!==v){clearInterval(v.ear);v.ac?.close().catch(()=>{});return}if(v.hearing)return;v.hearing=true;let mic=0,out=0;
 try{for(const s of (await v.pc.getStats()).values()){if(s.type==='media-source')mic=s.audioLevel||0;else if(s.type==='inbound-rtp')out=s.audioLevel||0}}catch{}
 v.hearing=false;if(talk!==v)return;const now=Date.now(),gap=now-(v.readAt||now),before=v.sounds;v.readAt=now;v.sounds=out>.01;if(gap>300)v.blind=now;
 if(v.sounds){if(!before&&now-(v.soundAt||0)>300)v.soundFrom=now;if(before&&!v.hush&&v.askText)v.askSound+=gap;v.soundAt=now;
  if(!v.hush&&now-v.soundFrom>250&&now-v.soundFrom<700&&(v.wordsAt||0)<v.soundFrom-2600){v.hush='off';v.fresh=0;v.heardTo=v.clock||0;v.audio.muted=true}}
 if(mic>GPT_MIC&&!v.muted){v.micOn=(v.micOn||0)+1;
  if(v.micOn>1){if(now-(v.micAt||0)>500&&(gptSounds(v)||gptUnheard(v)))v.overAt=now;v.micAt=now}}
 else v.micOn=0;
 if(gptVoiced(v,gap)){v.saidAt=now;if(v.voiced>=175&&!v.hush&&gptSounds(v))v.hush='low'}
 // How often and how long, for the log (talk_end): numbers only
 const q=v.quiet||={dips:0,dip_ms:0,stopped:0,silences:0,silent_ms:0};
 if(v.hush!==v.hushed){if(v.hush==='low')q.dips++;if(v.hush==='off'){q.silences++;if(v.hushed==='low')q.stopped++}v.hushed=v.hush}
 if(v.hush&&v.sounds)q[v.hush==='low'?'dip_ms':'silent_ms']+=gap;
 const to=v.hush==='low'?.55:1,vol=v.audio.volume;if(vol!==to)v.audio.volume=vol>to?Math.max(to,vol-.15):Math.min(to,vol+.15);
 if(v.hush==='low'&&now-v.saidAt>500||v.hush==='off'&&v.fresh&&(now-v.soundAt>300||now-v.fresh>2500))gptLoud(v)}
// A line is whole: kept like the Realtime voice's (talkLine), with when it was said. A noise or another language isn't
// kept, and nothing is changed on it (talkUnclear).
function gptLine(v,role){const l=v.open?.[role];if(!l)return;delete v.open[role];const text=l.text.trim();
 if(role==='user'){const short=talkShort(text);if(!short&&(talkNoise(text,null,'',v.languages)||talkForeign(text,v.languages))){v.odd=true;return}
  v.odd=false;v.lastUser=text}
 talkLine(v,role,text,'at'+l.from,l)}
function gptFlush(v){for(const role of Object.keys(v.open||{}).sort((a,b)=>v.open[a].from-v.open[b].from))gptLine(v,role)}
// The owner answered an open question: the Machine judges it now (talkAnswer, its own record and rules), not a backend turn
// later, and after a clear yes the voice says so at once. The backend's send_answer gets that same result.
async function gptJudge(v){await gptSettle(v);const r=await talkAnswer(v);if(r.tell&&talk===v){v.voiceAt=Date.now();gptSend(v,{type:'session.instructions.append',delegation_id:null,content:r.tell})}return r}
async function gptAnswer(v){const judged=v.judging;v.judging=null;let r=await judged;if(!r||['no_answer','not_asked'].includes(r.status))r=await talkAnswer(v);else if(r.tell)return {status:r.status,note:r.told};delete r.tell;delete r.told;return r}
// Before a tool runs: the owner's last words are all in, and kept (at most 2 seconds: they come as they are spoken)
async function gptSettle(v){for(let i=0;i<20&&talk===v&&Date.now()-(v.heardAt||0)<400;i++)await new Promise(ok=>setTimeout(ok,100));gptFlush(v);await v.posting}
function gptTick(v){gptState(v);for(const role of Object.keys(v.open||{}))if(Date.now()-v.open[role].at>GPT_REST)gptLine(v,role);
 // Two seconds without a sound while something is looked up: one word of life, in the voice's own way
 const quiet=Date.now()-Math.max(v.heardAt||0,v.voiceAt||0,v.work||0);
 if(v.work&&v.worked!==v.work&&quiet>1800&&!v.reading&&!v.asked&&!v.ending){v.worked=v.work;gptSay(v,v.notes.still)}}
// Something to tell, in the voice's own words. At most 500 tokens go at once: what is longer is cut at a word
function gptSay(v,text){let s=String(text||'');while(new TextEncoder().encode(s).length>1400)s=s.slice(0,-40).replace(/\s+\S*$/,'')||s.slice(0,-40);
 v.voiceAt=Date.now();if(s)gptSend(v,{type:'session.commentary.append',delegation_id:null,content:s})}
function gptOut(v,i,output,quiet){let {readout,...rest}=output||{};
 if(readout&&v.spoke!==i.spoke){readout=null;rest={note:v.notes.over}}
 gptSend(v,{type:'response.item.create',item:{type:'function_call_output',call_id:i.call_id,output:JSON.stringify(rest)}});
 if(quiet)v.work=0;else gptSend(v,{type:'response.create'});if(readout?.length)gptRead(v,readout)}
// A draft and its question, one part after the other: the next goes once the last words of the one before are said. The
// question is last; from then on (v.askClock) the owner's words can answer it. Talked over, or when the voice stops before
// the end of a text (most letter pairs of its last words, as a transcript can spell a number its own way), nothing is asked.
async function gptRead(v,parts){const mine=v.reading={},on=()=>talk===v&&v.reading===mine&&v.dc?.readyState==='open',flat=s=>talkWords(s).join('');v.askClock=null;
 for(const [n,content] of parts.entries()){
  if(n===parts.length-1){while(on()&&Date.now()-(v.soundAt||0)<400)await new Promise(ok=>setTimeout(ok,60));if(!on())return;gptLine(v,'assistant');v.askClock=v.clock||0;v.askText=v.askSound=0}  // the text before it has been heard
  const end=flat(content.match(/<say>(.*)<\/say>/s)?.[1]).slice(-14),at=Date.now();v.readOut='';gptSend(v,{type:'session.instructions.append',delegation_id:null,content});
  while(on()){await new Promise(ok=>setTimeout(ok,60));const rest=Date.now()-(v.voiceAt||0),said=flat(v.readOut),tail=said.slice(-60);
   if(end&&said.endsWith(end)&&rest>150)break;
   if((said?rest:Date.now()-at)>2000&&(!end||[...end].slice(1).filter((c,i)=>tail.includes(end[i]+c)).length>=(end.length-1)/2))break;
   if((said?rest:Date.now()-at)>6000){v.reading=v.asked=null;return}}
  if(!on())return}
 v.reading=null}
