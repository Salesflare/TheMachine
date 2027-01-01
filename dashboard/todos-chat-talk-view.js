// A lazy part (dashboard_parts.LAZY 'talk'): what draws a Talk session (its bar and Talk's view). A session only runs
// once 'talk' is in (todos-chat-talk-live.js), so todos-chat-talk.js calls these only while one is open.
function talkDraftHtml(s,went){const a=s.status==='prepared'?(s.next_actions||[]).find(a=>a.revision&&a.state?.status!=='sent'&&!(went&&sendBusy(a.state))&&(SENDS.includes(a.kind)&&a.body||a.kind==='doc_write')):0;if(!a)return '';
 if(a.kind==='doc_write')return html`<div class="chat-draft current"><span hidden data-smart="${a.revision}"></span><div class="chat-draft-head"><span>${docHead(a)}</span></div><div class="chat-clamp dw">${docWriteHtml(a)}</div></div>`;
 const to=a.to_name||[].concat(a.to||[]).join(', '),mail=a.kind==='email',rest=[...['cc','bcc'].filter(k=>a[k]?.length).map(k=>t(k==='cc'?'Cc':'Bcc')+': '+a[k].join(', ')),...(a.attachments||[]).map(f=>f.name)];  // all of what goes out, or it doesn't count as seen
 return html`<div class="chat-draft current"><span hidden data-smart="${a.revision}"></span>${to?html`<div class="chat-draft-head"><span>${t('To: {}',to)}</span></div>`:''}${a.subject&&!a.reply&&!/^re:/i.test(a.subject)?html`<div class="chat-draft-subject">${a.subject}</div>`:''}${rest.length?html`<div class="talk-about-rest" translate="no">${rest.map(x=>html`<div>${x}</div>`)}</div>`:''}<div class="chat-clamp${mail?html` mail-text`:''}">${mail?mailHtml(a.body):chatMarkdown(a.body)}</div></div>`}
// Once its send went out (or didn't), Talk's card says so instead of showing the draft: "Sent to Sam · 11:42"
function talkSentHtml(v,s){const sent=(s.next_actions||[]).find(a=>a.state?.status==='sent'),d=v?.done?.[s.id]||(sent?{state:'sent',at:sent.state.sent_at,to:sent.to_name||[].concat(sent.to||[]).join(', '),kind:sent.kind}:null);if(!d)return '';
 if(d.state==='sent'){const time=d.at?fmtHM(d.at):'';return html`<p class="talk-about-sent" role="status">${d.kind&&!SENDS.includes(d.kind)?t('Done')+(time?' · '+time:''):d.to&&time?t('Sent to {} · {}',d.to,time):time?t('Sent at {}',time):d.to?t('Sent to {}',d.to):t('Sent')}</p>`}
 return html`<p class="talk-about-sent failed" role="alert">${t('Didn’t go out.')}${d.why?' '+d.why:''}</p>`}
const talkCanDo=a=>a.revision&&!sendBusy(a.state)&&!['done','sent'].includes(a.state?.status);
// A result's text in a line or two: its words without the marks a longer view draws (**bold**, headings, lists, links). An
// underscore or star inside a name, an address or a number stays.
const talkPlain=text=>codeText(text).replace(/!?\[([^\]\n]*)\]\([^)\s]*\)/g,'$1').replace(/^\s{0,3}(?:#{1,6}|>)\s+/gm,'').replace(/^\s*[-*•]\s+/gm,'')
 .replace(/\*\*(?=\S)([^*\n]+?)\*\*/g,'$1').replace(/(^|[^\p{L}\p{N}_*])([*_]{1,2})(?=\S)([^*_\n]+?)\2(?![\p{L}\p{N}_*])/gu,'$1$3').replace(/\*\*/g,'');
// What the to-do is about, in two lines, and what its next steps do when there is no draft to show
function talkWhatHtml(s){const steps=s.status==='prepared'?taskActions(s).filter(a=>['calendar','linear','finish'].includes(a.kind)&&talkCanDo(a)):[],body=talkPlain(bodyAfterTitle(s.title,s.body||'')).replace(/\s+/g,' ').trim();
 return html`${body?html`<p class="talk-about-what" translate="no">${body}</p>`:''}${steps.length&&!talkDraftHtml(s)?html`<ul class="talk-about-steps" translate="no">${steps.slice(0,3).map(a=>html`<li>${(a.kind==='finish'?talkPlain(draftText(a)):draftText(a)).split('\n').filter(Boolean).slice(0,2).join(' · ')}</li>`)}${steps.length>3?html`<li>${t('+{} more',steps.length-3)}</li>`:''}</ul>`:''}`}
// The to-do's own button for its next step, as on the to-do: what the voice can't do is one tap away
function talkStepHtml(s){const a=s.status==='prepared'?taskActions(s).find(a=>talkCanDo(a)&&a.kind!=='open'&&(a.kind!=='handoff'||canHandoff(s))&&(a.kind!=='calendar'||!calGoing(s))):0;if(!a)return '';
 return html`<div class="talk-about-step">${a.kind==='handoff'?html`<button type="button" class="primary" data-fleet-handoff="${s.id}">${a.label||t('Hand off')}</button>`:html`<button type="button" class="primary" data-id="${s.id}" data-smart="${a.revision}">${sendLabel(a,s)||t(a.kind==='prepare'?'Prepare next step':'Review and send')}</button>`}</div>`}
function talkViewPaint(){if(state?.main_chat){self.mcVoice?.();return}const sec=$('#talk-view');if(!sec||sec.hidden)return;const v=talk,live=!!v?.main;
 if(!sec.firstElementChild)setHTML(sec,html`<div class="talk-head"><h2></h2></div><div class="talk-about-slot"></div><div class="chat-log talk-log" aria-live="polite"></div><div class="talk-foot"><div class="talk-again"></div></div>`);
 sec.querySelector('h2').textContent=t('Talk');
 // Ended: where the bar was, "Talk ended." and Start again
 const again=live?'':html`<p class="talk-mark">${t('Talk ended.')}</p>${talkOk()?html`<button type="button" class="talk-again-btn" data-talk-main>${t('Start again')}</button>`:''}`,ag=sec.querySelector('.talk-again');if(ag.innerHTML!==String(again))setHTML(ag,again);ag.hidden=live;
 const s=live&&v.sid?state.suggestions?.find(x=>x.id===v.sid)||(v.done?.[v.sid]?{id:v.sid,title:v.done[v.sid].title}:v.title?.id===v.sid?v.title:null):null;
 const about=s?html`<div class="talk-about" data-about="${s.id}"><div class="talk-about-top"><span>${t('Talking about')}</span><a href="#chat=${s.id}">${t('Open the chat')}</a></div><h3 translate="no">${s.title}</h3>${talkWhatHtml(s)}${talkSentHtml(v,s)}${talkDraftHtml(s,v.done?.[s.id]?.state==='sent')}${talkStepHtml(s)}</div>`:'';
 // At the end of the transcript, it stays there when the card changes (a draft that became "Sent to…" is much shorter)
 const slot=sec.querySelector('.talk-about-slot'),log=sec.querySelector('.talk-log');
 // The newest line stays in view as lines come and the card changes, unless the owner scrolled up to read back
 if(slot.dataset.k!==String(about)){const end=talkAtEnd(log);slot.dataset.k=about;setHTML(slot,about);const c=slot.querySelector('.chat-clamp');if(c){c.scrollTop=0;c.addEventListener('scroll',()=>{c._end=c.scrollTop>0&&c.scrollHeight-c.scrollTop-c.clientHeight<=2;talkMore(c)},{passive:true});new ResizeObserver(()=>talkMore(c)).observe(c)}requestAnimationFrame(()=>talkMore(c));if(end)log.scrollTop=log.scrollHeight}
 const key=talkLog.length+'|'+(v?.shown||0)+'|'+live+(v?.state==='error');if(log.dataset.k===key)return;const end=!log.dataset.k||talkAtEnd(log);log.dataset.k=key;
 setHTML(log,html`${talkLog.map(x=>x.record?talkRecordHtml(x.record):x.made?html`<p class="talk-mark talk-made">${t('Added a to-do: {}',x.title)}</p>`:!x.text?'':html`<div class="chat-msg ${x.role==='user'?'you':'machine'}"><div class="bubble" translate="no">${x.text}</div></div>`)}${!talkLog.length&&live&&v.state!=='error'?html`<p class="talk-mark">${t('Say something to start.')}</p>`:''}`);
 if(end)log.scrollTop=log.scrollHeight}
// The bar sits above the chat's message box; Talk's own floats at the bottom of the page when no chat is open
const talkDoes=x=>(x.items||[]).some(i=>i.kind&&!SENDS.includes(i.kind));  // more than messages: events, a last step
// Who Talk's yes sends to, on its Undo bar: "Sending to Sam in 10 s", then "Sent to Sam"; several, "Sending 3 emails in 10 s"
function talkSendingText(x,wait){const items=x.items||[],n=items.length;if(talkDoes(x))return wait==null?t('Done'):t('Doing it in {} s',wait);const mail=items.every(i=>i.kind==='email'),to=n===1?String(items[0].to||''):'';
 if(wait==null){const time=n===1&&x.results?.[0]?.at?fmtHM(x.results[0].at):'';
  return n>1?t(mail?'Sent {} emails':'Sent {} messages',n):to&&time?t('Sent to {} · {}',to,time):to?t('Sent to {}',to):time?t('Sent at {}',time):t('Sent')}
 return (n>1?t(mail?'Sending {} emails in {} s':'Sending {} messages in {} s',n,wait):to?t('Sending to {} in {} s',to,wait):t('Sending in {} s',wait)).replace(/(\S+) (\d+) s\b/,'$1\u00a0$2\u00a0s')}
// A send by voice after its Undo window: followed in the Machine's outbox (send_status) until it went out or didn't,
// then the bar and Talk's card say so, and the voice is told once ("Sent."). Never a guess from the clock.
const TALK_SETTLED=['sent','failed','blocked','canceled','none'];
async function talkSentWatch(v,x){if(x.watching)return;x.watching=true;
 for(let n=0;n<80&&talk===v&&!x.undone;n++){
  const out=await Promise.all(x.items.map(i=>micPost('talk_tool',{id:v.id,name:'send_status',args:{id:i.suggestion_id,approval_id:i.approval_id}}).then(r=>r.output||{}).catch(()=>({}))));
  if(talk!==v||x.undone)return;
  if(out.every(o=>TALK_SETTLED.includes(o.state))){x.results=out;x.settledAt=Date.now();
   for(const [k,i] of x.items.entries())(v.done||={})[i.suggestion_id]={...out[k],title:String(state.suggestions?.find(s=>s.id===i.suggestion_id)?.title||v.done?.[i.suggestion_id]?.title||'')};
   const bad=out.filter(o=>o.state!=='sent'),what=x.items.map(i=>i.to).filter(Boolean).join(', ')||'the draft';
   const note=(bad.length?v.notes.not_sent:x.items.every(i=>SENDS.includes(i.kind))&&v.notes.sent||v.notes.did||v.notes.sent)||'';   // the voice's words come from machine/talk_live.py
   if(note)talkTell(v,note.replace('{what}',what).replace('{at}',out[0].time||'').replace('{why}',bad.map(o=>o.why||o.say||'').join(' ').trim()),bad.length?'not_sent':'sent',x.items[0]?.suggestion_id);
   talkPaint();talkViewPaint();refresh().catch(()=>{});if(chatOpen())chatPoll();return}
  await new Promise(ok=>setTimeout(ok,n<10?1000:3000))}
 x.watching=false}
function talkPaint(){const v=talk;if(!v)return;const box=v.main&&talkViewOn()?$(state?.main_chat?'#main-chat .chat-compose':'#talk-view .talk-foot'):document.querySelector('#suggestions .chat-compose');
 if(!box&&!v.main&&!v.wear){talkEnd();return}
 let host=box,bar=box?.querySelector(':scope>.talk');
 if(!box){host=$('#talk-dock');if(!host){host=document.createElement('div');host.id='talk-dock';document.body.append(host)}bar=host.querySelector('.talk')}
 document.querySelectorAll('.talk').forEach(x=>{if(x!==bar&&!x.closest('#settings'))x.remove()});if(box)$('#talk-dock')?.remove();
 if(!bar){bar=document.createElement('div');bar.className='talk';if(box)box.insertBefore(bar,box.querySelector('.chat-box'));else host.append(bar)}
 if(!box&&!host.dataset.ro){host.dataset.ro=1;new ResizeObserver(()=>document.body.style.setProperty('--talk-dock-h',host.offsetHeight+'px')).observe(host)}
 const key=v.state+'|'+v.muted+'|'+(v.error||'')+'|'+(v.setup?.step||'');
 if(bar.dataset.k!==key){bar.dataset.k=key;
  setHTML(bar,v.state==='error'?html`<div class="talk-bar talk-err${v.ask||v.setup?html` talk-ask`:''}" role="alert"><span class="grow">${v.error}</span>${v.setup?codexButton(v.setup):''}${v.ask?html`<button type="button" class="primary talk-here" data-talk-ok>${t('Start talking')}</button>`:''}${v.settings?SETTINGS_BTN('talk-end'):''}${v.other?html`<button type="button" class="primary talk-here" data-talk-here>${t('End it and start here')}</button>`:''}${v.again?html`<button type="button" class="primary talk-here" data-talk-again>${t('Try again')}</button>`:''}<button type="button" class="talk-end" data-talk-close>${t('Close')}</button></div>`
   :html`<div class="talk-bar" role="status"><span class="talk-live"><i class="talk-dot${v.state==='live'?'':html` wait`}" aria-hidden="true"></i><strong>${t(v.state==='live'?'Live':'Connecting…')}</strong><span class="talk-time"></span></span><span class="talk-hint"></span><button type="button" class="talk-mute" data-talk-mute aria-pressed="${v.muted}"${v.state==='live'?'':html` disabled`}>${t(v.muted?'Unmute':'Mute')}</button><button type="button" class="talk-end" data-talk-end>${t('End (a button)')}</button></div>${v.per_use?html`<small class="talk-cost">${t('OpenAI charges your API key per minute of talk.')}</small>`:''}`)}
 talkStepPaint();if(v.state==='error'){v.wear?.sync?.(v);return}
 const left=v.limit-v.secs,near=v.state==='live'&&left<=v.limit-v.warn;
 bar.querySelector('.talk-time').textContent=near?t('{} left',micClock(Math.max(0,Math.ceil(left)))):v.state==='live'?micClock(v.secs):'';
 bar.querySelector('.talk-hint').textContent=v.muted?t('Muted'):v.state==='live'&&talkAsking(v)?t(v.does?'Say yes to do it.':'Say yes to send it.'):'';
 // A send by voice waits UNDO_SECONDS with Undo here (tap, or say "undo"), then says Sent for a moment
 const x=v.sent,wait=x?Math.ceil((x.until-Date.now())/1000):0,ok=x?.results?.every(o=>o.state==='sent'),
  kind=x?.undoing?'canceling':x&&Date.now()-x.lateAt<4000?'late':x&&!x.undone&&wait>0?'undo':x&&!x.undone&&!x.results?'going':x?.results&&Date.now()-x.settledAt<6000?(ok?'sent':'failed'):x?.undone&&(wait>-3||Date.now()-x.undoneAt<4000)?'undone':'';
 if(kind==='going'||kind==='late')talkSentWatch(v,x);
 let u=bar.querySelector('.talk-undo');if(!u){u=document.createElement('div');u.className='talk-undo';bar.querySelector('.talk-bar')?.after(u)}
 if(u.dataset.kind!==kind){u.dataset.kind=kind;  // the button stays the same element while the count goes down, so a tap never misses
  setHTML(u,kind==='undo'?html`<span class="talk-sending" role="status"></span><button type="button" class="talk-undo-btn" data-talk-undo>${t('Undo')}</button>`
   :kind==='sent'?html`<span class="talk-sending sent" role="status">${talkSendingText(x)}</span>`:kind==='going'?html`<span class="talk-sending" role="status">${talkDoes(x)?t('Working on it…'):t('Sending…')}</span>`
   :kind==='failed'?html`<span class="talk-sending failed" role="alert">${t('Didn’t go out.')}</span>`:kind==='canceling'?html`<span class="talk-sending" role="status">${t('Canceling…')}</span>`:kind==='late'?html`<span class="talk-sending failed" role="alert">${t('It was already on its way.')}</span>`:kind==='undone'?html`<span class="talk-sending" role="status">${talkDoes(x)?t('Canceled'):t('Canceled. It won’t be sent.')}</span>`:'')}
 if(kind==='undo'){const c=u.querySelector('.talk-sending'),text=talkSendingText(x,wait);if(c.textContent!==text)c.textContent=text}
 u.hidden=!kind;
 bar.querySelector('.talk-live').classList.toggle('near',near);v.wear?.sync?.(v,kind,wait)}
function talkFail(v,msg){if(talk!==v)return;v.state='error';v.error=msg;talkClose(v,1);talk=v;talkPaint();talkViewPaint()}
// A record the voice opened (open_record): a small card in the transcript, opening its own page or the meeting
const TALK_KIND={person:'Person',organization:'Organization',project:'Project',meeting:'Meeting',message:'Message',promise:'Promise'};
function talkRecordHtml(c){const title=(c.title||''),go=c.node?html`<a href="${graphHash(c.node)}">${title}</a>`:c.promise?html`<a href="${promiseHref({id:c.promise})}">${title}</a>`
  :c.event?html`<button type="button" class="talk-record-open" data-talk-event="${String(c.event)}"${c.kind==='meeting'?html` data-meeting`:''}>${title}</button>`:title;
 return html`<div class="talk-record"><span class="talk-record-kind">${t(TALK_KIND[c.kind]||'Message')}</span><strong translate="no">${go}</strong>${c.line?html`<small translate="no">${c.line}</small>`:''}</div>`}
function talkMute(v,on){if(talk!==v||v.state!=='live')return;v.muted=on;v.stream?.getAudioTracks().forEach(x=>{x.enabled=!on});talkMedia(v);talkPaint()}
// ---- Talk's own view: opening it, its size and leaving it
let talkBack='inbox';
function talkGoView(){if(state?.main_chat){location.hash='#chat';return}if(location.hash==='#talk')talkViewShow();else location.hash='#talk'}
function talkViewShow(){const sec=$('#talk-view');if(sec.hidden)talkBack=!$('#settings').hidden?'settings':document.querySelector('nav button.active')?.dataset.tab||'inbox';
 for(const x of document.querySelectorAll('main>section'))x.hidden=x!==sec;
 for(const b of document.querySelectorAll('nav button')){b.classList.remove('active');b.setAttribute('aria-current','false')}
 $('#open-settings')?.setAttribute('aria-current','false');lazyRun('talk',()=>{talkViewPaint();talkPaint()});moodAt(1);talkSide();scrollTo(0,0);talkFit();requestAnimationFrame(talkFit)}
// Talk's view is as tall as the window below the header: the page doesn't scroll, the transcript and the to-do do
function talkFit(){const sec=$('#talk-view');if(!sec||sec.hidden)return;const log=sec.querySelector('.talk-log'),end=!log||talkAtEnd(log);
 const vh=visualViewport?.height||innerHeight,m=getComputedStyle(sec.parentElement),below=(parseFloat(m.paddingBottom)||0)+(parseFloat(m.marginBottom)||0);
 sec.style.setProperty('--talk-h',Math.max(300,Math.floor(vh-(sec.getBoundingClientRect().top+scrollY)))+'px');sec.style.marginBottom=-below+'px';  // the bar at the window's foot, nothing empty under it
 if(log&&end)log.scrollTop=log.scrollHeight;talkMore(sec.querySelector('.talk-about .chat-clamp'))}
const talkAtEnd=el=>el.scrollTop+el.clientHeight>=el.scrollHeight-40;
// The card's draft scrolls inside it: a fade at its bottom while there is more below. Read to its end, it stays there
// when the card gains a row (Send, once the draft was seen). Its text can still lay out later, so the seen tick rechecks it.
const talkMore=c=>{if(!c)return;if(c._end)c.scrollTop=c.scrollHeight;c.classList.toggle('fade-more',c.scrollHeight-c.scrollTop-c.clientHeight>2)};
addEventListener('resize',()=>requestAnimationFrame(talkFit));visualViewport?.addEventListener('resize',()=>requestAnimationFrame(talkFit));
function talkLeave(){if(!talkViewOn())return;if(talkBack==='settings')showSettings();else document.querySelector(`nav [data-tab="${talkBack}"]`)?.click()}
addEventListener('hashchange',e=>{if(location.hash==='#talk'&&state?.main_chat)location.replace('#chat');else if(location.hash==='#talk'){if(talk?.main||talkLog.length)talkViewShow();else history.replaceState(null,'',location.pathname+location.search)}
 else if(/#talk$/.test(e.oldURL)&&!/^#chat=/.test(location.hash))talkLeave()});
// "Open the chat" stays in the page, also when the page's base is another path
document.addEventListener('click',e=>{if(e.target.closest('[data-talk-again]')){talkEnd();talkMain()}});
function talkRecordOpen(e){const b=e.target.closest('[data-talk-event]');if(!b)return false;const title=b.textContent;if('meeting' in b.dataset)openMeeting(b.dataset.talkEvent,title);else openEvent(b.dataset.talkEvent,title);return true}
$('#talk-view')?.addEventListener('click',e=>{if(talkRecordOpen(e))return;
 const a=e.target.closest('a[href^="#chat="]');if(!a||e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();chatGo(a.getAttribute('href').slice(6))});
{const sec=document.getElementById('talk-view');if(sec)new MutationObserver(()=>{talkSide();if(!sec.hidden)return;if(location.hash==='#talk')history.replaceState(null,'',location.pathname+location.search);if(talk)talkPaint()}).observe(sec,{attributes:true,attributeFilter:['hidden']})}
setInterval(()=>talkMore($('#talk-view .talk-about .chat-clamp')),500);
