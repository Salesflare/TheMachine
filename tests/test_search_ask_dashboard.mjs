import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Ask from search (machine/search/ask.py) in the palette, on made-up data: the usual results show at once; a question gets a
// short answer above them that comes in a few words at a time, with its messages as rows that open the message;
// keywords get nothing; it asks for the area in view; a failure says so in one line; without a model it stops asking.
// The question to try is only one the Machine said it can answer (search_ask_examples), and picking it asks at once
// with its person and days; while it works, three dots; a question about someone lists their messages under it.
// Words shaped like a question have Ask as their first row, and Enter on it asks at once.
// What the answer used besides messages (a promise, a fact, a summary, meeting notes) shows under it, each named as
// what it is and opening where it lives.
// SEARCH_ASK_SHOTS=dir saves shots at 390 and 1440, light and dark.
const dashboard=await dashboardPage();
const assets=JSON.parse(execFileSync('python3',['-c',
 'import json; from machine.config import BRAND_ASSETS; print(json.dumps({k: str(v) for k, v in BRAND_ASSETS.items()}))'],{encoding:'utf8'}));
const assetType={woff2:'font/woff2',webp:'image/webp',svg:'image/svg+xml'};
const now=new Date(),ago=d=>new Date(now-d*864e5).toISOString();
const id=n=>(n+'').padStart(2,'0').repeat(8);
const MSGS=[
 {id:41,account_id:'work',kind:'gmail.message',title:'Pilot timing',occurred_at:ago(2),body:'The pilot moves to March.',metadata:{from:'Kim Vale <kim@initech.example>'}},
 {id:42,account_id:'work',kind:'slack.message',title:'#pilot',occurred_at:ago(1),body:'Budget stays as it is.',metadata:{channel_name:'pilot',sender_display:'Lee Park'}}];
const ANSWER='Kim said the pilot moves to March, and Lee confirmed the budget stays the same. Nothing changes for the kickoff on the 4th.';
const PART='Kim said the pilot moves to March.',OLDER={answer:'The price is 40 a seat, Kim wrote in 2025.',sources:[{id:45,kind:'gmail.message',title:'Pilot price',from:'Kim Vale',at:ago(400)}]};
const MEMORY=[{type:'promise',id:7,title:'send the new pilot plan',from:'Kim Vale',at:ago(2),state:'open'},{type:'fact',id:3,title:'Initech renews for eight seats in January.',from:'',at:ago(9)},
 {type:'person',id:'p1',title:'Kim Vale',from:'',at:''},{type:'meeting',id:44,kind:'meeting.notes',title:'Pilot review',from:'',at:ago(4)},{type:'todo',id:id(1),title:'Send Kim the pilot plan',from:'',at:ago(0)}];
let asks,mode,release,examples,rest,turns,roles;
const reset=()=>{asks=[];mode='answer';release=null;examples=[];rest=null;turns=[];roles=[]};reset();
const LAST={from:'2026-10-26',to:'2026-11-01'};
const state=()=>({suggestions:[{id:id(1),title:'Send Kim the pilot plan',body:'',status:'pending',scope:'work',created_at:ago(0),event_ids:[41],people:[{id:'p1',name:'Kim Vale'}]}],promises:[],suggestion_counts:{},
 decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},model_status:{model:'acme/lm-2'}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(Object.hasOwn(assets,url.pathname)){res.setHeader('Content-Type',assetType[url.pathname.split('.').at(-1)]||'image/png');res.end(await readFile(assets[url.pathname]));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify(url.searchParams.has('q')?{found:[]}:{counts:{}}));return}
 if(url.pathname==='/api/events'){turns.push([url.searchParams.get('turn'),url.searchParams.get('words'),url.searchParams.get('q')]);res.end(JSON.stringify(/weak/.test(url.searchParams.get('q'))?[{...MSGS[0],weak:true},MSGS[1]]:MSGS));return}
 if(url.pathname==='/api/originals'){const m=MSGS.find(x=>String(x.id)===url.searchParams.get('event'));
  res.end(JSON.stringify({originals:m?[{event_id:m.id,kind:'email',from:m.metadata.from,occurred_at:m.occurred_at,subject:m.title,body:m.body}]:[]}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');
  if(r.action==='search_ask_examples'){examples.push(r.args);
   res.end(JSON.stringify({people:r.args.people.includes('p1')?[{id:'p1',name:'Kim Vale',...LAST}]:[]}));return}
  if(r.action==='graph_role'){roles.push(r.args);res.end('{}');return}
  if(r.action==='search_ask'&&r.args.more){res.end(JSON.stringify(await rest));return}
  if(r.action==='search_ask'){asks.push(r.args);
   if(mode==='looking'){res.end(JSON.stringify({looking:true,more:'aa11'}));return}
   if(mode==='further'){res.end(JSON.stringify({answer:PART,sources:[],more:'cc33',further:true}));return}
   if(mode==='further alone'){res.end(JSON.stringify({looking:true,more:'cc34',further:true}));return}
   if(mode==='part'){res.end(JSON.stringify({answer:PART,sources:[{id:41,kind:'gmail.message',title:'Pilot timing',from:'Kim Vale',at:MSGS[0].occurred_at}],more:'bb22'}));return}
   if(mode==='who'){res.end(JSON.stringify(roles.length?{answer:'Otto comes on Thursday at 8.',sources:[{id:41,kind:'gmail.message',title:'Leak',from:'Otto Finn',at:MSGS[0].occurred_at}],messages:[]}
    :{answer:'I don’t know yet who that is.',sources:[],messages:[],who:{ask:'Who is your plumber?',as:'plumber',people:[{id:'p7',name:'Otto Finn',role:'plumber'},{id:'p8',name:'Lee Park',role:'Friend, plumber'}]}}));return}
   if(release)await release;
   const q=r.args.query;
   res.end(JSON.stringify(mode==='off'?{off:true}:mode==='none'?{none:true}:mode==='empty'?{}:mode==='blank'?{answer:' ',sources:[]}:mode==='error'?{error:true}:/^(what|did|how|wat)\b/i.test(q)?{answer:ANSWER,sources:[
    {id:41,kind:'gmail.message',title:'Pilot timing',from:'Kim Vale',at:MSGS[0].occurred_at},{id:42,kind:'slack.message',title:'#pilot',from:'Lee Park',at:MSGS[1].occurred_at}],
    ...(mode==='scoped'?{sources:[{id:41,kind:'gmail.message',title:'Pilot timing',from:'Kim Vale',at:MSGS[0].occurred_at}],messages:[{id:43,kind:'gmail.message',title:'Kickoff date',from:'Kim Vale',at:ago(3)}]}:mode==='memory'?{sources:[{id:41,kind:'gmail.message',title:'Pilot timing',from:'Kim Vale',at:MSGS[0].occurred_at}],memory:MEMORY}:{})}:{none:true}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const shots=process.env.SEARCH_ASK_SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const open=async(width,height,colorScheme='light',reducedMotion='no-preference')=>{const mobile=width<600;reset();
 const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'Europe/Brussels',colorScheme,reducedMotion});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
 await page.goto(base);await page.locator('#task-'+id(1)).waitFor();return {context,page}};
const groups=page=>page.locator('#pal-list .pal-group').allTextContents();
const labels=page=>page.locator('#pal-list .pal-item .pal-label').allTextContents();
const palOpenNow=async(page,width)=>{if(width<600)await page.locator('#find-open').click();else await page.keyboard.press('ControlOrMeta+k');await page.locator('#palette').waitFor()};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // The flow, once at desktop size
 {const {context,page}=await open(1440,900);
  // Easy to find: Search says it can answer, and an empty field shows one question to try, a different one each
  // time (someone from the open to-dos, or a general one); a click asks it
  assert.equal(await page.locator('#side-find').getAttribute('placeholder'),'Search or ask');
  await palOpenNow(page,1440);
  assert.equal(await page.locator('#pal-q').getAttribute('placeholder'),'Search or ask');
  await page.locator('#pal-hint').waitFor();assert.deepEqual(examples[0],{people:['p1'],area:null},'asks which of the to-dos\' people it can answer about');
  const tries=[await page.locator('#pal-hint').textContent()];await page.keyboard.press('Escape');
  await palOpenNow(page,1440);await page.locator('#pal-hint').waitFor();tries.push(await page.locator('#pal-hint').textContent());
  assert.deepEqual(tries,['Try: what did Kim say last week?','Try: what did Kim say last week?'],'only a question it has messages for');
  assert.equal(examples.length,1,'asked once, not on every open');
  await page.locator('#pal-hint').click();assert.equal(await page.locator('#pal-q').inputValue(),'what did Kim say last week?');
  assert.ok(await page.locator('#pal-hint').isHidden(),'gone once there is text');
  await settled(()=>asks.length===1,true,'asked');
  assert.deepEqual(asks[0].plan,{person:'p1',...LAST,said_by:'person'},'with its person and days: no first turn');
  await page.keyboard.press('Escape');asks.length=0;
  await page.keyboard.press('Escape');await palOpenNow(page,1440);
  // Keywords: the results at once; asked, nothing back, nothing shown
  await page.keyboard.type('pilot march kickoff');
  await page.locator('#pal-list .pal-group',{hasText:'Messages'}).waitFor();
  await settled(()=>asks.length===1,true,'keywords are asked once typing rests');
  await page.evaluate(()=>new Promise(r=>setTimeout(r,50)));
  assert.ok(!(await groups(page)).includes('Answer'),'no answer for keywords');
  assert.ok(!(await labels(page)).some(l=>l.startsWith('Ask:')),'a few keywords: no Ask row');
  // A sentence without a question mark: Ask is the first row at once; Enter asks right away and shows the dots,
  // then the answer, with the word results still under it
  {let go;release=new Promise(r=>go=r);const n=asks.length,s='what did I research before buying in the last 2 weeks';
   await page.locator('#pal-q').fill(s);
   await page.locator('#pal-list .pal-item',{hasText:'Ask: '+s}).waitFor();assert.equal((await labels(page))[0],'Ask: '+s);
   assert.ok((await labels(page)).some(l=>l.startsWith('See all results')),'the word results follow');
   await page.keyboard.press('Enter');await page.locator('#pal-answer .pal-dots').waitFor();
   assert.ok(await page.locator('#palette').evaluate(d=>d.open),'Ask keeps the palette open');
   assert.ok(!(await labels(page)).some(l=>l.startsWith('Ask:')),'the dots take the row\'s place');
   await settled(()=>asks.length===n+1,true,'asked once, not again after typing rests');
   go();await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,ANSWER);
   await page.evaluate(()=>new Promise(r=>setTimeout(r,1000)));assert.equal(asks.length,n+1,'asked once')}
  // Not a question to the model: the row goes once it says so; asked anyway with Enter, it says Nothing found.
  {const s='pilot march kickoff budget notes';await page.locator('#pal-q').fill(s);
   await page.locator('#pal-list .pal-item',{hasText:'Ask: '+s}).waitFor();
   await page.waitForFunction(()=>![...document.querySelectorAll('#pal-list .pal-label')].some(l=>l.textContent.startsWith('Ask:')));
   await page.locator('#pal-q').fill(s+' again');await page.locator('#pal-list .pal-item',{hasText:'Ask: '+s}).waitFor();
   await page.keyboard.press('Enter');await page.locator('#pal-answer',{hasText:'Nothing found.'}).waitFor()}
  // A question: the results first, Looking… (it ends in ?), then the answer above them, a few words at a time
  let go;release=new Promise(r=>go=r);
  await page.locator('#pal-q').fill('what did kim say about the pilot?');
  await page.locator('#pal-list .pal-item',{hasText:'See all results'}).waitFor();
  await page.locator('#pal-answer .pal-dots').waitFor();
  assert.ok(!(await groups(page)).includes('Messages'),'while it answers: no Messages heading over See all results alone');
  assert.equal(await page.locator('#pal-answer').getAttribute('role'),'status');assert.equal(await page.locator('#pal-answer .pal-sr').textContent(),'Looking…');
  assert.notEqual(await page.locator('#pal-answer .pal-dots i').first().evaluate(e=>getComputedStyle(e).animationName),'none','the dots move');
  assert.equal((await groups(page))[0],'Answer');
  assert.ok((await labels(page)).length>0,'the results are there while it answers');
  const selBefore=await page.locator('#pal-list [aria-selected="true"] .pal-label').textContent();
  go();
  await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,ANSWER);
  const lastAsk=asks.at(-1);assert.equal(lastAsk.query,'what did kim say about the pilot?');assert.equal(lastAsk.area,null);
  assert.deepEqual((await labels(page)).slice(0,2),['Pilot timing','#pilot'],'its messages under it');
  assert.equal(await page.locator('#pal-list [aria-selected="true"] .pal-label').textContent(),selBefore,'the keyboard stays where it was');
  // The answer streams in: part of it shows before all of it (checked with a fresh answer)
  await page.locator('#pal-q').fill('');await page.locator('#pal-q').fill('how is the pilot going?');
  const partial=await page.waitForFunction(t=>{const p=document.querySelector('#pal-answer');const s=p&&!p.classList.contains('muted')?p.textContent:'';return s&&s.length<t.length?s:null},ANSWER,{polling:5});
  assert.ok(ANSWER.startsWith(await partial.jsonValue()));
  await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,ANSWER);
  // A source opens the message where messages open
  await page.locator('#pal-list .pal-item',{hasText:'Pilot timing'}).first().click();  // the answer's own row
  await page.locator('#email-dialog[open]').waitFor();assert.equal(await page.locator('#email-title').textContent(),'Pilot timing');
  await page.keyboard.press('Escape');
  // A question about someone: the other messages it read are the Messages, not keyword hits from another time
  mode='scoped';await palOpenNow(page,1440);await page.locator('#pal-q').fill('what did kim say this week?');
  await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,ANSWER);
  {const l=await labels(page);assert.deepEqual(l.slice(0,2),['Pilot timing','Kickoff date']);assert.ok(!l.includes('#pilot'),'no keyword hit');}
  mode='answer';await page.keyboard.press('Escape');
  // What it used besides messages: under the answer after its messages, each named as what it is, opening where it lives
  mode='memory';await palOpenNow(page,1440);await page.locator('#pal-q').fill('what is open with kim?');
  await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,ANSWER);
  assert.deepEqual((await labels(page)).slice(0,6),['Pilot timing','send the new pilot plan','Initech renews for eight seats in January.','Kim Vale','Pilot review','Send Kim the pilot plan']);
  {const subs=await page.locator('#pal-list .pal-item').evaluateAll(xs=>xs.slice(0,6).map(x=>x.textContent));
   for(const [n,word] of [[1,'Promise · Kim Vale'],[2,'Learned'],[3,'Summary'],[4,'Meeting notes'],[5,'To-do']])assert.ok(subs[n].includes(word),word+': '+subs[n]);
   assert.ok(!subs[0].includes('Promise'),'a message stays a message')}
  await page.locator('#pal-list .pal-item',{hasText:'send the new pilot plan'}).click();
  await page.waitForFunction(()=>location.hash==='#promise/7');assert.ok(!(await page.locator('#palette').evaluate(d=>d.open)),'the palette closes');
  await palOpenNow(page,1440);await page.locator('#pal-q').fill('what is open with kim then?');
  await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,ANSWER);
  await page.locator('#pal-list .pal-item',{hasText:'Initech renews'}).click();await page.waitForFunction(()=>!document.querySelector('#feedback').hidden);  // Learning, on What I've learned
  await palOpenNow(page,1440);await page.locator('#pal-q').fill('what is open with kim now?');
  await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,ANSWER);
  await page.locator('#pal-list .pal-item',{hasText:'Summary'}).click();await page.waitForFunction(()=>location.hash==='#graph/p1');
  await page.evaluate(()=>{location.hash='#todos'});mode='answer';
  // Typed over: a slow search by meaning starts for the words that stay, not for each letter; every one names its page and number
  {turns.length=0;await palOpenNow(page,1440);await page.locator('#pal-q').pressSequentially('pilot kickoff',{delay:15});
   await settled(()=>turns.some(t=>t[1]===null&&t[2]==='pilot kickoff'),true,'searched');
   assert.equal(turns.filter(t=>t[1]===null).length,1,'one search by meaning');assert.ok(turns.every(t=>/^[a-z0-9]{8}\.\d+$/.test(t[0])));
   await page.keyboard.press('Escape')}
  // Nothing here yet: it says it looks in the mailboxes, never that nothing was found, then the answer from them
  {let go;rest=new Promise(r=>go=r);mode='looking';await palOpenNow(page,1440);await page.locator('#pal-q').fill('what does the pilot cost');
   await page.locator('#pal-answer .pal-where',{hasText:'Looking in your mailboxes…'}).waitFor();
   go(OLDER);await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,OLDER.answer);assert.equal((await labels(page))[0],'Pilot price');
   rest=Promise.resolve({none:true});await page.locator('#pal-q').fill('what does the plane cost');
   await page.locator('#pal-answer',{hasText:'Nothing found.'}).waitFor();await page.keyboard.press('Escape')}
  // Looked into further: what is sure stays with "Looking further…" under it, then the fuller answer in its place; with nothing sure, only that
  for(const [m,q] of [['further','who objected to the pilot and why?'],['further alone','which trips clash with the pilot?']]){let go;rest=new Promise(r=>go=r);mode=m;
   await palOpenNow(page,1440);await page.locator('#pal-q').fill(q);await page.locator('.pal-where',{hasText:'Looking further…'}).waitFor();
   if(m==='further')await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,PART);
   go(OLDER);await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,OLDER.answer);
   assert.equal(await page.locator('.pal-where').count(),0);await page.keyboard.press('Escape')}
  // An empty answer after its dots showed: words in their place, never a box that goes away or stays empty
  for(const [m,q] of [['empty','which discount did we get?'],['blank','which discount was it again?'],['none','the pilot discount again?']]){mode=m;await palOpenNow(page,1440);await page.locator('#pal-q').fill(q);
   await page.locator('#pal-answer',{hasText:'Nothing found.'}).waitFor();await page.keyboard.press('Escape')}
  // A message that hardly has to do with a sentence (weak) is not listed, also when it turns out to be no question; when nothing can judge it, it is
  for(const [m,q,want] of [['answer','the weak pilot notes again',['#pilot']],['error','the weak pilot notes once more',['#pilot','Pilot timing']]]){mode=m;await palOpenNow(page,1440);await page.locator('#pal-q').fill(q);
   await settled(()=>asks.at(-1)?.query===q,true,'asked '+q);
   await page.waitForFunction(want=>{const xs=[...document.querySelectorAll('#pal-list .pal-item')].map(x=>x.textContent);return ['#pilot','Pilot timing'].every(l=>xs.some(x=>x.startsWith(l))===want.includes(l))},want);await page.keyboard.press('Escape')}
  // Nobody is known as that: the likely people to pick from, never picked by an Enter meant for the question; a pick is kept and asked again
  {mode='who';await palOpenNow(page,1440);await page.locator('#pal-q').fill('when does my plumber come?');
   await page.locator('.pal-group',{hasText:'Who is your plumber?'}).waitFor();
   assert.ok(!/^(Otto|Lee)/.test(await page.locator('#pal-list [aria-selected="true"]').textContent()),'nobody is preselected');
   assert.equal(await page.locator('#pal-list .pal-item',{hasText:'Lee Park'}).locator('small').textContent(),'Set as plumber');
   assert.equal(await page.locator('.pal-who .pal-label').first().evaluate(x=>getComputedStyle(x).color),await page.locator('#pal-answer').evaluate(x=>getComputedStyle(x).color),'the names read as clearly as the answer');
   await page.locator('#pal-list .pal-item',{hasText:'Otto Finn'}).click();
   await page.waitForFunction(()=>document.querySelector('#pal-answer')?.textContent==='Otto comes on Thursday at 8.');
   assert.deepEqual(roles,[{node_id:'p7',role:'plumber'}]);assert.ok(!(await groups(page)).includes('Who is your plumber?'));await page.keyboard.press('Escape')}
  // Part of it here: that stays as it is while the mailboxes are searched, and after, when they add nothing
  {let go;rest=new Promise(r=>go=r);mode='part';await palOpenNow(page,1440);await page.locator('#pal-q').fill('what did kim say on price');
   await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,PART);await page.locator('.pal-on').waitFor();
   go({same:true});await page.locator('.pal-on').waitFor({state:'detached'});
   assert.equal(await page.locator('#pal-answer').textContent(),PART);assert.equal((await labels(page))[0],'Pilot timing');await page.keyboard.press('Escape')}
  mode='answer';
  // The area in view goes with it
  await page.evaluate(()=>{scopeFilter='work'});await palOpenNow(page,1440);await page.keyboard.type('what about the pilot budget');
  await settled(()=>asks.at(-1)?.query==='what about the pilot budget',true,'asked');assert.equal(asks.at(-1).area,'work');
  await page.keyboard.press('Escape');
  // A failure: one short line, nothing else changes
  mode='error';await palOpenNow(page,1440);await page.keyboard.type('did the pilot move?');
  await page.locator('#pal-answer',{hasText:'Couldn’t answer that right now.'}).waitFor();
  assert.ok((await groups(page)).includes('Messages'));
  await page.keyboard.press('Escape');
  // No model: nothing shows, and it stops asking for this page
  mode='off';await palOpenNow(page,1440);await page.keyboard.type('what did lee say?');
  await settled(()=>asks.at(-1)?.query==='what did lee say?',true,'asked once');await page.evaluate(()=>new Promise(r=>setTimeout(r,50)));
  assert.ok(!(await groups(page)).includes('Answer'));const n=asks.length;
  await page.locator('#pal-q').fill('what did kim say then?');await page.evaluate(()=>new Promise(r=>setTimeout(r,1200)));
  assert.equal(asks.length,n,'no model: not asked again');
  await page.locator('#pal-q').fill('');assert.ok(await page.locator('#pal-hint').isHidden(),'no model: nothing to try');
  assert.equal(await page.locator('#pal-q').getAttribute('placeholder'),'Search');
  await context.close()}
 // Shots: 390 and 1440, light and dark
 for(const colorScheme of ['light','dark'])for(const [w,h] of [[390,844],[1440,900]]){
  const {context,page}=await open(w,h,colorScheme);await palOpenNow(page,w);
  await page.locator('#pal-hint').waitFor();if(shots)await page.screenshot({path:`${shots}/search-try-${w}-${colorScheme}.png`});
  // The Ask row on top, then Enter: the dots in its place
  {let go;release=new Promise(r=>go=r);const s='what did I research before buying in the last 2 weeks';await page.locator('#pal-q').fill(s);
   await page.locator('#pal-list .pal-item',{hasText:'Ask: '+s}).waitFor();await page.locator('#pal-list .pal-item',{hasText:'Pilot timing'}).waitFor();
   const row=await (await page.waitForFunction(()=>{const r=document.querySelector('#pal-list .pal-item')?.getBoundingClientRect();return r?.width&&{x:r.x,width:r.width}})).jsonValue();  // the list may be drawn again meanwhile
   assert.ok(row.x>=0&&row.x+row.width<=w,'the Ask row fits '+w);
   if(shots)await page.screenshot({path:`${shots}/search-ask-row-${w}-${colorScheme}.png`});
   if(w<600)await page.locator('#pal-list .pal-item').first().click();else await page.keyboard.press('Enter');
   await page.locator('#pal-answer .pal-dots').waitFor();if(shots)await page.screenshot({path:`${shots}/search-ask-asked-${w}-${colorScheme}.png`});
   go();await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,ANSWER);await page.locator('#pal-q').fill('')}
  await page.keyboard.type('what did kim say about the pilot?');
  await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,ANSWER);
  // the answer reads in full and fits the palette, never wider than the screen
  const box=await (await page.waitForFunction(()=>{const r=document.querySelector('#pal-answer')?.getBoundingClientRect();return r?.width&&{x:r.x,width:r.width}})).jsonValue();assert.ok(box.x>=0&&box.x+box.width<=w,'fits '+w);
  assert.ok(!(await groups(page)).includes('Messages'),'its messages are the answer\'s: no empty Messages heading');
  // a solid panel with room under its last row, so nothing behind reads as part of it
  const edge=await page.evaluate(()=>{const d=document.querySelector('#palette'),l=document.querySelector('#pal-list'),last=[...l.querySelectorAll('.pal-item')].at(-1);
   return {bg:getComputedStyle(d).backgroundColor,gap:d.getBoundingClientRect().bottom-last.getBoundingClientRect().bottom}});
  assert.ok(!/rgba\(.*, 0(\.\d+)?\)$/.test(edge.bg)&&edge.bg!=='transparent','opaque '+edge.bg);assert.ok(edge.gap>=8,'room under the last row at '+w+': '+edge.gap);
  if(shots)await page.screenshot({path:`${shots}/search-ask-${w}-${colorScheme}.png`});
  // Still looking in the mailboxes: with nothing yet, and under the part that is here
  rest=new Promise(()=>{});
  for(const m of ['looking','part']){mode=m;await page.locator('#pal-q').fill('what does it cost, '+m);await page.locator(m==='part'?'.pal-on .pal-where':'#pal-answer .pal-where').waitFor();
   if(m==='part')await page.waitForFunction(t=>document.querySelector('#pal-answer')?.textContent===t,PART);
   const over=await page.locator('.pal-answer').evaluateAll((xs,w)=>xs.filter(x=>{const b=x.getBoundingClientRect();return b.left<0||b.right>w}).length,w);assert.equal(over,0,'fits '+w);
   if(shots)await page.screenshot({path:`${shots}/search-${m}-${w}-${colorScheme}.png`})}
  mode='who';await page.locator('#pal-q').fill('when does my plumber come?');await page.locator('#pal-list .pal-item',{hasText:'Otto Finn'}).waitFor();
  await page.waitForFunction(()=>document.querySelector('#pal-answer')?.textContent==='I don’t know yet who that is.');
  {const over=await page.locator('#pal-list .pal-item').evaluateAll((xs,w)=>xs.filter(x=>{const b=x.getBoundingClientRect();return b.left<0||b.right>w}).length,w);assert.equal(over,0,'the people fit '+w)}
  if(shots)await page.screenshot({path:`${shots}/search-who-${w}-${colorScheme}.png`});
  mode='memory';await page.locator('#pal-q').fill('what is open with kim?');
  await page.locator('#pal-list .pal-item',{hasText:'Meeting notes'}).waitFor();
  {const over=await page.locator('#pal-list .pal-item').evaluateAll((xs,w)=>xs.filter(x=>{const b=x.getBoundingClientRect();return b.left<0||b.right>w}).length,w);assert.equal(over,0,'its rows fit '+w)}
  if(shots)await page.screenshot({path:`${shots}/search-ask-memory-${w}-${colorScheme}.png`});
  await context.close()}
 // Reduced motion: the dots stand still
 {const {context,page}=await open(1440,900,'light','reduce');release=new Promise(()=>{});await palOpenNow(page,1440);
  await page.keyboard.type('what did kim say about the pilot?');await page.locator('#pal-answer .pal-dots').waitFor();
  assert.equal(await page.locator('#pal-answer .pal-dots i').first().evaluate(e=>getComputedStyle(e).animationName),'none');
  if(shots)for(const n of [0,1]){await page.waitForTimeout(300);await page.locator('#palette').screenshot({path:`${shots}/search-dots-reduced-${n}.png`})}
  await context.close()}
 // The dots, two frames apart
 if(shots){const {context,page}=await open(1440,900);release=new Promise(()=>{});await palOpenNow(page,1440);
  await page.keyboard.type('what did kim say about the pilot?');await page.locator('#pal-answer .pal-dots').waitFor();
  for(const n of [0,1]){await page.waitForTimeout(n?400:0);await page.locator('#pal-answer').screenshot({path:`${shots}/search-dots-${n}.png`})}
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('search ask dashboard ok');
}finally{await browser?.close();server.close()}
