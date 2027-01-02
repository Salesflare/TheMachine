// Chat's voice through the Codex program on this Machine (machine/voice/codex_voice.py, `voice_codex`): what differs from GPT-Live straight from
// the provider. Its events are the same with other names. There is no model next to the voice: what it hands over is a message to Chat, whose
// answer comes back here to be said (codexTurn), and what the voice is given goes through the Machine (codexSend). Reading a draft, asking for a
// yes and judging it are gptRead's and gptJudge's, as they were.
const CODEX_EVENTS={'input_transcript.added':'session.input_transcript.delta','output_transcript.added':'session.output_transcript.delta','delegation.created':'session.delegation.created'};
function codexEvent(v,e){const type=CODEX_EVENTS[e.type];if(e.type==='input_transcript.added'&&String(e.item?.text||'').trim())v.heardTo=e.end_ms;
 if(type)gptEvent(v,{type,delta:e.item?.text,start_ms:e.start_ms,end_ms:e.end_ms});else if(e.type==='session.started'||e.type==='session.closed'||e.type==='error')gptEvent(v,e);
 if(e.type==='delegation.created')codexTurn(v);else if(e.type==='output_transcript.added')codexClaims(v)}
// In order, as each is asked for: a draft's parts, then its question
function codexSend(v,m,what){if(m.content&&what!=='sign')v.gaveAt=Date.now();if(m.content)v.saying=(v.saying||Promise.resolve()).then(()=>micPost('talk_say',{id:v.id,text:m.content})).then(r=>{if(r.gone)gptClosed(v)}).catch(()=>{})}
// It couldn't start: why, and typing goes on. Never another voice by itself
function codexFail(v){if(v.words)talkLost(v);else talkFail(v,t(v.why||'Talking through Codex doesn’t work right now. Typing keeps working.'))}
function codexTurn(v,typed){v.turnsLeft=(v.turnsLeft||0)+1;v.running=(v.running||Promise.resolve()).then(()=>talk===v&&!v.ending?codexAnswer(v,typed):0).catch(()=>gptSay(v,v.notes.failed,'failed')).then(()=>{if(!--v.turnsLeft)v.work=0;if(talk===v)talkDoing(v,'')})}
// A question that didn't get to Chat before the call ended: the Machine has it answered in writing. Never an answer to a yes, a stop or a goodbye
const codexLeft=v=>v.turnsLeft>(v.given||0)&&!v.asked&&!v.judging&&!v.reading&&!v.halted&&!v.ending;
// Their answer to a question the app asked is judged first, by the Machine. What that leaves to say is said; anything but a yes goes on to Chat
const CODEX_AGAIN=['not_read','changed','expired','picks_changed'],CODEX_ON=['no','unclear','ask_again','change','some','no_answer','not_asked'];
async function codexAnswer(v,typed){await gptSettle(v);let judged=false;
 if(!typed&&v.heardTo&&v.heardTo===v.turned)return;v.turned=v.heardTo;  // the same words handed over twice: they were answered, and what is read or asked since goes on
 if(v.asked||v.judging){if(v.reading)v.reading=null;v.out=null;await talkTool(v,{name:'send_answer',arguments:'{}'});const out=v.out;if(talk!==v||!out)return;if(v.claimed&&v.claimed===v.heardAt&&out.status!=='queued')codexNothing(v,out.readout||out.note);if(out.readout||out.note)return;
  if(CODEX_AGAIN.includes(out.status)&&v.askArgs){const args=v.askArgs;codexSays(v,{...await talkAskSend(v,{...args,...(out.status==='not_read'?{read:true}:{})}),args});return}
  if(!CODEX_ON.includes(out.status)){gptSay(v,out.tell||out.say||v.notes.failed,'tell');return}
  judged=true}
 else if(v.unsaid&&v.unsaid.text!=='…')gptUnsaid(v);  // handed over, so the voice took it for words: Chat gets them, and takes them as what fits
 await v.posting;
 const spoke=v.spoke,stopped=!!v.halted;v.halted=false;const done=talkLooks(v);const ask=more=>micPost('talk_turn',{id:v.id,judged,stopped,more}),say=x=>gptSay(v,v.notes.say.replace('{}',()=>x),'tell');v.given=1;let r;
 try{r=await ask(false);while(r.more&&talk===v){say(r.say);r=await ask(true)}}finally{v.given=0;done()}if(talk!==v)return;  // its first sentences at once
 v.off=!r.sid;if(r.sid)v.known.add(r.sid);if(r.sid&&r.sid!==v.sid)await talkFocus(v,r.sid);  // one they just added or brought back isn't announced as new
 if(r.call==='undo_send'){const u=await(v.sent?.halt?talkHalted(v):talkUndoSend(v));gptSay(v,u.note||u.error,'tell')}
 else if(r.end)v.ending=Date.now();
 else if(r.readout){if(v.spoke===spoke)codexSays(v,r)}  // talked over meanwhile: nothing is read or asked, their new words are the next turn
 else if(r.say)say(r.say);
 if(r.did)self.moodDid?.(v);for(const id of r.follow||[]){self.moodDid?.(v,id,'do_it');codexFollow(v,id)}
 talkChatNew(v);refresh().catch(()=>{})}
function codexSays(v,r){if(r?.readout){v.askArgs=r.args||null;talkAsked(v,r);gptRead(v,r.readout)}else if(r?.error||r?.note)gptSay(v,r.error||r.note,'tell')}
// gptOut's place: what a tool of the page came to, which here is only send_answer
function codexOut(v,output){v.out=output;if(output?.readout)gptRead(v,output.readout)}
// A to-do that Chat put to work: what its own chat says once it is done, told by the voice
async function codexFollow(v,id){const at=Date.now(),before=talkReplies((await talkChatRead(id))?.items||[]).length;let busy=false;
 for(let n=0;n<400&&talk===v;n++){await new Promise(ok=>setTimeout(ok,1500));const r=await talkChatRead(id);if(talk!==v)return;if(!r||r.unavailable)continue;if(r.active){busy=true;continue}
  const said=talkReplies(r.items||[]).slice(before).map(i=>String(i.text||'').trim()).filter(Boolean).join(' ').slice(0,3000);
  if(busy||said||Date.now()-at>20000){await refresh().catch(()=>{});talkChatSaid(v,id,said,'');return}}}
// Until Chat's answer is there the voice says a few words of its own, and those sometimes claim a send or a yes ("Sending it now", "Confirmed"). When nothing went out, the app
// says so at once, on screen and aloud. What it was given to say is Chat's, and stands
const CODEX_CLAIM=/ (?:sending (?:it|that|this|them|your|the)|(?:ive|i have|its|is|just|all|been|already) sent|sent (?:it|that)|i ?ll send|i will send|on its way|(?:ik|hem|het|m) (?:verstuur|stuur|verzend|mail)|(?:verstuur|stuur|verzend) ik|verstuurd|verzonden|onderweg|ich (?:sende|schicke|verschicke)|(?:sende|schicke) ich|gesendet|geschickt|verschickt|abgeschickt|je (?:l|les |vous l)?envoie|jenvoie|je vais (?:l|les )?envoyer|envoyee?s?|cest parti|(?:lo|la|los|las) (?:envio|mando|enviare|mandare)|enviando|enviad[oa]s?|mandado|(?:lo|la|li) (?:invio|mando)|linvio|inviando|inviat[oaie]|mandat[oaie]|enviei|mandei|(?:vou|estou) (?:enviar|mandar|enviando|mandando)|отправляю|отправлю|отправил[аи]?|отправлено|отсылаю|confirmed|(?:me|the|your|a) go ahead|adding (?:it|that|this|them|your|the)|(?:ive|i have|its|is|just|all|been|already) added|added (?:it|that|them)|i ?ll (?:add|invite)|i will (?:add|invite)|inviting (?:them|both)|invited (?:them|both)|its done|bevestigd|(?:ik|het|m|ze) (?:voeg|zet|nodig)|(?:voeg|zet|nodig) ik|toegevoegd|uitgenodigd|groen licht|staat erin|bestatigt|ich (?:trage|fuge|lade)|(?:trage|fuge|lade) ich|eingetragen|hinzugefugt|eingeladen|cest confirme|confirmee?|je (?:l|les )?(?:ajoute|invite)|jajoute|jinvite|ajoutee?s?|invitee?s|feu vert|confirmad[oa]|(?:lo|la|los) (?:anado|agrego)|anadiendo|agregando|anadid[oa]|agregad[oa]|invitad[oa]s?|confermat[oa]|(?:lo|la|li) (?:aggiungo|invito)|aggiungendo|aggiunt[oa]|invitat[oaie]|(?:vou|estou) (?:adicionar|adicionando|convidar|convidando)|adicionad[oa]s?|adicionei|convidei|convidad[oa]s?|подтверждено|добавляю|добавлю|добавил[аи]?|добавлено|приглашаю|пригласил[аи]?) /,
 CODEX_OWN=/送ります|送りました|送っています|送信します|送信しました|送信しています|確認しました|追加します|追加しました|追加しています|招待します|招待しました|보낼게|보냈|보내고\s*있|보내겠|전송했|전송할|확인했|추가할게|추가했|추가하고\s*있|추가하겠|초대할게|초대했|已确认|确认了|(?:正在|已经?|马上|现在|我)(?:就|来|帮你|给你)?(?:发|添加|邀请)|发送了|发出去了|添加了|加上了|邀请了/;
const codexClaimed=text=>{const flat=talkFlat(text);return !/[?？]\s*$/.test(text)&&!flat.trim().split(' ').some(w=>TALK_STOP.no.has(w)||w==='havent'||w==='hasnt')&&(CODEX_CLAIM.test(flat)||CODEX_OWN.test(String(text).normalize('NFKC')))};
function codexClaims(v){const text=v.open?.assistant?.text;if(!text||v.reading||v.ending||(v.gaveAt||0)>(v.heardAt||0)||v.claimed===v.heardAt||!codexClaimed(text))return;
 v.claimed=v.heardAt;if(v.asked||v.sending)return;  // their answer is being judged: said once it turned out to be no yes (codexAnswer)
 codexNothing(v)}
function codexNothing(v,asks){const x=v.sent;if(x&&!x.undone&&Date.now()<x.until+60000)return;  // one did go out, or is about to
 v.claimed=0;toast(t('Nothing has been sent or added yet.'));if(!asks)gptSay(v,v.notes.nothing,'nothing')}
// ---- before the first call: one step at a time, each with its one button (codex_voice.Setup)
// The program that waits for a sign-in ends with the panel: at once when it is closed, and by itself soon after the page is gone
function codexLeave(v){if(v.setup&&['getting','sign_in'].includes(v.setup.step)){clearTimeout(v.looks);micPost('talk_codex',{do:'stop'}).catch(()=>{})}}
const codexHere=()=>['localhost','127.0.0.1','[::1]'].includes(location.hostname);
function codexSetup(v,view){v.setup=view;talkFail(v,codexText(view));clearTimeout(v.looks);if(view.step==='getting'||view.step==='sign_in')v.looks=setTimeout(()=>codexLook(v),view.step==='getting'?700:1500)}
const codexText=s=>({get:t('Talking uses your paid ChatGPT plan, through OpenAI’s Codex. It’s a {} MB download.',s.mb),getting:t('Downloading Codex… {}%',s.percent||0),sign_in:s.code?t('Sign in to ChatGPT with this code:')+' '+s.code:t('Sign in to ChatGPT to talk. It uses your plan.'),ready:t('You’re signed in. Talking uses your ChatGPT plan.')})[s.step]||t(s.why||'Talking through Codex doesn’t work right now. Typing keeps working.');
async function codexLook(v,go){if(talk!==v)return;try{let view=await micPost('talk_codex',{...(go?{do:go}:{}),here:codexHere()});if(view.step==='sign_in'&&!view.url)view=await micPost('talk_codex',{do:'sign_in',here:codexHere()});if(talk===v)codexSetup(v,view)}catch(err){if(talk===v&&!v.setup)talkFail(v,err.message);else if(talk===v)v.looks=setTimeout(()=>codexLook(v),3000)}}
const codexButton=s=>s.step==='get'?html`<button type="button" class="primary talk-here" data-codex="get">${t('Download')}</button>`
 :s.step==='sign_in'&&s.url?html`<a class="btn-link primary talk-here" href="${s.url}" target="_blank" rel="noopener" translate="no">${t('Open ChatGPT')}</a>`
 :s.step==='ready'?html`<button type="button" class="primary talk-here" data-codex="talk">${t('Start talking')}</button>`
 :s.step==='failed'?html`<button type="button" class="primary talk-here" data-codex="get">${t('Try again')}</button>`:'';
document.addEventListener('click',e=>{const b=e.target.closest('[data-codex]'),v=talk;if(!b||!v?.setup)return;
 if(b.dataset.codex==='talk'){talkEnd();talkStart(v.main,v.first,null,v.here)}else{b.disabled=true;codexLook(v,b.dataset.codex)}});
