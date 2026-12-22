import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Try next (state.try_next, machine/app/try_next.py): one quiet row at the top of To-dos, under the setup to-do (also
// when that to-do is closed): its line, Try it, Not for me as a text link and × (Later). Not for me and × answer and the
// row goes; Try it answers 'tried' and opens the feature. Without one, nothing shows. Settings, General has its switch.
// Fake data only. SHOTS=<folder> saves screenshots at 1440 and 390, light and dark.
const dashboard=await dashboardPage();
const now=new Date().toISOString(),hoursAgo=h=>new Date(Date.now()-h*36e5).toISOString();
const AI={id:'chatgpt',title:'Use your Machine in ChatGPT? 3 emails from OpenAI this month.',icon:'ai',run:'go-settings-apps',focus:'[data-ai-app~="chatgpt"]'};
const LECHAT={id:'le-chat',title:'Use your Machine in Le Chat? 4 emails from Mistral AI this month.',icon:'ai',run:'go-settings-apps',focus:'[data-ai-app~="le-chat"]'};
const DESK={id:'wn-desktop-app',title:'The Machine on your desktop',text:'Get the app.',icon:'hint',run:'go-settings-apps',focus:'[data-app-desk]',computer:true};
const NEWS={id:'wn-routine-triggers',title:'Routines that run when something happens',text:'A routine can start when a matching email or message comes in.',icon:'hint',run:'go-routines'};
const SETUP={closed:false,dismissed:[],phones:1,whatsapp:true,calendar:true,mail_accounts:2,add:'google',more:true,memory:true,desktop:true,since:hoursAgo(24*40)};
let tryNext=null,setup=SETUP,extra={};
const posted=[];
const status=()=>({suggestions:[{id:'cd'.repeat(8),title:'Reply to Robin about the garden plan',body:'Robin asked for the dates.',status:'pending',scope:'personal',created_at:now,event_ids:[1]}],
 promises:[],connectors:[{id:'mail',service:'gmail',email:'owner@example.org',display_name:'Mail',status:'ok'}],suggestion_counts:{pending:1},decisions:[],analyses:[],deliveries:[],
 review_health:{},review_runs:[],review_live:{runs:[]},reviews_on:true,setup_hints:[],setup_card:setup,try_next:tryNext,try_next_on:true,...extra});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(status()));return}
 if(url.pathname==='/api/action'){const a=JSON.parse(body||'{}');if(a.action!=='todo_ready')posted.push(a);
  if(a.action==='try_answer'&&a.args?.answer==='seen'){res.end(JSON.stringify({try_next:tryNext,try_next_on:true}));return}
  if(a.action==='try_answer'){tryNext=null;res.end(JSON.stringify({try_next:null,try_next_on:true}));return}
  if(a.action==='ai_connections'){res.end(JSON.stringify({connections:[],areas:['work'],reach:{hosted:true,shared:'https://mcp.themachine.computer/mcp',address:'https://pat.mcp.themachine.computer/mcp'}}));return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const UA={chrome:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
 iphone:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1'};
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const open=async({width=1440,height=900,scheme='light',wait=true}={})=>{const mobile=width<600;
 const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,userAgent:UA[mobile?'iphone':'chrome'],colorScheme:scheme,locale:'en-US',deviceScaleFactor:+process.env.SCALE||1});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 await context.addInitScript(()=>{try{sessionStorage.setItem('device-session',String(Date.now()-120000))}catch{}});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
 await page.goto(base);await page.locator('#suggestions .card, #suggestions article').first().waitFor({timeout:15000}).catch(()=>{});
 if(tryNext&&wait)await page.locator('#try-next .try-row').waitFor();else{await page.locator('#setup-card').waitFor({state:'attached'});if(tryNext)await page.waitForFunction(()=>lazyIn('trynext'))}return {context,page}};
const row=page=>page.evaluate(()=>{const el=document.querySelector('#try-next');
 return {hidden:el.hidden,id:el.querySelector('.try-row')?.dataset.try||'',label:el.querySelector('.setup-label')?.innerText.replace(/\s+/g,' ').trim()||'',
  go:el.querySelector('[data-try-go]')?.innerText.trim()||'',no:el.querySelector('[data-try-no]')?.innerText.trim()||'',later:el.querySelector('[data-try-later]')?.getAttribute('aria-label')||''}});
const shot=async(page,name)=>{if(shots)await page.screenshot({path:`${shots}/${name}.png`})};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});

 // While the setup to-do is open it waits, until setup_until; with the to-do closed it shows
 {tryNext={...AI,setup_until:new Date(Date.now()+864e5).toISOString()};setup=SETUP;const {context,page}=await open({wait:false});
  assert.equal((await row(page)).hidden,true,'waits while the setup to-do is open');await context.close()}
 {tryNext={...AI,setup_until:new Date(Date.now()+864e5).toISOString()};setup={...SETUP,closed:true};const {context,page}=await open();
  assert.equal((await row(page)).hidden,false,'shows once the setup to-do is closed');await context.close()}
 // One offer line at the top of To-dos at a time: the cleanup offer (or Repeat?, a usage reset) goes first
 for(const key of ['newsletters','revisit']){tryNext=AI;setup={...SETUP,closed:true};extra={routine_offer:{key,n:40}};const {context,page}=await open({wait:false});
  assert.equal((await row(page)).hidden,true,'waits while the '+key+' offer line shows');extra={};await context.close()}
 // Without a suggestion: nothing
 {tryNext=null;setup=SETUP;const {context,page}=await open();assert.equal((await row(page)).hidden,true);await context.close()}

 for(const [width,height] of [[1440,900],[390,844]])for(const scheme of ['light','dark']){
  for(const [name,s,card] of [['ai',AI,SETUP],['news',NEWS,{...SETUP,closed:true}]]){
   tryNext=s;setup=card;const {context,page}=await open({width,height,scheme});const r=await row(page);
   assert.equal(r.hidden,false);assert.equal(r.id,s.id);assert.ok(r.label.startsWith(s.title),r.label);
   assert.equal(r.go,'Try it');assert.equal(r.no,'Not for me');assert.equal(r.later,'Later');
   const fits=await page.evaluate(()=>{const r=document.querySelector('#try-next .try-row').getBoundingClientRect();return r.right<=innerWidth&&document.documentElement.scrollWidth<=innerWidth});
   assert.ok(fits,'no sideways scroll at '+width);
   await shot(page,`try-${name}-${width}-${scheme}`);await context.close()}}

 // Not for me: answered, and the row goes
 {tryNext=AI;setup=SETUP;posted.length=0;const {context,page}=await open();
  await page.click('#try-next [data-try-no]');await page.waitForFunction(()=>document.querySelector('#try-next').hidden);
  assert.deepEqual(posted.find(p=>p.action==='try_answer'&&p.args.answer!=='seen')?.args,{id:'chatgpt',answer:'never'});
  assert.equal(posted.filter(p=>p.action==='try_answer'&&p.args.answer==='seen').length,1,'seen once, when it is drawn');await context.close()}
 // × is Later
 {tryNext=AI;posted.length=0;const {context,page}=await open();
  await page.click('#try-next [data-try-later]');await page.waitForFunction(()=>document.querySelector('#try-next').hidden);
  assert.deepEqual(posted.find(p=>p.action==='try_answer'&&p.args.answer!=='seen')?.args,{id:'chatgpt',answer:'later'});await context.close()}
 // Try it: answered as tried, and the palette command runs (Settings, Apps)
 {tryNext=AI;posted.length=0;const {context,page}=await open();
  await page.click('#try-next [data-try-go]');await page.waitForFunction(()=>document.querySelector('#try-next').hidden);
  assert.deepEqual(posted.find(p=>p.action==='try_answer'&&p.args.answer!=='seen')?.args,{id:'chatgpt',answer:'tried'});
  await page.waitForFunction(()=>!document.querySelector('#settings')?.hidden,null,{timeout:10000});
  // Settings, General has the switch, on
  await page.evaluate(()=>showSettings('general'));
  await page.locator('#try-switch').waitFor();assert.equal(await page.getAttribute('#try-switch','aria-checked'),'true');
  await context.close()}
 // Try it on Le Chat: Settings, Apps, its row scrolled into view and lit (Le Chat has a row there now)
 for(const [width,height] of [[1440,900],[390,844]]){tryNext=LECHAT;setup={...SETUP,closed:true};const {context,page}=await open({width,height,scheme:'dark'});
  await page.click('#try-next [data-try-go]');
  await page.waitForFunction(()=>document.querySelector('[data-ai-app~="le-chat"]')?.classList.contains('flash'),null,{timeout:10000});
  // the smooth scroll has settled: the row stays put between two looks
  await page.waitForFunction(()=>{const y=document.querySelector('#ai-official [data-ai-app="le-chat"]').getBoundingClientRect().top;const still=window.landY===y;window.landY=y;return still},null,{polling:100,timeout:5000});
  const box=await page.locator('#ai-official [data-ai-app="le-chat"]').boundingBox();
  assert.ok(box&&box.y>=0&&box.y+box.height<=height,width+': the Le Chat row in view');
  assert.equal(await page.locator('#ai-official [data-ai-lechat]').innerText(),'Add in Le Chat');
  await shot(page,`try-lechat-landed-${width}-dark`);await context.close()}
 // One only offered on a computer (the desktop app): not on a phone
 {tryNext=DESK;setup={...SETUP,closed:true};const {context,page}=await open({width:390,height:844,wait:false});
  assert.equal((await row(page)).hidden,true,'the desktop app is not suggested on a phone');await context.close()}
 {tryNext=DESK;setup={...SETUP,closed:true};const {context,page}=await open();assert.equal((await row(page)).hidden,false);await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok try next dashboard');
