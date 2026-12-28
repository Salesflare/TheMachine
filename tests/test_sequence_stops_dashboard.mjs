// LinkedIn sequences that stopped by themselves (machine/app/sequence_stops.py): their to-do with the button that fixes it
// (Resume, Sign in to LinkedIn, or Open LinkedIn and then Resume), and the closed LinkedIn row in Connections that says how
// many are paused, at 390 and 1440 in both themes. Made-up data only.
import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage(),now=new Date().toISOString(),posts=[],shots=process.env.SHOTS||'';
const card=(why,title,body)=>({id:'aaaabbbbccccdddd',title,body,status:'pending',scope:'work',origin:'machine',owner_step:1,created_at:now,event_ids:[1],reconnect:{sequences:why,account:'li'}});
const cards={
 failed:card('failed','2 LinkedIn sequences are paused','“Partner outreach”, “LinkedIn welcome”. Your Machine couldn’t get through to LinkedIn for a working day. 9 people are waiting. It looks again once a day and goes on when that works. Resume tries now.'),
 'signed-out':card('signed-out','LinkedIn sequence “Partner outreach” is paused','LinkedIn is signed out in your Machine’s browser. 5 people are waiting. Sign in and it goes on by itself.'),
 'security-check':card('security-check','LinkedIn sequence “Partner outreach” is paused','LinkedIn asks for a security check in your Machine’s browser. 5 people are waiting. Finish it there, then press Resume.')};
let why='failed',resumed=false;
const li=paused=>({id:'li',service:'linkedin',group:'chat',card_title:'LinkedIn',card_subtitle:'Work',li_welcome:true,li_paused:paused,total:3120,signals_24h:14,pending:0,last_success:now,last_sync_signals:2,sync_activity:[]});
let paused=2;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const path=new URL(req.url,'http://fixture.invalid').pathname;res.setHeader('Content-Type','application/json');
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(path==='/api/status'){res.end(JSON.stringify({suggestions:resumed?[]:[cards[why]],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[li(paused)]}));return}
 if(path==='/api/action'&&body){const {action,args}=JSON.parse(body);posts.push([action,args]);
  if(action==='linkedin_welcome_view'){res.end('{"sequences":true}');return}
  if(action==='linkedin_sequences_view'){res.end('{"sequences":[],"limits":{},"presets":[]}');return}
  if(action==='linkedin_sequences_resume'){resumed=true;res.end('{"resumed":2}');return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[];let browser;
const lead=page=>page.locator('#task-aaaabbbbccccdddd .actions>button.primary');
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [1440,390])for(const colorScheme of ['light','dark']){
  const context=await browser.newContext({viewport:{width,height:900},colorScheme});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  for(why of Object.keys(cards)){
   resumed=false;const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
   await page.goto(base);const todo=page.locator('#task-aaaabbbbccccdddd');await todo.waitFor();
   assert.equal(await lead(page).innerText(),{failed:'Resume','signed-out':'Sign in to LinkedIn','security-check':'Open LinkedIn'}[why]);
   assert.equal(await todo.locator('.actions>button.primary').count(),1);
   assert.ok(!/Do it|Plan it/.test(await todo.innerText()));
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   if(shots)await page.screenshot({path:`${shots}/todo-${why}-${width}-${colorScheme}.png`});
   if(why==='security-check'){await page.evaluate(()=>{window.openSignin=()=>{};document.querySelector('#task-aaaabbbbccccdddd .actions>button.primary').click()});
    await page.waitForFunction(()=>document.querySelector('#task-aaaabbbbccccdddd .actions>button.primary')?.textContent==='Resume')}
   if(why==='failed'){await lead(page).click();await todo.waitFor({state:'detached'});assert.deepEqual(posts.filter(p=>p[0]==='linkedin_sequences_resume').pop()[1],{why:'failed',account:'li'})}
   await page.close()}
  for(paused of [2,1,0]){
   resumed=true;const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
   await page.goto(base+'/#connections');const row=page.locator('article[data-conn="li"] .conn-row');
   await page.waitForFunction(()=>document.querySelector('article[data-conn="li"]'));
   const text=await row.textContent();
   if(paused)assert.match(text,paused>1?/2 sequences paused/:/1 sequence paused/);else assert.doesNotMatch(text,/paused/);
   assert.equal(await row.getAttribute('aria-expanded'),'false');  // said without opening it
   if(shots&&paused===2){await page.evaluate(()=>typeof showHealthPane==='function'&&showHealthPane('chat'));await row.waitFor();await page.screenshot({path:`${shots}/card-${width}-${colorScheme}.png`});
    if(await row.isVisible())await row.screenshot({path:`${shots}/card-row-${width}-${colorScheme}.png`})}
   await page.close()}
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('sequence stops ok');
