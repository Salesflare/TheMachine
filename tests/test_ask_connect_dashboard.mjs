import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// What to connect, under an answer in Chat that needs it (the end of dashboard/main-chat-rows.js): the buttons, Not now, a first read, a signed-out source, two
// tabs, and nothing wider than a phone. The server here stands in for the Machine. Made-up data.
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),at=new Date().toISOString();
let lines,calls,connectors;
const ask=(offers,more={})=>{calls=[];connectors=[];lines=[{id:1,ident:'l1',at,via:'app',who:'owner',text:'When do I see Robin?'},{id:2,ident:'l2',at,via:'app',who:'machine',text:'I can check that if you connect your calendar.',connect:{id:2,offers,...more}}]};
const BOTH=[{do:'connect',source:'calendar',label:'Google Calendar'},{do:'connect',source:'outlook_calendar',label:'Outlook Calendar'}];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}'),a=r.args||{};
  if(r.action==='main_chat_view'){const out={lines,older:false,todos:{},thinking:false,working:null},mark=JSON.stringify(out);res.end(JSON.stringify(a.mark===mark?{same:true,mark}:{...out,mark}));return}
  if(r.action==='main_chat_connect'){calls.push(['later',a]);lines[1].connect.quiet=true}
  if(r.action==='connect_abilities')calls.push(['on',a]);
  res.end('{"ok":true}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{for(const width of [1440,390]){const phone=width<600;ask(BOTH);
 const context=await browser.newContext({viewport:{width,height:844},isMobile:phone,hasTouch:phone,locale:'en-US',serviceWorkers:'block'});
 const open=async()=>{const p=await context.newPage();p.on('pageerror',e=>errors.push(e.message));await p.goto(base+'#chat');await p.locator('.ac-ask,.ac-line').first().waitFor();return p};
 const page=await open(),other=await open(),press=l=>phone?l.tap():l.click(),words=p=>p.locator('.ac-ask button').allTextContents();
 // Two equal buttons and a quiet way out; nothing wider than the screen, each fits a thumb on a phone
 assert.deepEqual(await words(page),['Connect Google Calendar','Connect Outlook Calendar','Not now']);
 const boxes=await page.locator('.ac-ask button').evaluateAll(b=>b.map(x=>{const r=x.getBoundingClientRect();return {h:r.height,right:r.right}}));
 assert.ok(Math.abs(boxes[0].h-boxes[1].h)<=.5);assert.ok(boxes.every(b=>b.right<=width));if(phone)assert.ok(boxes.every(b=>b.h>=44),JSON.stringify(boxes));
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 // Not now: one link stays, in the other tab as well, and a second press is no second answer
 await press(page.getByRole('button',{name:'Not now'}));await page.locator('.ac-ask.quiet').waitFor();
 assert.deepEqual(calls,[['later',{id:2,do:'later'}]]);assert.deepEqual(await words(page),['Connect Google Calendar']);
 await other.evaluate(()=>mcPoll());await other.locator('.ac-ask.quiet').waitFor();
 // Connect: remembers where they came from, so Connections brings them back here
 await press(page.locator('.ac-ask.quiet button'));
 assert.equal((await page.evaluate(()=>JSON.parse(sessionStorage.mcBack)))[0],'calendar');
 // Its first messages come in: a line, no buttons; then the answer, and the line is gone
 ask(BOTH,{reading:true});await other.evaluate(()=>mcPoll());await other.locator('.ac-line').waitFor();
 assert.match(await other.locator('.ac-line').textContent(),/Reading Google Calendar now/);assert.equal(await other.locator('.ac-ask').count(),0);
 delete lines[1].connect;lines.push({id:3,ident:'l3',at,via:'app',who:'machine',text:'Robin is on Tuesday at 10.'});
 await other.evaluate(()=>mcPoll());await other.getByText('Robin is on Tuesday at 10.').waitFor();assert.equal(await other.locator('.ac-line').count(),0);
 // Switched off: one button, which switches its reading on and leaves what it may do as it was
 ask([{do:'on',source:'calendar',label:'Google Calendar',account:'wcal'}]);const third=await open();
 await press(third.getByRole('button',{name:'Turn it on'}));await third.waitForFunction(()=>!document.querySelector('.ac-ask button:disabled'));
 assert.deepEqual(calls,[['on',{account:'wcal',signals:true,actions:false}]]);
 await context.close()}
 assert.deepEqual(errors,[]);console.log('ask connect ok')}finally{await browser.close();server.close()}
