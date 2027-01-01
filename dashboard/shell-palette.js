// The command palette (Ctrl/⌘K, /) and the shortcut sheet (?). A lazy part (dashboard_parts.LAZY 'palette'):
// shell-keys.js opens them through palOpen() and keysOpen(), and keeps the registry, the keys and Search's placeholder.
// Fuzzy match: the whole query in the label (at the start best, then at a word), else every word in order as letters.
function palScore(q,text){q=q.trim().toLowerCase();const t=String(text||'').toLowerCase();if(!q)return 1;if(!t)return -1;
 const at=t.indexOf(q);if(at===0)return 100-t.length/1000;if(at>0)return(/[\s\-:·/(]/.test(t[at-1])?85:70)-at/1000;
 let total=0;for(const w of q.split(/\s+/)){const i=t.indexOf(w);if(i>=0){total+=i===0||/[\s\-:·/(]/.test(t[i-1])?50:40;continue}
  let j=0,prev=-2,s=0;for(const ch of w){const k=t.indexOf(ch,j);if(k<0)return -1;s+=k===prev+1?3:k===0||/[\s\-:·/(]/.test(t[k-1])?2:.5;prev=k;j=k+1}total+=Math.min(35,s/(w.length*3)*35)}
 return total/q.split(/\s+/).length}
// A to-do by its title or who its messages went to (Northfield, Dana, dana@…), open, later and done alike; its line says where
// it is when that's not the main list (Later, Waiting on others, Done 5 minutes ago)
const palCardScore=(q,s)=>Math.max(palScore(q,s.title),cardWho(s)?palScore(q,cardWho(s))-5:-1);
const palCardSub=s=>[closed(s)?t(s.status==='completed'&&!lapsed(s)?'Done {}':'Marked not needed {}',ago(closedAt(s))):s.status==='snoozed'?t('Later'):waitsOnOthers(s)?t('Waiting on others'):looksDone(s)?t('Looks done'):'',s.scope==='work'?t('Work'):s.scope==='personal'?t('Personal'):''].filter(Boolean).join(' · ');
// Keywords count for whole words only ("mode" finds the theme); letters in order only on the label itself.
// Japanese and Chinese put no spaces between words: three of their characters count as one
const askWords=q=>q.split(/\s+/).length+Math.floor((q.match(/[\u3040-\u30ff\u4e00-\u9fff]/g)||[]).length/3);
const palMatch=(q,a,label)=>{const l=palScore(q,label),w=q.trim().toLowerCase(),k=a.keywords&&w.split(/\s+/).every(x=>a.keywords.toLowerCase().includes(x))?palScore(q,a.keywords)*.6:-1;return Math.max(l,k)};
// Recent commands, newest first (this browser only).
const PAL_RECENT='palette-recent';
const palRecent=()=>{try{const v=JSON.parse(localStorage.getItem(PAL_RECENT)||'[]');return Array.isArray(v)?v.filter(x=>typeof x==='string').slice(0,5):[]}catch{return []}};
function palRemember(id){try{localStorage.setItem(PAL_RECENT,JSON.stringify([id,...palRecent().filter(x=>x!==id)].slice(0,5)))}catch{}}
function palDialog(){let d=$('#palette');if(d)return d;d=document.createElement('dialog');d.id='palette';d.setAttribute('aria-label','Search and commands');
 d.innerHTML=`<div class="pal-field"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4 4"/></svg><input id="pal-q" type="text" role="combobox" aria-expanded="true" aria-controls="pal-list" aria-autocomplete="list" placeholder="Search or ask" autocomplete="off" spellcheck="false" enterkeyhint="go"></div><button type="button" class="pal-hint" id="pal-hint" hidden></button><div class="pal-list" id="pal-list" role="listbox" aria-label="Results"></div><div class="pal-foot"><span><kbd>↑</kbd><kbd>↓</kbd> move</span><span><kbd>Enter</kbd> run</span><span><kbd>Esc</kbd> close</span><span><kbd>?</kbd> shortcuts</span></div>`;
 document.body.append(d);const q=d.querySelector('#pal-q');
 q.addEventListener('input',()=>{pal.q=q.value;pal.sel=0;palRender();palFind()});
 q.addEventListener('keydown',e=>{if(e.isComposing||e.keyCode===229)return;
  if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();const n=pal.items.length;if(n){pal.sel=(pal.sel+(e.key==='ArrowDown'?1:-1)+n)%n;palPaint()}return}
  if(e.key==='Enter'){e.preventDefault();palPick(pal.sel);return}
  // Tab: focus stays in the field while it is open
  if(e.key==='Tab'){e.preventDefault();return}
  if(e.key==='Escape'){e.preventDefault();palClose()}});
 d.addEventListener('cancel',e=>{e.preventDefault();palClose()});
 d.addEventListener('click',e=>{if(e.target===d){palClose();return}if(e.target.closest('#pal-hint')){palTry();return}const o=e.target.closest('[data-pal]');if(o)palPick(+o.dataset.pal)});
 d.addEventListener('mousemove',e=>{const o=e.target.closest('[data-pal]');if(o&&+o.dataset.pal!==pal.sel){pal.sel=+o.dataset.pal;palPaint(false)}});
 return d}
function palShow(o){const d=palDialog();if(d.open||modalOpen())return;
 pal.todos=!!o?.todos;pal.from=document.activeElement;pal.ctx=kbCtx();pal.q='';pal.sel=0;pal.found=null;pal.msgs=null;pal.done=[];pal.ask=null;pal.tried=null;pal.seq++;pal.opens++;pal.hint=palExample();palExamplesLoad();if(typeof drawerClose==='function')drawerClose();
 const q=d.querySelector('#pal-q');q.value='';d.showModal();q.focus();palRender()}
const palArea=()=>scopeFilter==='work'||scopeFilter==='personal'?scopeFilter:null;
function palExamplesLoad(){if(!palAskable())return;const area=palArea();
  const people=[...new Set((state.suggestions||[]).filter(s=>!closed(s)&&(scopeFilter==='all'||!scopeFilter||s.scope===scopeFilter)).map(s=>(s.people||[])[0]?.id).filter(Boolean))].slice(0,6);
  const key=JSON.stringify([area,people]);if(pal.examplesKey===key&&Date.now()-pal.examplesAt<5*60e3)return;pal.examplesKey=key;pal.examplesAt=Date.now();
  request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'search_ask_examples',args:{people,area}})})
   .then(r=>{if(pal.examplesKey!==key)return;pal.examples=r&&typeof r==='object'?r:null;if(!pal.hint&&$('#palette')?.open){pal.hint=palExample();palAskShow()}}).catch(()=>{pal.examplesAt=0})}
function palExample(){const ex=pal.examples;if(!ex)return null;
  const people=(Array.isArray(ex.people)?ex.people:[]).map(p=>({p,n:String(p.name||'').trim().split(/\s+/)[0]})).filter(x=>/^\p{L}[\p{L}'’-]{1,19}$/u.test(x.n));
  const all=people.map(({p,n})=>({q:t('what did {} say last week?',n),plan:{person:p.id,from:p.from,to:p.to,said_by:'person'}}));
  return all.length?all[pal.opens%all.length]:null}
function palTry(){const q=$('#pal-q');if(!q||!pal.hint)return;pal.tried=pal.hint;q.value=pal.hint.q;q.focus();q.dispatchEvent(new Event('input'))}
function palClose(){const d=$('#palette');clearTimeout(pal.timer);clearTimeout(pal.askTimer);pal.ask=null;pal.seq++;if(d?.open)d.close();if(d?.contains(document.activeElement))document.activeElement.blur();  /* never left in the closed field, or keys would think you type */
 const f=pal.from;pal.from=null;if(f?.isConnected&&f!==document.body)f.focus({preventScroll:true})}
const palToggle=()=>$('#palette')?.open?palClose():palOpen();
function palRows(){const q=pal.q.trim(),ctx=pal.ctx,recent=palRecent(),groups=[],seen=new Set();
 const acts=actsFor(ctx).map(a=>({a,label:actLabel(a,ctx)}));
 if(!q){const rec=recent.map(id=>acts.find(x=>x.a.id===id)).filter(Boolean);rec.forEach(x=>seen.add(x.a.id));if(rec.length)groups.push(['Recent',rec]);
  for(const g of ['This to-do','Actions','Go to']){const xs=acts.filter(x=>x.a.group===g&&!seen.has(x.a.id));if(xs.length)groups.push([g,xs])}}
 else{const scored=acts.map(x=>({...x,s:palMatch(q,x.a,x.label)+(recent.includes(x.a.id)?8-recent.indexOf(x.a.id):0)})).filter(x=>x.s>8).sort((x,y)=>Math.round(y.s*10)-Math.round(x.s*10)||!!y.a.keys-!!x.a.keys||y.s-x.s);  /* a tie (or a shorter label only) goes to the one with its own key: the everyday action (New to-do before New event) */
  for(const g of ['This to-do','Actions','Go to']){const xs=scored.filter(x=>x.a.group===g).slice(0,8);if(xs.length)groups.push([g,xs])}
  if(groups.length>1){const best=g=>g[1][0].s;groups.sort((x,y)=>best(y)-best(x))}
  const cards=(state.suggestions||[]).filter(s=>!closed(s)).map(s=>({s,score:palCardScore(q,s)})).filter(x=>x.score>=40)  /* words, not scattered letters */.sort((x,y)=>y.score-x.score).slice(0,5);
  if(cards.length)groups.push(['To-dos',cards.map(({s})=>({a:{id:'card:'+s.id,run:()=>chatGo(s.id),entity:true},label:s.title,sub:palCardSub(s)}))]);
  // Done cards in their own group under the open ones: the loaded ones and what the Machine found among all of them
  {const seen=new Set(),done=[...(state.suggestions||[]).filter(closed),...pal.done||[]].filter(s=>!seen.has(s.id)&&seen.add(s.id)).map(s=>({s,score:palCardScore(q,s)})).filter(x=>x.score>=40).sort((x,y)=>y.score-x.score).slice(0,5);
   if(done.length)groups.push(['Done',done.map(({s})=>({a:{id:'card:'+s.id,run:()=>{doneExtra.set(s.id,s);cardsMerge();chatGo(s.id)},entity:true},label:s.title,sub:palCardSub(s)}))])}
  for(const [kind,name] of [['person','People'],['org','Organizations'],['project','Projects']]){const xs=(pal.found||[]).filter(n=>n.kind===kind).slice(0,5);
   if(xs.length)groups.push([name,xs.map(n=>({a:{id:'graph:'+n.id,run:()=>{location.hash=graphHash(n.id)},entity:true},label:n.name||n.id,sub:kind==='person'?(n.ids||[])[0]||'':kind==='org'&&n.domain!==n.name?n.domain||'':''}))])}
  // Messages: the top few of everything the Machine read (the results page's own search), then See all results
  // (a message the answer links to shows once, under the answer). A question about someone or some days lists the
  // other messages the answer read (theirs, those days, newest first), never keyword hits from another time; while
  // such a question is still being answered, only See all results.
  const ak=pal.ask?.q===q?pal.ask:null,asked=new Set(ak?.state==='done'?ak.sources.map(m=>m.id):[]);
  const read=ak?.state==='done'&&Array.isArray(ak.messages),holding=ak&&ak.state==='wait'&&(ak.mark||ak.plan||ak.mailboxes);
  // A row that hardly has to do with it (weak: embeddings.py) shows only when no model can say what is about a question
  const loose=!palAskable()||ak?.state==='error'&&!ak.none;
  const msgs=read?ak.messages.map(m=>({a:{id:'msg:'+m.id,run:()=>msgOpen(m),entity:true},label:m.title||m.from||t('Message'),sub:[m.title?m.from:'',m.at?humanTime(m.at):''].filter(Boolean).join(' · ')}))
   :holding?[]:(pal.msgs||[]).filter(m=>!asked.has(m.id)&&(!m.weak||loose)).slice(0,4).map(m=>({a:{id:'msg:'+m.id,run:()=>msgOpen(m),entity:true},label:m.title||t('Message'),sub:msgSub(m)}));
  // The owner's own pages and searches with those words (Browser history), from the same search
  const web=holding||read?[]:(pal.web||[]).filter(m=>!asked.has(m.id)).map(m=>({a:{id:'msg:'+m.id,run:()=>msgOpen(m),entity:true},label:m.title||m.body,sub:[m.metadata?.host,humanTime(m.occurred_at)].filter(Boolean).join(' · ')}));
  if(q.length>=2&&web.length)groups.push(['Browser history',web]);
  if(q.length>=2)groups.push([msgs.length?'Messages':'',[...msgs,  /* no heading over See all results alone */
   {a:{id:'msg-all',run:()=>msgSearch(q),entity:true},label:t('See all results for “{}”',q),sub:(pal.msgs===null||pal.msgs.early)&&!holding&&!read?t('Looking…'):pal.fail&&!msgs.length?t('Couldn’t search. Try again.'):''}]])}
 // From the sidebar's Search box: the to-dos first (before typing, the first open ones)
 if(pal.todos){if(!q){const open=(state.suggestions||[]).filter(s=>!closed(s)).slice(0,5);if(open.length)groups.unshift(['To-dos',open.map(s=>({a:{id:'card:'+s.id,run:()=>chatGo(s.id),entity:true},label:s.title,sub:palCardSub(s)}))])}
  else groups.sort((x,y)=>['To-dos','Done'].includes(y[0])-['To-dos','Done'].includes(x[0]))}
 // A question's answer on top, its messages under it (palAsk)
 const a=pal.ask;if(q&&a&&a.q===q&&(a.state==='done'||(a.mark||a.plan||a.mailboxes)&&a.state!=='none'))groups.unshift(['Answer',[...a.sources.map(m=>({a:{id:'ask:'+m.id,run:()=>msgOpen(m),entity:true},label:m.title||m.from||t('Message'),sub:[m.title?m.from:'',m.at?humanTime(m.at):''].filter(Boolean).join(' · ')})),...(a.memory||[]).map(palMemoryRow)],a],...(a.who?[[a.who.ask,a.who.people.map(p=>({a:{id:'who:'+p.id,who:p,entity:true},label:p.name,sub:t('Set as {}',a.who.as)}))]]:[]));
 // Words shaped like a question (a question mark, or a sentence of a few words) and no answer yet: Ask on top, so Enter
 // asks and shows it working; whether it is a question stays the model's call (a 'none' takes the row away)
 else if(palAskable()&&(/[?？¿؟]\s*$/.test(q)||askWords(q)>=PAL_SENTENCE)&&!(a?.q===q&&a.state==='none'))groups.unshift(['',[{a:{id:'ask',ask:true,entity:true},label:t('Ask: {}',q)}]]);
 return groups}
// What the answer used besides messages (ask_memory.py), each named as what it is and opening where it lives: a
// promise its page, a fact Learning, a person, project or organization its record, meeting notes the notes, a
// document's part (with where it is) the document, an earlier result of The Machine's work (an AI's conclusion,
// named so) its to-do
const PAL_MEMORY={promise:['Promise',m=>{location.hash=promiseHref(m)}],fact:['Learned',()=>{location.hash='#learning=learned'}],person:['Summary',m=>{location.hash=graphHash(m.id)}],
 project:['Project',m=>{location.hash=graphHash(m.id)}],org:['Organization',m=>{location.hash=graphHash(m.id)}],meeting:['Meeting notes',m=>msgOpen(m)],document:['Document',m=>msgOpen(m)],todo:['To-do',m=>{location.hash='#card='+encodeURIComponent(m.id)}],result:['AI result',m=>{location.hash='#card='+encodeURIComponent(m.id)}]};
const palMemoryRow=m=>{const [name,go]=PAL_MEMORY[m.type]||PAL_MEMORY.meeting;
 return {a:{id:'ask:'+m.type+':'+m.id,run:()=>go(m),entity:true},label:m.title||t(name),sub:[t(name),m.from,m.at?humanTime(m.at):''].filter(Boolean).join(' · ')}};
// While it works: three gentle dots (still with reduced motion), and Looking… for a screen reader
const palDots='<span class="pal-dots" aria-hidden="true"><i></i><i></i><i></i></span>',palWhere=a=>`<span class="pal-where">${esc(a.further?t('Looking further…'):t('Looking in your mailboxes…'))}</span></p>`;
const palAnswer=a=>a.state==='done'?`<p class="pal-answer" id="pal-answer" translate="no" dir="auto">${esc(a.text.slice(0,a.shown))}</p>${a.on?`<p class="pal-answer pal-on muted" role="status">${palDots}${palWhere(a)}`:''}`
 :a.state==='error'?`<p class="pal-answer muted" id="pal-answer">${esc(a.why||t('Couldn’t answer that right now.'))}</p>`
 :`<p class="pal-answer muted" id="pal-answer" role="status">${palDots}${a.mailboxes?palWhere(a):`<span class="pal-sr">${esc(t('Looking…'))}</span></p>`}`;
function palRender(){const d=$('#palette');if(!d?.open)return;palAskShow();const groups=palRows(),list=d.querySelector('#pal-list'),was=pal.items[pal.sel]?.a.id;pal.items=[];let html='';
 for(const [g,xs,ask] of groups){html+=`${g?`<div class="pal-group" role="presentation">${esc(g)}</div>`:''}${ask?palAnswer(ask):''}`;
  for(const x of xs){const i=pal.items.push(x)-1;const keys=x.a.review?'':x.a.keys;
   html+=`<div class="pal-item${x.a.who?' pal-who':''}" role="option" id="pal-o-${i}" data-pal="${i}" aria-selected="false"><span class="pal-label">${esc(x.label)}</span>${x.sub?`<small>${esc(x.sub)}</small>`:''}${keys?`<span class="pal-keys" aria-label="${esc(kbText(keys))}">${kbKeys(keys)}</span>`:''}</div>`}}
 if(!pal.items.length&&!groups.some(g=>g[2]))html=`<p class="pal-empty">${pal.q.trim().length>=2&&pal.found===null?'Looking…':'Nothing matches.'}</p>`;
 // an answer that comes in keeps the row the keyboard was on (it never jumps to the answer's messages)
 const kept=pal.keep&&was?pal.items.findIndex(x=>x.a.id===was):-1;pal.keep=false;if(kept>=0)pal.sel=kept;
 list.innerHTML=html;pal.sel=Math.min(pal.sel,Math.max(0,pal.items.length-1));
 if(kept<0&&pal.items[pal.sel]?.a.who)pal.sel=Math.max(0,pal.items.findIndex(x=>!x.a.who));  // who someone is, is only ever picked on purpose
 palPaint(kept<0)}
function palPaint(scroll=true){const d=$('#palette');if(!d)return;const q=d.querySelector('#pal-q');
 for(const o of d.querySelectorAll('[data-pal]'))o.setAttribute('aria-selected',String(+o.dataset.pal===pal.sel));
 const on=d.querySelector(`#pal-o-${pal.sel}`);if(on){q.setAttribute('aria-activedescendant',on.id);if(scroll)on.scrollIntoView({block:'nearest'})}else q.removeAttribute('aria-activedescendant')}
// Browser history's rows in api/events (search_browsing), shown apart
const palWeb=m=>/^browser\./.test(m.kind);
const palTop=rows=>[...rows.filter(m=>!m.weak).slice(0,4),...rows.filter(m=>m.weak).slice(0,4)];  // each kind's best: which one shows is known once it is asked
// People, organizations and projects come from the Graph's own search (api/graph?q=), a moment after typing stops;
// an answer to an older query is dropped.
// Messages come from the results page's search (api/events: by meaning and words, every account) on their own, as
// it can take longer: the rest shows first.
const PAL_REST=220;
function palFind(){clearTimeout(pal.timer);pal.stop?.abort();  /* a search for words typed over since stops, here and on the server (machine/web/newest.py) */
 const quick={signal:(pal.stop=new AbortController()).signal,restartWait:false};const q=pal.q.trim(),seq=++pal.seq;pal.fail=0;palAsk(q,seq);pal.web=[];if(q.length<2){pal.found=[];pal.msgs=[];return}pal.found=null;pal.msgs=null;
 pal.timer=setTimeout(async()=>{let found=[],done=[];const e=encodeURIComponent(q),turn='&turn='+PAL_PAGE+'.'+seq;
  // Two steps, as search() does; the keyboard stays on its row. The keyword step waits for the owner's date format.
  const ask=(more,then,wait)=>request('api/events?account=all&q='+e+more+turn,quick).then(r=>{if(seq===pal.seq)pal.fail=0;return Array.isArray(r)?r:[]}).catch(()=>{if(seq===pal.seq)pal.fail=1;return []}).then(rows=>wait?wait.then(()=>rows):rows).then(rows=>{if(seq===pal.seq&&$('#palette')?.open){pal.web=rows.filter(palWeb);then(rows.filter(m=>!palWeb(m)))}});let last=false;
  ask('&words=1',rows=>{if(!last&&rows.length){pal.msgs=Object.assign(palTop(rows),{early:true});pal.keep=true;palRender()}},localeIn());
  // by meaning, the slow one, once typing rests a little longer
  setTimeout(()=>{if(seq===pal.seq)ask('',rows=>{last=true;const top=palTop(rows),shown=(pal.msgs||[]).filter(m=>top.some(x=>x.id===m.id));
   pal.msgs=[...shown,...top.filter(m=>!shown.some(x=>x.id===m.id))];pal.keep=true;palRender()})},PAL_REST);
  await Promise.all([request('api/graph?q='+e+turn,quick).then(r=>{found=Array.isArray(r?.found)?r.found:[]}).catch(()=>{}),
   request('api/cards/done?limit=8&q='+e+turn,quick).then(r=>{done=Array.isArray(r?.cards)?r.cards:[]}).catch(()=>{})]);  /* done cards beyond the loaded ones */
  if(seq!==pal.seq||!$('#palette')?.open)return;pal.found=found;pal.done=done;palRender()},180)}
// Ask from search (machine/search/ask.py): words that ask something get a short answer from the person's own messages, above
// the results, with each message it used as a row that opens it. Only from the area in view (All, Work or Personal).
// Whether they ask something is the model's call from what they mean: a name or a few keywords get nothing back and
// the results stay as they are. It never holds the results up: it asks once typing rests, and an older answer is
// dropped. Nothing shows when no model is connected. A question mark shows Looking… while it works.
// Ask (the row above, or Enter on it): asked at once, its dots showing, and a 'none' says Nothing found.
const ASK_REST=800,PAL_SENTENCE=4;
function palAskNow(){const q=pal.q.trim(),a=pal.ask;if(a?.q===q&&a.state==='wait'){a.mark=a.asked=true;palRender();return}pal.ask=null;palAsk(q,pal.seq,true)}
function palAsk(q,seq,now){clearTimeout(pal.askTimer);if(pal.ask&&pal.ask.q!==q)pal.ask=null;
 // the suggested question, as offered: at once, with its person and days
 const plan=pal.tried?.q===q?pal.tried.plan:null;
 if(pal.askOff||pal.ask||!plan&&!now&&askWords(q)<3)return;
 pal.askTimer=setTimeout(async()=>{if(seq!==pal.seq||!$('#palette')?.open)return;
  const area=palArea(),a=pal.ask={q,state:'wait',text:'',sources:[],shown:0,mark:!!now||/[?？¿؟]\s*$/.test(q),asked:!!now,plan:!!plan};
  if(a.mark||a.plan){pal.keep=true;palRender()}
  const post=more=>request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'search_ask',args:{query:q,area,...more}})}).catch(()=>({error:true}));
  let r=await post({staged:true,turn:PAL_PAGE+'.'+seq,...(plan?{plan}:{})});
  if(pal.ask!==a)return;
  // In two parts: what the messages here say at once, or that it looks in the mailboxes; then the rest, only when it adds something
  if(r?.more){a.further=!!r.further;if(r.looking)a.mailboxes=a.asked=a.mark=true;else{palAnswered(a,r);a.on=true}
   pal.keep=true;palRender();if(a.state==='done')palReveal(a);
   const rest=await post({more:r.more});
   if(pal.ask!==a)return;a.on=a.mailboxes=false;
   if(a.state==='done'&&!(typeof rest?.answer==='string'&&rest.answer.trim())){pal.keep=true;palRender();return}
   r=rest}
  if(r?.off){pal.askOff=true;pal.ask=null}
  else if(typeof r?.answer==='string'&&r.answer.trim())palAnswered(a,r);
  // an error says what went wrong and what to do (ask_error); not a question: the results stay as they are; where its dots showed, it says Nothing found
  else if(r?.error)Object.assign(a,{state:'error',why:typeof r.message==='string'?r.message:''});
  else if(a.asked||a.mark||a.plan)Object.assign(a,{state:'error',none:true,why:t('Nothing found.')});
  else a.state='none';
  if(!$('#palette')?.open)return;pal.keep=true;palRender();if(a.state==='done')palReveal(a)},plan||now?0:ASK_REST)}
function palAnswered(a,r){Object.assign(a,{state:'done',text:r.answer.trim(),shown:0,sources:Array.isArray(r.sources)?r.sources:[],memory:Array.isArray(r.memory)?r.memory:[],messages:Array.isArray(r.messages)?r.messages:undefined,who:Array.isArray(r.who?.people)?r.who:null})}
// Who the one asked about is, picked from the likely people: kept as What they are to you, then asked again
async function palWho(p){const a=pal.ask;if(!a?.who||a.saving)return;a.saving=true;
 try{await graphPost('graph_role',{node_id:p.id,role:p.role})}catch(e){errCaught(e);a.saving=false;toast(e.message,true);return}
 if(pal.ask===a&&$('#palette')?.open)palAskNow()}
// The answer comes in a few words at a time, as it is read
function palReveal(a){const step=()=>{if(pal.ask!==a)return;a.shown=Math.min(a.text.length,(a.text.indexOf(' ',a.shown+4)+1||a.text.length));
 const p=$('#pal-answer');if(p)p.textContent=a.text.slice(0,a.shown);if(a.shown<a.text.length)setTimeout(step,28)};step()}
function palPick(i){const x=pal.items[i];if(!x)return;if(x.a.ask){palAskNow();return}if(x.a.who){palWho(x.a.who);return}const ctx=pal.ctx;palClose();if(!x.a.entity)palRemember(x.a.id);actRun(x.a,ctx)}

// The shortcut sheet (?), from the same registry.
function keysShow(){let d=$('#keys-sheet');if(!d?.open&&modalOpen())return;
 if(!d){d=document.createElement('dialog');d.id='keys-sheet';d.setAttribute('aria-labelledby','keys-title');document.body.append(d);d.addEventListener('click',e=>{if(e.target===d)d.close()})}
 const row=(keys,label,more='')=>`<p><span>${esc(label)}</span><span class="keys">${kbKeys(keys)}${more}</span></p>`,ctx={card:null,id:'',chat:false};
 const of=g=>ACTIONS.filter(a=>a.group===g&&a.keys&&!a.review&&!a.each&&!a.alias&&(!a.when||(()=>{try{return a.when(ctx)}catch{return false}})()||g==='This to-do'||g==='Calendar')).map(a=>row(a.keys,a.id==='talk'&&!state?.main_chat?'Talk (not on the Calendar)':actLabel(a,ctx))).join('');  // on the Calendar, T is Today
 d.innerHTML=`<form method="dialog"><div class="snooze-heading"><h2 id="keys-title">Keyboard shortcuts</h2><button aria-label="Close">×</button></div></form><div class="keys-sheet">
 <div><h3>General</h3>${row('mod+k','Search and commands','<span class="then">or</span><kbd>/</kbd>')}${of('Actions')}${row('esc','Close a chat or dialog')}</div>
 <div><h3>Go to</h3>${of('Go to')}</div>
 <div><h3>Calendar</h3>${of('Calendar')}${row('←','Previous')}${row('→','Next')}</div>
 <div><h3>Lists and to-dos</h3>${row('j','Next','<span class="then">or</span><kbd>↓</kbd>')}${row('k','Previous','<span class="then">or</span><kbd>↑</kbd>')}${row('enter','Open')}${row('→','Open a folded list')}${row('←','Fold it again')}${of('This to-do')}</div></div>`;
 d.showModal()}
const msgSub=m=>[String(m.metadata?.from||m.metadata?.sender_display||m.metadata?.channel_name||m.metadata?.chat_name||'').replace(/^\s*"?([^"<]*?)"?\s*<[^>]*>\s*$/,(all,n)=>n.trim()||all),when(m)].filter(Boolean).join(' · ');
const kbKeys=keys=>keys?keys.split(' ').map((k,i,all)=>(k.startsWith('mod+')?`<kbd>${KB_MAC?'⌘':'Ctrl'}</kbd><kbd>${esc(kbPart(k.slice(4)))}</kbd>`:`<kbd>${esc(kbPart(k))}</kbd>`)+(i<all.length-1&&all[0]==='g'?'<span class="then">then</span>':'')).join(''):'';
const actLabel=(a,ctx)=>typeof a.label==='function'?a.label(ctx):a.label;
