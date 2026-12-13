// What's new (state.whats_new, machine/store/whats_new.py): a small dialog with this morning's pick of features shipped
// since this person got started, at most five, one per view: picture, title, text and the entry's button. Back and Next
// stay in one place, Done on the last; dots, arrow keys and a swipe step too. Closing it any way marks them seen
// (whats_new_seen).
// Lazy (dashboard_parts.LAZY), loaded by shell-tabs.js whatsNewMaybe.
// Pictures ('art'), 440 by 180, no words: c card, f accent tint with accent edge, b text line, s title, m/t accent and
// its tint, e edge in a card, l accent line, k line on the accent, q quiet line. `new` stands in for a missing one.
// Shared shapes: wnR a rounded box, wnC a dot or ring, wnBar a line of text, wnTick a done mark, wnStar a sparkle
// (center, size), wnGo the dashed way from one thing to the next with its arrowhead (g after the dashes)
const wnStar=(x,y,s,c='m')=>`<path class="${c}" d="M${x} ${y-s}l${.3*s} ${.7*s} ${.7*s} ${.3*s}-${.7*s} ${.3*s}-${.3*s} ${.7*s}-${.3*s}-${.7*s}-${.7*s}-${.3*s} ${.7*s}-${.3*s}z"/>`;
const wnGo=(x,y,w,g=4)=>`<path class="l" stroke-dasharray="2 7" d="M${x} ${y}h${w}"/><path class="l" d="M${x+w+g} ${y-7}l7 7-7 7"/>`;
const wnR=(c,x,y,w,h,r)=>`<rect class="${c}" x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}"/>`;
const wnC=(c,x,y,r)=>`<circle class="${c}" cx="${x}" cy="${y}" r="${r}"/>`;
const wnBar=(x,y,w,c='b',h=6)=>wnR(c,x,y,w,h,h/2);
const wnTick=(x,y,r=10)=>`${wnC('m',x,y,r)}<path class="k" d="M${x-4.5} ${y+.5}l3.2 3.2 6-6.6"/>`;
const wnChoice=()=>wnR('c',40,40,186,100,12)+wnBar(56,58,90,'s')+wnBar(56,80,150)+wnBar(56,94,110)+wnTick(204,118,9);
// A task list moving, or half-typed text returning after a reload, with its cursor still where it was.
const wnKept=move=>[30,250].map(x=>wnR('c',x,34,140,112,12)+wnBar(x+16,50,60,'s')+`<path class="e" d="M${x} 66h140"/>`+wnBar(x+16,80,108)+wnBar(x+16,94,92)
 +wnBar(x+16,108,52,'m')+`<path class="l" d="M${x+74} 104v14"/>`).join('')
 +(move?wnGo(178,90,56):`${wnC('f',210,90,24)}<g class="l" transform="translate(198 78)"><path d="M3 12a9 9 0 0 1 15.4-6.4L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.4 6.4L3 16M3 21v-5h5"/></g>`);
const WN_ART={
 draftoptions:()=>wnChoice()+wnR('f',250,40,150,60,12)+wnBar(266,62,90,'s')+wnR('t',250,116,80,18,9)+wnR('t',338,116,62,18,9),
 explain:()=>wnChoice()+wnBar(56,110,104,'m',4)+wnGo(236,112,34)+wnR('f',288,82,110,60,10)+wnBar(301,99,70,'s')+wnBar(301,115,82),
 stop:()=>WN_ART.chats()+wnR('f',320,130,20,20,4),
 rxpick:()=>WN_ART.chats()+wnR('f',146,43,148,33,16)+wnTick(220,60),
 inbox:()=>WN_ART.chats()+wnR('c',14,10,70,160,12),
 inboxwide:()=>WN_ART.inbox()+wnR('f',356,10,70,160,12),
 inboxjump:()=>WN_ART.chats()+wnGo(46,90,25),
 slackreply:()=>WN_ART.chats()+wnGo(364,144,16),
 ticks:()=>WN_ART.chats()+'<path class="k" d="m304 142 4 4 8-8m-3 6 2 2 8-8"/>',
 taskimport:()=>wnKept(true),
 taskactions:()=>wnR('c',30,18,380,144,14)
  +[0,1,2].map(i=>wnC('q',52,48+i*37,7)+wnBar(69,45+i*37,112,'s')+wnR('t',320,38+i*37,70,20,10)).join('')
  +wnR('f',186,67,204,99,12)+wnBar(201,83,103,'s')+wnBar(201,103,166)+wnBar(201,116,125)
  +wnR('m',201,135,66,17,8)+wnBar(218,141,32,'t'),
 // The phone's + menu, with the meeting recorder highlighted.
 recordplus:()=>wnR('c',113,12,214,156,16)+wnBar(131,32,64,'s')+wnC('m',305,35,12)
  +'<path class="k" d="M305 30v10m-5-5h10"/>'+wnR('c',155,53,162,100,10)+wnBar(168,67,71)
  +wnR('f',162,83,148,34,6)+wnBar(195,97,91,'m')+wnBar(168,132,59)
  +'<g class="l" transform="translate(169 90)"><rect x="6" y="1" width="7" height="12" rx="3.5"/><path d="M3 10a6.5 6.5 0 0 0 13 0m-6.5 6.5V20"/></g>',
 // The desktop app: the dashboard in a window of its own, and the robot beside it with its small box open
 desktop:()=>wnR('c',24,20,254,140,12)
  +[0,1,2].map(i=>wnR(i?'c':'f',40,34+i*38,222,32,8)+wnBar(54,43+i*38,[150,120,170][i],'s')+wnBar(54,53+i*38,100)).join('')
  +wnR('c',292,14,100,74,12)+wnBar(304,30,52,'s')+wnBar(304,46,76)+wnBar(304,62,60)
  +`<path class="l" d="M342 100v12"/>${wnR('m',318,112,48,38,12)}${wnC('t',332,131,5)}${wnC('t',352,131,5)}`,
 // Send later: an approved message (its tick), its wait on the clock, then on its way
 // Swipe in the Inbox: a row slid to the right, its done mark on the tint it uncovered, rows above and below
 swipe:()=>[12,126].map(y=>wnR('c',40,y,360,42,12)+wnC('t',66,y+21,12)+wnBar(88,y+13,90,'s')+wnBar(88,y+25,170)).join('')
  +wnR('f',40,62,360,56,12)+wnTick(74,90,12)+wnR('c',116,62,284,56,12)+wnC('t',142,90,14)+wnBar(166,79,96,'s')+wnBar(166,95,170),
 later:()=>wnChoice()
  +wnGo(236,90,16)+wnC('f',300,90,30)+`<path class="l" d="M300 72v18l12 8"/>`+wnGo(338,90,16)
  +`${wnC('m',392,90,20)}<g class="k" transform="translate(383 81) scale(.75)"><path d="m22 2-7 20-4-9-9-4zM22 2 11 13"/></g>`,
 // A meeting with its guests, and its briefing: what was agreed earlier (ticked) and what's still open (rings)
 meeting:()=>wnR('f',30,40,130,100,12)+wnBar(46,58,80,'s')+wnBar(46,74,56)+['m','c','t'].map((c,i)=>wnC(c,54+i*18,112,8)).join('')+wnGo(170,90,16)
  +wnR('c',210,14,180,152,12)+wnStar(232,35,8)+wnBar(248,32,96,'s',5)
  +[0,1,2].map(i=>{const y=72+i*34;return (i>1?wnC('q',232,y,7):wnTick(232,y,8))+wnBar(250,y-8,[108,86,120][i],'s',5)+wnBar(250,y+2,124)}).join(''),
 // Search with a question in it, its answer with the sparkle, from older mail (the lit one, under older ones)
 mail:()=>wnR('c',40,14,344,40,20)+wnC('q',64,34,6)+`<path class="q" d="M68.5 38.5l5 5"/>`+wnBar(86,31,160,'s')
  +wnR('c',40,72,214,60,12)+wnStar(62,92,7.5)+wnBar(78,88,150)+wnBar(56,108,180)
  +[0,1].map(i=>{const x=284+i*24,y=70+i*22,c=i;return wnR(c?'f':'c',x,y,84,60,8)+`<path class="${c?'l':'e'}" d="M${x+6} ${y+10}l36 22 36-22"/>`}).join(''),
 // A connected AI's chat with The Machine: it starts from the brief (its bookmark), and what the owner settles is kept
 learn:()=>wnR('f',30,56,68,68,16)+wnStar(64,90,16)+wnGo(108,90,16)
  +`${wnR('c',150,14,240,152,12)}${wnR('t',166,30,160,34,10)}<g class="l" transform="translate(174 36) scale(.9)"><path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></g>`
  +wnBar(200,39,110,'s')+wnBar(200,51,80)+wnR('m',236,82,140,26,12)+wnBar(250,92,100,'t')+wnTick(178,140,8)+wnBar(194,137,150),
 // A newer model: the old one faded on the left, the new one lit up with its sparkle, and what it does going out fast
 // (speed lines): a chat's answer, and background work ticked off
 sol:()=>wnR('t',44,60,72,60,14)+wnStar(80,90,13,'q')+wnGo(126,90,20)
  +wnR('f',172,44,92,92,20)+wnStar(218,90,24)+`<path class="l" d="M272 66h12M268 90h18M272 114h12"/>`
  +wnR('c',296,44,96,34,14)+wnBar(310,58,66)+wnR('c',296,102,96,34,12)+wnBar(310,116,44)+wnTick(372,119,8),
 // A to-do with a link in it (the tinted chip), on its way to what it points at: a sheet (one cell lit) and a slide in front of it
 files:()=>wnR('c',24,46,144,88,12)+wnBar(40,62,96,'s')+wnBar(40,78,112)
  +wnR('t',40,100,104,22,11)+wnBar(52,108,80,'m')
  +wnGo(176,90,14,2)+`${wnR('c',212,14,162,112,10)}<path class="e" d="M212 40h162M212 68h162M212 96h162M264 14v112M320 14v112"/>`+wnR('f',265,41,54,26,0)
  +wnR('c',290,98,116,72,10)+wnBar(304,112,60,'s')+wnBar(304,130,88)+wnBar(304,144,70)+wnR('m',378,108,18,18,4),
 // The owner's profile: their picture and name, then its lines (one lit), each with Edit (pencil) and Remove (cross)
 profile:()=>`${wnR('c',70,14,300,152,12)}${wnC('m',102,44,18)}`+wnBar(130,34,120,'s',8)+wnBar(130,50,80)+wnStar(344,40,9)
  +[0,1,2].map(i=>{const y=86+i*26;return (i===1?wnR('f',84,y-11,272,22,6):'')+wnBar(96,y-3,[52,40,60][i],'s',5)+wnBar(166,y-3,[100,84,112][i],'b',5)
   +`<g class="l" transform="translate(308 ${y-6}) scale(.5)"><path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/></g><path class="q" d="M334 ${y-4}l8 8m0-8-8 8"/>`}).join(''),
 kept:()=>wnKept(false),
 // The recovery key (its groups) and the nightly backups it opens: the newest in front, under its moon
 backup:()=>`${wnR('c',30,50,150,80,12)}${wnC('m',66,90,18)}<g class="k" transform="translate(55 79) scale(.9)"><path d="m15.5 7.5 2.3 2.3a1 1 0 0 0 1.4 0l2.1-2.1a1 1 0 0 0 0-1.4L19 4M21 2l-9.6 9.6"/><circle cx="7.5" cy="15.5" r="5.5"/></g>`
  +wnBar(96,80,64,'s')+[0,1,2].map(i=>wnBar(96+i*24,96,18)).join('')+wnGo(190,90,16)
  +[2,1,0].map(i=>wnR(i?'c':'f',226+i*12,58-i*12,140,100,12)).join('')
  +wnBar(244,78,80,'s')+wnBar(244,94,100)
  +`<g class="l" transform="translate(336 126) scale(.8)"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></g>`+wnBar(244,136,72),
 // The team brief's lines as to-dos: who waits, a line on what they asked, what's at stake, the teammates in touch
 brief:()=>[0,1,2].map(i=>{const y=14+i*52;
  return `${wnR('c',50,y,340,44,10)}${wnC(i===1?'f':'m',74,y+22,11)}`+wnBar(96,y+12,[150,120,138][i],'s')+wnBar(96,y+26,[110,140,96][i])
   +(([x,w])=>wnR('t',x,y+10,w,24,12)+wnBar(x+12,y+19,w-24,'m'))([[270,60],[282,48],[262,68]][i])
   +[0,1].map(j=>wnC(j?'t':'f',356+j*14,y+22,8)).join('')}).join(''),
 // A chat: the app's mark and name, a message on the left and a picture on the right.
 chats:()=>`${wnR('c',90,10,260,160,12)}${wnC('m',112,30,9)}`+wnBar(128,27,90,'s')+`<path class="e" d="M90 50h260"/>`
  +`${wnC('f',112,100,9)}${wnR('c',128,84,140,32,14)}`+wnBar(142,97,104)
  +wnR('m',248,104,86,54,10)+wnC('t',307,119,4)+'<polygon class="k" points="262,146 279,125 296,146"/>',
 // A person's page with their address lit up, and the small composer it opens: To, subject, the message and Send
 compose:()=>`${wnR('c',30,38,160,104,12)}${wnC('m',58,66,14)}`+wnBar(80,58,84,'s')+wnBar(80,72,56)
  +`${wnR('t',44,96,132,28,8)}<g class="l" transform="translate(52 101) scale(.75)"><rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></g>`+wnBar(76,107,88,'m')
  +wnGo(196,90,14,2)
  +wnR('c',230,14,158,152,12)+wnBar(246,30,20,'b')+wnBar(274,30,84,'s')+`<path class="e" d="M230 46h158M230 74h158"/>`+wnBar(246,57,110,'s')
  +wnBar(246,88,126)+wnBar(246,102,112)+wnBar(246,116,84)+`${wnR('m',312,134,62,22,11)}<g class="k" transform="translate(330 137) scale(.66)"><path d="m22 2-7 20-4-9-9-4zM22 2 11 13"/></g>`+wnBar(350,142,14,'t'),
 // Siri: a spoken request (its sound wave over the words said) becomes a to-do
 siri:()=>wnR('c',34,18,216,148,12)+wnC('f',142,70,30)+`<path class="l" d="M130 66v8M136 58v24M142 52v36M148 58v24M154 66v8"/>`
  +wnBar(82,118,120,'s',8)+wnBar(102,134,80)+wnGo(258,112,22)
  +`${wnR('c',304,74,118,76,12)}${wnC('m',326,96,9)}`+wnBar(342,92,64,'s',8)+wnBar(318,116,90)+wnBar(318,130,66),
 // The Machine in the middle, with chats, a mailbox and a calendar connected to it, and room for more
 connect:()=>`<path class="l" stroke-dasharray="2 7" d="M118 90h76M246 78l76-36M246 102l76 36"/>`+wnR('f',190,60,60,60,14)+wnStar(220,87.5,13.5)
  +[[62,62,'<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>'],[326,14,'<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>'],[326,110,'<path d="M8 2v4M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>']]
   .map(([x,y,p])=>`${wnR('c',x,y,56,56,12)}<g class="l" transform="translate(${x+14} ${y+14}) scale(1.17)">${p}</g>`).join('')
  +`${wnC('t',90,148,12)}<path class="l" d="M90 142v12M84 148h12"/>`,
 // A watched page under its eye: one line of it changed (the old one crossed out, the new one in the accent), and that
 // change becomes a to-do
 watch:()=>wnR('c',34,18,216,148,12)+[0,1,2].map(i=>wnC('q',52+i*12,33,3.5)).join('')
  +`<path class="e" d="M34 47h216"/>${wnC('m',232,22,17)}<g class="k" transform="translate(220 10)"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></g>`
  +wnBar(52,60,118,'s',8)+wnBar(52,76,158)+wnR('f',46,90,192,44,8)+wnBar(58,100,96)+`<path class="q" d="M54 103h104"/>`+wnBar(58,116,124,'m')
  +wnBar(52,146,136)+wnGo(258,112,22)
  +`${wnR('c',304,74,118,76,12)}${wnC('m',326,96,9)}`+wnBar(342,92,64,'s',8)+wnBar(318,116,90)+wnBar(318,130,66),
 // Sign-ins coming in: a password manager's key and hidden password, on their way into the saved sign-ins, where the
 // one arriving (lit up) is for the same site as the one there: one marked Work (briefcase), one Personal (house)
 logins:()=>`${wnR('c',40,46,128,88,12)}${wnC('m',70,76,16)}<g class="k" transform="translate(59 65) scale(.9)"><path d="m15.5 7.5 2.3 2.3a1 1 0 0 0 1.4 0l2.1-2.1a1 1 0 0 0 0-1.4L19 4M21 2l-9.6 9.6"/><circle cx="7.5" cy="15.5" r="5.5"/></g>`
  +wnBar(96,70,52,'s')+wnBar(96,82,36)+[0,1,2,3,4].map(i=>wnC('b',60+i*12,114,3.5)).join('')
  +wnGo(176,90,16)+wnR('c',214,18,160,148,12)+wnBar(230,32,64,'s')+`<path class="e" d="M214 48h160"/>${wnR('f',222,55,144,34,8)}`
  +[['m',56,'<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>'],['m',42,'<path d="M3 10l9-7 9 7v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1zM9 21v-7h6v7"/>'],['t',36]].map(([c,w,p],i)=>{const y=72+i*38;
   return wnR(c,232,y-10,20,20,6)+wnBar(262,y-8,i<2?66:54,'s')+wnBar(262,y+3,w)+(p?`${wnC('t',350,y,12)}<g class="l" transform="translate(342.2 ${y-7.8}) scale(.65)">${p}</g>`:'')}).join(''),
 // A page in the browser whose fields fill in one after another, each done, with a quick mark (a bolt) on it
 formfill:()=>wnR('c',110,18,220,148,12)+[0,1,2].map(i=>wnC('q',128+i*12,33,3.5)).join('')+'<path class="e" d="M110 47h220"/>'
  +[70,102,134].map((y,i)=>wnBar(128,y-3,40,'s')+wnR('f',178,y-12,108,24,6)+wnBar(188,y-3,[72,54,64][i],'m')+wnTick(306,y,9)).join('')
  +wnC('m',330,22,17)+'<path class="k" d="M333 11l-9 13h7l-2 9 9-13h-7z"/>',
 shop:()=>wnChoice()+`<path class="l" d="M320 68h10l7 31h39l6-24h-50m10 35h2m24 0h2"/>`,
 new:()=>wnStar(220,90,24)};
let wn;
// One view: its picture, dot and text; Back (not on the first) left, Next right, Done in Next's place on the last.
// All changes opens the full changelog on the site (docs/changelog.md, themachine.computer/changelog).
function whatsNewGo(i){const d=$('#whats-new'),n=wn.list.length;if(!(i>=0&&i<n))return;const was=wn.i;wn.i=i;const last=i===n-1,acts=d.querySelector('.wn-acts'),a=document.activeElement,held=acts.contains(a)&&(a.classList.contains('primary')?'.primary':'.ghost');
 // the way in is set before the view comes up
 d.classList.toggle('wn-back',i<was);void d.offsetWidth;
 for(const sel of ['.wn-art','.wn-view','.wn-dots button'])d.querySelectorAll(sel).forEach((x,j)=>x.classList.toggle('on',j===i));
 d.querySelectorAll('.wn-dots button').forEach((b,j)=>b.toggleAttribute('aria-current',j===i));
 d.querySelectorAll('.wn-view h2').forEach((h,j)=>h.id=j===i?'wn-title':'');
 setHTML(acts,html`${i?html`<button type="button" class="ghost" data-wn-go="${i-1}">Back</button>`:''}<a href="https://themachine.computer/changelog" target="_blank" rel="noopener">All changes</a><button type="button" class="primary" ${last?'data-wn-close':html`data-wn-go="${i+1}"`}>${last?t('Done'):t('Next')}</button>`);
 // Enter keeps going
 if(held)(acts.querySelector(held)||acts.querySelector('.primary')).focus()}
function whatsNewOpen(n){const list=(n?.entries||[]).slice(0,5);if(!list.length||document.querySelector('dialog[open]'))return;
 let d=$('#whats-new');
 if(!d){d=document.body.appendChild(make('dialog',{id:'whats-new',tabindex:-1,'aria-labelledby':'wn-title'}));
  d.onclose=()=>{if(state?.whats_new){state.whats_new=null;sharePost('whats_new_seen',{}).catch(()=>{})}};
  d.onkeydown=e=>{const by={ArrowRight:1,ArrowLeft:-1}[e.key];if(by&&!e.altKey&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey){e.preventDefault();whatsNewGo(wn.i+by)}};
  let sw=null;
  d.addEventListener('touchstart',e=>{sw=e.touches.length===1?e.touches[0]:null},{passive:true});
  d.addEventListener('touchend',e=>{const t=e.changedTouches[0],dx=t.clientX-sw?.clientX;if(sw&&Math.abs(dx)>48&&Math.abs(dx)>1.5*Math.abs(t.clientY-sw.clientY))whatsNewGo(wn.i+(dx<0?1:-1));sw=null},{passive:true});
  d.onclick=e=>{const a=e.target.closest('button')?.dataset||{};
   // An entry runs a palette command by its id, or opens Search.
   if(a.wnRun){d.close();if(a.wnRun==='search')return palOpen();const ctx=kbCtx(),act=actsFor(ctx).find(x=>x.id===a.wnRun);if(act)actRun(act,ctx)}
   else if(a.wnGo)whatsNewGo(+a.wnGo);else if('wnClose'in a)d.close();
   // The dialog is the click target on the backdrop and on its own padding. Close only on the backdrop.
   else if(e.target===d){const r=d.getBoundingClientRect(),{clientX:x,clientY:y}=e;if(x<r.left||x>r.right||y<r.top||y>r.bottom)d.close()}}}
 const drawn=list.some(e=>WN_ART[e.art]);wn={list,i:0};
 setHTML(d,html`<button type="button" class="wn-x${drawn?' on-art':''}" data-wn-close aria-label="Close">×</button>${drawn?html`<div class="wn-arts" aria-hidden="true">${list.map(e=>html`<div class="wn-art"><svg viewBox="0 0 440 180">${raw((WN_ART[e.art]||WN_ART.new)())}</svg></div>`)}</div>`:''}${list.length>1?html`<div class="wn-dots" translate="no">${list.map((e,i)=>html`<button type="button" data-wn-go="${i}" aria-label="${e.title}"></button>`)}</div>`:''}<div class="wn-views" translate="no">${list.map(e=>html`<div class="wn-view"><h2>${e.title}</h2><p>${e.text}</p>${e.action?html`<button type="button" class="wn-run" data-wn-run="${e.action.run}">${e.action.label}</button>`:''}</div>`)}</div><div class="wn-acts"></div>`);
 // no button lit up: Tab reaches them, Esc closes
 whatsNewGo(0);d.showModal();d.focus()}
