import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// While a reply runs, a to-do's chat shows one thing: the dots (and, after a long wait, how long it has been beside
// them), as other chat apps do. Never also the card's "Making your change…" box with "You asked: …" (the message is
// the bubble right above), nor a "Working on it…" line over the message box (its Stop says it runs). A message from
// the chat may be a question or a change, and which is only known once the run answers: the card in the list says it
// neutrally. Made-up data. SHOTS=<folder> saves the chat at 390 and 1280, light and dark, before any check.
const dashboard=await dashboardPage(process.env.PAGE);
const ID='c0c0c0c0c0c0c0c0',t0=Date.now()-5*60000;
const draft=[{kind:'email',revision:'v1',label:'Send to Noor',to:['noor@example.com'],subject:'Pickup',body:'Hi Noor,\n\nSaturday at ten works for the pickup.\n\nBest,\nSam'}];
const cases=[{key:'question',text:'in which mailbox'},{key:'change',text:'make it shorter'}];
let card,asked,wait;
const state=()=>({suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const items=()=>[{kind:'source',from:'Noor Haddad',via:'email',title:'Pickup',text:'Can I pick it up on Saturday?',mine:false,at:t0},
 {kind:'reply',text:'Noor asked to pick it up on Saturday. Here is a short reply.',drafts:[{kind:'email',to:['noor@example.com'],subject:'Pickup',body:draft[0].body}],at:t0+60000},
 {kind:'you',text:asked,at:Date.now()-wait}];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');
  if(r.action==='card_chat'){res.end(JSON.stringify({session:true,active:true,status:'running',cursor:null,items:items(),live:null,step:null}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],shots=process.env.SHOTS,seen=[];if(shots)await mkdir(shots,{recursive:true});
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,phone] of [[390,844,true],[1280,800,false]])for(const scheme of ['light','dark'])for(const c of cases)for(const long of [false,true]){
  asked=c.text;wait=long?65000:4000;
  card={id:ID,title:'Check the pickup question',body:'Noor asked to pick it up on Saturday.',status:'instructions',scope:'personal',created_at:new Date(t0).toISOString(),event_ids:[1],
   outcome:'Reply drafted',next_actions:draft,preparation_status:'running',preparation_started_at:new Date(Date.now()-wait).toISOString(),
   latest_feedback:{id:'chat-'+c.key,feedback:c.text,choice:'other',source:'dashboard',created_at:new Date(Date.now()-wait).toISOString()}};
  const context=await browser.newContext({viewport:{width,height},locale:'en-US',timezoneId:'Europe/Brussels',hasTouch:phone,isMobile:phone,colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const base='http://127.0.0.1:'+server.address().port;
  // The card in the list first, with the part that draws a to-do being changed loaded (as the page does once idle)
  await page.goto(base);await page.waitForFunction(()=>typeof lazyRun==='function'&&document.querySelector('#task-'+'c0c0c0c0c0c0c0c0'));
  await page.evaluate(()=>new Promise(r=>lazyRun('redo',r)));await page.locator(`#task-${ID} .redo-box`).waitFor();
  const label=(await page.locator(`#task-${ID} .redo-box label`).innerText()).replace(/\s+\d+:\d\d$/,'');
  await page.evaluate(id=>{location.hash='#chat='+id},ID);
  await page.locator('#chat-log .chat-live').waitFor();await page.locator('#chat-log .chat-msg.you').waitFor();
  if(long)await page.locator('#chat-log .chat-live .elapsed').waitFor({timeout:4000}).catch(()=>{});  // checked below
  await page.evaluate(async()=>{await document.fonts.ready;for(let i=0;i<2;i++)await new Promise(r=>requestAnimationFrame(r))});
  const tag=`${c.key}${long?'-long':''}-${width}-${scheme}`;
  if(shots)await page.screenshot({path:`${shots}/${tag}.png`});
  seen.push({tag,long,label,...await page.evaluate(()=>{const main=document.querySelector('.chat-main'),live=document.querySelector('#chat-log .chat-live'),
   dots=live?.querySelector('.typing')?.getBoundingClientRect(),note=live?.querySelector('.chat-live-note')?.getBoundingClientRect();
   return {text:main.innerText,live:document.querySelectorAll('.chat-main .chat-live').length,typing:document.querySelectorAll('.chat-main .typing').length,
    redo:document.querySelectorAll('.chat-main .redo-box,.chat-main .redo-asked').length,status:document.querySelector('#chat-status').textContent.trim(),
    stop:!document.querySelector('[data-chat-stop]').hidden,elapsed:live?.querySelector('.elapsed')?.textContent||'',
    centers:dots&&note?Math.abs((dots.top+dots.bottom)/2-(note.top+note.bottom)/2):0,
    wide:document.documentElement.scrollWidth<=innerWidth}})});
  await context.close();
 }
 for(const s of seen){
  assert.equal(s.live,1,s.tag+': one live reply in the chat');assert.equal(s.typing,1,s.tag+': one set of dots');
  assert.equal(s.redo,0,s.tag+': no "change on its way" box in the chat');
  assert.equal(s.status,'',s.tag+': nothing above the message box');assert.ok(s.stop,s.tag+': Stop shows it runs');
  assert.doesNotMatch(s.text,/You asked|Making your change|Working on it/,s.tag+': no echo of the message and no second status');
  assert.equal(s.text.split(s.tag.startsWith('question')?'in which mailbox':'make it shorter').length-1,1,s.tag+': the message shows once, as its bubble');
  if(s.long){assert.match(s.elapsed,/^1:0\d$/,s.tag+': how long, after a long wait');assert.ok(s.centers<=0.5,s.tag+': the time sits on the dots’ center line ('+s.centers+')')}
  else assert.equal(s.elapsed,'',s.tag+': no time while the wait is short');
  assert.equal(s.label,'Working on it…',s.tag+': the card says a chat message neutrally, question or change');
  assert.ok(s.wide,s.tag+': nothing wider than the screen');
 }
 assert.deepEqual(errors,[]);
 console.log('ok - a reply on its way shows one indicator in the chat, and never echoes the message');
}finally{await browser?.close();server.close()}
