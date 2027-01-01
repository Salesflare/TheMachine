// What's new (state.whats_new, machine/store/whats_new.py): a small dialog with this morning's pick of features shipped
// since this person got started, at most five (and the phone assistant's), one per view: picture, title, text and the
// entry's button. Back and Next stay in one place, Done on the last; dots, arrow keys and a swipe step too. Closing it any way marks them seen
// (whats_new_seen).
// Lazy (dashboard_parts.LAZY), loaded by shell-tabs.js whatsNewMaybe.
// Pictures ('art'), 440 by 180, no words: c card, f accent tint with accent edge, b text line, s title, m/t accent and
// its tint, e edge in a card, l accent line, k line on the accent, q quiet line. `new` stands in for a missing one.
// An entry with a real screenshot (`shot`, its alt text) shows that instead, in the page's light or dark (brand/news, made by
// sandbox/whats_new_shots.mjs).
// Shared shapes: wnR a rounded box, wnC a dot or ring, wnBar a line of text, wnTick a done mark, wnStar a sparkle
// (center, size), wnGo the dashed way from one thing to the next with its arrowhead (g after the dashes)
const wnStar=(x,y,s,c='m')=>`<path class="${c}" transform="translate(${x} ${y}) scale(${s})" d="M0 -1l.3 .7 .7 .3-.7 .3-.3 .7-.3-.7-.7-.3 .7-.3z"/>`;
const wnGo=(x,y,w,g=4)=>`<path class="l" stroke-dasharray="2 7" d="M${x} ${y}h${w}"/><path class="l" d="M${x+w+g} ${y-7}l7 7-7 7"/>`;
const wnR=(c,x,y,w,h,r)=>`<rect class="${c}" x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}"/>`;
const wnC=(c,x,y,r)=>`<circle class="${c}" cx="${x}" cy="${y}" r="${r}"/>`;
const wnBar=(x,y,w,c='b',h=6)=>wnR(c,x,y,w,h,h/2);
const wnTick=(x,y,r=10)=>`${wnC('m',x,y,r)}<path class="k" d="M${x-4.5} ${y+.5}l3.2 3.2 6-6.6"/>`;
const wnIcon=(name,c,x,y,s)=>`<g class="${c}" transform="translate(${x} ${y}) scale(${s})">${ICONS[name]}</g>`;
const wnKey=(x,y)=>`<g class="k" transform="translate(${x} ${y})"><circle cx="6" cy="16" r="5"/><path d="m10 12 9-9m-3 3 3 3m-6 0 3 3"/></g>`;
const wnChoice=()=>wnR('c',40,40,186,100,12)+wnBar(56,58,90,'s')+wnBar(56,80,150)+wnBar(56,94,110)+wnTick(204,118,9);
// A task list moving, or half-typed text returning after a reload, with its cursor still where it was.
const wnKept=(move,less)=>[30,250].map(x=>wnR('c',x,34,140,112,12)+wnBar(x+16,50,60,'s')+`<path class="e" d="M${x} 66h140"/>`+wnBar(x+16,80,108)
 +(less&&x===250?'':wnBar(x+16,94,92)+(less?wnTick(x+24,118,8)+wnBar(x+38,115,76):wnBar(x+16,108,52,'m')+`<path class="l" d="M${x+74} 104v14"/>`))).join('')
 +(move?wnGo(178,90,56):wnC('f',210,90,24)+'<path class="l" d="M201 94a10 10 0 1 0 1-10l-2 3m0-6v6h6"/>');
// A chat: its header, then a picture or a reply with a done mark between messages.
const wnChat=history=>wnR('c',90,10,260,160,12)+wnC('m',112,30,9)+wnBar(128,27,90,'s')+'<path class="e" d="M90 50h260"/>'
  +wnC('f',112,history?77:100,9)+wnR('c',128,history?61:84,140,32,14)+wnBar(142,history?74:97,104)
  +(history?wnTick(192,109,8)+wnBar(207,106,48)+wnR('f',215,125,119,32,14)+wnBar(229,138,92,'m')
   :wnR('m',248,104,86,54,10)+wnC('t',307,119,4)+'<polygon class="k" points="262,146 279,125 296,146"/>');
const wnTask=()=>wnR('c',304,74,118,76,12)+wnC('m',326,96,9)+wnBar(342,92,64,'s',8)+wnBar(318,116,90)+wnBar(318,130,66);
const wnTaskRows=n=>wnR('c',30,18,380,144,14)
 +[0,1,2].slice(0,n).map(i=>wnC('q',52,48+i*37,7)+wnBar(69,45+i*37,112,'s')+wnR('t',320,38+i*37,70,20,10)).join('');
const wnFind=y=>wnR('c',60,y,320,38,19)+`<circle class="l" cx="82" cy="${y+17}" r="6"/><path class="l" d="m87 ${y+22} 5 5"/>`;  // a search field
const WN_ART={
 aiwork:()=>wnChoice()+wnGo(236,90,34)+wnTick(342,90),
 picker:()=>wnChoice(),
 // The approved first step and the follow-up it leads to.
 liseq:()=>wnKept(true)+wnTick(100,124),
 goals:()=>wnTaskRows(3),
 todosections:()=>wnTaskRows(2)+wnBar(52,122,96,'s')+'<path class="e" d="M30 105h380m-36 16 6 6 6-6"/>',
 draftoptions:()=>wnChoice()+wnR('f',250,40,150,60,12)+wnBar(266,62,90,'s')+wnR('t',250,116,80,18,9)+wnR('t',338,116,62,18,9),
 // What was asked in a chat, and that it comes back
 repeat:()=>wnChoice()+wnGo(236,90,34)+wnC('f',342,90,34)+'<path class="l" d="m356 72 6 6-6 6M362 78h-26a10 10 0 0 0-10 10v2M328 108l-6-6 6-6M322 102h26a10 10 0 0 0 10-10v-2"/>',
 // A clock at its hour, then done
 // Two voices at once: one speaks while the other's line comes in under it
 talk:()=>wnC('m',84,66,20)+wnC('f',356,122,20)
  +[14,30,46,24,52,34,18,40,26,12].map((h,i)=>`<path class="l" d="M${126+i*13} ${66-h/2}v${h}"/>`).join('')
  +[12,26,38,20,44,30,16].map((h,i)=>`<path class="q" d="M${236+i*13} ${122-h/2}v${h}"/>`).join(''),
 // A bill: the account it had before crossed out, the other one lit up with a warning
 bill:()=>wnR('c',110,12,220,156,12)+wnBar(130,32,70,'s',8)+wnBar(130,52,150)+wnBar(130,76,116)+'<path class="q" d="M124 79h128"/>'
  +wnR('f',122,96,196,40,8)+wnBar(134,113,116,'m')+wnC('m',296,116,11)+'<path class="k" d="M296 110v6.5m0 4.6v.1"/>'+wnBar(130,150,90),
 // A round watch: the time, the robot, and the count of what needs you
 face:()=>'<path class="c" d="M188 6h64l8 24h-80zM188 174h64l8-24h-80z"/>'+wnC('c',220,90,72)+wnBar(192,44,56,'s',12)+wnR('m',194,72,52,42,13)+wnC('t',209,93,5)+wnC('t',231,93,5)
  +wnC('f',250,70,10)+wnBar(196,128,48,'m',5),
 // The robot three times: he listens, works with his wrench, and is done
 moods:()=>[72,220,368].map((x,i)=>wnR('c',x-58,18,116,144,12)+wnR(i===2?'m':'f',x-30,52,60,46,13)+(i===1?`<path class="l" d="M${x-16} 70l8 5-8 5M${x+16} 70l-8 5 8 5"/>`:i?wnTick(x,75,11):wnC('m',x-12,74,5)+wnC('m',x+12,74,5))+wnBar(x-20,104,14,'s')+wnBar(x+6,104,14,'s')+wnBar(x-34,134,68)).join('')
  +'<path class="l" d="M36 66a14 14 0 0 0 0 18M29 59a25 25 0 0 0 0 32"/>'+'<path class="l" d="M256 93l8-16M260 64a7 7 0 1 0 12 4l-5 3-5-3z"/>',
 // A list of events with their days, and the one button for all of them
 calsteps:()=>wnR('c',90,10,260,160,12)+[0,1,2].map(i=>wnR('f',108,26+i*32,24,22,6)+wnBar(114,34+i*32,12,'m')+wnBar(146,30+i*32,[110,84,132][i],'s')+wnBar(146,40+i*32,70)+wnTick(328,37+i*32,8)).join('')
  +wnR('m',108,130,96,26,13)+wnBar(128,140,56,'t'),
 // Sites ticked in a list, each with its own line
 sites:()=>wnR('c',50,14,340,152,12)+[0,1,2].map(i=>wnTick(76,42+i*48,9)+wnBar(98,33+i*48,[120,92,140][i],'s')+wnBar(98,45+i*48,64)
  +`<path class="l" d="M282 ${[52,96,150][i]}l20 ${[-8,-4,-12][i]} 18 ${[3,-8,4][i]} 20 ${[-12,2,-12][i]} 22 ${[-4,-6,-3][i]}"/>`).join(''),
 ontime:()=>wnC('f',130,90,46)+'<path class="l" d="M130 60v30l-20-12"/>'+wnGo(202,90,34)+wnC('f',318,90,46)+wnTick(318,90),
 // A clock, and the message it waits for
 snoozereply:()=>wnC('f',130,90,46)+'<path class="l" d="M130 60v30l-20-12"/>'+wnGo(202,90,34)+wnR('f',266,58,120,64,14)+wnBar(284,78,76)+wnBar(284,96,48),
 explain:()=>wnChoice()+wnGo(236,90,34)+wnR('f',288,60,110,60,10),
 stop:()=>wnChat()+wnR('f',320,130,20,20,4),
 // What it is doing goes on, and one more message comes in under it
 addwhile:()=>wnR('c',90,10,260,160,12)+[116,130,144].map(x=>wnC('m',x,40,4)).join('')+wnBar(160,37,96,'s')+wnBar(112,58,150,'s')+wnBar(112,74,118,'s')+wnR('f',204,104,126,42,14)+wnBar(220,116,94)+wnBar(220,129,60)+'<path class="l" stroke-dasharray="2 7" d="M412 125h-42"/><path class="l" d="m370 118-7 7 7 7"/>',
 rxpick:()=>wnChat()+wnR('f',146,43,148,33,16)+wnTick(220,60),
 inbox:()=>wnChat()+wnR('c',14,10,70,160,12),
 // A question in the search, and the one person with the role it names
 askrole:()=>wnFind(22)+wnBar(104,38,70,'s')+wnBar(182,38,52,'m')+wnBar(242,38,90,'s')
  +wnR('c',110,82,220,76,12)+wnC('m',142,120,15)+wnBar(170,104,96,'s',8)+wnR('t',170,122,72,20,10)+wnBar(182,129,48,'m'),
 // A sentence in the search, the filters it became, and the two people they keep
 describe:()=>wnFind(14)+wnBar(104,30,196,'s')+wnR('t',60,64,92,24,12)+wnBar(74,73,50,'m')+wnR('t',160,64,76,24,12)+wnBar(174,73,34,'m')+wnR('t',244,64,108,24,12)+wnBar(258,73,66,'m')
  +[104,140].map((y,i)=>wnR('c',60,y,320,30,10)+wnC('m',80,y+15,8)+wnBar(98,y+12,i?84:110,'s')+wnBar(i?200:226,y+12,i?90:70)).join(''),
 inboxwide:()=>WN_ART.inbox()+wnR('f',356,10,70,160,12),
 // A done mark between messages, beside a new dot and a linked promise.
 inboxhistory:()=>wnChat(true)+wnR('c',14,10,70,160,12)+wnC('m',29,36,4)+wnBar(40,33,32,'s')
  +wnBar(28,62,42,'m',4)+'<path class="l" d="M28 70h42"/>',
 inboxjump:()=>wnChat()+wnGo(46,90,25),
 slackreply:()=>wnChat()+wnGo(364,144,16),
 ticks:()=>wnChat()+'<path class="k" d="m304 142 4 4 8-8m-3 6 2 2 8-8"/>',
 taskimport:()=>wnKept(true),
 // The to-do list clears two rows and leaves one thing to do.
 lessnoise:()=>wnKept(true,true),
 taskactions:()=>wnTaskRows(3)
  +wnR('f',186,67,204,99,12)+wnBar(201,83,103,'s')+wnBar(201,103,166)+wnBar(201,116,125)
  +wnR('m',201,135,66,17,8)+wnBar(218,141,32,'t'),
 // The phone's + menu, with the meeting recorder highlighted.
 recordplus:()=>wnR('c',113,12,214,156,16)+wnBar(131,32,64,'s')+wnC('m',305,35,12)
  +'<path class="k" d="M305 30v10m-5-5h10"/>'+wnR('c',155,53,162,100,10)+wnBar(168,67,71)
  +wnR('f',162,83,148,34,6)+wnBar(195,97,91,'m')+wnBar(168,132,59)
  +wnR('l',175,91,7,12,3.5)+'<path class="l" d="M172 100a6.5 6.5 0 0 0 13 0m-6.5 6.5V110"/>',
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
  +wnC('m',392,90,20)+wnIcon('telegram','k',383,81,.75),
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
 profile:()=>wnR('c',70,14,300,152,12)+wnC('m',102,44,18)+wnBar(130,34,120,'s',8)+wnBar(130,50,80)+wnStar(344,40,9)
  +[0,1,2].map(i=>{const y=86+i*26;return (i===1?wnR('f',84,y-11,272,22,6):'')+wnBar(96,y-3,[52,40,60][i],'s',5)+wnBar(166,y-3,[100,84,112][i],'b',5)
   +`<path class="l" d="M309 ${y+5}l2-4 6-6 2 2-6 6z"/><path class="q" d="M334 ${y-4}l8 8m0-8-8 8"/>`}).join(''),
 kept:()=>wnKept(false),
 // The team brief's lines as to-dos: who waits, a line on what they asked, what's at stake, the teammates in touch
 brief:()=>[[270,60],[282,48],[262,68]].map(([x,w],i)=>{const y=14+i*52;
  return wnR('c',50,y,340,44,10)+wnC(i===1?'f':'m',74,y+22,11)+wnBar(96,y+12,[150,120,138][i],'s')+wnBar(96,y+26,[110,140,96][i])
   +wnR('t',x,y+10,w,24,12)+wnBar(x+12,y+19,w-24,'m')
   +[0,1].map(j=>wnC(j?'t':'f',356+j*14,y+22,8)).join('')}).join(''),
 chats:()=>wnChat(),
 // A to-do being picked, and its draft that is there
 writing:()=>wnR('c',90,20,260,140,12)+wnBar(110,40,96,'s')+[190,214,176].map((w,i)=>wnBar(110,66+i*18,w)).join('')+wnBar(110,120,92,'m')+'<path class="l" d="M210 115v16"/>',
 opened:()=>wnChoice()+wnGo(236,90,34)+wnR('f',288,48,112,84,10)+wnStar(306,68,7.5)+[60,88,72].map((w,i)=>wnBar(i?300:320,64+i*20,w,'m')).join(''),
 // An email being written, with the line over its box lit up: a teammate and what they did
 teammate:()=>wnR('c',70,12,300,156,12)+wnBar(90,30,20,'b')+wnBar(118,30,96,'s')+'<path class="e" d="M70 48h300"/>'
  +wnR('f',84,58,190,32,10)+wnC('m',102,74,9)+wnBar(119,71,138,'m')
  +wnBar(90,106,210)+wnBar(90,120,176)+wnR('m',290,136,64,20,10)+wnBar(307,143,30,'t'),
 // A person's page with their address lit up, and the small composer it opens: To, subject, the message and Send
 compose:()=>wnR('c',30,38,160,104,12)+wnC('m',58,66,14)+wnBar(80,58,84,'s')+wnBar(80,72,56)
  +wnR('t',44,96,132,28,8)+wnIcon('gmail','l',52,101,.75)+wnBar(76,107,88,'m')
  +wnGo(196,90,14,2)
  +wnR('c',230,14,158,152,12)+wnBar(246,30,20,'b')+wnBar(274,30,84,'s')+`<path class="e" d="M230 46h158M230 74h158"/>`+wnBar(246,57,110,'s')
  +wnBar(246,88,126)+wnBar(246,102,112)+wnBar(246,116,84)+wnR('m',312,134,62,22,11)+wnIcon('telegram','k',330,137,.66)+wnBar(350,142,14,'t'),
 // Siri: a spoken request (its sound wave over the words said) becomes a to-do
 siri:()=>wnR('c',34,18,216,148,12)+wnC('f',142,70,30)+`<path class="l" d="M130 66v8M136 58v24M142 52v36M148 58v24M154 66v8"/>`
  +wnBar(82,118,120,'s',8)+wnBar(102,134,80)+wnGo(258,112,22)
  +wnTask(),
 // A voice note (its play button and sound wave), and under it what was said, lit up
 voicenote:()=>wnR('c',90,10,260,160,12)+wnC('m',112,32,9)+wnBar(128,29,90,'s')+'<path class="e" d="M90 52h260"/>'
  +wnR('m',108,64,190,34,14)+'<polygon class="k" points="122,73 122,89 135,81"/>'
  +`<path class="k" fill="none" d="${[4,9,14,7,11,16,9,5,12,15,8,4,10,6].map((h,i)=>`M${150+i*10} ${81-h/2}v${h}`).join('')}"/>`
  +wnR('f',108,106,224,52,12)+wnBar(122,118,186)+wnBar(122,130,196)+wnBar(122,142,112),
 // The Machine in the middle, with chats, a mailbox and a calendar connected to it, and room for more
 connect:()=>`<path class="l" stroke-dasharray="2 7" d="M118 90h76M246 78l76-36M246 102l76 36"/>`+wnR('f',190,60,60,60,14)+wnStar(220,87.5,13.5)
  +[[62,62,'whatsapp'],[326,14,'gmail'],[326,110,'calendar']]
   .map(([x,y,n])=>wnR('c',x,y,56,56,12)+wnIcon(n,'l',x+14,y+14,1.17)).join('')
  +`${wnC('t',90,148,12)}<path class="l" d="M90 142v12M84 148h12"/>`,
 // A watched page under its eye: one line of it changed (the old one crossed out, the new one in the accent), and that
 // change becomes a to-do
 watch:()=>wnR('c',34,18,216,148,12)+[0,1,2].map(i=>wnC('q',52+i*12,33,3.5)).join('')
  +'<path class="e" d="M34 47h216"/>'+wnC('m',232,22,17)+wnC('k',232,22,3)+'<path class="k" d="M222 22q10-14 20 0-10 14-20 0z"/>'
  +wnBar(52,60,118,'s',8)+wnBar(52,76,158)+wnR('f',46,90,192,44,8)+wnBar(58,100,96)+`<path class="q" d="M54 103h104"/>`+wnBar(58,116,124,'m')
  +wnBar(52,146,136)+wnGo(258,112,22)
  +wnTask(),
 // Sign-ins coming in: a password manager's key and hidden password, on their way into the saved sign-ins, where the
 // one arriving (lit up) is for the same site as the one there: one marked Work (briefcase), one Personal (house)
 logins:()=>wnR('c',40,46,128,88,12)+wnC('m',70,76,16)+wnKey(59,66)
  +wnBar(96,70,52,'s')+wnBar(96,82,36)+[0,1,2,3,4].map(i=>wnC('b',60+i*12,114,3.5)).join('')
  +wnGo(176,90,16)+wnR('c',214,18,160,148,12)+wnBar(230,32,64,'s')+`<path class="e" d="M214 48h160"/>${wnR('f',222,55,144,34,8)}`
  +[56,42,36].map((w,i)=>{const y=72+i*38;
   return wnR(i<2?'m':'t',232,y-10,20,20,6)+wnBar(262,y-8,i<2?66:54,'s')+wnBar(262,y+3,w)
    +(i<2?wnC('t',350,y,12)+`<path class="l" d="M344 ${y} ${i?'l6-5 6 5v6h-12z':'v-3h12v9h-12z m4-3v-3h4v3'}"/>`:'')}).join(''),
 // A page in the browser whose fields fill in one after another, each done, with a quick mark (a bolt) on it
 formfill:()=>wnR('c',110,18,220,148,12)+[0,1,2].map(i=>wnC('q',128+i*12,33,3.5)).join('')+'<path class="e" d="M110 47h220"/>'
  +[70,102,134].map((y,i)=>wnBar(128,y-3,40,'s')+wnR('f',178,y-12,108,24,6)+wnBar(188,y-3,[72,54,64][i],'m')+wnTick(306,y,9)).join('')
  +wnC('m',330,22,17)+'<path class="k" d="M333 11l-9 13h7l-2 9 9-13h-7z"/>',
 shop:()=>wnChoice()+`<path class="l" d="M320 68h10l7 31h39l6-24h-50m10 35h2m24 0h2"/>`,
 new:()=>wnStar(220,90,24)};
let wn;
// One view: its picture, dot and text; Back (not on the first) left, Next right, Done in Next's place on the last.
// All changes opens the full changelog on the site (docs/changelog.md, themachine.computer/changelog).
function whatsNewGo(i){const d=$('#whats-new'),{n,i:was}=wn;if(i<0||i>=n)return;wn.i=i;const last=i===n-1,acts=d.querySelector('.wn-acts'),a=document.activeElement,held=acts.contains(a)&&(a.matches('.primary')?'.primary':'.ghost');
 // the way in is set before the view comes up
 d.classList.toggle('wn-back',i<was);void d.offsetWidth;
 // Each group in the dialog has one element per entry, or is absent.
 d.querySelectorAll('.wn-art,.wn-dots button,.wn-view').forEach((x,j)=>{const on=j%n===i;x.classList.toggle('on',on);if(x.matches('button'))x.toggleAttribute('aria-current',on);if(x.matches('.wn-view'))x.firstElementChild.id=on?'wn-title':''});
 setHTML(acts,html`${i?html`<button type="button" class="ghost" data-wn-go="${i-1}">Back</button>`:''}<a href="https://themachine.computer/changelog" target="_blank" rel="noopener">All changes</a><button type="button" class="primary" ${last?'data-wn-close':html`data-wn-go="${i+1}"`}>${last?t('Done'):t('Next')}</button>`);
 // Enter keeps going
 if(held)(acts.querySelector(held)||acts.querySelector('.primary')).focus()}
// An entry for the phone's assistant (`app`) only where the app can be it and isn't yet: the phone says so itself, and what
// it leaves out isn't marked seen (unshown)
async function whatsNewOpen(n){const all=n?.entries||[];let held='';
 if(all.some(e=>e.app)){try{held=(await window.machinePhone?.assistant?.())?.state}catch{}if(!quietNow())return}
 const apps=all.filter(e=>e.app),can=held==='off',list=[...all.filter(e=>!e.app).slice(0,5),...can?apps:[]],unshown=can?[]:apps.map(e=>e.id);if(!list.length||document.querySelector('dialog[open]'))return;
 let d=$('#whats-new');
 if(!d){d=document.body.appendChild(make('dialog',{id:'whats-new',tabindex:-1,'aria-labelledby':'wn-title'}));
  d.onclose=()=>{if(state?.whats_new){state.whats_new=null;sharePost('whats_new_seen',wn.unshown.length?{unshown:wn.unshown}:{}).catch(()=>{})}};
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
 const drawn=list.some(e=>WN_ART[e.art]||e.shot),theme=document.documentElement.dataset.theme||(matchMedia('(prefers-color-scheme:light)').matches?'light':'dark');wn={n:list.length,i:0,unshown};
 setHTML(d,html`<button type="button" class="wn-x${drawn?' on-art':''}" data-wn-close aria-label="Close">×</button>${drawn?html`<div class="wn-arts" translate="no">${list.map(e=>e.shot?html`<div class="wn-art"><img src="/brand/news/${e.id}-${theme}.webp" width="440" height="180" alt="${e.shot}"></div>`:html`<div class="wn-art" aria-hidden="true"><svg viewBox="0 0 440 180">${raw((WN_ART[e.art]||WN_ART.new)())}</svg></div>`)}</div>`:''}${list.length>1?html`<div class="wn-dots" translate="no">${list.map((e,i)=>html`<button type="button" data-wn-go="${i}" aria-label="${e.title}"></button>`)}</div>`:''}<div class="wn-views" translate="no">${list.map(e=>html`<div class="wn-view"><h2>${e.title}</h2><p>${e.text}</p>${e.action?html`<button type="button" class="wn-run" data-wn-run="${e.action.run}">${e.action.label}</button>`:''}</div>`)}</div><div class="wn-acts"></div>`);
 // no button lit up: Tab reaches them, Esc closes
 whatsNewGo(0);d.showModal();d.focus()}
