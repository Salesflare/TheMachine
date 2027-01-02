import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Take care of this, easier to find (flag care_hints, machine/app/care_hints.py): its menu item and form say what it does, the form's
// success has an example and the rest folds under More, and a to-do it fits suggests it, with Not now.
// SHOT_DIR=<folder> also saves screenshots, light and dark.
const dashboard=await dashboardPage(),now=new Date().toISOString(),SAYS='I plan it, prepare the steps and follow up until it’s done. You approve each send.';
const todo={id:'f1e2d3c4b5a69788',title:'Get three quotes for the garden',body:'Birch, Elm and Ash each answered. Compare them and plan visits before spring.',status:'pending',scope:'personal',created_at:now,event_ids:[2]};
const other={id:'abcabcabcabcabc1',title:'Send the signed lease back',body:'Robin asked for it by Friday.',status:'pending',scope:'personal',created_at:new Date(Date.now()-864e5).toISOString(),event_ids:[3]};
const ANSWER='Three comparable quotes on one page and a visit planned with each.';let flag,hint,extra,calls;
const reset=()=>{flag=true;hint={id:todo.id,why:'people'};extra={};calls=[];};reset();
const goals={items:[],sides:['work','personal']};
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const asset={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type',asset.endsWith('png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({goals,...(flag?{care_hints:true,care_hint:hint}:{}),...extra,suggestions:[todo,other],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],review_live:{runs:[]},facts:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const call=JSON.parse(body);calls.push(call);
  if(call.action==='try_answer'){if(call.args.answer!=='seen')hint=null;res.end('{"try_next":null,"try_next_on":true}');return}
  if(call.action==='goal_change'){res.end(JSON.stringify({goals}));return}
  res.end('{}');return}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/#todos',errors=[];let browser;
const answers=()=>calls.filter(c=>c.action==='try_answer').map(c=>c.args);
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]])for(const scheme of ['light','dark']){reset();
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,hasTouch:width<600,isMobile:width<600,deviceScaleFactor:process.env.SHOT_DIR?3:1}),page=await context.newPage();
  page.on('pageerror',e=>errors.push(e.message));page.setDefaultTimeout(15000);
  const shot=async name=>{if(!process.env.SHOT_DIR)return;await page.evaluate(()=>Promise.all([document.fonts.ready,...document.getAnimations().map(a=>a.finished.catch(()=>{}))]));await page.screenshot({path:`${process.env.SHOT_DIR}/${name}-${width}-${scheme}.png`})};
  const card=page.locator('#task-'+todo.id),line=page.locator('.care-hint'),form=page.locator('#goal-care[open]');
  const load=async()=>{await page.goto('about:blank');await page.goto(base);await card.waitFor()};
  await load();
  // One line, on that to-do only; the page says it was shown
  await line.waitFor();assert.equal(await line.count(),1);
  assert.equal((await card.locator('.care-hint').textContent()).trim(),'This has several steps. Take care of this · Not now');
  assert.deepEqual((await waitForAction(calls,'try_answer')).args,{id:'care:'+todo.id,answer:'seen'});
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));await shot('hint');
  // The menu item is one short line, as every other; the form it opens says what it does
  await card.locator('.more-actions>summary').click();
  assert.equal((await card.locator('.more-menu [data-take-care]').textContent()).trim(),'Take care of this');await shot('menu');
  await page.keyboard.press('Escape');await page.evaluate(()=>document.querySelectorAll('.more-actions[open]').forEach(d=>d.open=false));
  // Pressed: the form says it too, success is theirs to write, with an example, and the rest is under More
  await line.locator('[data-take-care]').click();await form.waitFor();
  assert.equal(await form.locator('.care-says').textContent(),SAYS);
  assert.equal(await form.locator('[name=success]').getAttribute('placeholder'),'For example: signed by both of us before March');
  assert.ok(await form.locator('[name=limits]').isHidden());
  assert.equal(await form.locator('[name=success]').inputValue(),'');await shot('form');await form.locator('[name=success]').fill(ANSWER);
  await form.locator('.care-more>summary').click();assert.ok(await form.locator('[name=limits]').isVisible());await shot('form-more');
  assert.equal(await form.locator('text=I can research and prepare drafts').count(),0,'said once');
  assert.equal(await line.count(),0,'answered');assert.deepEqual(answers().at(-1),{id:'care:'+todo.id,answer:'tried'});
  await form.locator('[type=submit]').click();await form.waitFor({state:'hidden'});
  const sent=calls.find(c=>c.action==='goal_change').args;assert.deepEqual([sent.op,sent.success,sent.mode,sent.area],['delegate',ANSWER,'finite','personal']);
  // Not now: gone, and the Machine knows
  reset();hint={id:todo.id,why:'back'};await load();assert.match(await line.textContent(),/^This keeps coming back\./);await shot('hint-back');
  await line.locator('[data-care-no]').click();await line.waitFor({state:'detached'});
  await waitForAction(calls,c=>c.action==='try_answer'&&c.args.answer==='never');
  // Another offer line at the top goes first; a side without mail or chat never has it
  reset();extra={reset_nudge:{days:1}};await load();assert.equal(await line.count(),0);
  reset();goals.sides=['work'];await load();assert.equal(await line.count(),0);goals.sides=['work','personal'];
  // Off: everything as before
  reset();flag=false;await load();assert.equal(await line.count(),0);await card.locator('.more-actions>summary').click();
  assert.equal(await card.locator('[data-take-care] small').count(),0);await card.locator('[data-take-care]').click();await form.waitFor();
  assert.equal(await form.locator('.care-more').count(),0);assert.ok(await form.locator('[name=limits]').isVisible());
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('care hints dashboard ok');
