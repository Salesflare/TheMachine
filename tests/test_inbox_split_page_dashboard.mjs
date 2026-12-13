import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {alignAudit,checkAlign} from './align_audit.mjs';
import {inkAudit} from './ink_audit.mjs';
const {chromium}=await import('./browser.mjs');

// The Inbox side by side (inbox-split.js) is an app view as tall as the window: the page itself never scrolls and has
// no bar of its own, no footer under it, the title stays in view; only the list and the open conversation scroll, each
// in its pane. Moving between a short chat, a long chat and a long email thread (by tap and by key) keeps it so. A phone
// keeps the page as it was: the list, the footer under it, a tap opens the pushed screen. A person's photo shows in
// their row and the window's head (else initials); an email's head is a chat's, its long thread folded as Gmail's; a
// chat's own bubbles are green in dark mode too, readable (AA). A tap anywhere on the window's head (its empty space too)
// or ⋮'s Conversation info opens Conversation info, the person's page in it; Back and ⋮ keep their own.
// Answers come from the real handlers (tests/test_message_reply.py dump_channels, made-up messages), the threads made
// longer here; a stand-in server, so nothing is ever sent. INBOX_SPLIT_SHOTS=dir saves screenshots.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,NOW=Date.parse('2026-12-08T15:00:00Z');
// grp: a WhatsApp group (dump_channels GROUP), its head the group's, its info its members
const mail=rows.findIndex(r=>r.channel==='email'),wa=rows.findIndex(r=>r.channel==='whatsapp'&&!data.reply[r.id].group),li=rows.findIndex(r=>r.channel==='linkedin'),
 grp=rows.findIndex(r=>r.channel==='whatsapp'&&data.reply[r.id].group);
assert.ok(mail>=0&&wa>=0&&li>=0&&grp>=0);
// Current to-dos, a waiting to-do and a promise get a line; older closed responses must not draw a to-do line.
Object.assign(rows[li],{state:'todo',todo:'e'.repeat(16),title:'Send Sam the pilot dates'});
const TODOS={intercom:['waiting','Waiting on Dana: switching plans'],slack:['done','Send Rae the launch notes'],teams:['todo','Go through Kai\'s notes in the doc'],
 telegram:['promise','Bring the projector to the booth'],email:['dismissed','Confirm the booth quote']};
rows.forEach((r,i)=>{const t=TODOS[r.channel];if(t)Object.assign(r,t[0]==='promise'?{state:t[0],promise:40+i,by:'them',promiser:'Kai Mora',title:`${t[1]} <b>early</b>`,due:'2026-12-16'}:{state:t[0],todo:(i+1).toString(16).repeat(16),title:t[1]})});
// the Slack channel (dump_channels CHANNEL, a place titled by its name): its circle has the channel's #, never "?"
const slackRow=rows.find(r=>r.channel==='slack'&&data.reply[r.id].group);assert.equal(slackRow.who,'#launch');
// the email's window's head is who it's with by first name ("Mila, Theo, Ann": it went to three), never "Name
// <address>" or one of them alone; its subject a long one, the page's title under the head, whole and wrapping
data.reply[rows[mail].id].subject='Re: The booth quote for the spring fair, the load-in times and who brings the banner';
// a long email thread and a long chat; the WhatsApp one stays two lines
const para='The venue moved the load-in to the morning, so the booth has to be up by nine. '.repeat(6);
const at=(i,base)=>new Date(Date.parse(base)-(41-i)*60000).toISOString().replace('.000Z','+00:00');
{const a=data.originals[`event=${rows[mail].id}`].around,first=a.before[0];
 a.before=Array.from({length:30},(_,i)=>({...first,event_id:1000+i,key:`long${i}@x.example`,occurred_at:at(i,first.occurred_at),body:`${i+1}. ${para}`,url:`https://mail.google.com/mail/u/0/#all/long${i}`}));
 a.before[29].unread=true}  // unread in the mailbox: open
{const o=data.originals[`event=${rows[li].id}`],first=o.originals[0];
 o.around={event_id:first.event_id,earlier:false,after:[],before:Array.from({length:40},(_,i)=>({...first,event_id:2000+i,key:`li${i}`,from:i%2?'You':rows[li].who,occurred_at:at(i,first.occurred_at),body:`Line ${i+1}: when works for a call about the booth?`}))}}
// the Graph's photo of the one person in the WhatsApp chat and the email's sender (message_view.event_photos); the
// email went to three people, so its window's head is the group's, no one's photo (message_reply sends none)
const PIC='api/person-photo?p='+'c'.repeat(32);
for(const i of [wa,mail])rows[i].pic=PIC;data.reply[rows[wa].id].pic=PIC;
// who the Graph knows (message_reply's node and nodes): the WhatsApp chat's person, two of the email's three people;
// the email's newest message long, as a real reply chain's
const NODES={'p:cleo':'Cleo Ortiz','p:mila':'Mila Under','p:theo':'Theo Park'};
data.reply[rows[wa].id].node='p:cleo';
{const r=data.reply[rows[mail].id];r.people={...r.people,cc:['Theo Park <theo@north.example>','Ann Other <ann@else.example>']};r.group=[...r.group,'Ann'];
 r.nodes={'mila@north.example':{node:'p:mila',pic:PIC},'theo@north.example':{node:'p:theo'}};
 // two mailboxes to send from, each with its signature (message_reply_from)
 r.senders=[{account_id:'work',from:r.from},{account_id:'home',from:'me@home.example'}];r.signatures={work:'Booth team\nNorth fair',home:'Sent from home'};
 // the newest with a long body and two files: a picture shows its preview, a PDF its icon, each a download
 const o=data.originals[`event=${rows[mail].id}`].originals[0];o.body=[o.body,...Array.from({length:40},(_,i)=>`${i+1}. ${para.slice(0,160)}`)].join('\n\n');
 o.attachments=[{part:'1',name:'Booth layout.png',mime:'image/png',size:182000},{part:'2',name:'Quote for the spring fair.pdf',mime:'application/pdf',size:48000}]}
// Conversation info (message_info): the email's people with their role, its organization, project, files and to-dos
// (two open, one done); the chat's person (its top, so no People), their number, to-dos, photos, links and the
// organizations the Graph has for them (one named as they are: their own domain). An email's people are the ones on it,
// each with their address, the Graph's page for the ones it has. The group's: the real handler's (dump_channels)
// the chat's open to-do longer than a phone's row: it ends in "…" in its row
const LAMP='Pick up the desk lamp and the two oak chairs from the shop on the corner before it closes';
const IMG='data:image/png;base64,'+readFileSync(new URL('../brand/avatar-blink.png',import.meta.url)).toString('base64');
data.info={...data.info,[rows[mail].id]:{people:[{id:'p:mila',name:'Mila Under',role:'Head of ops',org:{id:'o:north',name:'North'},photo:PIC,addr:'mila@north.example'},
  {id:'p:theo',name:'Theo Park',role:null,addr:'theo@north.example'},{name:'Ann Other',addr:'ann@else.example'}],
 orgs:[{id:'o:north',name:'North',domain:'north.example'}],projects:[{id:'project:7',name:'Pilot rollout'}],
 files:['Pilot plan.pdf','Budget.xlsx','Kickoff notes.docx','Floor plan.png'].map(name=>({name,type:'',event:rows[mail].id})),
 todos:[{id:'a'.repeat(16),title:'Send the pilot plan'},{id:'b'.repeat(16),title:'Book the kickoff'},{id:'c'.repeat(16),title:'Share the contract',done:true}]},
 [rows[wa].id]:{head:{line:'+15550100123'},people:[{id:'p:cleo',name:'Cleo Ortiz',role:'Friend',photo:PIC,org:{id:'org:cleo.example',name:'Cleo Ortiz'}}],
  orgs:[{id:'org:cleo.example',name:'Cleo Ortiz',domain:'cleo.example'},{id:'o:north',name:'North',domain:'north.example'}],
  todos:[{id:'d'.repeat(16),title:LAMP},{id:'e'.repeat(16),title:'Send the photos back',done:true}],
  media:Array.from({length:8},(_,i)=>({id:'',src:IMG,alt:`Photo ${i+1}`})),links:['https://shop.example/p/oak-desk-lamp-with-dimmer/930','https://news.example/story']}};
// each info as it reads: its top (name, the line under it, its buttons), then each part's heading and rows shown
const CHAT_INFO=[['top','Cleo Ortiz','+1 555 010 0123 · WhatsApp','Profile','New to-do'],['To-dos',[`#card=${'d'.repeat(16)}`,LAMP,'']],
  ['Media, links and files',['https://shop.example/p/oak-desk-lamp-with-dimmer/930','Oak desk lamp with dimmer','shop.example'],['https://news.example/story','news.example/story','news.example']],
  ['Organizations',['#graph/org%3Acleo.example','Cleo Ortiz','cleo.example'],['#graph/o%3Anorth','North','north.example']]],
 EMAIL_INFO=[['top','Mila, Theo, Ann','3 people · Email','New to-do'],['To-dos',[`#card=${'a'.repeat(16)}`,'Send the pilot plan',''],[`#card=${'b'.repeat(16)}`,'Book the kickoff','']],
  ['Media, links and files',[null,'Pilot plan.pdf','PDF'],[null,'Budget.xlsx','XLSX'],[null,'Kickoff notes.docx','DOCX']],
  ['People',['#graph/p%3Amila','Mila Under','Head of ops · North'],['#graph/p%3Atheo','Theo Park','theo@north.example'],[null,'Ann Other','ann@else.example']],
  ['Organizations',['#graph/o%3Anorth','North','north.example']],['Projects',['#graph/project%3A7','Pilot rollout','']]],
 // everyone seen writing in the group, newest first, never the owner: the one the Graph has a link, the other by name
 GROUP_INFO=[['top','Booth crew','WhatsApp group · 2 members','New to-do'],['People',['#graph/p%3Amira','Mira Stone','Designer'],[null,'Owen Hart','']]];
const graphNode=id=>({id,kind:'person',name:NODES[id],strength:2,last_at:'2026-12-08T14:00:00Z',signals:3,ids:[],side:'work',side_by:'messages',edited:[],emails:[],phones:[],profile:{},links:[],recent:[],around:[],open:{}});
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
// INBOX_ALIGN_CROPS=dir saves 3x crops of each composer, head and the rows, and the audit's numbers (align.json);
// INBOX_ALIGN_REPORT=file measures without failing (for a before) and saves the numbers there; INBOX_ALIGN_DPR=1.5
// runs at that pixel ratio (a laptop's, or a scaled desktop's)
const dashboard=await dashboardPage(),en=await readCatalog('en'),shots=process.env.INBOX_SPLIT_SHOTS,crops=process.env.INBOX_ALIGN_CROPS,posted=[],audits=[];
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(['','0'].includes(url.searchParams.get('cursor')||'')?data.inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[`event=${url.searchParams.get('event')}`];
  if(!a||url.searchParams.has('before')){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/person-photo'||url.pathname==='/api/attachment'){res.setHeader('Content-Type','image/png');res.end(readFileSync(new URL('../brand/avatar-blink.png',import.meta.url)));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(url.pathname==='/api/graph'){const n=url.searchParams.get('node');res.end(JSON.stringify(n?graphNode(n):{projects:[],people:[],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/graph/timeline'){res.end('{"items":[],"next":null,"sources":{},"total":0}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){let s='';req.on('data',c=>s+=c);req.on('end',()=>{let b={};try{b=JSON.parse(s)}catch{}
  const a=b.action==='message_reply'&&!b.args?.draft&&data.reply[b.args?.event]||b.action==='message_info'&&(data.info[b.args?.event]||{});  // the window only: nothing is sent here
  if(!a){res.statusCode=400;res.end('{"error":"Not in this test"}');return}res.end(JSON.stringify(a))});return}
 if(req.method==='POST')posted.push(url.pathname);
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 // the app's own robot and typefaces (machine/config.py BRAND_ASSETS): the page as the owner sees it, its text measured
 const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 if(brand){res.setHeader('Content-Type',brand.endsWith('png')?'image/png':'font/woff2');res.end(readFileSync(new URL(`../brand/${brand}`,import.meta.url)));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],logged=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots||crops?[[1280,650,'light'],[1440,700,'light'],[1440,900,'light'],[1440,900,'dark'],[1920,1080,'light'],[1920,1080,'dark'],[390,844,'light'],[390,844,'dark']]:[[1280,650,'dark'],[1440,900,'light'],[1920,1080,'dark'],[390,844,'light']];
 // INBOX_SIZES=1440,390 runs those widths only (a quick look while tuning)
 for(const [width,height,scheme] of sizes.filter(([w])=>!process.env.INBOX_SIZES||process.env.INBOX_SIZES.split(',').includes(String(w)))){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC',deviceScaleFactor:+process.env.INBOX_ALIGN_DPR||3,
   hasTouch:width<561});
  await context.clock.install({time:NOW});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>m.type()==='error'&&logged.push(m.text()));
  const list=page.locator('#ib-list .ib-item'),win=page.locator('#send-dialog');
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})};
  // an email thread opens as Gmail's: the newest message's top right under the head, the ones before it above
  const newestTop=async why=>{await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
   // a phone's head gets smaller once scrolled, and the window sets its scroll again on the next frame: let it settle
   await page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return Math.abs(d.querySelector('#send-thread .reply-last').getBoundingClientRect().top-d.querySelector('.snooze-heading').getBoundingClientRect().bottom+1)<=.5},null,{timeout:3000}).catch(()=>{});
   // its rule tucked under the head's (the head covers it), so one rule shows, across the whole window as over the compose
   const m=await win.evaluate(d=>{const n=d.querySelector('#send-thread .reply-last').getBoundingClientRect(),h=d.querySelector('.snooze-heading'),H=h.getBoundingClientRect(),D=d.getBoundingClientRect();
    return {gap:n.top-H.bottom,top:d.scrollTop,page:scrollY,covered:h.contains(document.elementFromPoint(n.left+4,n.top+.5)),wide:Math.abs(H.left-D.left-d.clientLeft)<=1&&Math.abs(H.right-(D.left+d.clientLeft+d.clientWidth))<=1}});
   assert.ok(Math.abs(m.gap+1)<=.5&&m.covered&&m.wide&&m.top>100&&(width<900||m.page===0),`${why}: the newest message's top under the head, one full-width rule ${JSON.stringify(m)}`)};
  // a person's link: their Graph page, the window closed; Back: the conversation again
  // Back settles before the next step: the hash is the conversation's again and the reopen state is used up, so a late
  // reopen can't close the window (and the info over it) after the next tap. A CI run once timed out there.
  const visit=async(link,node,again)=>{const back=await page.evaluate(()=>location.hash);await link.click();
   await page.waitForFunction(h=>location.hash===h&&!document.querySelector('#people').hidden&&!document.querySelector('#send-dialog').open,`#graph/${encodeURIComponent(node)}`);
   await page.waitForFunction(n=>document.querySelector('#people-view').textContent.includes(n),NODES[node]);
   if(shots){await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));await shot('page-person')}
   await page.goBack();await page.waitForFunction(h=>location.hash===h&&!history.state?.reopen,back);await again();
   await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))))};
  // a phone's back arrow (events-pushed.css) in its window: its box from the window's left, its arrow's (the box less
  // its padding and border), its size, and how far the window scrolls sideways
  const backAt=sel=>page.evaluate(s=>{const d=document.querySelector(s),b=d.querySelector('.snooze-heading>button:last-child'),D=d.getBoundingClientRect(),B=b.getBoundingClientRect(),c=getComputedStyle(b);
   return {box:B.left-D.left,arrow:B.left+parseFloat(c.paddingLeft)+parseFloat(c.borderLeftWidth)-D.left,width:B.width,height:B.height,sideways:d.scrollWidth-d.clientWidth}},sel);
  // the info's Back, from a page one of its links opened: the info again over the window, loaded, scrolled where it was
  const infoAgain=async(top,why)=>{await page.waitForFunction(()=>document.querySelector('#conv-info[open] .ci-body[aria-busy=false]')&&document.querySelector('#send-dialog').open,null,{timeout:8000})
    .catch(async e=>{throw new Error(`${why}: no info again ${JSON.stringify(await page.evaluate(()=>({hash:location.hash,state:history.state,info:document.querySelector('#conv-info')?.open})))}`,{cause:e})});
   await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
   const at=await page.evaluate(()=>document.querySelector('#conv-info').scrollTop);assert.ok(Math.abs(at-top)<=1,`${why}: the info scrolled back to ${top}, at ${at}`)};
  // scrolled down a little first (as far as it goes, up to 160), the link in view
  const scrollInfo=async link=>{await page.evaluate(()=>{document.querySelector('#conv-info').scrollTop=160});await link.scrollIntoViewIfNeeded();
   return page.evaluate(()=>document.querySelector('#conv-info').scrollTop)};
  const phoneBack=()=>page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return d.open&&document.querySelector('#send-ctx')&&!document.querySelector('#conversations').hidden&&document.querySelector('#people').hidden});
  // Conversation info from a tap on the head (tap: where, the line under the name unless said; a function taps itself):
  // its parts as expected (no heading for an empty one), a pane on the right on a computer and the whole screen on a
  // phone; measured: each row's picture on its lines' middle and in one column with the headings, a to-do's ring on the
  // pictures' middle, × on the title's middle
  const info=async(name,want,tap='#send-title .reply-sub')=>{await(typeof tap==='function'?tap():win.locator(tap).click());await page.mouse.move(0,0);
   // the line under the name plain, underlined only under the mouse
   assert.equal(await win.locator('#send-title .reply-sub').evaluate(e=>getComputedStyle(e).textDecorationLine),'none','no lasting underline');const d=page.locator('#conv-info[open]');
   // A timeout names what it saw: the dialog open or not, the body busy, where the page is, and the page's errors.
   await d.locator('.ci-body[aria-busy=false]').waitFor().catch(async e=>{const s=await page.evaluate(()=>{const c=document.querySelector('#conv-info');
     return {open:c?.open,busy:c?.querySelector('.ci-body')?.ariaBusy,hash:location.hash,state:history.state,window:document.querySelector('#send-dialog')?.open}});
    throw new Error(`${name}'s info never loaded: ${JSON.stringify(s)} errors ${JSON.stringify([...errors,...logged.slice(-10)])}`,{cause:e})});
   await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
   assert.deepEqual(await d.evaluate(d=>[...[d.querySelector('.ci-top')].filter(Boolean).map(top=>['top',top.querySelector('b').textContent,top.querySelector('small').textContent,
    ...[...d.querySelectorAll('.ci-acts>*')].map(a=>a.textContent)]),...[...d.querySelectorAll('section')].map(s=>[s.querySelector('h3').textContent,...[...s.querySelectorAll('.ci-row')].filter(x=>x.checkVisibility()).map(x=>[x.getAttribute('href'),x.querySelector('b').textContent,x.querySelector('small')?.textContent??''])])]),want,`${name}'s info`);
   // one grid: each row's picture, circle or icon in one column on its text's middle, the text in one column after it,
   // the headings, Show done and See all's words and the photos on those columns, the top centered
   const g=await d.evaluate(d=>{const r=e=>e.getBoundingClientRect(),P=r(d),mid=e=>(r(e).top+r(e).bottom)/2,cx=e=>(r(e).left+r(e).right)/2,pad=(e,k)=>parseFloat(getComputedStyle(e)[k]),
     seen=[...d.querySelectorAll('.ci-row')].filter(x=>x.checkVisibility()),pics=seen.map(x=>x.firstElementChild),texts=seen.map(x=>x.lastElementChild),top=d.querySelector('.ci-top'),grid=d.querySelector('.ci-media');
    return {left:P.left,right:innerWidth-P.right,top:P.top,bottom:innerHeight-P.bottom,width:P.width,
     rows:pics.map((p,i)=>mid(p)-mid(texts[i])),names:texts.map(e=>r(e).left-r(texts[0]).left),cols:pics.map(e=>cx(e)-cx(pics[0])),col:[...d.querySelectorAll('h3')].map(h=>r(h).left-r(pics[0]).left),inset:r(pics[0]).left-P.left,
     more:[...d.querySelectorAll('.ci-more')].filter(b=>b.checkVisibility()).map(b=>r(b).left+pad(b,'paddingLeft')-r(texts[0]).left),
     grid:grid?[r(grid).left+pad(grid,'paddingLeft')-r(pics[0]).left,P.right-r(grid).right+pad(grid,'paddingRight')-18]:[],
     centered:top?[...top.children].map(e=>cx(e)-(P.left+P.right)/2):[],close:mid(d.querySelector('.snooze-heading>button'))-mid(d.querySelector('h2'))}});
   const phone=width<561,ok=Math.abs(g.right)<=.5&&Math.abs(g.top)<=.5&&Math.abs(g.bottom)<=.5&&(phone?Math.abs(g.left)<=.5:Math.abs(g.width-400)<=.5)&&Math.abs(g.inset-18)<=.5
    &&[...g.rows,...g.names,...g.cols,...g.col,...g.more,...g.grid,...g.centered].every(x=>Math.abs(x)<=.5)&&Math.abs(g.close)<=1;
   assert.ok(ok,`${name}'s info measured at ${width} ${JSON.stringify(g)}`);
   // beside the conversation, as a chat app's contact info: its bubbles, messages and box all left of the pane and whole
   // in their window; where list, conversation and pane don't all fit (under 1340) the pane takes the list's place
   await shot(`page-info-${name}`);await audit(`info ${name}`);
   if(!phone){const s=await page.evaluate(()=>{const r=e=>e.getBoundingClientRect(),P=r(document.querySelector('#conv-info')),w=document.querySelector('#send-dialog'),W=r(w);
     const parts=[...w.querySelectorAll('#send-ctx .convo-say,#send-thread>*,.reply-pill,.reply-go,#send-rich,.snooze-heading>*')].filter(e=>e.checkVisibility()).map(r).filter(b=>b.width&&b.height);
     return {n:parts.length,over:parts.filter(b=>b.right>P.left+.5||b.right>W.right+.5||b.left<W.left-.5).map(b=>[b.left,b.right]),P:P.left,W:[W.left,W.right],list:document.querySelector('#ib-list').checkVisibility(),inSplit:!!w.closest('#ib-pane')}});
    assert.ok(s.n>3&&!s.over.length&&(!s.inSplit||s.list===(width>=1340)),`${name}'s info beside the conversation at ${width} ${JSON.stringify(s)}`)}
   return d};
  // the head's items on one middle line, measured: Back (a phone's), the photo, ⋮ and Send (an email's) on the middle of
  // the name and the line under it
  const headLine=async why=>{const m=await win.evaluate(d=>{const r=e=>e.getBoundingClientRect(),mid=e=>(r(e).top+r(e).bottom)/2,seen=e=>e?.checkVisibility(),
    names=mid(d.querySelector('#send-title .reply-names'));
   return Object.fromEntries([['back','.snooze-heading>button:last-child'],['photo','#send-title .reply-av .person-pic'],['more','.reply-kebab'],['send','.snooze-heading .reply-go']]
    .map(([k,s])=>[k,d.querySelector(s)]).filter(([,e])=>seen(e)).map(([k,e])=>[k,Math.round((mid(e)-names)*100)/100]))});
   assert.ok(Object.keys(m).length>=2&&Object.values(m).every(x=>Math.abs(x)<=1),`${why}: the head on one middle line at ${width} ${JSON.stringify(m)}`);return m};
  // the empty space in the head beside the title, left of ⋮. A click at a point, so measured once an info closed just
  // before has left the layout: its close event (a frame after Escape) gives the pane's room back (ci-side), and under
  // 1340 the list comes back where the conversation was. A frame landing between the measure and the click sent the
  // click to the list (a CI run, 30 s on a shut info).
  const headSpace=async()=>{await page.waitForFunction(()=>!document.querySelector('#conversations.ci-side'));
   const p=await win.evaluate(d=>{const r=e=>d.querySelector(e).getBoundingClientRect(),t=r('#send-title .reply-names'),k=r('.reply-kebab'),h=r('.snooze-heading');return {x:(t.right+k.left)/2,y:(h.top+h.bottom)/2}});
   await page.mouse.click(p.x,p.y)};
  // ⋮: Conversation info first, with one icon column and one text column shared by buttons and links.
  const menuLine=async why=>{await win.locator('.reply-kebab').click();await win.locator('.reply-menu[role=menu]').waitFor();
   const m=await page.evaluate(()=>{const items=[...document.querySelectorAll('.reply-menu [role=menuitem]')].filter(x=>!x.hidden),r=e=>e.getBoundingClientRect(),
     words=x=>{const g=document.createRange();g.selectNodeContents(x.lastChild);return g.getBoundingClientRect()};
    return {items:items.map(x=>x.textContent.trim()),left:items.map(x=>r(x).left-r(items[0]).left),right:items.map(x=>r(x).right-r(items[0]).right),
     height:items.map(x=>r(x).height-r(items[0]).height),text:items.map(x=>words(x).left-words(items[0]).left),
     icons:items.map(x=>x.querySelector(':scope > [aria-hidden=true]')?.checkVisibility()===true),weights:items.map(x=>getComputedStyle(x).fontWeight),
     mid:items.map(x=>(words(x).top+words(x).bottom)/2-(r(x).top+r(x).bottom)/2)}});
   assert.equal(m.items[0],'Conversation info',`${why}: Conversation info first`);
   assert.ok(m.icons.every(Boolean)&&new Set(m.weights).size===1,`${why}: each item has an icon and the same weight ${JSON.stringify(m)}`);
   assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('.reply-menu')].map(x=>x.closest('dialog')?.id+(x.hidden?' hidden':''))),['send-dialog'],`${why}: one menu on the page`);
   assert.ok([...m.left,...m.right,...m.height,...m.text].every(x=>Math.abs(x)<=.5)&&m.mid.every(x=>Math.abs(x)<=1),`${why}: the menu's items in line at ${width} ${JSON.stringify(m)}`);return m};
  // the alignment audit (align_audit.mjs) where it stands, and its 3x crops
  const audit=async what=>{await page.evaluate(()=>document.fonts.ready);const r=[...await alignAudit(page,`${what} ${width} ${scheme}`),...await inkAudit(page,`${what} ${width} ${scheme}`)];audits.push(...r);
   if(crops)for(const [name,sel] of [['composer','#send-dialog[open] .reply-pill'],['toolbar','#send-dialog[open] #send-rich .mail-tools'],['head','#send-dialog[open] .snooze-heading'],['rows','#ib-list'],['pills','.ib-bar .scope-filter'],['info',':is(#conv-info[open],.ci-dock:not([hidden])) .ci-body']]){
    const b=await page.locator(sel).first().boundingBox().catch(()=>null);if(!b||!await page.locator(sel).first().isVisible())continue;
    const pad=name==='composer'?12:4,h=name==='rows'?Math.min(b.height,4*90):b.height;
    await page.screenshot({path:`${crops}/${what.replace(/\W+/g,'-')}-${name}-${width}x${height}-${scheme}.png`,clip:{x:Math.max(0,b.x-pad),y:Math.max(0,b.y-pad),width:Math.min(b.width+2*pad,width),height:h+2*pad}})}
   if(!process.env.INBOX_ALIGN_REPORT)checkAlign(r,`${what} at ${width} ${scheme}`)};
  // An email's window as Gmail's (events-reply-gmail.js), from its thread: the subject large, whole and wrapping over
  // the cards; an older card folded to its photo, name, day and a line, an unread one open; the newest open with its
  // photo, how long ago, "to …" that opens From, To and Date, its own Reply and ⋮ (Reply all, Forward), its files as
  // cards with a preview and a download; Reply, Reply all, Forward in a bar at the bottom. Then Reply: the compose alone
  // (a phone's whole screen), the cursor in its words; Back, the paperclip, Send and ⋮ on top; From a choice of two
  // mailboxes, each with its signature under the words; the reply mode at To's start, never a select; Bcc and the
  // subject behind the chevron; a chip's address on a tap; the toolbar at the bottom. Back keeps the draft (a Draft
  // card at the end of the thread), Discard draft drops it.
  const gmail=async why=>{const phone=width<600,seen=s=>win.locator(s).first().isVisible();
   // each body drawn as the viewer draws it (mailBodies), each line under a sender its words
   await page.waitForFunction(()=>document.querySelector('#send-thread .reply-last .email-text')&&[...document.querySelectorAll('#send-thread details.mg-msg .reply-gist')].every(g=>g.textContent));
   const g=await win.evaluate(d=>{const r=e=>e.getBoundingClientRect(),s=d.querySelector('#send-thread .mg-subject'),cs=getComputedStyle(s),near=[...d.querySelectorAll('#send-thread details.mg-msg')],last=d.querySelector('#send-thread .reply-last'),bar=d.querySelector('#send-thread .reply-acts');
    return {subject:s.textContent,size:parseFloat(cs.fontSize),lines:Math.round(r(s).height/parseFloat(cs.lineHeight)),cut:s.scrollWidth>s.clientWidth+1||cs.textOverflow==='ellipsis',
     folded:near.filter(x=>!x.open).every(x=>x.querySelector('.person-pic')&&/ago$/.test(x.querySelector('.mg-ago').textContent)&&(x.querySelector('.mg-ago').checkVisibility()||x.querySelector('.mg-when').checkVisibility())&&x.querySelector('.reply-gist').checkVisibility()&&!x.querySelector('.email-body').checkVisibility()),
     open:near.filter(x=>x.open).map(x=>x.querySelector('.reply-gist').textContent.split('.')[0]),
     last:[last.querySelector('.mg-top>.person-pic').checkVisibility(),/ago$/.test(last.querySelector('.mg-ago').textContent),/^to \S/.test(last.querySelector('.mg-to').textContent),[...last.querySelectorAll('.mg-top>.mg-ico')].map(x=>x.ariaLabel)],
     files:[...last.querySelectorAll('.mg-file')].map(x=>[x.querySelector('.mg-fname>span').textContent,!!x.querySelector('img'),x.querySelector('a[download]')?.getAttribute('download')]),
     newest:[last.matches('details')?last.open:true,last.querySelector('.email-text').checkVisibility()],
     flat:near.concat(last).every(x=>{const c=getComputedStyle(x),m=getComputedStyle(x.querySelector('.mg-top'),'::before');return c.borderLeftWidth==='0px'&&c.borderTopWidth==='1px'&&c.backgroundColor==='rgba(0, 0, 0, 0)'&&(m.content==='none'||m.content==='normal')}),
     bar:[[...bar.querySelectorAll('button')].map(x=>x.textContent),getComputedStyle(bar).position,Math.round(r(bar).top-r(last).bottom)]}});
   assert.equal(g.subject,'The booth quote for the spring fair, the load-in times and who brings the banner',`${why}: the subject without its Re:`);
   assert.ok(g.size>=22&&(!phone||g.lines>=2)&&!g.cut,`${why}: the subject large, whole and wrapping ${JSON.stringify(g)}`);
   assert.ok(g.folded,`${why}: an older one folded to its photo, name, day and a line`);
   assert.deepEqual(g.open,['30'],`${why}: the unread one open, the rest folded`);
   assert.deepEqual(g.last,[true,true,true,['Reply','More options']],`${why}: the newest's photo, how long ago, who it went to, its Reply and ⋮`);
   assert.deepEqual(g.files,[['Booth layout.png',true,'Booth layout.png'],['Quote for the spring fair.pdf',false,'Quote for the spring fair.pdf']],`${why}: its files as cards`);
   assert.deepEqual(g.newest,[true,true],`${why}: the newest open, its words shown`);
   assert.ok(g.flat,`${why}: a flat list, a thin line between messages, no card or chevron`);
   assert.deepEqual(g.bar,[['Reply','Reply all','Forward'],'static',0],`${why}: the bar right after the last message, in the flow`);
   // "to …" opens From, To and Date; its ⋮ Reply all and Forward
   const to=win.locator('#send-thread .reply-last .mg-to');await to.click();
   assert.deepEqual([await to.getAttribute('aria-expanded'),...await win.locator('#send-thread .reply-last .mg-meta dt').allInnerTexts()].filter(x=>x!=='Cc'),['true','From','To','Date'],`${why}: the details`);
   await shot('page-email-details');await to.click();assert.ok(!await seen('#send-thread .reply-last .mg-meta'),`${why}: folded again`);
   await win.locator('#send-thread .reply-last [data-mg-more]').click();
   assert.deepEqual(await win.locator('.mg-menu [role=menuitem]').allInnerTexts(),['Reply all','Forward'],`${why}: the message's ⋮`);
   await page.keyboard.press('Escape');assert.equal(await win.locator('.mg-menu').count(),0,`${why}: Escape closes it`);
   // Reply: the compose alone, the cursor in its words (a computer's opens as a card under the thread,
   // tests/test_email_inline_reply_dashboard.mjs: popped out here, the whole pane)
   await win.locator('#send-thread .reply-acts [data-reply=""]').click();await win.locator('.mail-more').waitFor();
   if(!phone){await win.locator('.mg-mode').click();await win.locator('.mg-menu [role=menuitem]',{hasText:'Pop out'}).click()}
   await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
   const c=await win.evaluate(d=>{const r=e=>e?.checkVisibility({visibilityProperty:true})?Math.round(e.getBoundingClientRect().left):null,q=s=>d.querySelector(s),D=d.getBoundingClientRect(),t=q('.mg-tools').getBoundingClientRect();
    return {thread:q('#send-thread').checkVisibility(),focus:document.activeElement?.id,back:q('.snooze-heading>button:last-child').ariaLabel,
     order:['.snooze-heading>button:last-child','.snooze-heading .reply-clip','.reply-kebab'].map(s=>r(q(s))),title:r(q('#send-title')),
     send:[d.querySelectorAll('.reply-go').length,q('.snooze-heading .reply-go')==null,q('.mg-tools .reply-go')?.textContent,q('.mg-tools').firstElementChild===q('.mg-tools .reply-go')],
     rules:[...d.querySelectorAll('.snooze-heading,#send-head,.send-top,.send-top>*')].filter(e=>e.checkVisibility()&&e.getBoundingClientRect().height).flatMap(e=>{const c=getComputedStyle(e),b=e.getBoundingClientRect(),f=q('[data-from]').getBoundingClientRect();return [[c.borderBottomWidth,b.bottom],[c.borderTopWidth,b.top]].filter(([w,y])=>w!=='0px'&&y<=f.top+1).map(([,y])=>Math.round(y))}),
     rows:[q('.mg-mode')?.closest('[data-f]')?.dataset.f,d.querySelectorAll('[data-all]').length,d.querySelectorAll('[data-f=bcc]').length,q('#send-subject-label').checkVisibility()],
     from:[...d.querySelectorAll('[data-from] option')].map(o=>o.textContent),sig:q('.reply-sig').innerText,
     tools:[!!q('.mg-tools .mail-tools'),Math.round(Math.min(D.bottom,innerHeight)-t.bottom)],whole:[D.left,D.top,Math.round(D.width),Math.round(D.height)]}});
   assert.ok(!c.thread&&c.focus==='send-rich-body'&&c.back==='Back',`${why}: the compose alone, the cursor in it ${JSON.stringify(c)}`);
   assert.ok(c.order.every(x=>x!=null)&&c.order.every((x,i)=>!i||x>c.order[i-1])&&c.title==null,`${why}: Back, paperclip, ⋮ on top ${JSON.stringify(c)}`);
   assert.ok(c.order[2]-c.order[1]<=(phone?84:44),`${why}: the paperclip beside ⋮ (a phone's camera between) ${JSON.stringify(c.order)}`);
   assert.deepEqual(c.send,[1,true,'Send',true],`${why}: one Send, named, at the start of the bottom bar`);
   assert.ok(c.rules.length<=1,`${why}: one line between the top and From ${JSON.stringify(c.rules)}`);
   assert.deepEqual(c.rows,['to',0,0,false],`${why}: the mode at To's start, no select, Bcc and the subject folded`);
   assert.deepEqual([c.from,c.sig],[[data.reply[rows[mail].id].from,'me@home.example'],'Booth team\nNorth fair'],`${why}: From two mailboxes, the first's signature`);
   assert.ok(c.tools[0]&&c.tools[1]>=0&&c.tools[1]<=24,`${why}: the toolbar at the bottom ${JSON.stringify(c)}`);
   if(phone){assert.deepEqual(c.whole,[0,0,width,height],`${why}: a phone's whole screen`);
    // the keyboard up (the page's viewport resizes its content to what's left): Send and the toolbar just over it
    await page.setViewportSize({width,height:420});await page.waitForFunction(()=>innerHeight===420);await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
    const k=await win.evaluate(d=>{const b=d.querySelector('.mg-tools').getBoundingClientRect(),s=d.querySelector('.mg-send');return [Math.round(innerHeight-b.bottom),s.checkVisibility()&&s.getBoundingClientRect().bottom<=innerHeight]});
    assert.ok(k[0]>=0&&k[0]<=24&&k[1],`${why}: Send and the toolbar over the keyboard ${JSON.stringify(k)}`);
    await page.setViewportSize({width,height});await page.waitForFunction(h=>innerHeight===h,height)}
   await win.locator('[data-from]').selectOption('1');assert.equal(await win.locator('.reply-sig').innerText(),'Sent from home',`${why}: the other mailbox's signature`);
   await win.locator('[data-from]').selectOption('0');
   // From as the rows' other values: its own chevron, no native control or pill
   assert.deepEqual(await win.locator('[data-from]').evaluate(e=>{const c=getComputedStyle(e);return [c.appearance,c.backgroundColor,c.borderTopWidth]}),['none','rgba(0, 0, 0, 0)','0px'],`${why}: From plain`);
   const chips=f=>win.locator(`[data-f="${f}"] .mg-chip>:first-child`).allInnerTexts();
   await win.locator('.mg-mode').click();assert.deepEqual(await win.locator('.mg-menu [role=menuitem]').allInnerTexts(),['Reply','Reply all','Forward'],`${why}: the reply modes`);
   await win.locator('.mg-menu [role=menuitem]',{hasText:'Reply all'}).click();assert.deepEqual(await chips('cc'),['Theo Park','Ann Other'],`${why}: Reply all`);assert.deepEqual(await chips('to'),['Mila Under'],`${why}: a bare address takes the thread's name`);
   const row=await win.locator('[data-f=to]').evaluate(r=>{const a=r.querySelector('.to-chip').getBoundingClientRect(),b=r.querySelector('[data-more]').getBoundingClientRect();return Math.abs((a.top+a.bottom)/2-(b.top+b.bottom)/2)});assert.ok(row<3,`${why}: the chevron sits on the chips' line (${row})`);
   await win.locator('[data-more]').click();assert.ok(await seen('[data-f=bcc]')&&await seen('#send-subject-label'),`${why}: the chevron shows Bcc and the subject`);
   // the chevron a plain icon: no background once the tap or the mouse has left it, one under a computer's mouse
   // (its alpha, once the background's fade has ended)
   const chev=()=>win.locator('[data-more]').evaluate(b=>Promise.all(b.getAnimations().map(a=>a.finished)).then(()=>/,\s*0\)$|^transparent$/.test(getComputedStyle(b).backgroundColor)));
   await page.mouse.move(0,0);await win.locator('[data-more]').evaluate(b=>b.blur());
   assert.ok(await chev(),`${why}: the chevron plain at rest`);
   if(!phone){await win.locator('[data-more]').hover();assert.ok(!await chev(),`${why}: the chevron's background under the mouse`);await page.mouse.move(0,0);assert.ok(await chev(),`${why}: plain again`)}
   // the quote's ••• a pill against what's behind it at every width (a phone's screen is white, a computer's page isn't)
   // (in dark the chips' raised fill and line, never darker than the sheet; in light a sunken fill)
   const pill=await win.evaluate(d=>{const b=getComputedStyle(d.querySelector('.mail-more')),k=getComputedStyle(d.querySelector('.to-chip'));let p=d.querySelector('.mail-more').parentElement;while(p&&getComputedStyle(p).backgroundColor==='rgba(0, 0, 0, 0)')p=p.parentElement;
    const s=getComputedStyle(p).backgroundColor,lum=x=>x.match(/[\d.]+/g).slice(0,3).reduce((a,v)=>a+ +v,0);
    return {chip:b.backgroundColor===k.backgroundColor&&b.borderTopColor===k.borderTopColor,apart:b.backgroundColor!==s,lighter:lum(b.backgroundColor)>=lum(s)}});
   assert.deepEqual(pill,scheme==='dark'?{chip:true,apart:pill.apart,lighter:true}:{chip:false,apart:true,lighter:false},`${why}: the ••• a pill as the chips in dark, a sunken one in light`);
   // one rule under the head, across the whole window (as under the thread's)
   const rule=()=>win.evaluate(d=>{const h=d.querySelector('.snooze-heading').getBoundingClientRect(),D=d.getBoundingClientRect();return Math.abs(h.left-D.left-d.clientLeft)<=1&&Math.abs(h.right-(D.left+d.clientLeft+d.clientWidth))<=1});
   assert.ok(await rule(),`${why}: the compose head's rule full width`);
   await shot('page-email-compose');await audit(`${why} compose`);
   await win.locator('[data-f=to] .mg-chip').first().click();assert.match(await win.locator('[data-f=to] .mg-chip').first().innerText(),/@/,`${why}: a chip's address on a tap`);
   await win.locator('[data-f=to] .mg-chip').first().click();assert.equal(await win.locator('[data-f=to] .mg-chip').first().innerText(),'Mila Under',`${why}: its name again on the next`);
   await win.locator('[data-more]').click();await win.locator('.mg-mode').click();await win.locator('.mg-menu [role=menuitem]',{hasText:/^Reply$/}).click();
   assert.equal(await win.locator('[data-f=cc]').count(),0,`${why}: Reply, no Cc`);
   // Back keeps the draft: the thread again, a Draft card at its end; it opens the compose with the words
   await win.locator('#send-rich-body').click();await page.keyboard.type('Thanks for the quote');
   await win.locator('.snooze-heading>button:last-child').click();await win.locator('#send-thread .mg-draft').waitFor();
   assert.ok(await win.evaluate(d=>d.open)&&/Thanks for the quote/.test(await win.locator('.mg-draft').innerText()),`${why}: Back keeps it`);await shot('page-email-draft');
   // the draft again: a phone's compose alone, a computer's card under the thread
   await win.locator('.mg-draft').click();assert.ok((phone?!await seen('#send-thread'):await seen('.mg-card'))&&/Thanks for the quote/.test(await win.locator('#send-rich-body').innerText()),`${why}: the draft again`);
   // Escape (a phone's Back) goes back to the thread too
   if(phone){await page.keyboard.press('Escape');await win.locator('#send-thread .mg-draft').waitFor();assert.ok(await win.evaluate(d=>d.open));await win.locator('.mg-draft').click()}
   await win.locator('.reply-kebab').click();await win.locator('.reply-menu [role=menuitem]',{hasText:'Discard draft'}).click();
   await win.locator('#send-thread').waitFor();assert.ok(!await win.locator('.mg-draft').count()&&!(await win.locator('#send-rich-body').innerText()).trim(),`${why}: Discard draft drops it`);
   // its toast says so; gone before the next measure (its shadow would sit on the filter pills)
   assert.match(await page.locator('#toast.show').innerText(),/^Draft discarded\s+Undo$/,`${why}: the toast, with Undo`);await page.evaluate(()=>document.querySelector('#toast').classList.remove('show'));await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));
   await win.locator('.reply-kebab').click();assert.ok(!await seen('.reply-menu [role=menuitem]:text("Discard draft")'),`${why}: nothing to discard while reading`);await page.keyboard.press('Escape')};
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.waitForFunction(()=>typeof state!=='undefined'&&state&&!document.querySelector('#tab-inbox').hidden);
  await page.evaluate(()=>document.querySelector('#tab-inbox').click());
  await page.waitForFunction(n=>document.querySelectorAll('#ib-list .ib-item').length===n,rows.length,{timeout:8000});
  for(const [state,label] of [['todo','To-do'],['waiting','Waiting on others'],['done',null],['dismissed',null]]){
   for(const r of rows.filter(r=>r.state===state)){
    const line=page.locator(`.ib-item:has([data-ib-event="${r.id}"]) .ib-out`);
    assert.equal(await line.count(),label?1:0,state);
    if(label){assert.equal(await line.locator('a[href^="#card="]').count(),1,state);
     // a title that already starts as its label ("Waiting on Dana: …") goes without it, never "Waiting on others Waiting on …"
     if(r.title.startsWith('Waiting on'))assert.deepEqual([await line.locator('b').count(),await line.textContent()],[0,r.title],state);
     else assert.equal(await line.locator('b').textContent(),en[label])}
   }
  }
  // a promise says who promised what and by when, never the bare word "Promise": the what links to the promise's page,
  // kept as text (another person's or an AI's words), untranslated, on one line cut like the to-do rows
  for(const r of rows.filter(r=>r.state==='promise')){
   const p=await page.locator(`.ib-item:has([data-ib-event="${r.id}"]) .ib-out`).evaluate(p=>{const a=p.querySelector('a'),s=getComputedStyle(p);
    return {label:p.querySelector('b').textContent,text:p.textContent,href:a.getAttribute('href'),no:a.getAttribute('translate'),tags:a.children.length,line:s.whiteSpace+' '+s.textOverflow}});
   assert.deepEqual(p,{label:en['{} promised'].replace('{}','Kai'),text:`${en['{} promised'].replace('{}','Kai')} ${r.title} · ${en['due {}'].replace('{}','Dec 16')}`,
    href:`#promise/${r.promise}`,no:'no',tags:0,line:'nowrap ellipsis'});
  }
  await shot('page-current-todos');
  // no "Checked …" status or Check now beside the channels: messages come in by themselves
  assert.ok(!/Checked|Check now/.test(await page.locator('#conversations').innerText())&&!await page.locator('#conversations [data-check-now]').count(),'no check row');
  assert.equal(await page.locator(`[data-ib-event="${slackRow.id}"] .person-pic`).getAttribute('data-i'),'#','a channel shows #');
  if(width<900){  // a phone: the page as before, the footer under the list, a tap opens the pushed screen
   assert.ok(await page.evaluate(()=>!document.querySelector('#conversations.ib-split')&&!document.documentElement.classList.contains('ib-wide')));
   assert.ok(await page.locator('.site-footer').isVisible(),'the footer stays on a phone');await shot('page-phone-list');
   // the rows as on a computer, a chat app's: photo and mark, name and time, the preview under; a line under one only
   // for the to-do that came of it (a link)
   await audit('phone list');
   // nothing draws a line after the last row: no border, gradient hairline or hr below it (the footer's included)
   assert.deepEqual(await page.evaluate(()=>{const end=[...document.querySelectorAll('#ib-list .ib-item')].pop().getBoundingClientRect().bottom-1;
    return [...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);
     return r.width&&r.bottom>end&&s.visibility!=='hidden'&&(e.tagName==='HR'||/gradient/.test(s.backgroundImage)||['Top','Bottom'].some(k=>parseFloat(s['border'+k+'Width'])&&s['border'+k+'Style']!=='none'&&(k==='Bottom'||r.top>=end)))}).map(e=>e.tagName+'.'+e.className)}),[],'no line after the last row');
   assert.ok(!/Not checked|Answered|No action/.test(await page.locator('#ib-list').innerText()),'no review notes under a row');
   // a Slack channel: its head on one middle line, no paperclip or camera; Back: the list
   await list.nth(rows.indexOf(slackRow)).locator('[data-ib-reply]').click();
   await page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return d.open&&document.querySelector('#send-ctx')&&document.querySelector('.reply-pill')});
   await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));await headLine('a phone Slack channel');
   assert.equal(await win.locator('.reply-clip').count(),0,'Slack: no paperclip or camera');await shot('page-phone-slack');
   await win.locator('.snooze-heading>button:last-child').click();await page.waitForFunction(()=>!document.querySelector('#send-dialog').open&&!document.querySelector('#conversations').hidden);
   // a group: the group's head, its info the members
   await list.nth(grp).locator('[data-ib-reply]').click();
   await page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return d.open&&document.querySelector('#send-ctx')&&document.querySelector('.reply-pill')});
   await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));await headLine('a phone group');
   assert.equal(await win.locator('#send-title .reply-av img').count(),0,'no member photo on a group');await shot('page-phone-group');await audit('phone group');
   await info('group',GROUP_INFO,'#send-title .reply-name');await shot('page-phone-info-group');await page.locator('#conv-info .snooze-heading>button').click();
   await page.waitForFunction(()=>!document.querySelector('#conv-info').open);
   await win.locator('.snooze-heading>button:last-child').click();await page.waitForFunction(()=>!document.querySelector('#send-dialog').open&&!document.querySelector('#conversations').hidden);
   await list.nth(wa).locator('[data-ib-reply]').click();
   await page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return d.open&&!d.closest('#ib-pane')&&document.querySelector('#send-ctx')});
   await shot('page-phone-open');await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));await audit('phone chat');
   await headLine('a phone chat');
   // The whole header still opens info, but the browser must not tint the row (including its safe-area padding).
   // Force :active without releasing a tap, which would navigate away before the screenshot.
   {
    await page.emulateMedia({reducedMotion:'reduce'});
    const cdp=await context.newCDPSession(page),head=win.locator('.snooze-heading'),selector='#send-dialog .snooze-heading';
    await cdp.send('DOM.enable');await cdp.send('CSS.enable');
    const {root:{nodeId}}=await cdp.send('DOM.getDocument');
    const active=async(s,on)=>{const {nodeId:id}=await cdp.send('DOM.querySelector',{nodeId,selector:selector+s});
     await cdp.send('CSS.forcePseudoState',{nodeId:id,forcedPseudoClasses:on?['active']:[]})};
    const colors=locator=>locator.evaluate(e=>{const s=getComputedStyle(e);return [s.backgroundColor,s.webkitTapHighlightColor]});
    const idle=await colors(head),transparent='rgba(0, 0, 0, 0)';
    const pressShot=name=>shots&&page.screenshot({path:`${shots}/header-${name}-${width}x${height}-${scheme}.png`,scale:'css'});
    assert.equal(idle[1],transparent,'the whole header suppresses the native tap highlight');
    await pressShot('idle');
    await active('',true);
    assert.deepEqual(await colors(head),idle,'pressing empty space leaves the header unchanged');
    for(const [name,s] of [['back',' > button:last-child'],['name',' .reply-head'],['menu',' .reply-kebab']]){
     const target=page.locator(selector+s),before=await colors(target);
     assert.equal(before[1],transparent,`${name} has no native tap highlight`);
     if(name==='name')assert.ok(await target.evaluate(e=>e.getBoundingClientRect().right<e.parentElement.getBoundingClientRect().right-20),
      'the name press area stops before the empty space');
     await active(s,true);
     assert.notEqual((await colors(target))[0],before[0],`${name} has its own press tint`);
     assert.deepEqual(await colors(head),idle,`${name} leaves the header unchanged`);
     await pressShot(name);
     await active(s,false);
     assert.deepEqual(await colors(target),before,`${name} clears its press tint`);
    }
    await active('',false);await cdp.detach();await page.emulateMedia({reducedMotion:null});
   }
   // a tap on the photo opens its info, a screen pushed over it: its back arrow where the window's is and as big, the
   // window scrolling only up and down, each part's line from edge to edge, the long to-do cut with "…" in its row
   {const ci=await info('chat',CHAT_INFO,'#send-title .reply-av'),[a,b]=[await backAt('#send-dialog'),await backAt('#conv-info')];
    assert.ok(['box','arrow','width','height'].every(k=>Math.abs(a[k]-b[k])<=.5)&&a.arrow>=12&&!a.sideways&&!b.sideways,`the info's back arrow as the window's ${JSON.stringify({window:a,info:b})}`);
    const m=await ci.evaluate(d=>{const D=d.getBoundingClientRect(),left=D.left+d.clientLeft,right=left+d.clientWidth,todo=d.querySelector('.ci-todo b'),T=todo.getBoundingClientRect();
     return {lines:[...d.querySelectorAll('.ci-part')].map(p=>{const r=p.getBoundingClientRect();return [r.left-left,right-r.right]}),
      todo:{cut:todo.scrollWidth>todo.clientWidth,end:getComputedStyle(todo).textOverflow,gap:right-T.right}}});
    assert.ok(m.lines.length>2&&m.lines.flat().every(x=>Math.abs(x)<=.5),`each line edge to edge ${JSON.stringify(m.lines)}`);
    assert.ok(m.todo.cut&&m.todo.end==='ellipsis'&&Math.abs(m.todo.gap-18)<=.5,`the long to-do ends in "…" in its row ${JSON.stringify(m.todo)}`);
    // their Graph page (Profile) from there, a screen of its own; Back: the info again, scrolled where it was, over
    // the chat; Back once more the chat
    let top=await scrollInfo(ci.locator('.ci-acts a'));assert.ok(top>40,`the info scrolls ${top}`);
    await visit(ci.locator('.ci-acts a'),'p:cleo',()=>infoAgain(top,'Back from Profile'));await shot('page-phone-info-again');
    // the same from its top (the name) and an organization, with the app's own back arrow on the info after
    await visit(ci.locator('.ci-top'),'p:cleo',()=>infoAgain(0,'Back from the name'));
    top=await scrollInfo(ci.locator('a[href="#graph/o%3Anorth"]'));
    await ci.locator('a[href="#graph/o%3Anorth"]').click();await page.waitForFunction(()=>location.hash==='#graph/o%3Anorth'&&!document.querySelector('#send-dialog').open);
    await page.goBack();await infoAgain(top,'Back from an organization');
    // and a to-do
    await ci.locator('.ci-todo').first().click();await page.waitForFunction(h=>location.hash===h&&!document.querySelector('#send-dialog').open,`#card=${'d'.repeat(16)}`);
    await page.goBack();await infoAgain(top,'Back from a to-do');
    // a photo opens over the info; Back: the info as it was
    await ci.locator('.ci-media .wa-photo').first().click();await page.waitForFunction(()=>document.querySelector('#wa-photo-view')?.open);
    await page.goBack();await page.waitForFunction(()=>!document.querySelector('#wa-photo-view').open);await infoAgain(top,'Back from a photo');
    // Back from the info itself: the chat
    await page.goBack();await page.waitForFunction(()=>!document.querySelector('#conv-info').open);await phoneBack()}
   // the name, the line under it and the empty space too, People only; its Back: the chat again
   for(const tap of ['#send-title .reply-name','#send-title .reply-sub',headSpace]){await info('chat',CHAT_INFO,tap);await page.locator('#conv-info .snooze-heading>button').click();
    await page.waitForFunction(()=>!document.querySelector('#conv-info').open&&document.querySelector('#send-dialog').open)}
   // ⋮ keeps its menu, Conversation info first in it, and that opens it too
   await menuLine('a phone chat');await shot('page-phone-chat-menu');assert.ok(!await page.evaluate(()=>document.querySelector('#conv-info').open),'⋮ opens its menu only');
   await info('chat',CHAT_INFO,()=>page.locator('.reply-menu [role=menuitem]').first().click());await page.locator('#conv-info .snooze-heading>button').click();
   await page.waitForFunction(()=>!document.querySelector('#conv-info').open&&document.querySelector('#send-dialog').open);
   // the head's Back keeps its own: the list again, no info
   await win.locator('.snooze-heading>button:last-child').click();await page.waitForFunction(()=>!document.querySelector('#send-dialog').open&&!document.querySelector('#conversations').hidden);
   assert.ok(!await page.evaluate(()=>document.querySelector('#conv-info').open),'Back opens no info');
   // a long email thread: the newest message's top at the top; its people
   await list.nth(mail).locator('[data-ib-reply]').click();await win.locator('#send-thread .reply-last').waitFor();await newestTop('a phone email');
   await shot('page-phone-email');await headLine('a phone email');const ci=await info('email',EMAIL_INFO,'#send-title .reply-name');const top=await scrollInfo(ci.locator('a[href="#graph/p%3Atheo"]'));
   await visit(ci.locator('a[href="#graph/p%3Atheo"]'),'p:theo',()=>infoAgain(top,'Back from a person on an email'));
   await page.locator('#conv-info .snooze-heading>button').click();await page.waitForFunction(()=>!document.querySelector('#conv-info').open);await phoneBack();await newestTop('a phone email again');
   await gmail('a phone email');
   await context.close();continue}
  await page.waitForFunction(()=>document.querySelector('#conversations.ib-split'));
  // the page is the window: nothing to scroll, no footer, the title in view, each pane scrolling by itself
  const still=async why=>{await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
   const m=await page.evaluate(()=>{const s=document.scrollingElement,f=document.querySelector('.site-footer'),h=document.querySelector('#ib-head');
    return {top:s.scrollTop,y:scrollY,tall:s.scrollHeight,inner:innerHeight,footer:!!f&&!!f.offsetParent,title:h.getBoundingClientRect().top,pane:document.querySelector('#ib-pane').getBoundingClientRect().bottom}});
   assert.ok(m.top===0&&m.y===0,`${why}: the page scrolled ${JSON.stringify(m)}`);
   assert.ok(m.tall<=m.inner,`${why}: the page is taller than the window ${JSON.stringify(m)}`);
   assert.ok(!m.footer,`${why}: no footer under the Inbox`);
   assert.ok(m.title>=0,`${why}: the title in view ${JSON.stringify(m)}`);
   assert.ok(m.pane<=m.inner&&m.pane>m.inner-60,`${why}: the pane down to the window's edge ${JSON.stringify(m)}`)};
  await still('empty');await shot('page-empty');
  const shown=i=>page.waitForFunction(id=>{const d=document.querySelector('#ib-pane>#send-dialog');return d?.open&&document.querySelector('#send-ctx')&&location.hash==='#conversations/'+id},rows[i].id);
  const tap=async(i,why)=>{await list.nth(i).locator('.ib-row').click();await shown(i);await still(why)};
  const mailWidth=async sel=>win.locator(sel).evaluate(e=>{const d=e.closest('dialog'),r=d.getBoundingClientRect(),m=e.getBoundingClientRect();
   return {width:m.width,left:m.left-r.left-d.clientLeft,right:r.left+d.clientLeft+d.clientWidth-m.right}});
  const centered=async sel=>{const m=await mailWidth(sel);assert.ok(m.width<=760&&Math.abs(m.left-m.right)<=1,JSON.stringify(m));return m.width};
  if(width===1920){
   const dock=page.getByRole('complementary',{name:'Conversation info'}),manual=page.locator('#conv-info');
   const ready=async i=>{await dock.locator('.ci-top b').filter({hasText:NAMES[i]}).waitFor();
    assert.equal(await dock.locator('[data-ci-close]').count(),0)};
   const NAMES={[mail]:'Mila, Theo, Ann',[wa]:'Cleo Ortiz'};
   const menuItems=async want=>{await win.locator('.reply-kebab').click();
    const items=win.getByRole('menuitem');assert.deepEqual(await items.allTextContents(),want);
    assert.ok(await items.first().evaluate(e=>e===document.activeElement));
    await page.keyboard.press('Escape');await win.getByRole('menu').waitFor({state:'hidden'})};
   assert.equal(await dock.count(),0,'no info without an open conversation');
   await tap(mail,'wide email');await ready(mail);await newestTop('wide email');
   assert.equal(await centered('#send-thread'),760);
   const frame=await dock.evaluate(a=>{const d=a.previousElementSibling,l=document.querySelector('#ib-list'),s=getComputedStyle(a);
    return {background:s.backgroundColor===getComputedStyle(d).backgroundColor,line:s.borderInlineStartWidth,
     color:s.borderInlineStartColor===getComputedStyle(d.parentElement).borderLeftColor,edge:d.getBoundingClientRect().right-a.getBoundingClientRect().left,list:l.checkVisibility()}});
   assert.deepEqual(frame,{background:true,line:'1px',color:true,edge:0,list:true});
   await menuItems(['Open in Gmail ↗']);await shot('page-email');await audit('wide email');
   await win.locator('#send-thread [data-reply]').last().click();await win.locator('.mg-card').waitFor();
   assert.equal(await centered('.mg-card'),760);await shot('page-email-inline');await audit('wide email inline');
   await tap(wa,'wide chat');await ready(wa);await dock.getByRole('link',{name:'Profile'}).waitFor();
   await dock.getByRole('button',{name:'New to-do'}).waitFor();
   assert.ok(await win.locator('.reply-pill').evaluate(e=>e.clientWidth>e.closest('dialog').clientWidth-80),'chat composer fills its pane');
   assert.equal(await win.locator('.reply-kebab').isVisible(),false,'no empty menu for a chat with no Open in link or sendable draft');
   await shot('page-chat');await audit('wide chat');
   await dock.getByRole('button',{name:'See all'}).click();
   await page.setViewportSize({width:1880,height});await ready(wa);
   await page.setViewportSize({width:1879,height});await dock.waitFor({state:'hidden'});
   assert.ok(!await manual.isVisible(),'automatic info does not open manual info on shrink');
   await win.locator('.reply-kebab').click();
   await win.getByRole('menuitem',{name:'Conversation info'}).click();await manual.locator('.ci-body[aria-busy=false]').waitFor();
   await page.setViewportSize({width,height});await ready(wa);
   assert.ok(!await manual.isVisible(),'only one panel on widen');
   assert.equal(await dock.getByRole('button',{name:'See all'}).count(),0,'the same docked content survives resizing');
   await page.keyboard.press('Escape');await ready(wa);
   await page.setViewportSize({width:1280,height:650});await manual.waitFor();
   assert.equal(await manual.locator('[data-ci-close]').isVisible(),true,'the manual panel returns at the smaller size');
   await manual.locator('[data-ci-close]').click();await manual.waitFor({state:'hidden'});
   await page.setViewportSize({width,height});await ready(wa);
   await visit(dock.getByRole('link',{name:'Profile'}),'p:cleo',async()=>{await shown(wa);await ready(wa)});
   // Keep the only sender's address as the name when the docked header is no longer a button. It doesn't need
   // a second line or a People row. In a group, the address is the name in the People row, with no second line.
   const id=rows[mail].id,address='info@north.example',reply=data.reply[id],details=data.info[id];
   try{
    data.reply[id]={...reply,to:address,people:{to:[address],cc:[],all:false},group:null,nodes:{}};
    data.info[id]={head:{line:address.toUpperCase()},people:[{name:address,addr:address}]};
    await tap(mail,'wide email from an unnamed sender');
    const top=dock.locator('.ci-top');await top.getByText(address,{exact:true}).waitFor();
    assert.equal(await top.locator('small').textContent(),catalogText(en,'Email'));
    assert.equal(await dock.locator('.ci-row').count(),0);
    await tap(wa,'back to chat');await ready(wa);
    data.reply[id]=reply;
    data.info[id]={...details,people:[...details.people,{name:address,addr:address}]};
    await tap(mail,'wide email with an unnamed participant');await ready(mail);
    const person=dock.locator('.ci-row').filter({hasText:address});
    assert.equal(await person.locator('b').textContent(),address);assert.equal(await person.locator('small').count(),0);
   }finally{data.reply[id]=reply;data.info[id]=details}
   await page.evaluate(()=>document.querySelector('[data-tab="inbox"]').click());
   await page.evaluate(id=>lazyRun('replywin',()=>openReply(id)),rows[wa].id);
   await page.waitForFunction(()=>document.querySelector('#send-dialog:modal .reply-pill'));
   await win.locator('.reply-kebab').click();await win.getByRole('menuitem',{name:'Conversation info'}).click();
   await manual.locator('.ci-body[aria-busy=false]').waitFor();assert.ok(await manual.locator('[data-ci-close]').isVisible());
   await context.close();continue
  }
  // a Slack channel: the head as a chat's, no paperclip (its send path carries text only: SOURCE_KINDS.sends files)
  await tap(rows.indexOf(slackRow),'a Slack channel');await headLine('an Inbox Slack channel');
  // titled by the channel as its row is, never by who wrote its newest message
  assert.deepEqual(await win.evaluate(d=>['.reply-name','.reply-sub'].map(s=>d.querySelector('#send-title '+s).textContent).concat(d.querySelector('#send-title .reply-av .person-pic').dataset.i)),['#launch','Slack channel','#']);
  assert.equal(await win.locator('.reply-clip').count(),0,'Slack: no paperclip');await shot('page-slack');await audit('inbox slack');
  // a group: the head the group's own (its name's initials, never a member's photo), a tap on it its info with the
  // members, never one person's page; each message beside its sender's own photo, else their initials
  await tap(grp,'a group');await headLine('an Inbox group');
  assert.deepEqual(await win.evaluate(d=>[d.querySelector('#send-title .reply-name').textContent,d.querySelector('#send-title .reply-av .person-pic').dataset.i,d.querySelectorAll('#send-title .reply-av img').length]),['Booth crew','BC',0]);
  assert.deepEqual(await win.evaluate(d=>[...d.querySelectorAll('#send-ctx .convo-av')].map(a=>a.dataset.i+(a.querySelector('img')?' photo':''))),['MS photo','OH','MS photo']);
  await shot('page-group');await audit('inbox group');
  await info('group',GROUP_INFO,headSpace);await shot('page-info-group');await page.keyboard.press('Escape');
  await page.waitForFunction(()=>!document.querySelector('#conv-info').open);await shown(grp);
  await tap(wa,'a short chat');await shot('page-chat');await audit('inbox chat');
  // the photo in the row and the head, initials where there's none
  assert.ok(await list.nth(wa).locator('.person-pic img').count()&&!await list.nth(li).locator('.person-pic img').count());
  assert.equal(await win.locator('#send-title .reply-av img').count(),1);
  await headLine('an Inbox chat');
  // the whole head opens its info, a pane on the right, as WhatsApp's: the photo, the name, the line under it, the empty
  // space beside them, Enter on it; Escape closes it, the chat as it was. No link of its own: the person's page is in
  // the info (Back: the chat again)
  assert.equal(await win.locator('.snooze-heading a').count(),0,'no link in the head');
  // Back from a page opens the conversation twice before its window is in (Back's own, and the Inbox shown again): the
  // later one waits for the first, so its answer never closes the window, or the info opened over it in between.
  // The window's close event comes late here, after the answer: Chromium fires it with the next frame, and on a busy
  // machine that came after the window was open again, which took that opening's conversation with it (a CI run, 30 s
  // on a window with none). The opening waits for it (openReply).
  {let n=0;await page.route('**/api/action',async r=>{if(r.request().postDataJSON()?.action==='message_reply'&&++n===2)await new Promise(f=>setTimeout(f,1500));await r.continue()});
   await win.evaluate(d=>{const hold=e=>{if(e.target!==d)return;e.stopImmediatePropagation();removeEventListener('close',hold,true);window.lateClose=()=>d.dispatchEvent(new Event('close'))};
    addEventListener('close',hold,true);d.close()});await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);
   const answered=page.waitForResponse(r=>r.url().endsWith('/api/action')&&r.request().postDataJSON()?.action==='message_reply');
   await page.evaluate(id=>{const o=openReply;window.repliesOpening=0;openReply=async x=>{window.repliesOpening++;try{return await o(x)}finally{window.repliesOpening--}};
    history.replaceState(null,'','#conversations/'+id);ibOpen(id,0);ibOpen(id,0)},rows[wa].id);
   await answered;await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));await page.evaluate(()=>lateClose());
   await shown(wa);await win.locator('#send-title .reply-name').click();await page.locator('#conv-info[open] .ci-body[aria-busy=false]').waitFor();
   await page.waitForFunction(()=>window.repliesOpening===0);await page.unroute('**/api/action');
   assert.deepEqual(await page.evaluate(()=>[document.querySelector('#send-dialog').open,document.querySelector('#send-dialog').classList.contains('ib-in'),document.querySelector('#conv-info').open,
    document.querySelectorAll('#ib-pane #send-ctx .convo-say').length>0]),[true,true,true,true],'a second opening in flight, and a late close event before it, leave the window, its conversation and its info');
   await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#conv-info').open)}
  for(const tap of ['#send-title .reply-av','#send-title .reply-name','#send-title .reply-sub',headSpace,async()=>{await win.locator('#send-title .reply-head').focus();await page.keyboard.press('Enter')}]){
   const ci=await info('chat',CHAT_INFO,tap);
   // the long to-do ends in "…" inside the pane beside the chat too, as on a phone, nothing past its edge
   if(tap==='#send-title .reply-av'){const m=await ci.evaluate(d=>{const right=d.getBoundingClientRect().left+d.clientLeft+d.clientWidth,todo=d.querySelector('.ci-todo b'),T=todo.getBoundingClientRect();
     return {cut:todo.scrollWidth>todo.clientWidth,end:getComputedStyle(todo).textOverflow,gap:right-T.right,sideways:d.scrollWidth-d.clientWidth}});
    assert.ok(m.cut&&m.end==='ellipsis'&&Math.abs(m.gap-18)<=.5&&!m.sideways,`${width}: the long to-do ends in "…" in the pane ${JSON.stringify(m)}`);await shot('page-info-chat')}
   // Back from their page: the chat, its info beside it again
   if(tap==='#send-title .reply-av'){await visit(ci.locator('.ci-top'),'p:cleo',async()=>{await shown(wa);await infoAgain(0,'Back from the name in the Inbox')});await still('back on the chat')}
   // The Inbox opening the same conversation again (a late Back, the split redrawn) leaves the window and its info as
   // they are: it once closed and reopened the window, and the info with it, after the tap (a CI run, 30 s on a shut
   // info).
   if(tap==='#send-title .reply-name'){await page.evaluate(()=>dispatchEvent(new PopStateEvent('popstate',{state:null})));
    await page.evaluate(()=>new Promise(r=>setTimeout(()=>requestAnimationFrame(()=>requestAnimationFrame(r)),50)));
    assert.deepEqual(await page.evaluate(()=>[document.querySelector('#conv-info').open,document.querySelector('#send-dialog').open]),[true,true],'the info stays open')}
   await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#conv-info').open);await shown(wa)}
  // ⋮ keeps its menu (no info), Conversation info first in it and in line with the others; it opens the info too
  await menuLine('an Inbox chat');await shot('page-chat-menu');assert.ok(!await page.evaluate(()=>document.querySelector('#conv-info').open),'⋮ opens its menu only');
  await info('chat',CHAT_INFO,()=>page.locator('.reply-menu [role=menuitem]').first().click());await page.keyboard.press('Escape');
  await page.waitForFunction(()=>!document.querySelector('#conv-info').open);await shown(wa);
  // the other way asked about, for the shots only: a small ⓘ beside ⋮ (not shipped)
  if(shots){await page.evaluate(()=>{const b=document.createElement('button');b.id='alt-info';b.type='button';
    b.innerHTML='<svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.6v.1"/></svg>';
    b.style.cssText='display:grid;place-items:center;color:var(--muted)';document.querySelector('#send-dialog .snooze-heading>button:last-child').before(b);document.activeElement.blur()});
   await shot('page-chat-alt-info-icon');await page.evaluate(()=>document.querySelector('#alt-info').remove())}
  // the open row stays marked under the mouse, and a hovered one is lighter than it
  const fill=i=>list.nth(i).evaluate(e=>getComputedStyle(e).backgroundColor),alpha=s=>+(s.match(/[\d.]+/g)[3]??1);
  const sel=await fill(wa);await list.nth(li).hover();await still('a row hovered');const hov=await fill(li);
  assert.ok(alpha(sel)>=.08&&alpha(hov)>0&&alpha(hov)<=alpha(sel)-.03,`selected ${sel}, hovered ${hov}`);
  // and the open row under the mouse keeps its fill: no button's own hover paints over it
  await list.nth(wa).hover();await still('the open row hovered');
  assert.deepEqual([await fill(wa),await list.nth(wa).locator('.ib-row').evaluate(e=>getComputedStyle(e).backgroundColor)],[sel,'rgba(0, 0, 0, 0)']);
  if(scheme==='dark'){  // their bubbles and the owner's apart, the owner's a green, its words AA on it
   const c=await page.evaluate(()=>{const rgb=s=>s.match(/[\d.]+/g).slice(0,3).map(v=>s.startsWith('color(')?v*255:+v),lum=c=>{const [r,g,b]=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*r+.7152*g+.0722*b},
     me=document.querySelector('#send-ctx .convo-turn.me .convo-say'),them=document.querySelector('#send-ctx .convo-turn:not(.me) .convo-say'),
     a=rgb(getComputedStyle(me).backgroundColor),b=rgb(getComputedStyle(them).backgroundColor),t=rgb(getComputedStyle(me).color),[hi,lo]=[lum(t),lum(a)].sort((x,y)=>y-x);
    return {me:a,them:b,ratio:(hi+.05)/(lo+.05)}});
   assert.ok(c.me[1]>c.me[0]+15&&c.me[1]>c.me[2]+15,`the owner's bubble is green ${JSON.stringify(c)}`);
   assert.ok(Math.abs(c.me[1]-c.them[1])>25,`the two bubbles apart ${JSON.stringify(c)}`);
   assert.ok(c.ratio>=4.5,`AA on the owner's bubble ${JSON.stringify(c)}`)}
  await tap(mail,'a long email thread');await win.locator('#send-thread .reply-last').waitFor();await still('the thread drawn');
  await centered('#send-thread');
  // the head as a chat's: their photo with the mail mark, who it's with, "Email · their address" or "Email · N people";
  // this one went to three people, so no one's photo
  assert.equal(await win.locator('#send-title .reply-av img').count(),0);
  assert.deepEqual(await win.evaluate(d=>[d.querySelector('#send-title .reply-name').innerText,d.querySelector('#send-title .person-pic').dataset.i]),['Mila, Theo, Ann','MA'],'the names only, no address or escaped brackets');
  assert.match(await win.locator('#send-title .reply-sub').innerText(),/^Email · (\d+ people|\S.*)$/);
  // folded as Gmail's: the first, "N more messages", the last two, the newest open
  assert.equal(await win.locator('#send-thread .reply-near').count(),3);
  const folded=+(await win.locator('#send-thread .reply-fold').innerText()).match(/^(\d+) more messages$/)?.[1];assert.ok(folded>20,'the ones between folded');
  await newestTop('a long email thread');await shot('page-email');
  if(shots){const y=await win.evaluate(d=>[d.scrollTop,d.scrollTop=0][0]);await shot('page-email-top');await win.evaluate((d,y)=>d.scrollTop=y,y)}  // the folded rows over it
  // its people and its senders open their Graph page; Back: the thread again, as it opened
  {const ci=await info('email',EMAIL_INFO),done=ci.locator('.ci-part:has(.ci-todo) [data-ci-more]'),all=ci.locator('.ci-part:has(.ci-ico) [data-ci-more]');
   assert.deepEqual([await done.textContent(),await all.textContent()],['Show done (1)','See all']);await done.click();
   assert.deepEqual(await ci.locator('.ci-rest .ci-todo').evaluateAll(a=>a.map(x=>[x.getAttribute('href'),x.textContent])),[[`#card=${'c'.repeat(16)}`,'Share the contract']],'Show done: the done one');
   assert.equal(await done.isVisible(),false);await all.click();assert.equal(await all.isVisible(),false);
   assert.deepEqual(await ci.locator('.ci-part:has(.ci-ico) .ci-row').evaluateAll(a=>a.map(x=>x.querySelector('b').textContent)),['Pilot plan.pdf','Budget.xlsx','Kickoff notes.docx','Floor plan.png'],'See all: every file');
   await shot('page-info-email-done');
   const top=await scrollInfo(ci.locator('a[href="#graph/p%3Amila"]'));
   await visit(ci.locator('a[href="#graph/p%3Amila"]'),'p:mila',async()=>{await shown(mail);await infoAgain(top,'Back from a person in the Inbox')});
   assert.deepEqual([await done.isVisible(),await all.isVisible(),await ci.locator('.ci-rest .ci-todo').isVisible()],[false,false,true],'Show done and See all open again');
   await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#conv-info').open);
   await win.locator('#send-thread .reply-last').waitFor();await newestTop('the thread again');
   const from=win.locator('#send-thread .mg-line a[href]');assert.ok(await from.count()>2,'their messages link them');assert.equal(await from.first().getAttribute('href'),'#graph/p%3Amila');
   assert.equal(await win.locator('#send-thread .reply-last .mg-line [href]').count(),0,'the owner\'s own: no link');
   await visit(from.first(),'p:mila',()=>shown(mail));await win.locator('#send-thread .reply-last').waitFor();await still('back on the thread')}
  await headLine('an Inbox email');
  // ⋮ on an email being read: Conversation info and Open in (Send later waits for a reply with something in it), its
  // menu right under it
  assert.deepEqual((await menuLine('an Inbox email')).items,['Conversation info','Open in Gmail ↗'],'no Send later while reading');
  const [k,m]=await page.evaluate(()=>['.reply-kebab','.reply-menu[role=menu]'].map(s=>{const x=document.querySelector(s).getBoundingClientRect();return {right:x.right,top:x.top,bottom:x.bottom}}));
  assert.ok(Math.abs(k.right-m.right)<=1&&m.top>=k.bottom&&m.top<=k.bottom+10,`the menu under ⋮ at ${width} ${JSON.stringify([k,m])}`);
  await shot('page-email-menu');await page.keyboard.press('Escape');
  // Escape in the Inbox's pane closes the menu, back on ⋮ (the list's Escape waits for the next one)
  assert.ok(await page.evaluate(()=>document.querySelector('.reply-menu').hidden&&document.activeElement.matches('.reply-kebab')),'Escape closes the menu first');
  // its Conversation info opens the email's
  await info('email',EMAIL_INFO,async()=>{await win.locator('.reply-kebab').click();await page.locator('.reply-menu [role=menuitem]').first().click()});
  await page.keyboard.press('Escape');await page.waitForFunction(()=>!document.querySelector('#conv-info').open);await shown(mail);
  await win.locator('#send-thread .reply-fold').click();await still('the folded ones opened');
  assert.equal(await win.locator('#send-thread .reply-near').count(),folded+3);assert.equal(await win.locator('#send-thread .reply-fold').count(),0);
  assert.ok(await win.evaluate(d=>{const s=[d,...d.querySelectorAll('*')].find(x=>x.scrollHeight>x.clientHeight+40&&/auto|scroll/.test(getComputedStyle(x).overflowY));return !!s}),'the thread scrolls in its pane');
  await shot('page-email-unfolded');
  await gmail('an Inbox email');
  await win.locator('#send-thread [data-reply]').last().click();await win.locator('.mail-more').waitFor();await still('the email reply box');await audit('inbox email');
  await tap(li,'a long chat');await tap(wa,'back to the short chat');await tap(mail,'the email again');await tap(0,'the top one');
  // the last row, from the list scrolled down, and the keys walking the whole list
  await page.evaluate(()=>{const l=document.querySelector('#ib-list');l.scrollTop=l.scrollHeight});
  await tap(rows.length-1,'the last row');
  await list.nth(0).locator('.ib-row').focus();
  for(let i=1;i<rows.length;i++){await page.keyboard.press('ArrowDown');await shown(i);await still(`key to row ${i}`)}
  await page.keyboard.press('Enter');await still('Enter: the box');
  await page.mouse.move(width/2,height/2);await page.mouse.wheel(0,2000);await still('a wheel over the pane');
  // a banner coming in above: the split moves down and gets shorter, the page still the window
  await page.evaluate(()=>{const b=document.querySelector('#limit-banner');b.textContent='A banner over the page';b.hidden=false});
  await page.waitForFunction(()=>document.querySelector('#ib-pane').getBoundingClientRect().bottom<=innerHeight);await still('a banner above');
  await shot('page-keys');
  // the Reply window over a to-do (outside the Inbox): its composer and head, as the Inbox's
  // (its close event comes a moment later and puts the window back where it lives: wait for that, as a person would)
  await page.evaluate(()=>document.querySelector('#send-dialog').close());await page.evaluate(()=>document.querySelector('[data-tab="inbox"]').click());
  await page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return !d.open&&!d.closest('#ib-pane')&&!document.querySelector('#send-ctx')});
  await page.evaluate(id=>lazyRun('replywin',()=>openReply(id)),rows[wa].id);
  await page.waitForFunction(()=>{const d=document.querySelector('#send-dialog');return d.open&&!d.closest('#ib-pane')&&document.querySelector('#send-ctx')&&document.querySelector('.reply-pill')});
  await page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running'));await audit('reply window chat');
  await context.close();
 }
 for(const f of [crops&&`${crops}/align.json`,process.env.INBOX_ALIGN_REPORT].filter(Boolean)){const {writeFileSync}=await import('node:fs');writeFileSync(f,JSON.stringify(audits,null,1))}
 assert.deepEqual(errors,[]);assert.deepEqual(posted,[],'opening a conversation changes nothing');
 console.log('inbox split page dashboard ok');
}finally{await browser?.close();server.close()}
