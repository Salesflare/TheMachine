import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A person's page opened from another tab on a computer (a name in an Inbox conversation, a link on To-dos) has ‹ Inbox
// (‹ To-dos) at the top left of its head, in the Graph crumb's place (graphBackLink). It goes back as Back does, to the
// place left: the same filter, the same conversation open on the right, the list scrolled where it was, not loaded anew.
// The browser's Back and Forward do the same; Escape doesn't navigate. A page opened in the Graph itself, or by its
// address as the app loads, has the Graph crumb and no ‹. A phone also keeps its own ‹ People. Answers come from the real
// handlers (tests/test_message_reply.py dump_channels, made-up messages); a stand-in server, so nothing is ever sent.
// PROFILE_BACK_SHOTS=dir saves screenshots (3x) and the head's crops with their box numbers (head.json).
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,mail=rows.find(r=>r.channel==='email'),wa=rows.find(r=>r.channel==='whatsapp'&&!data.reply[r.id].group);
assert.ok(mail&&wa);
// a long list, the email far down it, so the list scrolls; the rows above it are the WhatsApp chat's, each its own thread
const NAMES=['Avery Lane','Blake Moss','Casey Reed','Drew Hale','Emery Stone','Finley Ward','Gray Holt','Harper Cole','Indy Park','Jules Hart'];
data.inbox.items=[...Array.from({length:30},(_,i)=>({...wa,id:90000+i,thread:'t'+i,who:NAMES[i%10],what:'Can we move the call to Thursday?'})),...rows];
data.reply[mail.id].nodes={'mila@north.example':{node:'p:mila'}};
const NODES={'p:mila':'Mila Under','p:theo':'Theo Park'};
const person=id=>({id,kind:'person',name:NODES[id],strength:2,last_at:'2026-12-08T14:00:00Z',signals:3,ids:[],side:'work',side_by:'messages',edited:[],emails:[],phones:[],profile:{},links:[],recent:[],around:[],open:{}});
const list=Object.keys(NODES).map(id=>({...person(id),closeness:'regular'}));
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage(),shots=process.env.PROFILE_BACK_SHOTS,loads=[];
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){const c=url.searchParams.get('cursor')||'';loads.push([c,url.searchParams.get('show')]);res.end(JSON.stringify(['','0'].includes(c)?data.inbox:{items:[],next:null}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[`event=${url.searchParams.get('event')}`];
  if(!a||url.searchParams.has('before')){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/graph'){const n=url.searchParams.get('node');res.end(JSON.stringify(n?person(n):{projects:[],people:list,quiet:[],new:[],orgs:[],boards:[],person_names:[],project_names:[]}));return}
 if(url.pathname==='/api/graph/timeline'){res.end('{"items":[],"next":null,"sources":{},"total":0}');return}
 if(req.method==='POST'&&url.pathname==='/api/action'){let s='';req.on('data',c=>s+=c);req.on('end',()=>{let b={};try{b=JSON.parse(s)}catch{}
  const a=b.action==='message_reply'&&!b.args?.draft&&data.reply[b.args?.event]||b.action==='message_info'&&{};  // the window only: nothing is sent here
  if(!a){res.statusCode=400;res.end('{"error":"Not in this test"}');return}res.end(JSON.stringify(a))});return}
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');res.end(readFileSync(new URL(`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[url.pathname];
 if(brand){res.setHeader('Content-Type',brand.endsWith('png')?'image/png':'font/woff2');res.end(readFileSync(new URL(`../brand/${brand}`,import.meta.url)));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],heads={};let browser;
const MILA='#graph/'+encodeURIComponent('p:mila');
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const open=async(width,height,scheme,hash)=>{const mobile=width<600,context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC',isMobile:mobile,hasTouch:mobile,deviceScaleFactor:shots?3:1});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(`${width} ${scheme}: ${e.message}`));await page.goto(base+hash);return {context,page}};
 const settled=page=>page.waitForFunction(()=>!document.getAnimations().some(a=>a.playState==='running')&&[...document.images].every(i=>i.complete));
 const shot=async(page,name,width,height,scheme)=>{if(!shots)return;await settled(page);await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})};
 // the head's back link and title, each by its box (the link's ‹ is the box's start, its word the text's own box)
 const headBoxes=page=>page.evaluate(()=>{const a=document.querySelector('#page-head .page-back'),r=document.createRange();r.selectNodeContents(a);
  const box=x=>{const b=x.getBoundingClientRect();return {left:b.left,top:b.top,right:b.right,bottom:b.bottom}};
  return {link:box(a),word:box(r),title:box(document.querySelector('#page-head .page-title')),head:box(document.querySelector('#page-head'))}});
 const onPerson=page=>page.waitForFunction(h=>location.hash===h&&!document.querySelector('#people').hidden&&document.querySelector('#people-view .person-page')&&document.querySelector('#page-head').offsetParent,MILA);
 for(const [width,height,scheme] of [[1440,900,'light'],[1440,900,'dark'],[1440,700,'light'],[1440,700,'dark'],[1024,768,'light'],[1024,768,'dark']]){
  const {context,page}=await open(width,height,scheme,'#conversations'),at=`${width} ${scheme}`;
  await page.locator('#ib-list .ib-item').nth(32).waitFor();
  // Waiting on me, scrolled down to the email, opened on the right
  await page.click('#conversations [data-ib-show="me"]');await page.locator('#ib-list .ib-item').nth(32).waitFor();
  await page.locator(`#ib-list [data-ib-event="${mail.id}"]`).scrollIntoViewIfNeeded();await page.click(`#ib-list [data-ib-event="${mail.id}"]`);
  const who=page.locator('#ib-pane #send-dialog .reply-person').first();await who.waitFor();
  const left=await page.evaluate(()=>({hash:location.hash,top:document.querySelector('#ib-list').scrollTop}));
  assert.ok(left.top>200,`${at}: the list is scrolled down (${left.top})`);
  if(width===1440&&scheme==='light')await shot(page,'inbox-before',width,height,scheme);
  // the sender's name opens their page: ‹ Inbox at the head's top left, over the title, the Graph trail kept under it
  await who.click();await onPerson(page);await page.locator('#page-head .page-back').waitFor();
  const head=await page.evaluate(()=>({back:document.querySelector('#page-head .page-back').textContent,href:document.querySelector('#page-head .page-back').getAttribute('href'),
   crumb:!!document.querySelector('#page-head .page-crumb'),title:document.querySelector('#page-head .page-title').textContent,trail:document.querySelector('#people-view .graph-crumbs').innerText.replace(/\s+/g,' ').trim()}));
  assert.deepEqual(head,{back:'Inbox',href:'#conversations',crumb:false,title:'People',trail:'Graph › People › Mila Under'},at);
  const b=await headBoxes(page);heads[`${width}x${height}-${scheme}`]=b;
  assert.ok(Math.abs(b.link.left-b.title.left)<=1,`${at}: ‹ Inbox starts where the title does (${b.link.left} ${b.title.left})`);
  assert.ok(b.title.top-b.link.bottom>=8&&b.word.top>=b.head.top,`${at}: ‹ Inbox is over the title, in the head ${JSON.stringify(b)}`);
  assert.ok(b.link.bottom-b.link.top>=20,`${at}: a target tall enough to hit (${b.link.bottom-b.link.top})`);
  await shot(page,'person-from-inbox',width,height,scheme);
  if(shots){await settled(page);await page.screenshot({path:`${shots}/head-crop-${width}x${height}-${scheme}.png`,clip:{x:b.head.left,y:b.head.top,width:Math.min(420,b.head.right-b.head.left),height:b.head.bottom-b.head.top}})}
  // Escape stays on the page
  await page.keyboard.press('Escape');await page.locator('#people-view .person-page').waitFor();assert.equal(await page.evaluate(()=>location.hash),MILA,`${at}: Escape doesn't navigate`);
  // ‹ Inbox: the same filter, the same conversation open, the list where it was, not loaded anew
  const before=loads.length;
  const back=async how=>{await page.waitForFunction(h=>location.hash===h&&!document.querySelector('#conversations').hidden&&document.querySelector('#ib-pane #send-dialog[open] .reply-person'),left.hash);
   const now=await page.evaluate(()=>({top:document.querySelector('#ib-list').scrollTop,show:document.querySelector('#conversations [data-ib-show][aria-pressed=true]').dataset.ibShow,
    sel:document.querySelector('#ib-list .ib-sel [data-ib-event]')?.dataset.ibEvent,items:document.querySelectorAll('#ib-list .ib-item').length}));
   assert.deepEqual(now,{top:left.top,show:'me',sel:String(mail.id),items:data.inbox.items.length},`${at} ${how}: back where it was left`);
   assert.ok(loads.slice(before).every(([c])=>c==='0'),`${at} ${how}: only the check for new messages, never the list loaded anew (${JSON.stringify(loads.slice(before))})`)};
  await page.click('#page-head .page-back');await back('‹ Inbox');
  if(width===1440&&scheme==='light')await shot(page,'inbox-after-back',width,height,scheme);
  // Forward: the page again, with its ‹ Inbox; the browser's Back: the Inbox as it was
  await page.goForward();await onPerson(page);await page.locator('#page-head .page-back').waitFor();
  await page.goBack();await back('browser Back');
  // from the person's page into the Graph (its trail's People): the Graph's own head, no ‹
  await page.goForward();await onPerson(page);await page.click('#people-view .graph-crumbs a[data-crumb="people"]');
  await page.waitForFunction(()=>location.hash==='#graph=people'&&document.querySelector('#page-head .page-crumb'));assert.equal(await page.locator('#page-head .page-back').count(),0,at);
  await context.close()}
 // To-dos: ‹ To-dos, back to To-dos
 {const {context,page}=await open(1440,900,'light','');await page.locator('#page-head .page-title').waitFor();
  await page.evaluate(h=>{location.hash=h},MILA);await onPerson(page);await page.locator('#page-head .page-back').waitFor();
  assert.equal(await page.locator('#page-head .page-back').textContent(),'To-dos');await shot(page,'person-from-todos',1440,900,'light');
  await page.click('#page-head .page-back');await page.waitForFunction(()=>!document.querySelector('#inbox').hidden&&document.querySelector('#people').hidden);await context.close()}
 // Opened by its address as the app loads, or from the Graph's own list: the Graph crumb, no ‹
 {const {context,page}=await open(1440,900,'light',MILA);await onPerson(page);await page.waitForFunction(()=>document.querySelector('#page-head .page-crumb')?.textContent==='Graph');
  assert.equal(await page.locator('#page-head .page-back').count(),0,'opened by its address');
  // A page without a back link keeps its compact Graph crumb.
  const title=await page.evaluate(()=>document.querySelector('#page-head .page-title').getBoundingClientRect().top);
  assert.ok(title<heads['1440x900-light'].title.top,`the direct page title is below its compact Graph crumb`);await shot(page,'person-direct',1440,900,'light');
  await page.click('#people-view .graph-crumbs a[data-crumb="people"]');await page.locator('#people-view .graph-list').first().waitFor();
  await page.evaluate(()=>graphOpen('p:theo'));await page.waitForFunction(()=>document.querySelector('#people-view .person-page h3')?.textContent==='Theo Park');
  assert.equal(await page.locator('#page-head .page-back').count(),0,'opened from the Graph');await context.close()}
 // A phone: ‹ Inbox goes back to the pushed conversation, and ‹ People still opens the Graph list.
 for(const scheme of ['light','dark']){const {context,page}=await open(390,844,scheme,'#conversations');
  await page.locator(`#ib-list [data-ib-event="${mail.id}"]`).click();const who=page.locator('#send-dialog .reply-person').first();await who.waitFor();await who.click();
  await page.waitForFunction(h=>location.hash===h&&document.querySelector('#people-view .person-page'),MILA);
  const link=page.locator('#page-head .page-back');await link.waitFor();
  assert.equal(await link.textContent(),'Inbox');
  const b=await headBoxes(page);assert.ok(b.link.bottom-b.link.top>=44&&b.link.right-b.link.left>=44,'a full mobile tap target');
  assert.ok(b.title.top-b.link.bottom>=8&&Math.abs(b.link.left+6-b.title.left)<=1,'the link has the same gap and left edge as the title');
  assert.equal(await page.locator('#people-view .graph-crumbs>a[data-crumb="people"]').isVisible(),true,'a phone keeps its ‹ People');
  await shot(page,'person-phone',390,844,scheme);
  await link.tap();await page.locator('#send-dialog[open] .reply-person').first().waitFor();
  assert.ok(new URL(page.url()).hash.startsWith('#conversations'),'back to the same conversation on mobile');await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
if(shots){const {writeFileSync}=await import('node:fs');writeFileSync(`${shots}/head.json`,JSON.stringify(heads,null,1))}
console.log('ok');
