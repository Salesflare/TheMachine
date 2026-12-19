// One temporary conversation. No chat draft keys, formatting, action links or Talk tools.
function practiceMeeting(id){
 if(talk||mic){toast(t('Stop talking or recording before practice.'),true);return}
 const d=document.createElement('dialog'),pairs=[];
 d.id='practice';d.setAttribute('aria-labelledby','practice-title');document.body.append(d);
 let goal='',question='',voice=false,reading=false;
 const stop=()=>{if(reading)window.speechSynthesis?.cancel();reading=false};
 d.onclose=()=>{stop();if(mic?.input==='practice-input')micCancel();d.remove()};
 d.addEventListener('pointerdown',e=>{if(e.target.closest('[data-mic]')){stop();voice=true}},true);
 function paint(result){
  const done=result&&!question;
  setHTML(d,html`<div class="snooze-heading"><h2 id="practice-title">${done?t('Practice feedback'):t('Practice this meeting')}</h2><button aria-label="Close" data-exit>×</button></div>
   ${done?result.stronger?html`<p class="muted">${t('Your answer: “{}”',result.answer)}</p>
    <p>${result.missed}</p><strong>${t('Try saying')}</strong><p translate="no">${result.stronger}</p>
    <p class="fine muted">${t('From the briefing: “{}”',result.quote)}</p>`:html`<p>${t('There’s nothing specific to suggest from this briefing.')}</p>`
   :html`<p class="fine muted">${question?t('Simulation · Question {} of 3',pairs.length+1):t('Simulation only. Nothing here counts as an action or a promise. Close to discard.')}</p>
    ${question?html`<p translate="no">${question}</p>`:''}
    <div class="change-editor"><label for="practice-input">${question?t('Your answer'):t('What do you want to achieve? (optional)')}</label>
    <div class="mic-wrap"><textarea id="practice-input" maxlength="${question?1200:300}" rows="3" autocomplete="off"></textarea>${micBtn()}</div></div>
    <p role="status"></p><div class="actions"><button class="primary" data-next>${!question?t('Start practice'):pairs.length===2?t('Get feedback'):t('Answer')}</button>
    ${question&&pairs.length<2?html`<button class="ghost" data-finish>${t('Get feedback')}</button>`:''}</div>`}`);
  d.querySelector('[data-exit]').onclick=()=>d.close();
  d.scrollTop=0;
  if(done)return;
  const input=d.querySelector('textarea'),status=d.querySelector('[role=status]');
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
     if(local){const speech=new SpeechSynthesisUtterance(t('Simulation: {}',question));speech.voice=local;reading=true;window.speechSynthesis.speak(speech)}}
   }catch{controls.forEach(b=>b.disabled=false);status.textContent=t('Practice couldn’t continue. Try again.')}}
  d.querySelector('[data-next]').onclick=()=>next(false);
  const end=d.querySelector('[data-finish]');
  if(end){end.onclick=()=>next(true);input.oninput=()=>end.hidden=!pairs.length&&!input.value.trim();input.oninput()}
  input.onkeydown=e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();next(false)}};
 }
 paint();d.showModal()}
