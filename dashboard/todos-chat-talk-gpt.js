// Talk on GPT-Live (machine/gpt_live.py): what differs from the Realtime voice. The service made the session, with its
// instructions and tools, so this page only listens to its events and runs the tools (talkTool, as always). Both sides
// can speak at once and nothing says a reply is over: what each says comes in pieces with a start and an end on the
// session's own clock, and is put together into lines here. talk_live.live_answer judges a spoken yes by that clock.
const GPT_LINE=1200,GPT_REST=900;  // ms: a longer pause on its clock starts a new line; this long without a piece ends one
// The words a listener makes while the other talks: they never stop a draft being read out
const GPT_HMS=new Set(talkWords(`ok okay oke yes yep yeah right ja genau oui daccord si va bene sim да ага угу はい うん ええ 네 예 응 好 好的 对 是 是的 嗯 m mm mmm mhm hm hmm uh ah oh`));
// what: the kind of thing sent, for the service's log (talkAlive takes it along): when, the kind and the to-do, never the text
const gptSend=(v,m,what,id=v.sid)=>{if(v.dc?.readyState==='open'){v.next=true;if(m.content&&what!=='sign')v.noteAt=Date.now();if(v.codex)codexSend(v,m,what);else v.dc.send(JSON.stringify(m));if(what){v.wire.push([Date.now()-(v.t0||Date.now()),what,id||'']);v.kind=what}}};
// The offer goes with this page's network addresses in it: there is one request, and nothing to add later
const gptGathered=pc=>pc.iceGatheringState==='complete'?0:new Promise(ok=>{pc.addEventListener?.('icegatheringstatechange',()=>pc.iceGatheringState==='complete'&&ok());setTimeout(ok,1500)});
// It couldn't start (no key, no answer, a backend it refuses): the Realtime session instead, on the same microphone. Without
// old (the included minutes are used up and there is an own key) it is GPT-Live again, the Machine's next way
function gptBack(v,old=true){if(talk!==v||!v.gpt)return;if(v.codex){codexFail(v);return}if(v.from&&old&&!v.words){talkCut(v);return}if(v.words){talkLost(v);return}v.gpt=false;v.bye=null;if(v.main)v.sid=null;v.state='start';clearInterval(v.tick);clearTimeout(v.late);const pc=v.pc,id=v.id;v.pc=v.dc=null;v.audio?.remove();
 try{pc?.close()}catch{}micPost('talk_end',{id}).catch(()=>{}).then(()=>{if(talk===v)talkConnect(v,old)})}
// It closed without this page: a hosted Machine's control plane may have ended it, and then it says why. No answer in 6 s: a lost connection
async function gptClosed(v){if(v.over)return;v.over=v.ended=true;if(v.cut){gptAgain(v);return}const r=await Promise.race([micPost('talk_end',{id:v.id,closed:true,...(v.codex&&codexLeft(v)&&{asked:true})}).catch(()=>{}),new Promise(ok=>setTimeout(ok,6000))]);
 await v.judging;v.over=false;if(talk!==v)return;if(!r?.why){talkLost(v);return}
 talkTone();
 const why=t(r.why)+talkUnknown(v);if(document.hidden){talkEnd();toast(why)}else talkFail(v,why)}
// The voice's own service ended the call (its filter does that at some words): heard as two falling notes, and said on screen, with what
// became of the last question. In the background it waits there for them
function talkCut(v){talkTone();const how=talkUnknown(v);talkFail(v,how?t('Talk ended by itself.')+how:t('Talk ended by itself. Nothing new was sent or done. Start it again to go on.'))}
// That needn't end the talk: a new session goes on at the same to-do, on the same microphone, with the minutes counted on, at most
// GPT_CUTS times. All that belonged to the old one goes: its open question, what was being read, and a yes given there (talkAnswer).
// Only what was approved before is still followed. The Machine keeps what the owner heard (after, talk_live.Talk.carry).
const GPT_CUTS=3,gptIn=(ms,p)=>Promise.race([p,new Promise(ok=>setTimeout(ok,ms))]);
async function gptAgain(v){const asked=!!v.asked,cut=v.kind||'none';talkDoing(v,'');gptFlush(v);v.asked=v.reading=null;v.aliveAt=0;talkAlive(v);
 await gptIn(3000,v.posting);await gptIn(6000,v.judging);await gptIn(3000,micPost('talk_end',{id:v.id,cut,why:v.whys||[]}).catch(()=>{}));if(talk!==v)return;
 if((v.cuts||0)>=GPT_CUTS||v.ending){talkCut(v);return}
 clearInterval(v.tick);v.closed=true;try{v.pc?.close()}catch{}v.audio?.remove();
 const keep=Object.fromEntries(['here','agreed','main','sid','wear','stream','muted','secs','limit','warn','per_use','gpt','queue','relay','known','prep','told','last','sent','earlier','sending','done','order','title','drafts','keys','wake','hiddenAt'].map(k=>[k,v[k]]));
 const n=talk=talkFresh({...keep,first:v.main?v.sid:v.first,from:v.id,cuts:(v.cuts||0)+1,before:v.secs*1000,waits:asked&&!!v.sid,lostAt:Date.now(),tell:v.tell.filter(([x])=>typeof x!=='function')});
 for(const x of [n.sent,...n.earlier||[]])if(x)x.watching=false;
 talkPaint();await talkConnect(n);if(talk===n&&n.relay)talkFollow(n,n.relay)}
// The new session is on: what waited for their OK is on the screen, with its button, and the voice says so. Nothing is read again
function gptBackAt(v){const s=state.suggestions?.find(x=>x.id===v.sid),lost=talkUnknown(v),there=v.wear?!!v.wear.screen:!document.hidden;
 if(lost)toast(t('Talk ended by itself.')+lost);
 else if(v.waits){if(v.wear)v.wear.screen?.(v.sid);else if(!(v.main&&talkViewOn()))talkToScreen(v,v.sid)}
 talkTell(v,v.notes[lost?'back_unknown':!v.waits?'back':there?'back_screen':'back_todo'].replace('{title}',()=>String(s?.title||v.title?.title||'').slice(0,120)),'back',v.sid)}
// Closing: the session is told, so nothing goes on being paid for, and the connection stays just long enough for that
function gptBye(v){const {pc,dc}=v;gptFlush(v);gptSend(v,{type:'session.close'},'close');v.aliveAt=0;talkAlive(v);v.pc=v.dc=null;setTimeout(()=>{try{dc.close()}catch{}try{pc.close()}catch{}},400)}
function gptEvent(v,e){const now=Date.now();
 if(e.type==='session.started'){clearTimeout(v.late);talkReady(v)}
 else if(e.type==='session.input_transcript.delta'){v.heardAt=now;gptWords(v,'user',e)}
 else if(e.type==='session.output_transcript.delta'){if(v.ending)v.byeHeard=true;gptWords(v,'assistant',e);v.voiceAt=now}
 else if(e.type==='session.delegation.created'){v.work=now;v.answering=false;v.askTo=v.userTo;talkDoing(v,'look');if(v.asked&&v.askClock!=null&&!v.reading&&!v.judging)v.judging=gptJudge(v)}
 else if(e.type==='response.event'){const r=e.event||{};
  if(r.type==='response.created')v.called=v.answering=false;
  else if(r.type==='response.output_text.delta')v.answering=true;
  else if(r.type==='response.output_item.done'&&r.item?.type==='function_call'){v.called=true;const i=r.item;i.spoke=v.spoke;v.running=(v.running||Promise.resolve()).then(async()=>{await gptSettle(v);return talkTool(v,i)})}
  else if(/^response\.(completed|failed|incomplete)$/.test(r.type)&&!v.called){const judged=v.judging;v.work=0;talkDoing(v,'');v.judging=null;if(r.type==='response.failed')gptFailed(v,judged)}}
 else if(e.type==='session.closed'){v.cut||=e.reason==='content';v.whys=[...(v.whys||[]).filter(x=>now-x.at<5000||x.e.error?.code==='content_filter').slice(-3).map(x=>x.e),{...e,session:undefined}];if(v.ending)talkEnd();else gptClosed(v)}
 else if(e.type==='error'){talkStep(v,'');v.cut||=e.error?.code==='content_filter';(v.whys||=[]).push({at:now,e});console.warn('Talk:',e.error?.code||e.error?.type||'error');if(v.state!=='live'||e.error?.code==='responses_validation_failed')gptBack(v)}
 gptState(v);talkDue(v,false)}
// The model behind the voice gave no answer (its limit, or it is down): said, never a silence. A yes the Machine took already has its own words
async function gptFailed(v,judged){const r=await judged;if(talk===v&&!v.ending&&!r?.tell)gptSay(v,v.notes.failed,'failed')}
// Who is speaking now, for the notes that wait for a pause and the goodbye (talkTellNext, talkDue)
function gptState(v){const now=Date.now();v.speaking=now-(v.heardAt||0)<GPT_REST;v.playing=now-(v.voiceAt||0)<GPT_REST;
 v.responding=v.playing||!v.ending&&(!!v.reading||!!v.work||!!v.asked&&now-v.askedAt<15000)}
function gptWords(v,role,e){const text=String(e.delta||''),from=e.start_ms|0,to=e.end_ms|0;if(!text)return;v.words=true;
 v.clock=Math.max(v.clock||0,to);const open=v.open||={};
 if(open[role]&&from-open[role].to>GPT_LINE)gptLine(v,role);
 // Their words come written a little after they said them (v.micAt): its next sentence goes below those too. Talked over: a new sentence once those words are done answers them, so it stands below them. "Okay" isn't talking over
 const mine=v.turns?.assistant,said=open.user||v.turns?.user,whole=role==='assistant'&&/[.!?…。！？]\s*$/.test(mine?.text)&&/^\s*[^\s\p{Ll}\p{P}]/u.test(text),
  below=whole&&!!said&&(said.began??said.from)>mine.from&&from>=said.to&&talkWords(said.text).some(w=>!GPT_HMS.has(w))||role==='assistant'&&v.micAt>v.voiceAt+150&&(whole||from-mine?.to>700);
 if(below)gptLine(v,role);
 const other=role==='user'?'assistant':'user';if(!open[role]&&open[other]&&from>=open[other].to)gptLine(v,other);  // the other side is done
 const odd=role==='assistant'&&v.unsaid;if(odd){if(from<odd.to||from-(mine?.to||0)<700||from-odd.to>GPT_ANSWER)v.unsaid=null;else if(!v.reading&&!v.asked&&!(v.noteAt>odd.at)&&v.kind!=='sign')gptUnsaid(v)}
 if(role==='assistant'&&v.next&&/^\s*\p{Lu}/u.test(text)){const l=open[role];v.next=false;  // it goes on after a tool with a new sentence: the one before ends
  if(l){if(from-l.to>150&&/[\p{L}\p{N}]\s*$/u.test(l.text))l.text+='.'}else if(from-(v.turns?.assistant?.to||0)<GPT_TURN)v.stop=true}
 const l=open[role]||={text:'',began:from,from:role==='user'&&gptOver(v)?Math.min(from,(v.saidTo||from)-1):from,below};l.text+=text;l.to=Math.max(l.to||0,to);l.at=Date.now();if(role==='user')l.stop||=talkStop(v,l.text,false);
 if(v.wear?.say){if(role==='assistant')talkDoing(v,'');if(role==='assistant'&&(l.hid||v.reading?.text))l.hid=true;else l.seen=(l.seen||'')+text}
 gptShow(v,role,l);
 if(role==='assistant'){v.saidTo=to;v.readOut+=text;if(text.trim()&&v.askClock!=null&&from>=v.askClock)v.askText+=to-from;return}
 // The watch plays on from what it has: it is told to stop there, as the Realtime voice's own event does
 v.userTo=to;if(talkWords(gptSaid(role,l.text)).some(w=>!GPT_HMS.has(w))){if(l.began-v.askTo>GPT_LINE)talkStep(v,'');v.spoke=(v.spoke||0)+1;v.reading=null;if(gptAgo(v)<GPT_LAG&&!l.cut){l.cut=true;v.wear?.ev?.('output_audio_buffer.cleared')}}}  // talked over: the rest of a draft isn't read
// When to speak, stop and wait is the model's: it hears the owner while it talks. The page never touches its sound. It only
// counts what sounded, for a yes: what the owner starts to say while the voice still sounds was said over it, whatever the
// session's clock says (v.overAt; its text comes about a second later), and is never a yes to its question.
// On the watch the voice is heard later than it sounds here, and the owner's words come here later still (Bluetooth and the
// buffers on both sides): so long after the last sound here, they may still be talking over it. The phone app says how long
// that is now (wear.lag, ms); one that doesn't: 1.8 s, about 1.1 s measured and room for buffers that have grown.
// gptAgo: ms since the owner last heard the voice; below 0 while the watch still has some of it.
const gptAgo=v=>Date.now()-(v.soundAt||0)-(v.wear?Math.min(Math.abs(v.wear.lag?.())||1800,6000):0);
const GPT_MIC=.06;
// Words can sound later than their text says: a question counts as heard only once at least half of it has (gptUnheard).
const gptUnheard=v=>v.askClock!=null&&!!v.soundAt&&(!v.askText||v.askSound<v.askText/2);
// Said over the voice, as far as this page can tell. A slow page reads the levels too rarely to know (v.blind): then
// anything said within 2.5 seconds of the voice's last sound counts as over it, so the question is asked again.
// The owner's words come more than a second after they start to say them (1.1 to 1.35 s, measured): sooner than that after
// the voice's last sound, they began over it, however softly. The session's own clock can't tell: it runs on the voice's
// text, which is seconds ahead of its sound.
const GPT_LAG=1050,gptOver=v=>{const now=Date.now();return now-(v.overAt||0)<2500||gptAgo(v)<GPT_LAG||gptUnheard(v)||gptAgo(v)<2500&&(now-(v.blind||0)<2500||now-v.readAt>300)};
async function gptHear(v){if(talk!==v){clearInterval(v.ear);return}if(v.hearing)return;v.hearing=true;let mic=0,out=0;
 try{for(const s of (await v.pc.getStats()).values()){if(s.type==='media-source')mic=s.audioLevel||0;else if(s.type==='inbound-rtp')out=s.audioLevel||0}}catch{}
 v.hearing=false;if(talk!==v)return;const now=Date.now(),gap=now-(v.readAt||now),before=v.sounds;v.readAt=now;v.sounds=out>.01;if(gap>300)v.blind=now;if(before&&!v.sounds&&now-(v.overAt||0)<2000)self.moodCut?.();
 if(v.sounds){if(before&&v.askText)v.askSound+=gap;v.soundAt=now}
 if(mic>GPT_MIC&&!v.muted){v.micOn=(v.micOn||0)+1;  // two readings, or one loud one: a short yes lasts a tenth of a second
  if(v.micOn>1||mic>GPT_MIC*2){if(now-(v.micAt||0)>500&&(gptAgo(v)<150||gptUnheard(v)))v.overAt=now;v.micAt=now}}
 else v.micOn=0}
// On screen a turn is one block per speaker. It grows while the other one talks too, and turns stand in the order they
// began. A pause doesn't end one; the other's whole answer in between does, and for the voice
// the owner speaking once it stopped. (What is kept to judge a yes stays in the short
// lines of gptLine.) The owner's first words wait for a third one or a pause: a noise is dropped then (state: 'keep' or 'drop').
const GPT_TURN=5000,gptClean=s=>String(s||'').replace(/\s+/g,' ').replace(/^[\s.,;:!?…]+/,'').replace(/ +([.,])(?=\s|\p{Lu}|$)/gu,'$1').replace(/ +,(?=\p{L})/gu,', ').replace(/(\p{Ll}[.!?…])(?=\p{Lu})/gu,'$1 ').trim();
// The owner's words without sound marks; while they still come in, a mark that isn't whole yet waits
const gptSaid=(role,text,whole)=>text==='…'?text:gptClean(role==='user'?talkSounds(whole?text:String(text).replace(/\[\s*\p{L}*$/u,'')):text);
const gptJoin=(a,b)=>a&&b?a+(/[\u3040-\u30ff\u4e00-\u9fff。、？！]$/.test(a)?'':' ')+b:a||b;
function gptShow(v,role,l,state){const text=gptSaid(role,l.text,state==='keep');if(!l.turn){if(state==='drop'||!text||role==='user'&&!state&&talkWords(text).length<3)return;
  const turns=v.turns||={},mine=turns[role];let other=turns[role==='user'?'assistant':'user'];while(other?.from>l.began)other=other.was;  // theirs may come written after its answer began
  const asked=role==='user'?0:Math.max(other?.from||0,v.open?.user?.began||0);  // the voice stopped, the owner spoke: what it says next is its answer, however fast
  l.turn=mine&&!l.below&&l.began-mine.to<GPT_TURN&&!(other?.to>mine.to&&(l.began-other.to>700||role==='user'&&/[.!?…。！？]\s*$/.test(mine.text)))&&!(asked>mine.from&&l.began>asked&&l.began-mine.to>500)?mine:turns[role]={role,was:mine,text:'',from:l.began,to:0,ident:`talk-${v.id}-${role}-${l.began}`};l.before=l.turn.text;if(v.stop&&role==='assistant'){v.stop=false;if(/[\p{L}\p{N}]$/u.test(l.before))l.before+='.'}
  if(l.turn!==mine&&v.main){let n=talkLog.length;while(n&&talkLog[n-1].from>l.began)n--;l.turn.at=Math.min(Date.now(),(talkLog[n]?.at||1/0)-1);talkLog.splice(n,0,l.turn)}}
 l.turn.to=Math.max(l.turn.to,l.to);l.turn.text=state==='drop'?l.before:gptJoin(l.before,text);gptToWatch(v,role,l,state);if(v.main){v.shown=(v.shown||0)+1;talkViewPaint()}}
// A line is whole: kept like the Realtime voice's (talkLine), with when it was said. A noise or a few words in another language aren't
// kept (a sentence is: they can switch to any), and nothing is changed on it (talkUnclear).
function gptLine(v,role){const l=v.open?.[role];if(!l)return;delete v.open[role];const text=gptSaid(role,l.text,true);
 if(role==='user'){l.stop||=talkStop(v,text);if(!l.stop&&talkWords(text).length<4&&!talkShort(text)&&(talkNoise(text,null,'',v.languages)||talkForeign(text,v.languages))){v.odd=true;gptShow(v,role,l,'drop');v.unsaid=v.asked?null:{...l,text:!text||talkNoise(text,null,'',v.languages)?'…':text};return}
  v.odd=false;v.lastUser=text}
 // The question's mark can come after an early yes: without it, nothing was asked, and the owner's yes stayed unanswered
 gptShow(v,role,l,'keep');l.turn||=v.turns?.[role]||{from:l.from,text:''};talkLine(v,role,role==='assistant'&&/^\s*[?？]/.test(l.text)?('? '+text).trim():text,'at'+l.from,l,role==='user'&&talkMarked(l.text))}
// Something left out as misheard that the voice then answers was understood as something: it stands there after all, as what was written down or
// "…", and never counts as a yes (sound). Answered: it starts to speak after it, by itself. Talking on over a cough, or a note of ours, is no answer
const GPT_ANSWER=15000;
function gptUnsaid(v){const {text,began,from,to,at}=v.unsaid,l={text,began,from,to,at,seen:v.wear?text:''};v.unsaid=null;gptShow(v,'user',l,'keep');l.turn||={from,text};talkLine(v,'user',text,'at'+from,l,true)}
// The same turns on the watch, without a draft's words (gptWords leaves them out of seen)
function gptToWatch(v,role,l,state){const turn=l.turn;if(!v.wear?.say||!turn)return;const w=turn.watch||={k:'t'+(v.keys=(v.keys||0)+1),lines:new Map()};
 if(state==='drop')w.lines.delete(l);else if(l.seen)w.lines.set(l,gptSaid(role,l.seen,state==='keep'));
 const text=[...w.lines.values()].reduce(gptJoin,'');if(text!==(w.text||'')){w.text=text;v.wear.say({k:w.k,mine:role==='user',text})}}
// What is read out next, and its question, come below what was said before
function gptRest(v){if(!v.wear)return;for(const l of [v.open?.assistant])if(l)l.seen='';if(v.turns?.assistant)v.turns.assistant.watch=null}
function gptFlush(v){for(const role of Object.keys(v.open||{}).sort((a,b)=>v.open[a].from-v.open[b].from))gptLine(v,role)}
// The owner answered an open question: the Machine judges it now (talkAnswer, its own record and rules), not a backend turn
// later, and after a clear yes the voice says so at once. The backend's send_answer gets that same result.
async function gptJudge(v){await gptSettle(v);const r=await talkAnswer(v);gptTold(v,r);return r}
// What the voice says or asks at once about an answer: that it goes out, a step's question once more, or that it is on the screen
function gptTold(v,r){if(talk!==v)return;if(r.readout){v.askedAt=Date.now();gptRead(v,r.readout)}else if(r.tell){v.voiceAt=Date.now();gptSend(v,{type:'session.instructions.append',delegation_id:null,content:r.tell},'tell')}}
async function gptAnswer(v){const judged=v.judging;v.judging=null;let r=await judged;if(!r||['no_answer','not_asked'].includes(r.status)){r=await talkAnswer(v);if(r.readout||r.open){gptTold(v,r);return {status:r.status,note:r.told}}}else if(r.tell||r.readout)return {status:r.status,note:r.told};
 if(r.over){v.reading=null;return talkAskSend(v,v.askArgs)}  // a yes before the question had ended: only the question again, without waiting for them
 if(!v.codex)delete r.tell;delete r.told;return r}
// Before a tool runs: the owner's last words are all in, and kept (at most 2 seconds: they come as they are spoken)
async function gptSettle(v){const answer=v.asked&&v.askClock!=null;  // an answer goes on until they were quiet for a line's rest: "Yes" can be followed by "but not Sam"
 for(let i=0;i<(answer?100:20)&&talk===v&&Date.now()-(v.heardAt||0)<(answer?GPT_REST:400);i++)await new Promise(ok=>setTimeout(ok,100));gptFlush(v);await v.posting}
// A lookup still runs and nobody has made a sound for a while: the voice says so in a few words of its own, once for each question and never
// the same line twice in a row, with what was found by then. Only then: every other silence is the model's to fill or to keep. What a tool
// gave just now is most likely being said already, so that waits a little longer. (ms; its words take about half a second to sound)
const GPT_STILL=2300,GPT_GIVEN=2700,GPT_ASKED=1200;  // GPT_ASKED: after it handed the question over, for a first word of its own
function gptSign(v){const now=Date.now(),q=`${v.spoke||0}/${v.typed||0}`,signs=v.notes?.signs;if(v.gotFor!==q){v.gotFor=q;v.got=''}
 if(!signs?.length||!v.work||v.signedFor===q||v.ending||v.asked||v.reading||v.judging||v.answering||v.open?.user||v.micOn||now-v.work<GPT_ASKED||v.dc?.readyState!=='open')return;
 const quiet=Math.min(gptAgo(v),now-(v.voiceAt||0),now-Math.max(v.micAt||0,(v.heardAt||0)-GPT_LAG));if(quiet<(now-(v.gaveTo||0)<GPT_REST?GPT_GIVEN:GPT_STILL))return;
 v.signedFor=q;v.signs=(v.signs??-1)+1;gptSend(v,{type:'session.instructions.append',delegation_id:null,content:signs[v.signs%signs.length].replace('{got}',()=>v.got?v.notes.got.replace('{title}',()=>v.got):'')},'sign');v.voiceAt=now}
function gptTick(v){gptState(v);gptSign(v);for(const role of Object.keys(v.open||{}))if(Date.now()-v.open[role].at>GPT_REST)gptLine(v,role);}
// Something to tell, in the voice's own words. At most 500 tokens go at once: what is longer is cut at a word
function gptSay(v,text,what,id){let s=String(text||'');while(new TextEncoder().encode(s).length>1400)s=s.slice(0,-40).replace(/\s+\S*$/,'')||s.slice(0,-40);
 v.voiceAt=Date.now();if(s)gptSend(v,{type:'session.commentary.append',delegation_id:null,content:s},what,id)}
function gptOut(v,i,output,quiet){if(v.codex){codexOut(v,output);return}
 v.gaveTo=Date.now();v.got=String(output?.opened?.title||v.got||'').replace(/["“”{}]/g,'').slice(0,80);let {readout,...rest}=output||{};
 if(readout&&v.spoke!==i.spoke){readout=null;rest={note:v.notes.over}}
 gptSend(v,{type:'response.item.create',item:{type:'function_call_output',call_id:i.call_id,output:JSON.stringify(rest)}},i.name);
 talkStep(v,quiet||readout?.length?'':'after');if(quiet)v.work=0;else gptSend(v,{type:'response.create'});if(readout?.length)gptRead(v,readout)}
// A draft and its question, one part after the other: the next goes once the last words of the one before are said. The
// question is last; from then on (v.askClock) the owner's words can answer it. Talked over, or when the voice stops before
// the end of a text (most letter pairs of its last words, as a transcript can spell a number its own way), nothing is asked.
async function gptRead(v,parts){gptRest(v);const text=parts.length>1||!v.asked;if(text)v.wear?.say?.({did:v.does?'read_step':'read'});const mine=v.reading={text},on=()=>talk===v&&v.reading===mine&&v.dc?.readyState==='open',flat=s=>talkWords(s).join(''),ask=()=>{v.askClock=v.clock||0;v.askText=v.askSound=0;v.askedAt=Date.now()};let again=false;v.askClock=null;
 for(const [n,content] of parts.entries()){
  if(n===parts.length-1){while(on()&&Date.now()-(v.soundAt||0)<400)await new Promise(ok=>setTimeout(ok,60));if(!on())return;gptLine(v,'assistant');gptRest(v);mine.text=!v.asked;ask()}  // the text before it has been heard
  const end=flat(content.match(/<say>(.*)<\/say>/s)?.[1]).slice(-14),at=Date.now();v.readOut='';gptSend(v,{type:'session.instructions.append',delegation_id:null,content},n===parts.length-1?'question':'text');
  while(on()){await new Promise(ok=>setTimeout(ok,60));const rest=Date.now()-(v.voiceAt||0),said=flat(v.readOut),tail=said.slice(-60);
   if(end&&said.endsWith(end)&&rest>150)break;
   // The voice broke its question off at an early yes: it is asked once more, and only what is said after that can answer it
   if(v.askClock!=null&&!again&&said&&rest>1500&&v.heardAt>at&&!/[?？]|か[。.]?\s*$/.test(v.readOut)){again=true;gptLine(v,'assistant');ask();v.readOut='';v.voiceAt=Date.now();gptSend(v,{type:'session.instructions.append',delegation_id:null,content},'question');continue}
   if((said?rest:Date.now()-at)>2000&&(!end||[...end].slice(1).filter((c,i)=>tail.includes(end[i]+c)).length>=(end.length-1)/2))break;
   // A step asked about in other words is looked at below. Its text can pause for seconds while the voice still sounds: then it isn't over
   if(v.does&&v.askClock!=null){if(Date.now()-(v.soundAt||0)<900)continue;if(said&&rest>(/[?？]\s*$/.test(v.readOut)?900:2500))break}
   if((said?rest:Date.now()-at)>6000){v.reading=v.asked=null;return}}
  if(!on())return}
 // A step's question has to be said as it is: another one is asked again at once, before a yes to it is waited for
 if(v.does&&v.askClock!=null){gptLine(v,'assistant');await v.posting;const r=await micPost('talk_heard',{id:v.id,clock:v.askClock}).catch(()=>null);if(!on())return;
  if(r?.status){v.reading=null;if(r.open)talkToScreen(v,r.open);gptTold(v,r);return}}
 v.reading=null}
