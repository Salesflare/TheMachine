// A lazy part (dashboard_parts.LAZY 'mainchat'): Chat (#chat, machine/app/main_chat.py), the one ongoing conversation. It looks like a
// to-do's chat; a to-do shows in it as a small card with its draft and its own button, the full one only where it came up last.
const mc={d:null,older:[],more:null,mine:[],files:[],timer:0,fails:0,back:'inbox',draft:'',key:'',held:''};
// Its row in the menu, its place in the page and its mark for the page's layout come with this part, so the page's first load has none of it
$('#talk-view').before(Object.assign(document.createElement('section'),{id:'main-chat',hidden:true,ariaLabel:t('Chat')}));
$('#side-talk').after(htmlNodes(html`<a class="side-new side-talk mc-side" id="side-mchat" href="#chat" hidden title="${t('Chat')}">${raw(CHAT_ICON)}<span>${t('Chat')}</span></a>`));
PAGE_MARKS.find(m=>m[0]==='m-chat')[1]+=',#main-chat:not([hidden])';
const mcEl=q=>document.querySelector('#main-chat '+q),mcOn=()=>!$('#main-chat').hidden;
const mcAsks=()=>[t('What should I do next?'),t('What did I promise this week?'),t('Who’s still waiting for me?')];
function mcShow(){const sec=$('#main-chat');if(!sec.hidden)return;
 mc.back=!$('#settings').hidden?'settings':document.querySelector('nav button.active')?.dataset.tab||'inbox';
 if(!sec.firstElementChild){mcDraw(sec);mc.robot=mcEl('.mc-robot');mcKeepEnd(mcEl('#mc-log'));lazyPart('atwork').catch(()=>{});localCache.read('main-chat').then(k=>{if(k&&!mc.d){mc.d=k.value;mcPaint(true)}})}
 for(const x of document.querySelectorAll('main>section'))x.hidden=x!==sec;
 for(const b of document.querySelectorAll('nav button')){b.classList.remove('active');b.setAttribute('aria-current','false')}
 $('#open-settings')?.setAttribute('aria-current','false');$('#side-mchat').setAttribute('aria-current','page');mcMark(true);pageMarks();mcPaint(true);mcPoll();
 if(matchMedia('(pointer:fine)').matches)mcEl('#mc-input').focus({preventScroll:true})}
// At its end the thread stays there when the bar, the robot or the keyboard take room
function mcKeepEnd(l){let was=0;mc.end=true;l.addEventListener('scroll',()=>{if(l.clientHeight===was)mc.end=l.scrollTop+was>=l.scrollHeight-40},{passive:true});new ResizeObserver(()=>{was=l.clientHeight;if(mc.end)l.scrollTop=l.scrollHeight}).observe(l)}
// Show me, where he raised his hand (machine/delivery/hand.py): the chat, at what that to-do came back with, and its card under it
async function mcHand(id){try{const r=await sharePost('main_chat_show',{id});mc.to=r.line;mc.top=1;refresh().then(()=>{if(mcEl(`#mc-log [data-line="${r.line}"]`)){mc.top=1;mcTo(r.line)}},()=>{})}catch(e){errCaught(e);toast(e.message,true)}if(mcOn())await mcPoll();else mcShow()}
// From a to-do, to where it was talked about: read back to that line, once
async function mcTo(id){mc.to=0;mc.pick=id;const row=()=>mcEl(`#mc-log [data-line="${id}"]`);
 if(!row()&&mc.d){const r=await sharePost('main_chat_view',{before:(mc.older[0]||mc.d.lines[0])?.id,until:id});mc.older=[...r.lines,...mc.older];mc.more=r.older;Object.assign(mc.d.todos,r.todos);mc.grew=1}
 if(mc.top)mc.pick=0;mcPaint();mc.end=false;row()?.scrollIntoView({block:mc.top?'start':'center'});mc.top=0}
document.addEventListener('click',e=>{const a=e.target.closest('[data-mc-line]');if(a)mc.to=+a.dataset.mcLine});
PAGE_MARKS.push(['m-mchat','.mc-on']);  // the app's own top bar stays over this chat
const mcMark=on=>{$('#main-chat').parentNode.classList.toggle('mc-on',on);$('#side-mchat').classList.toggle('mc-here',on);pageMarks()};
function mcDraw(sec){setHTML(sec,html`<div class="chat-layout mc-page" role="region" aria-label="${t('Chat')}"><div class="chat-main">
 <div class="chat-log" id="mc-log" aria-live="polite"><div class="mc-robot chat-prep"><div><img src="brand/avatar.png" data-look="brand/avatar.png" data-hand="brand/avatar.png" alt=""><ul class="steps"><li></li></ul><p class="note"></p></div></div></div>
 <div class="chat-compose"><div class="chat-picks" id="mc-picks" hidden></div><p class="chat-drop-hint">${t('Drop to add to your message')}</p><div class="chat-tray" id="mc-tray" hidden></div><div class="chat-box"><button type="button" class="chat-attach" data-mc-attach aria-label="${t('Add files')}" title="${t('Add files')}">${state.chat_sticker_pick?PLUS:attachIco}</button><input type="file" id="mc-file" multiple hidden accept="${CHAT_ACCEPT}"><textarea id="mc-input" spellcheck="true" autocapitalize="sentences" rows="1" aria-label="${t('Message')}" placeholder="${t('Type or talk')}" enterkeyhint="send"></textarea><div class="chat-tools"><span class="grow"></span>${micBtn()}<button type="button" class="chat-mic chat-talk" data-talk-main aria-label="${t('Talk live')}" title="${t('Talk live')}" hidden>${WAVE}</button><button type="button" class="chat-send chat-stop" data-mc-stop aria-label="${t('Stop')}" title="${t('Stop')}" hidden>${STOP}</button><button type="button" class="chat-send" data-mc-send aria-label="${t('Send')}" title="${t('Send')}" disabled>${SEND}</button></div></div></div></div></div>`)}
// ---- the thread
// What changed, with only the to-do's name in it as a link
const mcEvent=l=>{const n=!l.undone&&mc.d.todos?.[l.todo]?.title,i=n?l.text.indexOf(n):-1;return i<0?l.text:html`${l.text.slice(0,i)}<a class="learn-link" href="#chat=${l.todo}" translate="no">${n}</a>${l.text.slice(i+n.length)}`};
const mcTodo=id=>state.suggestions?.find(s=>s.id===id);
// The robot at the end of the thread: one element all along, changed in place, so his moves go on while lines come above him. At rest he blinks and
// now and then hops, tilts or rocks (shell-touch.js); at work he has his step, and its seconds once it takes longer
function mcRobot(){const r=mc.robot.firstChild,[,ul,note]=r.children,li=ul.firstChild,w=mc.waits?mc.d.thinking||{}:mc.d?.working,said=w?w.title||t(mc.waits?'Thinking…':'Preparing…'):'';
 if(mc.on!==!!w){mc.on=!!w;r.className=w?'prep-main':''}li.dataset.look=w?.look||'think';if(mc.said!==said)li.textContent=mc.said=said;note.textContent=w&&Date.now()-new Date(w.at)>5e3?elapsed(w.at):''}
function mcCard(id,last){const s=mcTodo(id),was=mc.d.todos?.[id];if(!s&&!was)return '';
 const head=html`<div class="chat-result-head"><a class="chat-result-title mc-open" href="#chat=${id}" translate="no">${s?.title||was.title}</a>${!s||closed(s)?html`<span class="mc-done">${t('Done')}</span>`:''}</div>`;
 if(!last||!s||closed(s))return html`<div class="chat-result earlier">${head}</div>`;
 const p=chatParts(s),sends=chatSends(s),on=sends.length&&chatSendOn(),a=!sends.length&&s.status==='prepared'&&(s.next_actions||[]).find(x=>x.revision&&SENDS.includes(x.kind)&&(x.body||x.message));
 return html`<div class="chat-result current" data-about="${id}">${head}${a?mcDraft(a):''}${!sends.length&&s.status==='prepared'&&talk?calSteps(s).map(x=>html`<div class="mc-step" data-step-rev="${x.revision}" translate="no">${stepLines(x)}</div>`):''}${on?sends.map(x=>chatSendLine({kind:x.a.kind,to:[].concat(x.a.to_name||x.a.to||[])},x)):''}${!sends.length&&p.lead?html`<div class="chat-card-send mc-btns">${p.lead}${a?html`<button type="button" class="ghost" data-mc-edit="${a.revision}" data-id="${id}">${t('Edit')}</button>`:''}</div>`:''}</div>`}
// Rows they can change (main-chat-rows.js) are drawn into their place by rwPaint, where they came up last; earlier only their name
function mcPart(p,last){if(!last)return html`<div class="chat-result earlier"><span class="chat-result-title" translate="no">${p.name}</span></div>`;(mc.parts??={})[p.id]=p;if(!self.rwPaint)lazyPart('parts').then(()=>mcPaint(),()=>{});return html`<div data-rw="${p.id}"></div>`}
// Everything that goes out is on it: a yes is only for a draft that showed whole (draftSeenBoxes)
function mcDraft(a){const to=a.to_name||[].concat(a.to||[]).join(', '),rest=[...['cc','bcc'].filter(k=>a[k]?.length).map(k=>t(k==='cc'?'Cc':'Bcc')+': '+a[k].join(', ')),...(a.attachments||[]).map(f=>f.name)],mail=a.kind==='email';
 return html`<div class="chat-draft current"><span hidden data-smart="${a.revision}"></span><div class="chat-draft-head"><span translate="no">${[chatVia(a.kind),to].filter(Boolean).join(' · ')}</span></div>${a.subject&&!a.reply&&!/^re:/i.test(a.subject)?html`<div class="chat-draft-subject" translate="no">${a.subject}</div>`:''}${rest.map(x=>html`<div class="mc-files" translate="no">${x}</div>`)}<div class="${mail?'mail-text':'say'}" translate="no">${mail?mailHtml(a.body):chatMarkdown(a.body||a.message)}</div></div>`}
const MC_PLACES={telegram:'Telegram',slack:'Slack'};
// A sticker (machine/stickers.py): the robot's own as its picture; one of theirs from another pack in Telegram is its emoji, large
const mcSticker=(l,s=l.sticker)=>s.file?html`<img class="mc-sticker" src="brand/${s.file}" alt="${s.name}" width="120" height="120" decoding="async">`:html`<div class="mc-emoji" translate="no">${l.text}</div>`;
// What is being said aloud now, before the Machine has it as a line (todos-chat-talk-gpt.js, gptShow); one deleted since stays away
function mcAloud(known){const out={};for(const x of talkLog){if(!x.ident||!x.text)continue;if(known.has(x.ident))x.kept=true;else if(x.kept)continue;out[x.ident]={ident:x.ident,at:mcNow(x.at),who:x.role==='user'?'owner':'machine',text:x.text}}return out}
// A person, meeting or message the voice opened
const mcRecord=r=>lazyIn('talk')?talkRecordHtml(r):(lazyPart('talk').then(()=>mcPaint(),()=>{}),'');
// Everything stands by when it was said, by the Machine's clock, the same before and after it is kept: what is on the screen never changes places
function mcNow(at=Date.now()){return new Date(at+(mc.skew||0)).toISOString()}
const mcByTime=l=>l.map(x=>[Date.parse(x.at),x]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);
function mcLog(){const d=mc.d;if(!d)return html`<p class="chat-note">${t('Loading…')}</p>`;
 // A line's box, with the reactions, its time, Copy and Delete, is the message viewer's picker (events-react-picker.js)
 if(!self.mcReact)lazyPart('rx').then(()=>mcPaint(),()=>{});const rx=l=>l.id&&self.mcReact?mcReact(l):'';
 const known=new Set(d.lines.map(l=>l.ident)),aloud=mcAloud(known),rows=mcByTime([...mc.older,...d.lines.map(l=>({...l,...aloud[l.ident]})),...[...mc.mine,...Object.values(aloud)].filter(m=>!known.has(m.ident))]),out=[],at={};
 if(!rows.length&&!talk?.main)return html`<div class="mc-hello"><img class="sticker" src="brand/wave.webp" data-look="brand/wave-look.webp" data-hand="brand/wave-hand.webp" alt=""><h3>${state.first_name?t('Hi {}, what are we tackling?',state.first_name):t('Hi, what are we tackling?')}</h3><p>${t('Ask me anything, or tell me what to do. Type it or say it.')}</p></div>`;
 rows.forEach((l,i)=>{for(const id of l.cards||[])at[id]=i;at[l.part?.id]=i});
 if(d.lines.length)out.push(html`<div class="mc-start">${mc.more??d.older?html`<button type="button" data-mc-older>${t('Earlier messages')}</button>`:''}<button type="button" data-mc-clear>${t('Delete this chat')}</button></div>`);
 let day='';
 rows.forEach((l,i)=>{const dd=chatDayOf(Date.parse(l.at));if(dd!==day){day=dd;out.push(html`<div class="chat-day">${t(dd)}</div>`)}
  const on=l.id&&l.id===mc.pick?' picked':'';
  if(l.who==='event')out.push(html`<div class="chat-event">${mcEvent(l)}${l.undone?html` <span class="learned-sep" aria-hidden="true">·</span> ${t('Undone')}`:l.undo?html` <span class="learned-sep" aria-hidden="true">·</span> <button type="button" class="mc-undo" data-mc-undo="${l.id}">${t('Undo')}</button>`:''}</div>`);
  else if(l.who==='owner')out.push(html`<div class="chat-msg you mc-said${on}" data-rx-wrap data-line="${l.id||''}">${MC_PLACES[l.via]?html`<div class="chat-from mc-via"><span><i class="via-ico via-${l.via}" aria-hidden="true"></i>${MC_PLACES[l.via]}</span></div>`:''}${l.sticker?mcSticker(l):html`<div class="bubble">${l.text?html`<div class="say" translate="no">${ownEmo(l,chatMarkdown(l.text),1)}</div>`:''}${(l.files||[]).map(f=>html`<div class="mc-files" translate="no">${f}</div>`)}</div>`}${rx(l)}</div>`);
  else{if(l.text)out.push(html`<div class="chat-msg machine mc-said${on}${rows[i-1]?.ident==='sticker-'+l.ident?.slice(7)?' mc-with':''}" data-rx-wrap data-line="${l.id||''}">${l.sticker?mcSticker(l):html`<div class="bubble" translate="no">${ownEmo(l,chatMarkdown(l.text),1)}</div>`}${rx(l)}</div>`);if(l.record)out.push(mcRecord(l.record));for(const id of l.cards||[])out.push(mcCard(id,at[id]===i))}
  if(l.part)out.push(mcPart(l.part,at[l.part.id]===i));
  if(l.connect){if(self.acHtml)out.push(acHtml(l.connect));else lazyPart('parts').then(()=>mcPaint(),()=>{})}});
 // The answer so far, while the rest of it is made
 if(d.thinking?.words)out.push(html`<div class="chat-msg machine mc-said"><div class="bubble" translate="no">${chatMarkdown(d.thinking.words)}</div></div>`);
 // A typed yes while it asks for a spoken one: it stays in the box, and here is why
 if(mc.aloud&&talk?.main&&(talkAsking(talk)||talk.reading||talk.judging))out.push(html`<div class="chat-event">${t('Say yes out loud, or press the button on the draft.')}</div>`);
 mc.waits=d.thinking||mc.mine.some(m=>!m.off&&!known.has(m.ident));
 return html`${out}`}
function mcPaint(end){const log=mcEl('#mc-log');if(!log)return;const at=end||log.scrollTop+log.clientHeight>=log.scrollHeight-40,top=log.scrollTop,h=log.scrollHeight,grew=mc.grew;mc.grew=0;
 chatPatch({childNodes:[...log.childNodes].slice(0,-1),append:n=>mc.robot.before(n)},mcLog());self.rwPaint?.();mcRobot();if(lazyIn('atwork'))atWorkLook();if(at)log.scrollTop=log.scrollHeight;else log.scrollTop=grew?top+log.scrollHeight-h:top;
 const none=!!mc.d&&!mc.d.lines.length&&!mc.mine.length&&!talk?.main,picks=mcEl('#mc-picks');if(picks.hidden===none){setHTML(picks,none?html`${mcAsks().map(x=>html`<button type="button" class="chat-say" data-mc-say="${x}">${x}</button>`)}`:'');picks.hidden=!none}
 mcSendState()}
async function mcRemove(id){try{await sharePost('main_chat_remove',{id});mc.older=mc.older.filter(l=>l.id!==id);await mcPoll();mcPaint()}catch(e){errCaught(e);toast(e.message,true)}}
// ---- reading it: every second while something is on its way, else now and then
async function mcPoll(){clearTimeout(mc.timer);if(!mcOn())return;
 if(!document.hidden)try{const was=mc.d,r=await sharePost('main_chat_view',mc.d?.mark?{mark:mc.d.mark}:{});mc.fails=0;if(r.now&&!talk)mc.skew=Date.parse(r.now)-Date.now();
  if(!r.same){mc.d=r;const known=new Set(r.lines.map(l=>l.ident));mc.mine=mc.mine.filter(m=>!known.has(m.ident));localCache.put('main-chat',{...r,thinking:0});
   if(was&&(was.thinking||was.working)&&(!was.thinking!==!r.thinking||was.working?.todo!==r.working?.todo))refresh().then(()=>mcOn()&&mcPaint(),()=>{})}  // never waited for: the answer shows while the list is still read
  mcPaint(!was);if(mc.to)await mcTo(mc.to)}catch(e){mc.fails++;if(e.status===400){errCaught(e);toast(e.message,true)}}
 clearTimeout(mc.timer);mc.timer=setTimeout(mcPoll,mc.fails?Math.min(6e4,4e3*2**(mc.fails-1)):mc.d?.thinking||mc.mine.length?500:mc.d?.working?1000:talk?.main?2000:1e4)}
// ---- the voice in it (todos-chat-talk-*.js, talkViewPaint): the same thread and box, with its bar above the box and the robot, large, above that
function mcVoice(){if(mc.wait||!mcOn())return;mc.wait=requestAnimationFrame(()=>{mc.wait=0;if(!mcOn())return;moodAt(talk?.main?1:0);self.moodTalk?.();mcPaint()})}
document.addEventListener('visibilitychange',()=>{if(!document.hidden)mcPoll()});
// ---- the message box
function mcSendState(){const f=mcEl('#mc-input'),has=!!f.value.trim()||mc.files.length>0,stop=!!mc.d?.working&&!has;const live=!!talk?.main&&talk.state!=='error',wave=talkOk()&&!talk?.main&&!has&&!stop,ph=t(live?'Message':'Type or talk');if(f.placeholder!==ph)f.placeholder=ph;mcEl('[data-talk-main]').hidden=!wave;mcEl('[data-mic]').hidden=live;mcEl('[data-mc-send]').hidden=stop||wave;mcEl('[data-mc-stop]').hidden=!stop;mcEl('[data-mc-send]').disabled=!has||mc.files.some(x=>x.state!=='ok')}
function mcGrow(){const f=mcEl('#mc-input');if(mc.aloud&&!f.value){mc.aloud=false;mcPaint()}mcSendState();f.style.height='34px';f.style.height=Math.min(160,Math.max(34,f.scrollHeight))+'px'}
function mcTray(){const b=mcEl('#mc-tray');setHTML(b,chatTrayHTML(mc.files,'mc-drop'));b.hidden=!mc.files.length;mcSendState()}
function mcAddFiles(list){for(const f of list){const name=chatFileName(f),why=mc.files.length>=CHAT_LIMIT.count?t('A message can carry up to {} files.',CHAT_LIMIT.count):chatFileProblem(f,name);if(why){toast(why,true);break}
 mc.draft||=crypto.randomUUID().replace(/-/g,'').slice(0,16);const img=CHAT_IMAGE.test(name),x={key:crypto.randomUUID(),name,size:f.size,type:img?f.type||'image/png':f.type||'file',url:'',state:'up'};mc.files.push(x);
 (async()=>{try{const url=await chatDataUrl(f);if(img)x.url=url;Object.assign(x,await chatUpload({suggestion_id:'new:'+mc.draft},name,url),{state:'ok'})}catch(e){errCaught(e);mc.files=mc.files.filter(y=>y!==x);toast(name+': '+e.message,true)}mcTray()})()}
 mcTray();mcEl('#mc-input').focus()}
async function mcSend(){const f=mcEl('#mc-input'),text=f.value.trim(),files=mc.files,draft=mc.draft;if(!text&&!files.length||files.some(x=>x.state!=='ok'))return;
 // While they talk, what they type is for the voice, so there is one answer. A file or a long text it can't take is answered in writing
 const v=talk;if(v?.main&&v.state==='live'&&!files.length&&new Blob([text]).size<=1200){f.value='';mcGrow();const went=await talkTyped(v,text,1200);if(went==='sent')return;
  f.value=[text,f.value].filter(Boolean).join('\n');mcGrow();if(went==='aloud'){mc.aloud=true;mcPaint(true);return}f.value=''}
 const m={ident:crypto.randomUUID(),at:mcNow(),who:'owner',text,files:files.map(x=>x.name)};mc.mine.push(m);mc.files=[];mc.draft='';f.value='';mcTray();mcGrow();mcPaint(true);
 try{await sharePost('main_chat_say',{id:m.ident,text,...(files.length?{draft,files:files.map(x=>x.id)}:{})});mcPoll()}
 catch(e){errCaught(e);mc.mine=mc.mine.filter(x=>x!==m);f.value=[text,f.value].filter(Boolean).join('\n');mc.files=[...files,...mc.files];mc.draft=mc.draft||draft;mcTray();mcGrow();mcPaint();toast(e.message,true)}}
{const sec=$('#main-chat'),doing=async(b,fn)=>{b.disabled=true;try{await fn()}catch(e){errCaught(e);toast(e.message,true)}finally{b.disabled=false}};
 sec.addEventListener('input',e=>{if(e.target.id==='mc-input')mcGrow()});
 sec.addEventListener('keydown',e=>{if(e.target.id!=='mc-input'||e.key!=='Enter'||e.isComposing)return;const mod=e.ctrlKey||e.metaKey;if(!mod&&(e.shiftKey||matchMedia('(pointer: coarse)').matches))return;e.preventDefault();mcSend()});
 sec.addEventListener('change',e=>{if(e.target.id==='mc-file'){mcAddFiles([...e.target.files]);e.target.value=''}});
 sec.addEventListener('paste',e=>{const l=[...e.clipboardData?.files||[]];if(l.length){e.preventDefault();mcAddFiles(l)}});
 sec.addEventListener('dragover',e=>{if(e.dataTransfer?.types.includes('Files'))e.preventDefault()});
 sec.addEventListener('drop',e=>{const l=[...e.dataTransfer?.files||[]];if(l.length){e.preventDefault();mcAddFiles(l)}});
 sec.addEventListener('click',e=>{const b=e.target.closest('button,a'),x=b?.dataset;
  if(!b){if(mc.pick){mc.pick=0;mcPaint()}return}
  if(b.matches('a[href^="#chat="]')){if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();location.hash=b.getAttribute('href');return}
  if(x.talkEvent){talkRecordOpen(e);return}
  if('mcAttach' in x)attachOpen(b,mcEl('#mc-file'),mcAddFiles,()=>mc.files.length);else if('mcSend' in x)mcSend();
  else if('mcStop' in x)doing(b,async()=>{await sharePost('main_chat_stop',{});await mcPoll()});
  else if(x.mcSay){mcEl('#mc-input').value=x.mcSay;mcSend()}
  else if(x.mcDrop){const f=mc.files.find(y=>y.key===x.mcDrop);mc.files=mc.files.filter(y=>y!==f);mcTray();if(f?.id)sharePost('chat_file_remove',{suggestion_id:'new:'+mc.draft,id:f.id}).catch(()=>{})}
  else if(x.mcUndo)doing(b,async()=>{await sharePost('main_chat_undo',{id:+x.mcUndo});await refresh();await mcPoll()});
  else if('mcClear' in x){if(confirm(t('Delete the whole chat? What changed on your to-dos stays.')))doing(b,async()=>{await sharePost('main_chat_clear',{});mc.older=[];mc.more=null;await mcPoll()})}
  else if('mcOlder' in x)doing(b,async()=>{const r=await sharePost('main_chat_view',{before:(mc.older[0]||mc.d.lines[0]).id});mc.older=[...r.lines,...mc.older];mc.more=r.older;Object.assign(mc.d.todos,r.todos);mc.grew=1;mcPaint()});
  else if(x.mcEdit){openSend(x.id,x.mcEdit,2);lazyRun('compose',()=>{if($('#send-dialog').open)editSend()})}
  else if(b.closest('.chat-result')&&b.tagName==='BUTTON')$('#suggestions').onclick(e)});
 // Another view opened: it stops asking, and Back brings it here again
 new MutationObserver(()=>{if(sec.hidden){clearTimeout(mc.timer);$('#side-mchat').setAttribute('aria-current','false');mcMark(false);if(location.hash==='#chat')history.replaceState(null,'',location.pathname+location.search)}}).observe(sec,{attributes:true,attributeFilter:['hidden']});
 const linked=()=>{if(location.hash==='#chat'&&state?.main_chat)mcShow()};
 addEventListener('hashchange',e=>{linked();if(/#chat$/.test(e.oldURL)&&!location.hash&&mcOn()){if(mc.back==='settings')showSettings();else document.querySelector(`nav [data-tab="${mc.back}"]`)?.click()}});
 const kb=()=>{if(!mcOn())return;const v=visualViewport;document.body.classList.toggle('kb-open',document.activeElement?.id==='mc-input'&&(innerHeight-v.height-v.offsetTop>1||innerHeight<screen.height*.6));const l=mcEl('#mc-log');l.scrollTop=l.scrollHeight};
 window.visualViewport?.addEventListener('resize',()=>requestAnimationFrame(kb));
 // The list came in anew: the cards with it
 const seen=()=>{if(state?.main_chat&&$('#side-mchat').hidden){$('#side-mchat').hidden=false;linked()}if(mcOn()&&mc.d){const k=state.version||shownAt;if(k!==mc.key){mc.key=k;mcPaint()}}};seen();setInterval(seen,1000)}
