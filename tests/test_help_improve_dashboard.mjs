import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Settings, Security, Help improve The Machine: one switch, the line that says what goes, what stays off from an earlier
// choice and Turn all on (machine/learning/help_improve.py, tests/test_help_improve.py). SHOTS=dir saves screenshots.
const dashboard=await dashboardPage();
const ALL={on:true,off:[],ask:[],more:false};
const security={level:'standard',settings:{notify_text:'on',save_logins:'on'},standard:{notify_text:'on',save_logins:'on'},careful:{notify_text:'off',save_logins:'off'},fleets:[],floor:false};
let improve,fleets,posts,fail;
const learnings=()=>({offer:true,vote:true,vote_mode:'on',network:true,auto:true,ask:null,last_shared:null,shared:[],improve});
const server=createServer(async(req,res)=>{
 const path=new URL(req.url,'http://fixture.invalid').pathname;res.setHeader('Content-Type','application/json');
 const asset={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[path];
 if(asset){res.setHeader('Content-Type',asset.endsWith('png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(path==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],voices:[],facts:[],
  security:{...security,fleets},team_learnings:learnings()}));return}
 if(path==='/api/action'){let body='';for await(const c of req)body+=c;const {action,args}=JSON.parse(body);
  if(action==='set_help_improve'){posts.push(args);if(fail){res.statusCode=500;res.end('{"error":"Try again"}');return}
   improve=args.all?ALL:{...improve,on:args.on,more:args.on&&(improve.off.length+improve.ask.length>0)};
   res.end(JSON.stringify({team_learnings:learnings(),security:{...security,fleets}}));return}}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[],shots=process.env.SHOTS;let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [390,1440])for(const scheme of ['light','dark']){
  const open=async(start,team=[])=>{improve=start;fleets=team;posts=[];fail=false;
   const context=await browser.newContext({viewport:{width,height:900},colorScheme:scheme}),page=await context.newPage();
   page.on('pageerror',e=>errors.push(e.message));
   await page.goto(base+'/');await page.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});
   await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="security"]').click();
   await page.locator('#improve-switch').waitFor();return page};
  const done=async(page,name)=>{assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no horizontal scroll at '+width);
   if(!shots)return;await page.evaluate(()=>{document.activeElement?.blur();document.querySelector('#toast').classList.remove('show');return document.fonts.ready});await page.mouse.move(0,0);
   await page.evaluate(()=>Promise.all(document.getAnimations().map(a=>a.finished.catch(()=>{}))));
   await page.locator('#settings-share').screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})};
  const is=(page,on)=>page.locator(`#improve-switch[aria-checked="${on}"]:enabled`).waitFor();
  // Nothing chosen before: on, one line, nothing else
  let page=await open(ALL);
  assert.equal(await page.locator('#settings-share [role="switch"],#settings-share input').count(),1,'one switch');
  await is(page,true);assert.equal(await page.locator('#improve-note').isVisible(),false);assert.equal(await page.locator('#improve-fleet').isVisible(),false);
  await done(page,'on');
  await page.locator('#improve-switch').click();await is(page,false);await done(page,'off');
  await page.locator('#improve-switch').click();await is(page,true);
  assert.deepEqual(posts,[{on:false},{on:true}]);await page.context().close();
  // Earlier choices: said while on and while off, and only Turn all on changes them
  page=await open({on:true,off:['help','errors'],ask:['vote'],more:true},[{id:'fl_1',name:'Acme',level:'standard'}]);
  assert.equal(await page.locator('#improve-note').textContent(),'Not sent, as you chose: Help topics, error reports. Asks you first: votes. Turn all on');
  assert.equal(await page.locator('#improve-fleet').isVisible(),true);await done(page,'mixed');
  await page.locator('#improve-switch').click();await is(page,false);
  assert.equal(await page.locator('#improve-note').textContent(),'Stays off, as you chose: Help topics, error reports. Asks you first: votes.');await done(page,'mixed-off');
  await page.locator('#improve-switch').click();await is(page,true);
  await page.locator('#improve-all').click();await page.locator('#improve-note').waitFor({state:'hidden'});
  assert.deepEqual(posts,[{on:false},{on:true},{on:true,all:true}]);
  // A press that fails changes nothing
  fail=true;await page.locator('#improve-switch').click();await is(page,true);await page.context().close();
 }
 assert.deepEqual(errors,[]);
 console.log('help improve dashboard ok');
}finally{await browser?.close();server.close()}
