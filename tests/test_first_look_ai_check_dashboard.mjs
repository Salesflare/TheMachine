import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The AI's real check (model_check.py) before the first look: while it hasn't answered, the first look says it starts
// once the AI answers a short test; when it failed, one short line and the provider's own error behind Details. On a
// hosted Machine the needs-you line sends the owner back to the AI step. Made-up fixtures, nothing sent.
const dashboard=await dashboardPage(),shots=process.env.FIRST_LOOK_AI_CHECK_SHOTS;
const FAILED='Your AI didn’t answer a short test. Sign in again or use another AI.',WAITS='It starts once your AI answers a short test.';
const ERROR='401 Unauthorized: OAuth token has expired. Run claude login.',manage='https://example.invalid/setup';
const LIMIT='Your AI reached its usage limit. Your first look starts by itself once it resets.',LIMIT_ERROR='You have hit your usage limit. Try again in ~87 min.';
const QUOTA='Your AI account is out of credits. Add credits with your provider, and your first look starts by itself.',QUOTA_ERROR='You exceeded your current quota (insufficient_quota).';
const PAID='This needs a paid Claude plan.',FREE='This ChatGPT account is on the free plan. The Machine works best with a paid plan.';
let look=null,hosted=false,auto=false;
const live=()=>({runs:[],queue:null,first_look:look});
const state=()=>({suggestions:[],promises:[],connectors:[{id:'work',display_name:'Work mail',service:'gmail'}],suggestion_counts:{},decisions:[],digest_row:{kind:'morning',at:new Date(Date.now()-36e5).toISOString(),counts:{}},
 analyses:[],deliveries:[],review_health:{},review_runs:[],reviews_on:false,review_live:live(),first_look_done:null,...(hosted?{manage_url:manage,reviews_auto:auto}:{})});
const errors=[];
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/reviews/live'){res.end(JSON.stringify(live()));return}
 if(url.pathname==='/api/action'){res.end(JSON.stringify({sources:[]}));return}
 if(shots&&/^\/brand\/[\w.-]+\.(webp|png)$/.test(url.pathname)){readFile(new URL('..'+(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname),import.meta.url)).then(b=>{res.setHeader('Content-Type','image/'+url.pathname.split('.').pop());res.end(b)},()=>{res.statusCode=404;res.end()});return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[390,844],[1440,900]]:[[390,844]],schemes=shots?['light','dark']:['light'];
 for(const [width,height] of sizes)for(const colorScheme of schemes){
  hosted=false;look={state:'waiting',why:'model_check',days:7,quick:true,hours:168};
  const context=await browser.newContext({viewport:{width,height},colorScheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const empty=()=>page.locator('#suggestions .first-look-empty').innerText();
  await page.goto('http://127.0.0.1:'+server.address().port);
  await page.waitForFunction(k=>document.querySelector('#suggestions .first-look-empty')?.textContent.includes(k),WAITS);
  assert.equal(await page.locator('#suggestions .fl-detail').count(),0);  // nothing failed yet
  // Nothing read yet: no digest to open, no check to press, and the page has its name
  assert.equal(await page.locator('.ad-entry').count(),0);assert.equal(await page.locator('[data-check-now]').count(),0);
  assert.equal(await page.locator('#page-head .page-title').textContent(),'To-dos');
  // The check failed: the short line, the provider's own words folded under Details
  look={...look,error:ERROR,checked_at:new Date().toISOString()};await page.evaluate(async()=>{await refresh()});
  await page.waitForFunction(k=>document.querySelector('#suggestions .first-look-empty')?.textContent.includes(k),FAILED);
  assert.ok(!(await empty()).includes(WAITS));
  const detail=page.locator('#suggestions .fl-detail');
  assert.equal(await detail.locator('summary').innerText(),'Details');
  assert.equal(await detail.locator('p').isVisible(),false);
  await detail.locator('summary').click();
  assert.equal(await detail.locator('p').innerText(),ERROR);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  if(shots)await page.screenshot({path:`${shots}/dashboard-failed-${width}-${colorScheme}.png`});
  // Hosted: back to the AI step on the setup page, where the same error shows
  hosted=true;await page.evaluate(async()=>{await refresh()});
  await page.waitForFunction(k=>document.querySelector('#needs-you')?.textContent.includes(k),FAILED);
  assert.equal(await page.locator('#needs-you a',{hasText:'Pick your AI'}).getAttribute('href'),manage+'#model');
  await page.waitForFunction(k=>document.querySelector('#suggestions .first-look-empty')?.textContent.includes(k),WAITS);  // said once, up top
  assert.equal(await page.locator('#suggestions .fl-detail').count(),1);
  if(shots)await page.screenshot({path:`${shots}/dashboard-hosted-${width}-${colorScheme}.png`});
  // A line about the plan (model_check.plan_note): one more sentence, with nothing to buy
  assert.ok(!(await page.locator('body').innerText()).includes('needs a paid'));
  for(const [extra,line] of [[{plan:'claude'},PAID],[{plan:'chatgpt',plan_free:true},FREE]]){
   look={...look,plan:undefined,plan_free:undefined,...extra};await page.evaluate(async()=>{await refresh()});
   await page.waitForFunction(k=>document.querySelector('#needs-you')?.textContent.includes(k),FAILED+' '+line);
   if(shots)await page.screenshot({path:`${shots}/dashboard-hosted-plan-${extra.plan}-${width}-${colorScheme}.png`})}
  hosted=false;await page.evaluate(async()=>{await refresh()});
  await page.waitForFunction(k=>document.querySelector('#suggestions .first-look-empty')?.textContent.includes(k),FAILED+' '+FREE);
  assert.equal(await page.locator('a[href*="pricing"],a[href*="upgrade"]').count(),0);
  if(shots)await page.screenshot({path:`${shots}/dashboard-plan-${width}-${colorScheme}.png`});
  // It answered (signed in again): the first look is due
  hosted=false;look={state:'due',days:7,quick:true,hours:168};await page.evaluate(async()=>{await refresh()});
  await page.waitForFunction(()=>/Starting now/.test(document.querySelector('#suggestions .first-look-empty')?.textContent||''));
  assert.equal(await page.locator('#suggestions .fl-detail').count(),0);
  await context.close();
 }
 // A usage limit (model_check.limit_note): no "Sign in again", it goes on by itself, and Needs you has nothing to ask.
 // Out of credits: add credits, with Pick your AI on a hosted Machine.
 for(const [width,height] of shots?[[390,844],[1440,900]]:[[390,844]])for(const colorScheme of shots?['light','dark']:['light']){
  const context=await browser.newContext({viewport:{width,height},colorScheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const flSays=k=>page.waitForFunction(k=>document.querySelector('#suggestions .first-look-empty')?.textContent.includes(k),k);
  hosted=false;look={state:'waiting',why:'model_check',days:7,quick:true,hours:168,error:LIMIT_ERROR,limit:'limit'};
  await page.goto('http://127.0.0.1:'+server.address().port);await flSays(LIMIT);
  assert.ok(!(await page.locator('body').innerText()).includes(FAILED));
  assert.equal(await page.locator('#suggestions .fl-detail').count(),1);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  if(shots)await page.screenshot({path:`${shots}/dashboard-limit-${width}-${colorScheme}.png`});
  // A new hosted Machine (reviews turn on by themselves): nothing in Needs you, the first look says it
  hosted=true;auto=true;await page.evaluate(async()=>{await refresh()});await flSays(LIMIT);
  assert.equal(await page.locator('#needs-you a',{hasText:'Pick your AI'}).count(),0);
  assert.ok(!(await page.locator('#needs-you').innerText()).includes('usage limit'));
  assert.equal(await page.locator('#needs-you a',{hasText:'Turn on checks'}).count(),0);
  if(shots)await page.screenshot({path:`${shots}/dashboard-hosted-limit-${width}-${colorScheme}.png`});
  look={...look,error:QUOTA_ERROR,limit:'quota'};await page.evaluate(async()=>{await refresh()});
  await page.waitForFunction(k=>document.querySelector('#needs-you')?.textContent.includes(k),QUOTA);
  assert.equal(await page.locator('#needs-you a',{hasText:'Pick your AI'}).getAttribute('href'),manage+'#model');
  if(shots)await page.screenshot({path:`${shots}/dashboard-hosted-quota-${width}-${colorScheme}.png`});
  hosted=false;await page.evaluate(async()=>{await refresh()});await flSays(QUOTA);
  if(shots)await page.screenshot({path:`${shots}/dashboard-quota-${width}-${colorScheme}.png`});
  auto=false;await context.close()}
 // The phone app says what Claude needs, and nothing about a ChatGPT plan
 {const context=await browser.newContext({viewport:{width:390,height:844},userAgent:'Mozilla/5.0 (iPhone) TheMachineApp/1'}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  for(const [extra,line] of [[{plan:'chatgpt',plan_free:true},''],[{plan:'claude'},PAID]]){
   hosted=true;look={state:'waiting',why:'model_check',days:7,quick:true,hours:168,error:ERROR,...extra};
   await page.goto('about:blank');await page.goto('http://127.0.0.1:'+server.address().port);
   await page.waitForFunction(k=>document.querySelector('#needs-you')?.textContent.includes(k),FAILED);
   const said=await page.locator('#needs-you').innerText();
   assert.equal(said.includes('plan'),!!line);assert.ok(said.includes(line))}
  // Out of credits in the phone app: nothing to buy, only that it starts by itself
  look={...look,plan:undefined,error:QUOTA_ERROR,limit:'quota'};await page.evaluate(async()=>{await refresh()});
  await page.waitForFunction(k=>document.querySelector('#needs-you')?.textContent.includes(k),'Your AI account is out of credits. Your first look starts by itself once it has credits again.');
  assert.ok(!(await page.locator('#needs-you').innerText()).includes('Add credits'));
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('first look ai check dashboard ok');
