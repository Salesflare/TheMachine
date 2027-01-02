// A lazy part (dashboard_parts.LAZY 'reveal'), with the flag `reveals`: a Subscriptions to-do that is opened (its chat) unrolls as a receipt, a row at a time, while
// the total counts up. It stays, with a button under it, until they go on; then it becomes the list with its buttons. One subscription they stopped opening: what it costs in a year, a beat, and what is left without it, with the list's own Keep and Cancel it under the paper.
// Which to-dos and rows, and how often: machine/store/reveals.py (state.reveals). It gives row numbers; every amount here comes from the rows of the list itself.
// A tap, a key or a scroll while it unrolls: the whole receipt at once. When it stays: on to the list. With reduced motion it is whole from the start, and the list comes at once.
// The list is there all the time, unseen, for a screen reader.
// Admin's Subscriptions tab has the same the first time it is opened (admin-reveal.js).
// It is drawn from the time alone (rvDraw), above the chat or Admin, which waits unseen under it; nothing of it is changed. Once it stays, nothing runs but his own blink.
const RV_IN=180,RV_ROW=130,RV_ROWS=900,RV_MONTHS=600,RV_BEAT=460,RV_POP=260,RV_LAND=440,RV_WAIT=600;
const rv={at:'',on:null,done:0};
// In whole cents, so nothing is rounded: {currency: what these rows cost in a year}
const rvYear=(rows,out=new Map)=>{for(const r of rows)out.set(r.currency,(out.get(r.currency)||0)+(r.choice&&r.choice!=='keep'?0:Math.round(r.amount*100)*(r.period==='year'?1:12)));return out};
const rvSay=sums=>[...sums].map(([c,v])=>sbMoney(v/100,c)),rvPrice=r=>r.period==='year'?t('{} a year',sbMoney(r.amount,r.currency)):t('{} a month',sbMoney(r.amount,r.currency));
const rvOf=(s,list)=>list.map(n=>s.subs.rows.find(r=>r.n===n)).filter(Boolean);
const rvCanvas=()=>make('canvas',{width:320,height:268});
// Which robot there is, ready to be drawn. His pictures come along while the to-do is still only on the list, so he is there at once when it opens
const rvOwn=()=>state.robot_model?'robotmodel':state.robot_alive?'moods':'';
async function rvBot(c,saving){const own=rvOwn();if(!own){const i=new Image;i.src='brand/robot-hand.webp';await i.decode();c.getContext('2d').drawImage(i,40,40);return null}
 await lazyPart(own);const bot=own==='robotmodel'?robotModel(c):robotEyes(c);if(own==='robotmodel')modelPic('brand/him-'+(saving?'yes':'hand')+'.webp').catch(()=>{});await bot.ready;return bot}
const revealWarm=s=>{const p=state.reveals?.[s.id];p?.play&&rvWarm(p.kind==='saving')};
function rvWarm(saving){if(rv.warm!=null)return;rv.warm=false;rvBot(rvCanvas(),saving).then(b=>{b?.stop?.();rv.warm=true},()=>{rv.warm=null})}
const rvRest=n=>t(['{} on the list isn’t in this total','{} on the list aren’t in this total'],n);
// Above the list: the same total, less what they cancel, and how many rows it leaves out
function revealFoot(s){const p=state.reveals[s.id],rows=rvOf(s,[...p.rows,...p.more]),rest=s.subs.rows.length-rows.length;rvOpened(s,p);rv.on?.pick?.(s);
 return html`<div class="rv-foot"><span>${t('In a year')}</span><b translate="no">${rvSay(rvYear(rows)).map(x=>html`<span>${x}</span>`)}</b>${rest?html`<small>${rvRest(rest)}</small>`:''}</div>`}
// Looked at once each time it is opened, as it is drawn for the first time: never under somebody who is reading it already
addEventListener('hashchange',()=>{if(location.hash==='#chat='+rv.at)return;rv.at='';rv.on?.end()});  // the page may have drawn the new one already
function rvOpened(s,p){if(chatId!==s.id||rv.at===s.id)return;rv.at=s.id;const sent=self.rvNot===s.id;self.rvNot='';  // sent: put on this screen from another one (shell-there.js), where somebody may be looking along
 if(p.play&&!sent&&!s.subs.rows.some(r=>r.choice))rvStart(rvChat(s,p))}
const rvStart=w=>{if(!(rv.on||Date.now()-rv.done<864e5||document.hidden||self.COMPACT||talk||$('dialog[open]')))rvPlay(w).catch(e=>{errCaught(e);rv.on?.end()})};
const rvAt=el=>el.getBoundingClientRect();
// A chat opens at its last words; this one at the list's first row, under the total
const rvHead=()=>Math.max(0,(chatScroller()||$('.chat-head'))?.getBoundingClientRect()[chatScroller()?'top':'bottom']||0);
function rvUp(){const el=$('#chat-log .sb-lead'),l=chatScroller(),d=el?rvAt(el).top-rvHead()-12:0;if(Math.abs(d)>1)l?l.scrollTop+=d:scrollBy(0,d)}
// Where it plays. title, saving; rows: [name, price]; more and rest: how many only count, and how many don't; label, steps and zero: what the total says; seen: what to keep; own(s): the buttons under a saving, as the list has them; root: what waits
// unseen; here: whether they still look at it; list: whether it is drawn; top, till: from where to where it may be; side: where its amounts are; up: brings the list in sight; at(i): where row i goes [name, price]; area: what the paper grows to; end: where the total goes [element, its place]
function rvChat(s,p){const of=x=>$('#chat-log '+x),rows=rvOf(s,p.rows),all=[...rows,...rvOf(s,p.more)],saving=p.kind==='saving',r=rows[0];
 return {title:s.title,saving,rows:rows.map(r=>[r.name,rvPrice(r)]),more:p.more.length,label:t('In a year'),zero:rvSay(new Map([...rvYear(all)].map(([c])=>[c,0]))),seen:{suggestion_id:s.id},root:'#chat-log',own:s=>saving&&subsRow(s,s.subs.rows[0]),s,
  steps:(saving?r.period==='year'?[rvYear(rows)]:Array.from({length:12},(_,i)=>new Map([[r.currency,Math.round(r.amount*100)*(i+1)]])):[...rows.map((_,i)=>rvYear(rows.slice(0,i+1))),...p.more.length?[rvYear(all)]:[]]).map(rvSay),
  here:()=>chatId===s.id,list:()=>of('.sb-list'),top:rvHead,till:()=>rvAt($('#chat-log')).bottom,up:rvUp,at:i=>{const li=document.querySelectorAll('#chat-log .sb-row')[s.subs.rows.indexOf(rows[i])];return li?['b','.sb-sub'].map(x=>li.querySelector(x)):[]},area:()=>[of('.sb-lead'),of('.sb-list')],end:()=>[of('.rv-foot b')]}}
async function rvPlay(w){const root=document.documentElement.classList,c=rvCanvas(),{saving,steps}=w,wait=()=>$(w.root),still=matchMedia('(prefers-reduced-motion:reduce)').matches,gone=new AbortController;
 // start: when it began; stays: since when it is whole; off: since when it becomes the list
 let bot,raf,start=still?-1e9:0,stays,off,kept,own,to,lost,grow;const real=new Set,q=x=>box.querySelector(x),box=make('div',{class:'rv-all'}),it=rv.on={end(){if(rv.on!==it)return;rv.on=null;cancelAnimationFrame(raf);gone.abort();for(const el of real)el.style.opacity='';if(w.here())w.up();bot?.stop?.();box.remove();root.remove('rv-on');if(wait())wait().style.opacity=''},
  go(){if(!stays)start=-1e9;else if(off||still)it.end();else{off=performance.now();raf=requestAnimationFrame(frame)}},
  // The list was drawn again: the buttons under a saving are the same, and with Keep the total is back
  pick(s){const h=w.own(s),acts=q('.rv-acts');if(!h||!acts||own===h.s)return;own=h.s;setHTML(acts,h);kept=h.s.includes('data-sb-to=""')&&!h.s.includes('sb-acts');if(stays&&!off)rvDraw(whole)}};
 root.add('rv-on');
 for(const x of ['keydown','wheel','touchmove','visibilitychange','resize','pointerdown','focusin'])addEventListener(x,e=>{const in_=box.contains(e.target),move=/^[wt]/.test(x);if(x==='visibilitychange'||x==='resize')return it.end();
  if(move){if(in_)e.preventDefault();if(off||performance.now()-stays<500)return}  // the same scroll that made it whole doesn't also take it away
  else if(x==='keydown'?stays&&/^(Tab|Shift|Control|Alt|Meta|Enter| )$/.test(e.key):x==='focusin'?!stays||!wait().contains(e.target)&&!e.target.matches('input,textarea'):in_)return;it.go()},{capture:true,passive:false,signal:gone.signal});
 box.onclick=e=>{if(!saving||!e.target.closest('.rv-acts'))it.go()};
 // He and the list have to be there soon (the chat draws it once it was read); else it is for another time
 const ready=Promise.all([rvBot(c,saving),new Promise(r=>{const see=()=>{if(rv.on===it)w.list()?r():requestAnimationFrame(see)};see()})]).then(([b])=>{bot=b;if(rv.on!==it)b?.stop?.();return true});
 if(!await Promise.race([ready.catch(()=>false),new Promise(r=>setTimeout(r,RV_WAIT,false))])||rv.on!==it||!w.here()||!w.list())return it.end();
 // From where to where it is, and as many rows as there is room for: the others are in "and N more"
 const log=rvAt(wait()),top=w.top(),high=Math.min(w.till(),innerHeight)-top,n=w.rows.length,fit=Math.max(5,Math.floor((high-300)/21));if(n>fit){w.more+=n-fit;w.rows.length=fit}
 Object.assign(box.style,{left:log.left+'px',top:top+'px',width:log.width+'px',height:high+'px'});
 const day=localeDate(new Date,DL,{dateStyle:'medium'});
 setHTML(box,html`<div class="rv-in"><div class="rv-top" aria-hidden="true"><i class="rv-bot"></i><p class="rv-sum"><span></span><s></s><b></b></p></div><div class="rv-paper" aria-hidden="true"><div class="rv-long"><p class="rv-head"><b>${codeText(w.title)}</b><span>${day}</span></p>${w.rows.map(r=>html`<p class="rv-row"><b>${r[0]}</b><i></i><span>${r[1]}</span></p>`)}${[w.more&&t('and {} more',w.more),w.rest&&rvRest(w.rest)].map(x=>x?html`<p class="rv-row rv-more">${x}</p>`:'')}</div><i class="rv-roll"></i></div><ul class="rv-acts">${saving?'':html`<li><button type="button" class="primary">${t('Go through them')}</button></li>`}</ul></div>`);
 q('.rv-bot').replaceWith(c);c.className='rv-bot';
 const paper=q('.rv-paper'),long=q('.rv-long'),roll=q('.rv-roll'),acts=q('.rv-acts'),[label,was,sum]=q('.rv-sum').children,lines=[...box.querySelectorAll('.rv-row')];
 wait().before(box);root.remove('rv-on');it.pick(w.s);const over=()=>q('.rv-top').offsetHeight+long.offsetHeight+acts.offsetHeight-high;
 // On a low screen the rows are closer together
 if(over()>0)box.style.setProperty('--rv-gap','4px');if(over()>9)return it.end();const full=long.offsetHeight,head=lines[0].offsetTop;
 rv.done=Date.now();sharePost('reveal_seen',w.seen).catch(()=>{});
 const each=Math.min(RV_ROW,(saving?RV_MONTHS:RV_ROWS)/steps.length),T=RV_IN+each*steps.length,drop=T+RV_BEAT,whole=(saving?drop:T)+RV_POP;
 const put=(el,x)=>{if(el.textContent!==x.join('\n'))el.textContent=x.join('\n')},ease=u=>u<0?0:u>1?1:1-(1-u)**3;
 // The size of the last total from the start, so nothing moves under the numbers
 const last=steps.at(-1);q('.rv-sum').classList.toggle('rv-many',last.length>1||Math.max(...last.map(x=>x.length))>9);
 function rvDraw(ms,u=0){const came=ease(ms/RV_IN),k=Math.min(steps.length,(ms-RV_IN)/each),n=Math.max(0,Math.floor(k)),row=Math.max(0,Math.min(lines.length,saving?k*2:k*lines.length/steps.length)),done=ease((ms-T)/160),less=saving&&ms>=drop&&!kept,k2=Math.min(1,u/.7),e=k2<.5?4*k2**3:1-(2-2*k2)**3/2;
  // The roll goes down and gets thinner; what it has passed can be read
  const line=lines[Math.min(lines.length-1,Math.floor(row))],down=line.offsetTop+(row<lines.length?row%1:1)*line.offsetHeight,open=Math.min(full,down+(full-down)*done);
  paper.style.height=(ms<RV_IN?head*came:open)+'px';roll.style.height=22-12*open/full+'px';roll.style.opacity=1-done;
  box.firstChild.style.opacity=came;c.style.translate=`0 ${(1-came)*-14}px`;
  put(sum,n&&!less?steps[n-1]:w.zero);put(was,less?last:[]);put(label,[less?t('Without it'):w.label]);box.className='rv-all'+(less?' rv-less':'')+(ms<whole?'':' rv-whole')+(u?' rv-land':'');
  const pop=less?ms-drop:ms-T;sum.style.scale=1+.09*Math.sin(Math.PI*Math.min(1,Math.max(0,pop/RV_POP)));
  if(ms<T-120)bot?.look?.(roll);else if(!stays){bot?.look?.(null);if(!saving||less)bot?.pose?.(saving?'yes':'hand')}
  if(!u)return;
  // The paper becomes the list: it grows to the list's size and gives way to it, while each row goes to its own place there, in the list's letters, and the total to its own
  if(!to){w.up();to=rvTo()}wait().style.opacity=Math.min(1,u/.45);paper.style.setProperty('--rv-off',Math.min(1,u/.75));paper.style.setProperty('--rv-in',grow.map(v=>v*e+'px').join(' '));paper.style.overflow='visible';const over=ease((u-.72)/.28);
  for(const el of real)el.style.opacity=over;c.style.opacity=1-ease(u*1.5);
  for(const [el,x,y,by] of to){el.style.translate=x*e+'px '+y*e+'px';el.style.scale=1+(by-1)*e;el.style.opacity=1-over}for(const el of [acts,label,...lost])el.style.opacity=1-ease(u*3)}
 function rvTo(){const out=[],size=el=>parseFloat(getComputedStyle(el).fontSize),go=(el,there,side='left',b=there&&rvAt(there))=>{if(!there)return;const a=rvAt(el);el.style.transformOrigin=side+' center';if(el!==was)real.add(there);out.push([el,b[side]-a[side],b.top+b.height/2-a.top-a.height/2,size(there)/size(el)])};
  w.rows.forEach((_,i)=>{const [name,price]=w.at(i);go(lines[i].children[0],name);go(lines[i].children[2],price,w.side)});
  const a=rvAt(long),[from,till]=w.area().map(x=>rvAt(x)),[end,place]=w.end();grow=[from.top-a.top,a.right-till.right,a.bottom-till.bottom,till.left-a.left].map(v=>v-12);
  go(saving?was:sum,end,'right',place);lost=[q('.rv-head'),...saving?[sum]:[],...lines.filter(l=>!out.some(x=>x[0].parentNode===l))];return out}
 // Once it is whole he looks at the button one time; the next frame is for when they go on
 const look=(at,ms)=>setTimeout(()=>{if(rv.on===it&&!off)bot?.look?.(at)},ms);
 function frame(now){if(rv.on!==it)return;const u=off&&Math.max(.001,(now-off)/RV_LAND);if(u>=1||!w.here())return it.end();start||=now;const ms=Math.min(whole,now-start);rvDraw(ms,u);
  if(ms<whole||off)raf=requestAnimationFrame(frame);else{stays=now;look(acts,1400);look(null,2300)}}
 raf=requestAnimationFrame(frame)}
