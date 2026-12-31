// New card: the owner adds a card in their own words. It goes through the same path as the cards the review makes
// (card_new), so it has the same states, buttons, chat, snooze and handoffs; the next review fills it in. Creating
// it sends nothing. One field is enough; Work or Personal, a due date, a person and a message (mail, Slack, WhatsApp...) are optional chips.
// A lazy part (dashboard_parts.LAZY 'newtodo'): new-todo.js opens it through newTodo(), nothing here until it's in.
const nc={scope:null,due:null,repeat:null,about:[],attach:[],files:[],draft:'',pick:null,hits:[],timer:null,busy:false,look:null};
// "Friday", "in 2 weeks", "tomorrow", "24 Oct", "Oct 24", "24/10" or 2026-10-24, read as a date from today on; with a time
// too: "15:00", "2pm", "in 2 hours", "now", "tomorrow 9", "fri at 3pm". The same in the app's other languages ("over 2 uur",
// "morgen 9u", "demain 14h", "morgen um 9 Uhr", "mañana a las 9", "domani alle 15", "amanhã às 9"). A Date; .timed when a time was given.
const NC_WORDS=[[/\b(?:eind van de week|fin de semaine|fin de la semaine|ende der woche|fine settimana|fim da semana|fin de semana)\b/g,'end of week'],
 [/\b(?:eind van de maand|fin du mois|ende des monats|fine mese|fim do mes|fin de mes)\b/g,'end of month'],
 [/\b(?:volgende week|la semaine prochaine|semaine prochaine|nachste woche|la semana que viene|la proxima semana|proxima semana|semana que viene|la prossima settimana|prossima settimana|settimana prossima|semana que vem)\b/g,'next week'],
 [/\b(?:overmorgen|apres-demain|apres demain|ubermorgen|pasado manana|dopodomani|depois de amanha)\b/g,'in 2 days'],
 [/\b(?:vanavond|ce soir|heute abend|esta noche|stasera|hoje a noite)\b/g,'tonight'],
 [/\b(?:aujourd'hui|aujourd hui)\b/g,'today'],[/\b(?:a las|a la|alle|om|um|a|as)\b(?= \d)/g,'at'],[/\bun'/g,'a '],[/\b(\d{1,2}) uhr (\d{2})\b/g,'$1:$2'],[/\b(\d{1,2}) uhr\b/g,'$1:00']];
const NC_WORD={vandaag:'today',heute:'today',hoy:'today',oggi:'today',hoje:'today',morgen:'tomorrow',demain:'tomorrow',manana:'tomorrow',domani:'tomorrow',amanha:'tomorrow',
 nu:'now',maintenant:'now',jetzt:'now',ahora:'now',adesso:'now',agora:'now',over:'in',dans:'in',en:'in',tra:'in',fra:'in',em:'in',
 uur:'hours',uren:'hours',heure:'hours',heures:'hours',stunde:'hours',stunden:'hours',hora:'hours',horas:'hours',ora:'hours',ore:'hours',
 minuut:'minutes',minuten:'minutes',minuto:'minutes',minutos:'minutes',minuti:'minutes',dag:'days',dagen:'days',jour:'days',jours:'days',tag:'days',tage:'days',tagen:'days',dia:'days',dias:'days',giorno:'days',giorni:'days',
 weken:'weeks',semaine:'weeks',semaines:'weeks',woche:'weeks',wochen:'weeks',semana:'weeks',semanas:'weeks',settimana:'weeks',settimane:'weeks',
 maand:'months',maanden:'months',mois:'months',monat:'months',monate:'months',monaten:'months',mes:'months',meses:'months',mese:'months',mesi:'months',
 een:'a',ein:'a',eine:'a',einer:'a',einem:'a',un:'a',une:'a',una:'a',uno:'a',um:'a',uma:'a',twee:'two',deux:'two',zwei:'two',dos:'two',due:'two',dois:'two',duas:'two',drie:'three',trois:'three',drei:'three',tres:'three',tre:'three',
 maandag:'mon',lundi:'mon',montag:'mon',lunes:'mon',lunedi:'mon',segunda:'mon',dinsdag:'tue',mardi:'tue',dienstag:'tue',martes:'tue',martedi:'tue',terca:'tue',
 woensdag:'wed',mercredi:'wed',mittwoch:'wed',miercoles:'wed',mercoledi:'wed',quarta:'wed',donderdag:'thu',jeudi:'thu',donnerstag:'thu',jueves:'thu',giovedi:'thu',quinta:'thu',
 vrijdag:'fri',vendredi:'fri',freitag:'fri',viernes:'fri',venerdi:'fri',sexta:'fri',zaterdag:'sat',samedi:'sat',samstag:'sat',sabado:'sat',sabato:'sat',zondag:'sun',dimanche:'sun',sonntag:'sun',domingo:'sun',domenica:'sun',
 volgende:'next',prochain:'',prochaine:'',nachste:'next',nachsten:'next',proximo:'next',proxima:'next',prossimo:'next',prossima:'next',feira:'',
 januari:'jan',janvier:'jan',januar:'jan',enero:'jan',gennaio:'jan',janeiro:'jan',februari:'feb',fevrier:'feb',februar:'feb',febrero:'feb',febbraio:'feb',fevereiro:'feb',
 maart:'mar',mars:'mar',marz:'mar',marzo:'mar',marco:'mar',avril:'apr',abril:'apr',aprile:'apr',mei:'may',mai:'may',mayo:'may',maggio:'may',maio:'may',
 juni:'jun',juin:'jun',junio:'jun',giugno:'jun',junho:'jun',juli:'jul',juillet:'jul',julio:'jul',luglio:'jul',julho:'jul',augustus:'aug',aout:'aug',agosto:'aug',
 septembre:'sep',septiembre:'sep',settembre:'sep',setembro:'sep',oktober:'oct',octobre:'oct',octubre:'oct',ottobre:'oct',outubro:'oct',novembre:'nov',noviembre:'nov',novembro:'nov',
 decembre:'dec',dezember:'dec',diciembre:'dec',dicembre:'dec',dezembro:'dec'};
function ncDue(text,today=new Date()){let t=String(text||'').trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[’`]/g,"'").replace(/\s+/g,' ').replace(/^(by|on|due|before) /,'');
 for(const[re,to]of NC_WORDS)t=t.replace(re,to);
 t=t.split(' ').map(w=>w in NC_WORD?NC_WORD[w]:w).filter(Boolean).join(' ').replace(/^at /,'');if(!t)return null;
 const timed=x=>{if(x)x.timed=true;return x};
 if(t==='now')return timed(new Date(today));
 const NUM={a:1,an:1,one:1,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9,ten:10};
 let m=/^in (\d{1,3}(?:[.,]5)?|a|an|one|two|three|four|five|six|seven|eight|nine|ten|half an?) ?(h|hrs?|hours?|m|mins?|minutes?)$/.exec(t);
 if(m){const n=/^half/.test(m[1])?.5:NUM[m[1]]||+m[1].replace(',','.');return timed(new Date(+today+n*(/^h/.test(m[2])?36e5:6e4)))}
 // A time of day: 15:00, 15.30, 15h, 15h30, 9u, 2pm, 2:30 pm; a bare hour ("9") only after a day ("tomorrow 9")
 const clock=(s,bare)=>{const c=/^(\d{1,2})(?:[:.](\d{2})|[hu](\d{2})?)?(?: ?([ap])\.?m?\.?)?$/.exec(s);if(!c)return null;
  if(!bare&&c[2]==null&&c[3]==null&&!c[4]&&!/[hu]$/.test(s))return null;let h=+c[1];const min=+(c[2]??c[3]??0);
  if(c[4]){if(h<1||h>12)return null;h=h%12+(c[4]==='p'?12:0)}if(h>23||min>59)return null;return[h,min]};
 let day=null,hm=null;
 m=/^(.*?) ?(?:at )?(\d{1,2}(?:[:.]\d{2}|[hu](?:\d{2})?)?(?: ?[ap]\.?m?\.?)?)$/.exec(t);
 if(m&&m[1]&&!/^(in \d+|\d{1,2})$/.test(m[1])&&(hm=clock(m[2],true))){day=ncDay(m[1].replace(/ at$/,''),today);if(!day)hm=null}
 if(!day&&(hm=clock(t,false))){const x=new Date(today);x.setHours(hm[0],hm[1],0,0);if(x<today)x.setDate(x.getDate()+1);return timed(x)}
 if(day&&hm){day.setHours(hm[0],hm[1],0,0);return timed(day)}
 if(t==='tonight'){const x=new Date(today);x.setHours(18,0,0,0);return x>today?timed(x):ncDay('today',today)}
 return ncDay(t,today)}
function ncDay(t,today){const d=new Date(today.getFullYear(),today.getMonth(),today.getDate()),add=n=>{d.setDate(d.getDate()+n);return d};
 const MONTHS=['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'],DAYS=['sun','mon','tue','wed','thu','fri','sat'];
 const NUM={a:1,an:1,one:1,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9,ten:10};
 if(t==='today'||t==='tonight')return d;if(t==='tomorrow'||t==='tmr')return add(1);
 let m=/^in (\d{1,3}|a|an|one|two|three|four|five|six|seven|eight|nine|ten) (day|week|month)s?$/.exec(t);
 if(m){const n=NUM[m[1]]||+m[1];if(m[2]==='month'){const x=new Date(d.getFullYear(),d.getMonth()+n,d.getDate());return x.getDate()===d.getDate()?x:new Date(d.getFullYear(),d.getMonth()+n+1,0)}return add(m[2]==='week'?7*n:n)}
 if(t==='next week')return add(((8-d.getDay())%7)||7);
 if(t==='end of week'||t==='eow'||t==='this week')return add((5-d.getDay()+7)%7);
 if(t==='end of month'||t==='eom')return new Date(d.getFullYear(),d.getMonth()+1,0);
 m=/^(this |next )?(sun|mon|tue|wed|thu|fri|sat)[a-z]*$/.exec(t);
 if(m)return add((DAYS.indexOf(m[2])-d.getDay()+7)%7||7);
 m=/^(?:(sun|mon|tue|wed|thu|fri|sat)[a-z]* next week|next week (?:on )?(sun|mon|tue|wed|thu|fri|sat)[a-z]*)$/.exec(t);
 if(m){add(((8-d.getDay())%7)||7);return add((DAYS.indexOf(m[1]||m[2])+6)%7)}
 m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(t);if(m){const x=new Date(+m[1],+m[2]-1,+m[3]);return x.getMonth()===+m[2]-1?x:null}
 const dm=(day,mon)=>{if(mon<0||day<1||day>31)return null;let x=new Date(d.getFullYear(),mon,day);if(x.getMonth()!==mon)return null;if(x<d)x=new Date(d.getFullYear()+1,mon,day);return x};
 m=/^(\d{1,2})(?:st|nd|rd|th|e|er|\.)? (?:of |de )?([a-z]{3})[a-z]*$/.exec(t);if(m)return dm(+m[1],MONTHS.indexOf(m[2]));
 m=/^([a-z]{3})[a-z]* (\d{1,2})(?:st|nd|rd|th)?$/.exec(t);if(m)return dm(+m[2],MONTHS.indexOf(m[1]));
 m=/^(\d{1,2})[/.](\d{1,2})$/.exec(t);if(m)return dm(+m[1],+m[2]-1);
 return null}
const ncISO=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
// The moment with its offset, for due_at: 2026-10-27T15:00:00+01:00
const ncAt=d=>{const o=-d.getTimezoneOffset(),p=n=>String(Math.floor(Math.abs(n))).padStart(2,'0');return ncISO(d)+'T'+p(d.getHours())+':'+p(d.getMinutes())+':00'+(o<0?'-':'+')+p(o/60)+':'+p(o%60)};
const ncRead=d=>localeDate(d,DL,{weekday:'short',day:'numeric',month:'short'})+(d.timed?' '+fmtHM(d):'');
function ncDialog(){let d=$('#new-card');if(d)return d;d=document.createElement('dialog');d.id='new-card';d.setAttribute('aria-labelledby','new-card-title');
 setHTML(d,html`<form method="dialog"><div class="snooze-heading"><h2 id="new-card-title">New to-do</h2><button aria-label="Close">×</button></div></form><p class="nc-drop-hint">Drop to add to the to-do</p><div class="chat-tray nc-tray" id="nc-tray" hidden></div><div class="chat-box"><span class="nc-attach"><button type="button" class="chat-attach" id="nc-attach" aria-label="Add files" title="Add files">${CLIP}</button><button type="button" class="chat-attach" id="nc-camera" aria-label="Take a photo" title="Take a photo">${CAMERA}</button></span><input type="file" id="nc-file" multiple hidden accept="${CHAT_ACCEPT}"><input type="file" id="nc-camera-file" hidden accept="image/*" capture="environment"><textarea id="nc-text" spellcheck="true" autocapitalize="sentences" data-keep="new" rows="2" aria-label="${t('What needs doing?')}" placeholder="${t('What needs doing?')}" maxlength="2000" enterkeyhint="done"></textarea><div class="chat-tools">${micBtn()}<button type="button" class="chat-send" id="nc-add" aria-label="Add the to-do" title="Add the to-do" disabled>${SEND}</button></div></div><div class="nc-look" id="nc-look" aria-live="polite" hidden></div><div class="nc-chips" id="nc-chips" role="group" aria-label="Optional"></div><div class="nc-pick" id="nc-pick" hidden></div><p class="nc-error" id="nc-error" role="alert"></p><p class="nc-foot"><span>Nothing is sent. I’ll fill in the rest.</span><span class="nc-keys">Enter adds it</span></p>`);
 document.body.append(d);
 const text=$('#nc-text');text.addEventListener('input',()=>{ncReady();ncSize()});
 text.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing){e.preventDefault();ncCreate()}});
 $('#nc-add').onclick=()=>ncCreate();
 $('#nc-look').addEventListener('click',e=>{const b=e.target.closest('[data-nc-look]');if(b)ncCreate(true)});
 // Files: the paperclip, a pasted screenshot, or a drop on the form; on a touch screen the camera beside it takes a
 // photo straight away (the back camera), which joins the tray like any image
 $('#nc-attach').onclick=()=>$('#nc-file').click();
 $('#nc-camera').onclick=()=>$('#nc-camera-file').click();
 for(const id of ['#nc-file','#nc-camera-file'])$(id).addEventListener('change',e=>{ncAddFiles([...e.target.files]);e.target.value=''});
 text.addEventListener('paste',e=>{const files=[...(e.clipboardData?.files||[])];if(!files.length||e.clipboardData.getData('text/plain'))return;e.preventDefault();ncAddFiles(files)});
 $('#nc-tray').addEventListener('click',e=>{const x=e.target.closest('[data-nc-remove]');if(!x)return;const f=nc.files.find(v=>v.key===x.dataset.ncRemove);nc.files=nc.files.filter(v=>v!==f);ncForget([f]);ncTray();ncLook();text.focus()});
 {let depth=0;const files=e=>[...(e.dataTransfer?.types||[])].includes('Files');
  d.addEventListener('dragenter',e=>{if(!files(e))return;e.preventDefault();depth++;d.classList.add('nc-drop')});
  d.addEventListener('dragover',e=>{if(!files(e))return;e.preventDefault();e.dataTransfer.dropEffect='copy'});
  d.addEventListener('dragleave',e=>{if(!files(e))return;if(--depth<=0){depth=0;d.classList.remove('nc-drop')}});
  d.addEventListener('drop',e=>{if(!files(e))return;e.preventDefault();depth=0;d.classList.remove('nc-drop');ncAddFiles([...e.dataTransfer.files])})}
 $('#nc-chips').addEventListener('click',e=>{const x=e.target.closest('[data-nc-drop]');if(x){const[k,i]=x.dataset.ncDrop.split(':');if(k==='due')nc.due=null;else if(k==='repeat')nc.repeat=null;else nc[k].splice(+i,1);ncChips();return}
  const b=e.target.closest('[data-nc]');if(!b)return;const k=b.dataset.nc;
  if(k==='work'||k==='personal'){nc.scope=nc.scope===k?null:k;ncChips();return}ncPick(nc.pick===k?null:k)});
 $('#nc-pick').addEventListener('click',e=>{const h=e.target.closest('[data-hit]');if(h)ncChoose(+h.dataset.hit)});
 d.addEventListener('close',()=>{if(d.open)return;ncPick(null);ncForget(nc.files);nc.files=[];ncTray();ncLook();if(nc.byPointer)setTimeout(()=>document.activeElement?.closest?.('[data-new-card]')&&document.activeElement.blur())});
 return d}
function ncChips(){ncRepeatFollow();const due=nc.due?html`<button type="button" class="set" data-nc="due">Due ${ncRead(nc.due)}<span class="x" data-nc-drop="due:0" aria-label="Remove the due date">×</span></button>`:html`<button type="button" data-nc="due" aria-expanded="${nc.pick==='due'}">Due</button>`;
 const set=(k,list,label)=>html`${list.map((x,i)=>html`<button type="button" class="set" data-nc="${k}">${label(x)}<span class="x" data-nc-drop="${k}:${i}" aria-label="Remove">×</span></button>`)}`;
 setHTML($('#nc-chips'),html`${[['work','Work'],['personal','Personal']].map(([k,t])=>html`<button type="button" data-nc="${k}" aria-pressed="${nc.scope===k}">${t}</button>`)}${due}${ncRepeatChip()}${set('about',nc.about,x=>x.name)}${nc.about.length<5?html`<button type="button" data-nc="about" aria-expanded="${nc.pick==='about'}">Person</button>`:''}${set('attach',nc.attach,x=>ncWords(x.title,32)||'Message')}${nc.attach.length<5?html`<button type="button" data-nc="attach" aria-expanded="${nc.pick==='attach'}" title="Attach a message this to-do is about" aria-label="Attach a message"><svg class="nc-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4.5h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-8l-5 4v-4H5a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>Message</button>`:''}`)}
const NC_PICK={due:['When is it due?','Friday, 15:00, in 2 hours, tomorrow 9'],about:['Link a person','A name or a company'],attach:['Attach a message','Search by text or sender']};
// A message hit in the Message picker: where it came from, its subject (a chat message's first words), sender and day.
const NC_SOURCE={'gmail.message':'Email','ms_graph.message':'Email','outlook.message':'Email','salesflare.email':'Email','fleet.email':'Email','slack.message':'Slack','teams.message':'Teams','whatsapp.message':'WhatsApp','telegram.message':'Telegram','signal.message':'Signal chats','imessage.message':'iMessage','linkedin.message':'LinkedIn','x.dm':'X','x.mention':'X','intercom.conversation':'Intercom','fleet.message':'Message'};
const ncWords=(v,n=60)=>{const w=String(v||'').replace(/<(https?:\/\/[^|>]+)(?:\|([^>]+))?>/g,(_,u,l)=>l||u).replace(/<[^>]*>/g,'').split(/\s+/).filter(Boolean).join(' ');return w.length>n?ellipsis(w.slice(0,n).replace(/\s+\S*$/,'')):w};
function ncHit(e){const m=e.metadata||{},mail=NC_SOURCE[e.kind]==='Email',d=new Date(e.occurred_at);
 return {id:e.id,title:(mail?ncWords(e.title,90):ncWords(e.body)||ncWords(e.title))||(mail?'(no subject)':'Message'),source:NC_SOURCE[e.kind]||'Message',
  who:m.from_me?'You':sender(m.sender_display||m.from_name||m.from||m.chat_name||''),when:isNaN(d)?'':localeDate(d,DL,{day:'numeric',month:'short',...(d.getFullYear()!==new Date().getFullYear()?{year:'numeric'}:{})})}}
// The calendar icon's quick picks, like Snooze's: a time today or a morning, or a day from the date picker.
const ncMorning=x=>{const [h,m]=(state.hours?.morning||'09:00').split(':');x.setHours(+h,+m,0,0);return x};
const NC_QUICK=[['2h','2 hours'],['tomorrow','Tomorrow'],['3d','3 days'],['1w','1 week']],ncQuickName=(q,name)=>t(name)+(q==='2h'?'':' · '+fmtHM(ncQuick(q)));
const ncQuick=(q,now=new Date())=>{if(q==='2h'){const x=new Date(+now+2*36e5);x.timed=true;return x}const x=ncMorning(new Date(now.getFullYear(),now.getMonth(),now.getDate()+({tomorrow:1,'3d':3,'1w':7})[q]));x.timed=true;return x};
function ncPick(k){nc.pick=k;nc.hits=[];const box=$('#nc-pick');if(!box)return;ncChips();if(!k){box.hidden=true;box.replaceChildren();return}
 box.hidden=false;if(k==='repeat'){ncRepeatPick(box);return}setHTML(box,html`${k==='due'?html`<div class="nc-due-row">`:''}<input id="nc-find" type="search" autocomplete="off" aria-label="${NC_PICK[k][0]}" placeholder="${NC_PICK[k][1]}">${k==='due'?html`<button type="button" class="nc-cal" id="nc-cal" title="Quick picks" aria-label="Quick picks" aria-expanded="false" aria-controls="nc-quick"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M4 6.5h16v13H4zM4 10.5h16M8.5 3.5v5M15.5 3.5v5"/></svg></button></div><div class="nc-quick" id="nc-quick" role="group" aria-label="Quick picks" hidden>${NC_QUICK.map(([q,name])=>html`<button type="button" data-nc-quick="${q}">${ncQuickName(q,name)}</button>`)}<label class="nc-date-pick">Choose date<input id="nc-date" type="date" min="${ncISO(new Date())}" aria-label="Choose date"></label></div>`:''}<p class="nc-read" id="nc-read" aria-live="polite"></p><ul class="nc-hits" id="nc-hits"></ul>`);
 const f=$('#nc-find');f.focus();
 if(k==='due'){const cal=$('#nc-date'),quick=$('#nc-quick'),icon=$('#nc-cal');icon.addEventListener('click',()=>{quick.hidden=!quick.hidden;icon.setAttribute('aria-expanded',String(!quick.hidden));if(!quick.hidden)quick.querySelector('button')?.focus()});
  quick.addEventListener('click',e=>{const q=e.target.closest('[data-nc-quick]');if(q){nc.due=ncQuick(q.dataset.ncQuick);ncPick(null);$('#nc-text').focus()}});
  cal.addEventListener('click',()=>{try{cal.showPicker?.()}catch{}});cal.addEventListener('change',()=>{const m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(cal.value);if(m){nc.due=new Date(+m[1],+m[2]-1,+m[3]);ncPick(null);$('#nc-text').focus()}});
  $('#nc-read').addEventListener('click',e=>{const d=e.target.closest('[data-nc-set]')&&ncDue(f.value);if(d){nc.due=d;ncPick(null);$('#nc-text').focus()}})}
 f.addEventListener('input',()=>{if(k==='due'){const d=ncDue(f.value);setHTML($('#nc-read'),f.value.trim()?d?html`<button type="button" class="link" data-nc-set>Due ${ncRead(d)}</button> <small>Enter sets it</small>`:html`I can’t read that yet. Try 15:00, in 2 hours or Friday.`:'');return}clearTimeout(nc.timer);nc.timer=setTimeout(()=>ncSearch(k,f.value),200)});
 f.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();ncPick(null);$('#nc-text').focus();return}
  if(e.key!=='Enter'||e.isComposing)return;e.preventDefault();if(k==='due'){const d=ncDue(f.value);if(d){nc.due=d;ncPick(null);$('#nc-text').focus()}}else if(nc.hits.length)ncChoose(0)})}
async function ncSearch(k,q){q=q.trim();const list=$('#nc-hits');if(!list)return;if(q.length<2){nc.hits=[];list.replaceChildren();return}
 try{if(k==='about')nc.hits=await pickerFind(q,n=>['person','org','project'].includes(n.kind)&&!nc.about.some(a=>a.id===n.id));
  else{const r=await request('api/events?account=all&kind=message&q='+encodeURIComponent(q));nc.hits=(Array.isArray(r)?r:[]).filter(e=>NC_SOURCE[e.kind]).filter(e=>!nc.attach.some(a=>a.id===e.id)).slice(0,6).map(ncHit)}}
 catch(e){nc.hits=[]}
 if(nc.pick!==k||document.getElementById('nc-find')?.value.trim()!==q)return;
 setHTML(list,k==='about'?pickerFindRows(nc.hits,'Nobody by that name.'):nc.hits.length?html`${nc.hits.map((h,i)=>html`<li><button type="button" class="nc-msg" data-hit="${i}"><span class="nc-msg-title" translate="no">${h.title}</span><small><span class="nc-src">${h.source}</span>${[h.who,h.when].filter(Boolean).map(x=>html`<span class="nc-msg-meta">${x}</span>`)}</small></button></li>`)}`:html`<li class="nc-read">No messages match.</li>`)}
function ncChoose(i){const h=nc.hits[i];if(!h)return;if(nc.pick==='about')nc.about.push({id:h.id,name:h.name});else nc.attach.push({id:h.id,title:h.title});ncPick(null);$('#nc-text').focus()}
function ncOpen(o={}){const d=ncDialog();if(d.open)return;Object.assign(nc,{scope:scopeFilter==='work'||scopeFilter==='personal'?scopeFilter:null,due:null,repeat:null,about:o.about||[],attach:[],files:[],look:null,
  draft:[...crypto.getRandomValues(new Uint8Array(8))].map(b=>b.toString(16).padStart(2,'0')).join(''),pick:null,busy:false,byPointer:false});
 const t=$('#nc-text');t.value='';t.style.height='';$('#nc-add').disabled=true;$('#nc-error').textContent='';ncTray();ncLook();ncPick(null);d.showModal();t.focus();ncKeyboard();
 if(o.text){t.value=o.text;t.dispatchEvent(new Event('input'))}}
// draft: this form's own key, so Add pressed again after a lost answer gives the to-do already made, never a second one
// doIt: Do it on what a picture looks like (ncLook): the to-do is added, then pressed like any other
async function ncCreate(doIt=false){const text=ncFilled()?'':ncTyped();if((!text&&!nc.files.length)||nc.busy||nc.files.some(f=>f.state==='up'))return;if(nc.pick==='due'){const d=ncDue(document.getElementById('nc-find')?.value);if(d)nc.due=d}nc.busy=true;ncReady();$('#nc-error').textContent='';
 try{const made=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'card_new',args:{text,scope:nc.scope,due:nc.due?ncISO(nc.due):null,due_at:nc.due?.timed?ncAt(nc.due):null,about:nc.about.map(a=>a.id),attach:nc.attach.map(a=>a.id),...(nc.repeat?{repeat:nc.repeat}:{}),draft:nc.draft,...(nc.files.length?{files:nc.files.map(f=>f.id)}:{})}})});
  nc.files=[];self.keptBoxGone?.('new');$('#new-card').close();toast(made.repeats?t('Added. {}.',repeatText(made.repeats.rule,made.repeats.anchor)):'Added');if(chatId)chatGo(made.id);else{showTab('inbox');history.replaceState(null,'',location.pathname+location.search+'#card='+made.id)}await refresh();if(doIt===true)saveDecision(made.id,'accept').catch(e=>{errCaught(e);toast(e.message,true)})}
 catch(e){errCaught(e);$('#nc-error').textContent=e.message||'Couldn’t add the to-do'}finally{nc.busy=false;ncReady()}}
// New to-do's files (machine/chat_files.py, as in the chat): each uploads at once under the form's draft key, and the to-do
// takes them when it is added. Closed without adding, they are taken back (and would go after a day anyway). Files
// alone are enough (a PDF shared from the phone): the Machine reads them and fills the to-do in.
const ncTyped=()=>document.getElementById('nc-text')?.value.trim();
const ncSize=()=>{const x=$('#nc-text');x.style.height='auto';x.style.height=Math.min(200,Math.max(44,x.scrollHeight))+'px'};
// The field holds a picture's title as it came: not the owner's own words, so it is sent as none (the Machine has it too)
const ncFilled=()=>!!nc.look?.filled&&ncTyped()===nc.look.filled;
// What came with a shared picture, without the name the phone gave it ("Screenshot (Dec 30, 2026 15:59:51)", IMG_20261230_155951.jpg), in
// any language: a file's name, or a few words around a date and a time with its seconds. Nobody writes those; any other line stays.
const NC_NAMED=/^(?:img|pxl|dsc[nf]?|mvimg|screen[ _-]?shot|signal|photo|image)[ _-]?\d[\w.-]*$|^[^\s/]*(?:19|20)\d{6}[-_]?\d{4,}[^\s/]*$|^[^\s/]+\.(?:png|jpe?g|webp|gif|hei[cf]|avif)$/i,
 NC_CLOCK=/\p{Nd}{1,2}\s?[:.٫h時时시]\s?\p{Nd}{2}\s?[:.٫m分분]\s?\p{Nd}{2}(?!\p{Nd})/u,
 NC_SHOT=/^(?:screen ?shot|schermafbeelding|schermopname|bildschirmfoto|capture d.écran|captura de (?:pantalla|tela|ecrã)|schermata|снимок экрана|скриншот|スクリーンショット|스크린샷|屏幕截图|截图|截屏)(?!\p{L})/iu;
function ncPhoneName(line){const s=line.trim();if(!s||s.length>100)return false;if(NC_NAMED.test(s))return true;
 const clock=NC_CLOCK.exec(s),rest=clock?s.replace(clock[0],' '):s,numbers=rest.match(/\p{Nd}+/gu)||[];
 if(!(numbers.length>1||numbers.some(n=>n.length===8)))return false;
 return clock?(rest.match(/\p{L}+/gu)||[]).length<=6:NC_SHOT.test(s)}
const ncShared=(text,files)=>files.some(f=>/^image\//.test(f.type)||CHAT_IMAGE.test(f.name))?text.split('\n').filter(x=>!ncPhoneName(x)).join('\n').trim():text;
// The copy of a picture that is read: a phone's whole screenshot takes a model three times as long and says nothing more. Long ones keep
// their width readable. Null: small already, or this browser can't, and the file itself is read.
async function ncSmall(f){try{const b=await createImageBitmap(f),k=Math.min(1,Math.max(1600/Math.max(b.width,b.height),720/Math.min(b.width,b.height)));if(k===1&&f.size<4e5)return null;
 const c=make('canvas');c.width=Math.round(b.width*k);c.height=Math.round(b.height*k);const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.imageSmoothingQuality='high';g.drawImage(b,0,0,c.width,c.height);
 const d=c.toDataURL('image/jpeg',.85).split(',')[1];return d&&d.length<26e5?d:null}catch{return null}}
function ncReady(){const b=$('#nc-add');if(b)b.disabled=nc.busy||(!ncTyped()&&!nc.files.length)||nc.files.some(f=>f.state==='up');
 for(const x of document.querySelectorAll('[data-nc-look]'))x.disabled=!!b?.disabled}
// What the first picture asks for (flag screenshot_todos; machine/app/picture_reads.py): its to-do goes into the field, to change like
// any text, and one line under it says the next step, with Do it. Adding never waits for it: an answer that comes later fills the
// to-do in on the Machine. The day and side it names become the chips. Nothing the owner typed or picked changes, and what came goes again with the picture.
async function ncLook(){if(state?.screenshot_todos!==true)return;const f=nc.files.find(x=>CHAT_IMAGE.test(x.name)&&x.id);if(nc.look?.id===f?.id){ncLookPaint();return}
 const was=nc.look;if(ncFilled()){$('#nc-text').value='';ncSize()}if(was?.due&&nc.due===was.due)nc.due=null;if(was?.scope&&nc.scope===was.scope)nc.scope=null;
 const look=nc.look=f?{id:f.id,state:'reading'}:null;ncLookPaint();if(was&&$('#new-card')?.open)ncChips();if(!f)return;
 try{const small=await f.small;for(let n=0;n<9&&nc.look===look&&look.state==='reading';n++){const r=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf,...(small&&!n?{'X-Upload':'chat-file'}:{})},body:JSON.stringify({action:'picture_read',args:{draft:f.draft,id:f.id,...(small&&!n?{small}:{})}})});Object.assign(look,r)}
  if(look.state==='reading')look.state='none'}catch{look.state='none'}
 if(nc.look!==look||!$('#new-card')?.open)return;
 if(look.state==='ready'){const m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(look.date||'');look.due=look.scope=null;if(m&&!nc.due&&nc.pick!=='due')nc.due=look.due=new Date(+m[1],+m[2]-1,+m[3]);if(look.area&&!nc.scope)nc.scope=look.scope=look.area;if(look.due||look.scope)ncChips();
  if(!ncTyped()&&look.title){$('#nc-text').value=look.filled=look.title.trim();ncSize()}}
 ncLookPaint()}
function ncLookPaint(){const box=$('#nc-look'),l=nc.look;if(!box)return;box.hidden=!l;if(box.hidden){box.replaceChildren();return}
 if(l.state==='reading'){setHTML(box,html`<p class="nc-looking">Reading the picture…</p>`);return}
 if(l.state==='none'){setHTML(box,html`<p>${l.what?t('Looks like {}.',l.what):t('Couldn’t read that file.')} ${t('What needs doing?')}</p>`);return}
 setHTML(box,html`<p>${l.next?t('Next: {}',l.next):t('Looks like {}.',l.what)}</p><button type="button" data-nc-look="do">Do it</button>`);ncReady()}
function ncTray(){const t=$('#nc-tray');if(t){setHTML(t,chatTrayHTML(nc.files,'nc-remove'));t.hidden=!nc.files.length}ncReady()}
function ncForget(list){for(const f of list)if(f?.id)request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'chat_file_remove',args:{draft:f.draft,id:f.id}})}).catch(()=>{})}
function ncAddFiles(list){const problems=[],draft=nc.draft;$('#nc-error').textContent='';
 for(const f of list){const name=chatFileName(f),img=CHAT_IMAGE.test(name);
  if(nc.files.length>=CHAT_LIMIT.count){problems.push(t('A to-do can carry up to {} files.',CHAT_LIMIT.count));break}
  const why=chatFileProblem(f,name);if(why){problems.push(why);continue}
  const item={key:crypto.randomUUID(),name,size:f.size,type:img?(f.type||'image/png'):(f.type||'file'),url:'',state:'up',draft,small:img&&state?.screenshot_todos===true?ncSmall(f):null};nc.files.push(item);
  (async()=>{try{const url=await chatDataUrl(f);if(img){item.url=url;ncTray()}
    const r=await chatUpload({draft},name,url);
    item.id=r.id;if(!nc.files.includes(item)){ncForget([item]);return}Object.assign(item,{name:r.name,type:r.type,state:'ok'})}
   catch(err){errCaught(err);nc.files=nc.files.filter(x=>x!==item);$('#nc-error').textContent=`${name}: ${(I18N.cat&&i18nLookup(err.message))||err.message}`}ncTray();ncLook()})()}
 if(problems.length)$('#nc-error').textContent=problems.join(' ');ncTray();$('#nc-text')?.focus()}
// New to-do's Repeats chip and its choices (new-todo.js): from the due date when one is set, else today. A day
// named in Custom… ("every Friday") is its first due date (first), as those words in the to-do itself make it
const ncRepeatBase=()=>ncISO(nc.due||new Date());
const ncRepeatChip=()=>nc.repeat?html`<button type="button" class="set" data-nc="repeat">${repeatText(nc.repeat,ncRepeatBase())}<span class="x" data-nc-drop="repeat:0" aria-label="${t('Doesn’t repeat')}">×</span></button>`:html`<button type="button" data-nc="repeat" aria-expanded="${nc.pick==='repeat'}">${t('Repeats')}</button>`;
function ncRepeatPick(box){setHTML(box,rpListHTML(ncRepeatBase(),nc.repeat));
 const set=(rule,first)=>{nc.repeat=rule;if(first&&first!==ncRepeatBase())nc.due=rpDate(first);ncPick(null);$('#nc-text').focus()};
 box.querySelector('[data-rp]')?.focus();
 box.querySelector('.rp-list').addEventListener('click',e=>{const b=e.target.closest('[data-rp]');if(!b)return;if(b.dataset.rp==='custom'){repeatCustom(box,set,ncRepeatBase());return}set(repeatOptions(ncRepeatBase())[+b.dataset.rp][0])});
 box.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();ncPick(null);$('#nc-text').focus()}})}
// A due date moved after "Monthly on the first Monday": the same kind of day from the new date
// (the last one stays the last one, also in a month where it is the fourth)
function ncRepeatFollow(){const n=nc.repeat?.nth,d=nc.due;if(n!=null&&d&&!(n<0&&d.getDate()+7>new Date(d.getFullYear(),d.getMonth()+1,0).getDate()))nc.repeat={...nc.repeat,nth:rpNth(d)}}
