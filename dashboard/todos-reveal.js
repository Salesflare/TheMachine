// A lazy part (dashboard_parts.LAZY 'reveal'), with the flag `reveals`: a Subscriptions to-do that is opened (its chat) unrolls as a receipt, a row at a time, while
// the total counts up, and then becomes the list with its buttons. One subscription they stopped opening: what it costs in a year, a beat, and what is left without it.
// Which to-dos and rows, and how often: machine/store/reveals.py (state.reveals). It gives row numbers; every amount here comes from the rows of the list itself.
// A tap, a key or a scroll ends it at once. With reduced motion there is only the end: the list from its first row, with its total above it (revealFoot, always there).
// It is drawn from the time alone (rvDraw), above the chat, which waits unseen under it; nothing of the chat is changed.
const RV_IN=180,RV_ROW=130,RV_ROWS=900,RV_MONTHS=600,RV_HOLD=800,RV_BEAT=460,RV_LAND=440,RV_WAIT=600;
const rv={at:'',on:null,done:0};
// In whole cents, so nothing is rounded: {currency: what these rows cost in a year}
const rvYear=(rows,out=new Map)=>{for(const r of rows)out.set(r.currency,(out.get(r.currency)||0)+(r.choice&&r.choice!=='keep'?0:Math.round(r.amount*100)*(r.period==='year'?1:12)));return out};
const rvSay=sums=>[...sums].map(([c,v])=>sbMoney(v/100,c)),rvPrice=r=>r.period==='year'?t('{} a year',sbMoney(r.amount,r.currency)):t('{} a month',sbMoney(r.amount,r.currency));
const rvOf=(s,list)=>list.map(n=>s.subs.rows.find(r=>r.n===n)).filter(Boolean);
// Which robot there is, ready to be drawn. His pictures come along while the to-do is still only on the list, so he is there at once when it opens
const rvOwn=()=>state.robot_model?'robotmodel':state.robot_alive?'moods':'';
async function rvBot(c,saving){const own=rvOwn();if(!own){const i=new Image;i.src='brand/robot-hand.webp';await i.decode();c.getContext('2d').drawImage(i,40,40);return null}
 await lazyPart(own);const bot=own==='robotmodel'?robotModel(c):robotEyes(c);if(own==='robotmodel')modelPic('brand/him-'+(saving?'yes':'hand')+'.webp').catch(()=>{});await bot.ready;return bot}
function revealWarm(s){const p=state.reveals?.[s.id];if(!p?.play||rv.warm!=null||rvStill.matches)return;rv.warm=false;rvBot(make('canvas',{width:320,height:268}),p.kind==='saving').then(b=>{b?.stop?.();rv.warm=true},()=>{rv.warm=null})}
// Above the list: the same total, less what they cancel, and how many rows it leaves out
function revealFoot(s){const p=state.reveals[s.id],rows=rvOf(s,[...p.rows,...p.more]),rest=s.subs.rows.length-rows.length;rvOpened(s,p);
 return html`<div class="rv-foot"><span>${t('In a year')}</span><b translate="no">${rvSay(rvYear(rows)).map(x=>html`<span>${x}</span>`)}</b>${rest?html`<small>${t(['{} on the list isn’t in this total','{} on the list aren’t in this total'],rest)}</small>`:''}</div>`}
// Looked at once each time it is opened, as it is drawn for the first time: never under somebody who is reading it already
addEventListener('hashchange',()=>{if(location.hash==='#chat='+rv.at)return;rv.at='';rv.on?.end()});  // the page may have drawn the new one already
function rvOpened(s,p){if(chatId!==s.id||rv.at===s.id)return;rv.at=s.id;const sent=self.rvNot===s.id;self.rvNot='';  // sent: put on this screen from another one (shell-there.js), where somebody may be looking along
 if(!p.play||s.subs.rows.some(r=>r.choice))return;if(rvStill.matches)return rvTop(s.id);
 if(rv.on||Date.now()-rv.done<864e5||document.hidden||self.COMPACT||talk||sent||document.querySelector('dialog[open]'))return;
 rvPlay(s,p).catch(e=>{errCaught(e);rv.on?.end()})}
const rvStill=matchMedia('(prefers-reduced-motion:reduce)');
// A chat opens at its last words; this one at the list's first row, under the total. Held for a moment, as the chat goes to its end a little after it was read
const rvHead=()=>Math.max(0,(chatScroller()||$('.chat-head'))?.getBoundingClientRect()[chatScroller()?'top':'bottom']||0);
function rvUp(){const el=document.querySelector('#chat-log .sb-lead'),l=chatScroller(),d=el?el.getBoundingClientRect().top-rvHead()-12:0;if(Math.abs(d)>1)l?l.scrollTop+=d:scrollBy(0,d);return el}
function rvTop(id,until=0){const left=new AbortController,go=now=>{if(chatId!==id||left.signal.aborted)return;if(rvUp())until||=now+250;if(!until||now<until)requestAnimationFrame(go);else left.abort()};
 for(const w of ['wheel','touchmove','keydown'])addEventListener(w,()=>left.abort(),{signal:left.signal,passive:true});requestAnimationFrame(go)}
async function rvPlay(s,p){const root=document.documentElement,c=make('canvas',{width:320,height:268}),rows=rvOf(s,p.rows),more=rvOf(s,p.more),saving=p.kind==='saving',gone=new AbortController,on=(el,what,f)=>el.addEventListener(what,f,{capture:true,passive:true,signal:gone.signal});
 let bot=null,raf=0,landed=false;const real=new Set,picks=[];const box=make('div',{class:'rv-all','aria-hidden':'true'}),it=rv.on={end(){if(rv.on!==it)return;rv.on=null;cancelAnimationFrame(raf);gone.abort();for(const el of [...real,...picks.map(x=>x[0])])el.style.opacity=el.style.translate='';if(chatId===s.id&&!landed)rvTop(s.id);bot?.stop?.();box.remove();root.classList.remove('rv-on');const log=$('#chat-log');if(log)log.style.opacity=''}};
 root.classList.add('rv-on');
 // Any key or scroll, and a press anywhere else, ends it and does what it always does; a tap on it only ends it
 for(const w of ['keydown','wheel','touchmove'])on(document,w,()=>it.end());on(document,'pointerdown',e=>{if(!box.contains(e.target))it.end()});on(document,'visibilitychange',()=>it.end());on(window,'resize',()=>it.end());box.onclick=()=>it.end();
 // He and the list have to be there soon (the chat draws it once it was read); else it is for another time
 const ready=Promise.all([rvBot(c,saving),new Promise(r=>{const see=()=>{if(rv.on===it)$('#chat-log .sb-list')?r():requestAnimationFrame(see)};see()})]).then(([b])=>{bot=b;if(rv.on!==it)b?.stop?.();return true});
 if(!await Promise.race([ready.catch(()=>false),new Promise(r=>setTimeout(r,RV_WAIT,false))])||rv.on!==it||chatId!==s.id||!$('#chat-log .sb-list'))return it.end();
 const log=$('#chat-log').getBoundingClientRect(),from=rvHead(),day=new Intl.DateTimeFormat(DL,{day:'numeric',month:'short',year:'numeric'}).format(new Date);
 setHTML(box,html`<div class="rv-in"><div class="rv-top"><i class="rv-bot"></i><p class="rv-sum"><span></span><s></s><b></b></p></div><div class="rv-paper"><div class="rv-long"><p class="rv-head"><b>${codeText(s.title)}</b><span>${day}</span></p>${rows.map(r=>html`<p class="rv-row"><b>${r.name}</b><i></i><span>${rvPrice(r)}</span></p>`)}${more.length?html`<p class="rv-row rv-more"><b>${t('and {} more',more.length)}</b></p>`:''}<p class="rv-end"></p></div><i class="rv-roll"></i></div></div>`);
 Object.assign(box.style,{left:log.left+'px',top:from+'px',width:log.width+'px',height:Math.min(log.bottom,innerHeight)-from+'px'});box.querySelector('.rv-bot').replaceWith(c);c.className='rv-bot';document.body.append(box);
 rv.done=Date.now();sharePost('reveal_seen',{suggestion_id:s.id}).catch(()=>{});
 const q=x=>box.querySelector(x),paper=q('.rv-paper'),long=q('.rv-long'),roll=q('.rv-roll'),[label,was,sum]=q('.rv-sum').children,lines=[...box.querySelectorAll('.rv-row')],full=long.offsetHeight,head=lines[0].offsetTop;
 // What the total says after each row; of one subscription, after each month
 const steps=saving?rows[0].period==='year'?[rvYear(rows)]:Array.from({length:12},(_,i)=>new Map([[rows[0].currency,Math.round(rows[0].amount*100)*(i+1)]])):[...rows.map((_,i)=>rvYear(rows.slice(0,i+1))),...more.length?[rvYear([...rows,...more])]:[]],
  each=Math.min(RV_ROW,(saving?RV_MONTHS:RV_ROWS)/steps.length),T=RV_IN+each*steps.length,drop=saving?T+RV_BEAT:1/0,land=(saving?drop:T)+RV_HOLD;let to=null;
 const put=(el,x)=>{if(el.textContent!==x.join('\n'))el.textContent=x.join('\n')},ease=u=>u<0?0:u>1?1:1-(1-u)**3;put(label,[t('In a year')]);
 // The size of the last total from the start, so nothing moves under the numbers
 const last=rvSay(steps.at(-1));q('.rv-sum').classList.toggle('rv-many',last.length>1||Math.max(...last.map(x=>x.length))>9);
 it.draw=rvDraw;function rvDraw(ms){const came=ease(ms/RV_IN),k=Math.min(steps.length,(ms-RV_IN)/each),n=Math.max(0,Math.floor(k)),row=Math.max(0,Math.min(lines.length,saving?k*2:k)),done=ease((ms-T)/160),less=ms>=drop,u=(ms-land)/RV_LAND,w=Math.min(1,u/.7),e=w<0?0:w<.5?4*w**3:1-(2-2*w)**3/2;
  // The roll goes down and gets thinner; what it has passed can be read
  const line=lines[Math.min(lines.length-1,Math.floor(row))],down=row>=lines.length?head+(lines.at(-1).offsetTop-head+lines.at(-1).offsetHeight):line.offsetTop+(row%1)*line.offsetHeight,open=Math.min(full,down+(full-down)*done);
  paper.style.height=(ms<RV_IN?head*came:open)+'px';roll.style.cssText=`height:${22-12*open/full}px;opacity:${1-done}`;
  box.firstChild.style.opacity=came;c.style.translate=`0 ${(1-came)*-14}px`;
  put(sum,less?rvSay(steps.at(-1)).map(()=>sbMoney(0,rows[0].currency)):n?rvSay(steps[n-1]):rvSay(new Map([...steps[0]].map(([x])=>[x,0]))));put(was,less?last:[]);if(less)put(label,[t('Without it')]);box.classList.toggle('rv-less',less);
  const pop=less?ms-drop:ms-T;sum.style.scale=1+.09*Math.sin(Math.PI*Math.min(1,Math.max(0,pop/260)));
  if(ms<T-120)bot?.look?.(roll);else{bot?.look?.(null);if(!saving||less)bot?.pose?.(saving?'yes':'hand')}
  if(u<0)return;
  // The paper becomes the list: it grows to the list's size and gives way to it, while each row goes to its own place there, in the list's letters and with its buttons, and the total to its own
  if(!to){rvUp();landed=true;box.classList.add('rv-land');to=rvTo()}$('#chat-log').style.opacity=Math.min(1,u/.45);paper.style.setProperty('--rv-off',Math.min(1,u/.75));paper.style.setProperty('--rv-e',e);paper.style.overflow='visible';const over=ease((u-.72)/.28);
  for(const el of real)el.style.opacity=over;for(const [el,y] of picks){el.style.opacity=Math.min(1,u/.6);el.style.translate='0 '+y*(1-e)+'px'}c.style.opacity=1-ease(u*1.5);
  for(const [el,x,y,by] of to){el.style.translate=x*e+'px '+y*e+'px';el.style.scale=1+(by-1)*e;el.style.opacity=1-over}q('.rv-head').style.opacity=label.style.opacity=1-ease(u*3);if(saving)sum.style.opacity=1-ease(u*3)}
 function rvTo(){const list=[...document.querySelectorAll('#chat-log .sb-row')],out=[],size=el=>parseFloat(getComputedStyle(el).fontSize),go=(el,there,side='left')=>{if(!there)return;const a=el.getBoundingClientRect(),b=there.getBoundingClientRect();el.style.transformOrigin=side+' center';if(el!==was)real.add(there);out.push([el,b[side]-a[side],b.top+b.height/2-a.top-a.height/2,size(there)/size(el)])};
  rows.forEach((r,i)=>{const li=list[s.subs.rows.indexOf(r)];go(lines[i].children[0],li?.querySelector('b'));go(lines[i].children[2],li?.querySelector('.sb-sub'));const k=li?.querySelector('.sb-pick');if(k)picks.push([k,lines[i].getBoundingClientRect().top+lines[i].offsetHeight/2-k.getBoundingClientRect().top-k.offsetHeight/2])});
  const a=long.getBoundingClientRect(),from=document.querySelector('#chat-log .sb-lead').getBoundingClientRect(),till=document.querySelector('#chat-log .sb-list').getBoundingClientRect();['top','right','bottom','left'].forEach((k,i)=>paper.style.setProperty('--rv-'+k,[from.top-a.top,a.right-till.right,a.bottom-till.bottom,till.left-a.left][i]-12+'px'));
  const end=document.querySelector('#chat-log .rv-foot b');go(saving?was:sum,end,'right');return out}
 let start=0;const frame=now=>{start||=now;const ms=now-start;if(rv.on!==it)return;if(ms>=land+RV_LAND||chatId!==s.id)return it.end();rvDraw(ms);raf=requestAnimationFrame(frame)};raf=requestAnimationFrame(frame)}
