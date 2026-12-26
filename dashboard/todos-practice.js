// One temporary conversation. No chat draft keys, formatting, action links or Talk tools.
// Typed: three questions, one model turn each. By voice: Talk live's session with the briefing's role-play and no
// tools; what both sides say stays on this page (never talk_line), and its last exchanges go to the same feedback turn.
function practiceMeeting(id){
 if(talk||mic){toast(t('Stop talking or recording before practice.'),true);return}
 const d=document.createElement('dialog'),pairs=[];
 d.id='practice';d.setAttribute('aria-labelledby','practice-title');document.body.append(d);
 let goal='',question='',voice=false,reading=false,live=null;
 const on=(s,f)=>{const b=d.querySelector(s);if(b)b.onclick=f};
 const stop=()=>{if(reading)speechSynthesis.cancel();reading=false};
 d.onclose=()=>{stop();liveEnd();if(mic?.input==='practice-input')micCancel();d.remove()};
 d.addEventListener('pointerdown',e=>{if(e.target.closest('[data-mic]')){stop();voice=true}},true);
 addEventListener('pagehide',()=>liveEnd());
 function liveEnd(){const v=live;if(!v)return;live=null;clearTimeout(v.limit);clearTimeout(v.late);hang(v);
  v.stream?.getTracks().forEach(x=>x.stop());v.audio?.remove();if(v.id)micPost('talk_end',{id:v.id}).catch(()=>{})}
 // GPT-Live is told, so nothing goes on being paid for; the connection stays just long enough for that
 function hang({pc,dc,gpt}){const bye=()=>{try{dc?.close();pc?.close()}catch{}};try{if(gpt&&dc?.readyState==='open'){dc.send(JSON.stringify({type:'session.close'}));setTimeout(bye,400);return}}catch{}bye()}
 // Each question with what the owner said after it, the last eight
 const spoken=lines=>{const out=[];let q='',a='';for(const l of lines){if(!l.you){if(a){if(q)out.push({question:q.slice(-350),answer:a.slice(0,1200)});q=''}q=(q+' '+l.text).trim();a=''}else a=(a+' '+l.text).trim()}
  if(q&&a)out.push({question:q.slice(-350),answer:a.slice(0,1200)});return out.slice(-8)};
 // Used up: no word about the microphone in a chat here. With nothing said yet, typing is the way on
 const whyNot=(v,w)=>w&&!/^Talk’s min/.test(w)?t(w):t('Talk’s minutes for this month are used up. There are new ones on the 1st.')+(spoken(v.lines).length?'':' '+t('You can still practice by typing.'));
 function paintLive(v){if(!d.open)return;const said=spoken(v.lines).length;
  setHTML(d,html`<div class="snooze-heading"><h2 id="practice-title">${t('Practice this meeting')}</h2><button aria-label="Close" data-exit>×</button></div>
   <p class="fine muted">${t('Simulation only. Nothing here counts as an action or a promise. Close to discard.')}${v.perUse?' '+t('OpenAI charges your API key per minute of talk.'):''}</p>
   ${v.lines.map(l=>html`<p translate="no">${l.you?t('You: {}',l.text):t('Simulation: {}',l.text)}</p>`)}
   <p role="status" class="muted">${t(v.state)}</p>
   <div class="actions">${v.ask||v.silent?html`<button class="primary" data-ok>${t(v.ask?'Start talking':'Try again')}</button>`:''}${v.ask?'':live!==v&&!said?html`<button class="${v.silent?'ghost':'primary'}" data-type>${t('Practice by typing')}</button>`:html`<button class="primary" data-next${said?'':' disabled'}>${t('Get feedback')}</button>`}</div>`);
  on('[data-exit]',()=>d.close());
  on('[data-ok]',()=>startLive(v.agreed||v.ask));on('[data-type]',()=>paint());
  on('[data-next]',async e=>{const got=spoken(v.lines);liveEnd();e.target.disabled=true;d.querySelector('[role=status]').textContent=t('Thinking…');
   try{const r=await micPost('meeting_practice',{suggestion_id:id,goal,pairs:got,finish:true});if(d.open){pairs.push(...got);paint(r||{})}}
   catch{if(d.open)d.querySelector('[role=status]').textContent=t('Practice couldn’t continue. Try again.')}});
  d.scrollTop=d.scrollHeight}
 async function startLive(agreed){stop();const v=live={lines:[],state:'Connecting…',agreed};paintLive(v);
  const fail=msg=>{if(live!==v)return;liveEnd();v.state=msg;paintLive(v)};
  try{await lazyPart('voice');v.stream=await micStream(()=>live!==v)}catch(e){const m=self.micTrouble?await micTrouble(e):null;fail(m?.msg||t('Talk live couldn’t start. Try again.'));return}
  if(live!==v){v.stream.getTracks().forEach(x=>x.stop());return}
  connect(v,fail)}
 // GPT-Live when the Machine has it (r.gpt, as in todos-chat-talk-gpt.js), else, or with old after it couldn't start, the Realtime session.
 // Closed or refused by a hosted Machine's control plane, it says why; `again` is the Machine's next way (todos-chat-talk-live.js)
 async function connect(v,fail,old){
  const back=async again=>{if(live!==v)return;if(v.state==='Live'){if(v.over)return;v.over=true;const r=await micPost('talk_end',{id:v.id,closed:true}).catch(()=>{});fail(r?.why?whyNot(v,r.why):t('Talk live lost its connection. Start it again to go on.'));return}
   clearTimeout(v.late);clearTimeout(v.limit);hang(v);v.audio?.remove();micPost('talk_end',{id:v.id}).catch(()=>{}).then(()=>{if(live===v)connect(v,fail,again!==true)})};
  const until=(s,why)=>{clearTimeout(v.limit);v.limit=setTimeout(()=>{const b=d.querySelector('[data-next]');if(live===v)b&&!b.disabled?b.click():fail(why)},s*1000)};
  // It speaks first, within two seconds or so. Nothing within six, also after a "hello?", is said, with a way to start over
  const quiet=()=>{clearTimeout(v.late);if(v.lines.every(l=>l.you))v.late=setTimeout(()=>{v.silent=true;fail(t('The simulation stayed silent.'))},6000)};
  try{const r=await micPost('talk_start',{suggestion_id:id,practice:true,goal,...(old?{old:true}:{}),...(v.agreed?{agreed:true}:{}),client:talkClient(),languages:navigator.languages.slice(0,8)});v.id=r.id;if(live!==v){micPost('talk_end',{id:r.id}).catch(()=>{});return}
   v.gpt=!!r.gpt;v.perUse=!!r.per_use;if(v.gpt)await lazyPart('talk');if(live!==v)return;
   until(r.limit||600,t('Talk live ends after 10 minutes. Start it again to go on.'));
   const pc=v.pc=new RTCPeerConnection();v.audio=document.createElement('audio');v.audio.autoplay=true;v.audio.hidden=true;d.append(v.audio);
   pc.ontrack=e=>{v.audio.srcObject=e.streams[0];v.audio.play?.().catch(()=>{})};pc.addTrack(v.stream.getAudioTracks()[0],v.stream);
   const dc=v.dc=pc.createDataChannel('oai-events'),send=m=>dc.send(JSON.stringify(m));
   dc.onopen=()=>{if(v.gpt)return;send({type:'session.update',session:{type:'realtime',instructions:r.instructions,tools:[],audio:{input:{transcription:r.transcription||{model:'gpt-4o-mini-transcribe'},...(r.noise?{noise_reduction:r.noise}:{}),...(r.turn?{turn_detection:r.turn}:{})},output:{...(r.voice?{voice:r.voice}:{}),...(r.speed?{speed:r.speed}:{})}}}});
    send({type:'response.create'});v.state='Live';if(live===v)paintLive(v)};
   dc.onmessage=e=>{let m;try{m=JSON.parse(e.data)}catch{return}
    if(v.gpt){if(live!==v)return;const said=/^session\.(in|out)put_transcript\.delta$/.exec(m.type);
     if(m.type==='session.started'){clearTimeout(v.late);send({type:'session.instructions.append',delegation_id:null,content:r.begin});v.state='Live';paintLive(v);quiet()}
     else if(said&&m.delta){const you=said[1]==='in',own=v.lines.findLast(x=>x.you===you),l=v.lines.at(-1)?.you===you||m.start_ms-own?.to<500?own:{you,raw:''};l.raw+=m.delta;l.to=m.end_ms;l.text=gptClean(l.raw);if(l!==own&&l.text)v.lines.push(l);paintLive(v);quiet()}
     else if(m.type==='session.closed'||m.type==='error')back();
     return}
    const text=String(m.transcript||'').trim();
    if(!text||live!==v||!/^(response\.output_audio_transcript\.done|conversation\.item\.input_audio_transcription\.completed)$/.test(m.type))return;
    v.lines.push({you:m.type[0]==='c',text});paintLive(v)};
   const offer=await pc.createOffer();await pc.setLocalDescription(offer);if(v.gpt)await gptGathered(pc);
   const a=await micPost('talk_offer',{id:v.id,sdp:v.gpt&&pc.localDescription?.sdp||offer.sdp});if(live!==v)return;
   if(a.fallback){v.why=a.why;back(a.again);return}if(a.last)until(a.seconds,whyNot(v,r.used_up));if(v.gpt)v.late=setTimeout(back,8000);await pc.setRemoteDescription({type:'answer',sdp:a.sdp})}
  catch(err){v.ask=err.field==='talk_consent';fail(v.why&&!v.ask?whyNot(v,v.why):err.message||t('Talk live couldn’t start. Try again.'))}}
 function paint(result){
  const done=result&&!question;
  setHTML(d,html`<div class="snooze-heading"><h2 id="practice-title">${done?t('Practice feedback'):t('Practice this meeting')}</h2><button aria-label="Close" data-exit>×</button></div>
   ${done?html`${result.stronger?html`<p class="muted">${t('Your answer: “{}”',result.answer)}</p>
    <p>${result.missed}</p><strong>${t('Try saying')}</strong><p translate="no">${result.stronger}</p>`:html`<p>${t('There’s nothing specific to suggest this time.')}</p>`}
    <div class="actions"><button class="primary" data-again>${t('Practice again')}</button></div>`
   :html`<p class="fine muted">${question?t('Simulation · Question {} of 3',pairs.length+1):t('Simulation only. Nothing here counts as an action or a promise. Close to discard.')}</p>
    ${question?html`<p translate="no">${question}</p>`:''}
    <div class="change-editor"><label for="practice-input">${question?t('Your answer'):t('What do you want to achieve? (optional)')}</label>
    <div class="mic-wrap"><textarea id="practice-input" class="filled" maxlength="${question?1200:300}" rows="3" autocomplete="off"></textarea>${micBtn()}</div></div>
    <p role="status"></p><div class="actions"><button class="primary" data-next>${!question?t('Start practice'):pairs.length===2?t('Get feedback'):t('Answer')}</button>
    ${question&&pairs.length<2?html`<button class="ghost" data-finish>${t('Get feedback')}</button>`:''}
    ${!question&&talkOk()?html`<button class="link" data-live>${t('Practice by voice')}</button>`:''}</div>`}`);
  on('[data-exit]',()=>d.close());
  d.scrollTop=0;
  on('[data-again]',()=>{pairs.length=0;paint()});
  if(done)return;
  const input=d.querySelector('textarea'),status=d.querySelector('[role=status]');
  if(!question)input.value=goal;
  on('[data-live]',()=>{if(mic)return;goal=input.value.trim();startLive()});
  async function next(finish){
   if(mic||input.disabled)return;
   const answer=input.value.trim();
   if(question&&!answer&&(!finish||!pairs.length)){input.focus();return}
   stop();
   const history=question&&answer?[...pairs,{question,answer}]:pairs;
   if(!question)goal=answer;
   const controls=d.querySelectorAll('textarea,button:not([data-exit])');
   controls.forEach(b=>b.disabled=true);status.textContent=t('Thinking…');
   try{
    const r=await micPost('meeting_practice',{suggestion_id:id,goal,pairs:history,finish,voice,languages:navigator.languages.slice(0,3)});
    if(!d.open)return;
    if(history!==pairs)pairs.push(history.at(-1));
    question=r.question||'';paint(r);
    if(voice&&question){
     const local=window.speechSynthesis?.getVoices().find(v=>v.localService&&v.lang.slice(0,2)===document.documentElement.lang.slice(0,2));
     if(local){const speech=new SpeechSynthesisUtterance(t('Simulation: {}',question));speech.voice=local;reading=true;speechSynthesis.speak(speech)}}
   }catch{controls.forEach(b=>b.disabled=false);status.textContent=t('Practice couldn’t continue. Try again.')}}
  on('[data-next]',()=>next(false));
  const end=d.querySelector('[data-finish]');
  if(end){end.onclick=()=>next(true);input.oninput=()=>end.hidden=!pairs.length&&!input.value.trim();input.oninput()}
  input.onkeydown=e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();next(false)}};
 }
 paint();d.showModal()}
