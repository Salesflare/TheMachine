import './noon.mjs';
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The quiet line over the box when a teammate was just in touch with who this goes to (events-teammate.js): in a new
// email, a to-do's draft, and an email's and a chat's reply. The box is there first and never waits for the answer; no
// contact, an error or an answer for someone else shows nothing; it asks again when From or To changes, and when a refresh
// brings a change in the Fleet (sharing off, someone left); a press opens what the teammate shared, with the draft still there; without a Fleet nothing is asked. Which contact there is, is
// tests/test_teammate_line.py's. Made-up data from the real handlers, a local stand-in server, nothing sent.
const root=new URL('../',import.meta.url);
const py=`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`;
const run=spawnSync(process.env.PYTHON||'python3',['-c',py],{cwd:fileURLToPath(root),encoding:'utf8'});
assert.equal(run.status,0,run.stderr);
const data=JSON.parse(run.stdout),rows=data.inbox.items,ID=rows.find(r=>r.channel==='email').id,CHAT=rows.find(r=>r.channel==='whatsapp'&&!data.reply[r.id]?.group).id;
data.reply[ID].people={to:['Mila Under <mila@north.example>'],cc:[],all:false};
data.reply[ID].senders=[...data.reply[ID].senders.slice(0,1),{account_id:'home',from:'owner@mail.example'}];
const ago=h=>new Date(Date.now()-h*36e5).toISOString(),noon=new Date();noon.setDate(noon.getDate()-1);noon.setHours(12,0,0,0);
const yesterday=noon.toISOString(),old=new Date(noon-3*864e5),work='owner@acme.example',home='owner@mail.example',sam='sam@client.example';
const todo={id:'1234567890abcdef',title:'Write to Sam',body:'x',status:'prepared',event_ids:[1],scope:'work',created_at:ago(5),
 next_action:{kind:'email',revision:'bbbbbbbbbbbb',account_id:'work',from:work,to:[sam,'kim@client.example'],cc:[],bcc:[],subject:'Hi',body:'Hi Sam and Kim'}};
const state={suggestions:[todo],promises:[],suggestion_counts:{prepared:1},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:true,fleets:[],stamp:'1'}};
let answer=()=>({}),hold=null;const asked=[];
const dashboard=await dashboardPage();
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/inbox'){res.end(JSON.stringify(data.inbox));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify(url.searchParams.get('thread')?{subject:'Quote',messages:[{at:yesterday,from:'Ada <ada@acme.example>',to:sam,cc:'',body:'The quote is attached.',attachments:[]}]}:{}));return}
 if(url.pathname==='/api/originals'){const a=data.originals[`event=${url.searchParams.get('event')}`];if(!a){res.statusCode=404;res.end('{"error":"x"}');return}res.end(JSON.stringify(a));return}
 if(req.method==='POST'){let s='';req.on('data',c=>s+=c);req.on('end',async()=>{const b=JSON.parse(s||'{}');
  if(b.action==='teammate_line'){asked.push(b.args);const said=answer(b.args);await hold;if(said===null){res.statusCode=500;res.end('{"error":"Held back here"}');return}res.end(JSON.stringify(said));return}
  if(b.action==='compose_from'){res.end(JSON.stringify({from:[{account_id:'work',from:work,area:'Work'},{account_id:'home',from:home,area:'Personal'}],default:work,to_name:'Sam Lee',node_id:null}));return}
  const a=b.action==='message_reply'&&data.reply[b.args?.event];if(!a){res.statusCode=400;res.end('{"error":"Not in this test"}');return}res.end(JSON.stringify(a))});return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const EMAIL={who:'Ada',at:yesterday,how:'email',to:'Sam',thread:'fl_1:m1:t1',title:'Quote'},errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]]){
  const context=await browser.newContext({viewport:{width,height}}),page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/');await page.waitForFunction(()=>state.suggestions?.length);
  const mate=page.locator('#send-mate'),close=()=>page.evaluate(async()=>{$('#send-dialog').close();await $('#send-dialog').closing}),
   compose=()=>page.evaluate(to=>lazyPart('compose').then(()=>openCompose(to)),sam),frames=()=>page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))),
   // go(), and the page has the Machine's answer to what it asked
   answered=async go=>{const got=page.waitForResponse(r=>(r.request().postData()||'').includes('teammate_line'));await go();await (await got).finished();await frames()};
  // A new email: the box is ready while the answer is still out; then one line, over the message
  let free;hold=new Promise(r=>free=r);answer=a=>a.account_id==='work'?{line:EMAIL}:{};asked.length=0;
  await compose();await page.locator('#send-rich-body').click();await page.keyboard.type('Hi Sam');
  assert.equal(await mate.count(),0);free();hold=null;await mate.waitFor();
  assert.equal(await mate.textContent(),'Ada emailed them yesterday');assert.deepEqual(asked,[{to:[sam],account_id:'work'}]);
  assert.equal(await page.locator('#send-rich-body').innerText(),'Hi Sam');assert.equal(await page.evaluate(()=>document.activeElement.id),'send-rich-body');
  assert.ok(await page.evaluate(()=>$('#send-mate').getBoundingClientRect().bottom<=$('#send-rich').getBoundingClientRect().top+1),'over the box');
  // a press opens the shared thread, the draft under it untouched
  await mate.click();await page.locator('#email-dialog .email').waitFor();assert.match(await page.locator('#email-content').innerText(),/The quote is attached/);
  await page.evaluate(()=>$('#email-dialog').close());assert.equal(await page.locator('#send-rich-body').innerText(),'Hi Sam');
  // From on the Personal mailbox: asked again, and gone
  await page.locator('#send-from').click();await answered(()=>page.locator(`#cm-menu [data-cm-value="${home}"]`).click());
  assert.equal(asked.at(-1).account_id,'home');assert.equal(await mate.count(),0);
  await close();
  // It looks like the app's other quiet links
  answer=()=>({line:EMAIL});await compose();await mate.waitFor();
  assert.deepEqual(await mate.evaluate(b=>{const s=getComputedStyle(b),a=getComputedStyle($('#send-mailapp a'));return [s.textDecorationLine===a.textDecorationLine,s.textDecorationColor===a.textDecorationColor,s.textUnderlineOffset===a.textUnderlineOffset,s.textDecorationLine]}),[true,true,true,'underline']);
  // A refresh that brings nothing new in the Fleet asks nothing; one that does asks again: the line stays the same, or goes
  const again=()=>page.evaluate(()=>refresh()),n0=asked.length;
  await again();await frames();assert.equal(asked.length,n0);
  state.fleet.stamp='2-'+width;await answered(again);assert.equal(asked.length,n0+1);assert.equal(await mate.count(),1);
  state.fleet.stamp='3-'+width;answer=()=>({});await answered(again);assert.equal(await mate.count(),0);
  // The answer that was out when sharing stopped never shows
  await close();hold=new Promise(r=>free=r);answer=()=>({line:EMAIL});const sent=page.waitForRequest(r=>(r.postData()||'').includes('teammate_line'));const n2=asked.length;await compose();await sent;
  while(asked.length===n2)await new Promise(setImmediate);  // the server has it and holds it
  hold=null;answer=()=>({});state.fleet.stamp='4-'+width;await answered(again);await answered(free);assert.equal(await mate.count(),0);
  // No Fleet any more: gone without asking
  await close();answer=()=>({line:EMAIL});await compose();await mate.waitFor();const n1=asked.length;
  state.fleet={on:false};await again();await frames();assert.equal(await mate.count(),0);assert.equal(asked.length,n1);
  state.fleet={on:true,fleets:[],stamp:'5-'+width};await again();await close();
  // Nothing to say, or an error: no line, no message
  for(const said of [()=>({}),()=>null]){answer=said;await answered(compose);assert.equal(await mate.count(),0);assert.doesNotMatch(await page.locator('#toast').textContent(),/Held back here/);await close()}
  // An answer that comes after the window closed never lands on the next one
  hold=new Promise(r=>free=r);answer=()=>({line:EMAIL});asked.length=0;const out=page.waitForRequest(r=>(r.postData()||'').includes('teammate_line'));await compose();await out;
  await close();hold=null;answer=()=>({});await answered(compose);await answered(free);
  assert.equal(await mate.count(),0);await close();
  // A meeting, with its shared line only; a day before yesterday by its date
  answer=()=>({line:{who:'Ada',at:old.toISOString(),how:'meeting',to:'Sam',title:'Ada walked Sam through the quote'}});
  await compose();await mate.waitFor();assert.match(await mate.textContent(),/^Ada met them on \w+/);await mate.click();
  assert.equal((await page.locator('#email-content').innerText()).trim(),'Ada walked Sam through the quote');await page.evaluate(()=>$('#email-dialog').close());await close();
  // A to-do's draft, to two people: who of them
  answer=()=>({line:EMAIL});asked.length=0;await page.evaluate(([i,r])=>openSend(i,r),[todo.id,'bbbbbbbbbbbb']);await mate.waitFor();
  assert.equal(await mate.textContent(),'Ada emailed Sam yesterday');assert.deepEqual(asked,[{to:[sam,'kim@client.example'],suggestion_id:todo.id,revision:'bbbbbbbbbbbb'}]);await close();
  // The Inbox: an email's reply (once it is being written), and a chat's, by the message answered
  asked.length=0;answer=()=>({line:EMAIL});await page.evaluate(id=>lazyPart('replywin').then(()=>openReply(id)),ID);await page.waitForFunction(()=>$('#send-dialog').open&&sendDraft?.openCompose);
  await page.evaluate(()=>sendDraft.openCompose());await mate.waitFor();assert.ok(await mate.isVisible());
  assert.deepEqual(asked.at(-1),{to:['Mila Under <mila@north.example>'],event:ID,account_id:await page.evaluate(()=>sendDraft.account)});
  // another From: the line of the first mailbox goes at once, and that mailbox is asked for
  const box=await page.evaluate(()=>{sendDraft.popOut();return sendDraft.senders.findIndex(x=>x.account_id!==sendDraft.account)}),other=await page.evaluate(i=>sendDraft.senders[i].account_id,box);
  assert.ok(box>=0);answer=a=>a.account_id===other?{}:{line:EMAIL};await answered(()=>page.locator('#send-head [data-from]').selectOption(String(box)));
  assert.equal(asked.at(-1).account_id,other);assert.equal(await mate.count(),0);answer=()=>({line:EMAIL});await close();
  asked.length=0;await page.evaluate(id=>openReply(id),CHAT);await mate.waitFor();assert.deepEqual(asked,[{event:CHAT}]);
  assert.ok(await page.evaluate(()=>$('#send-mate').getBoundingClientRect().bottom<=$('#send-body').getBoundingClientRect().top),'over a chat box');
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);await close();assert.equal(await mate.count(),0);
  // Not in a Fleet: never asked
  asked.length=0;await page.evaluate(()=>{state.fleet={on:false}});await compose();await frames();assert.equal(asked.length,0);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
