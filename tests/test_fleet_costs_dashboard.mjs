import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {leaveAsks,settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// A hosted Machine's What it costs, Start another Fleet and Leave this Fleet (dashboard/fleet-costs.js): the app's own
// window over the control plane's answer (/_machine/fleet-costs). An owner sees each member's line and the total, the
// Fleet's billing details (saved from here) and, for what changes a price (Confirm and start paying; the card, invoices
// and canceling), a form that hops to that step of the account (/_machine/account-hop) with the Fleet. A member sees who
// pays and can ask the Fleet to pay for their Machine. Starting a Fleet and leaving one that costs nothing happen here; a
// leave that changes a price, or an answer {hop}, opens the account's step. No list prices, discounts or prorating.
// SHOTS=<folder> saves each window, light and dark, on a phone and a computer.
const dashboard=await dashboardPage();
const FL='fl_'+'a'.repeat(16),FA='fl_'+'c'.repeat(16),at='2026-10-20T08:00:00+00:00';
const fleet={on:true,kinds:{},kind_rules:{},no_details:[],scoped:[],scopes:{},intro_offers:[],waiting:[],asked:[],log:[],notices:[],free:[],briefs:{},
 fleets:[{id:FL,kind:'work',label:'Work Fleet',name:'Acme',asks:[],joined_at:at,people:[{member_id:'m',name:'Sam Doe',role:'owner',me:true},{member_id:'m3',name:'Pat Lee',role:'member'}],members:[],rules:{},exceptions:{}},
  {id:FA,kind:'family',label:'Family Fleet',name:'The Does',asks:[],joined_at:at,people:[{member_id:'m2',name:'Sam Doe',role:'member',me:true},{member_id:'m4',name:'Alex Doe',role:'owner'}],members:[],rules:{},exceptions:{}}]};
let yours={pays:'fleet'};
const acme=()=>({id:FL,name:'Acme',kind:'work',role:'owner',free:false,until:'',payer:'',yours,leave:{can:false,admin:false},total:40,
 lines:[{name:'Sam Doe',amount:20,you:true,what:'seat',plan:'standard',device:false},{name:'Pat Lee',amount:20,you:false,what:'seat',plan:'standard',device:false},{name:'Kim Park',amount:0,you:false,what:'own',plan:'standard'}],
 invoice:{amount:'€40.00',day:'2027-01-01'},confirm:40,
 billing:{email:'',name:'Acme Inc.',vat:'',placeholder:'sam@acme.example',card:'',shared:false,invoices:false,ends:'',cancel:false,card_step:true}});
const does=asked=>({id:FA,name:'The Does',kind:'family',role:'member',free:false,until:'',payer:'Alex Doe',leave:{can:true,web:false,work:false,last:false},
 yours:asked?{pays:'self',asked:'standard'}:{pays:'self',ask:20,first:true}});
let asked=false,leaveWeb=false,createHop=false,left='',known='';const posts=[],hops=[];
const view=()=>{const a=does(asked);if(leaveWeb)a.leave={can:true,web:true,work:false,last:false};return {fleets:[acme(),a],start:{kinds:['work'],max_name:60,email:'sam@acme.example'}}};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;res.setHeader('Content-Type','application/json');
 if(req.url==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(req.url==='/api/status'){res.end(JSON.stringify({suggestions:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
  fleet:{on:true,waiting:0},manage_url:'https://app.example.test/setup',account_url:'https://app.example.test/account'}));return}
 if(req.url.startsWith('/api/fleet')){if(/refresh=1/.test(req.url))known=left;res.end(JSON.stringify({...fleet,fleets:fleet.fleets.filter(f=>f.id!==known)}));return}  // its list is from before until it asks anew
 if(req.url==='/_machine/account-hop'){hops.push(Object.fromEntries(new URLSearchParams(body)));res.setHeader('Content-Type','text/html');res.end('<p>hop</p>');return}
 if(req.url==='/_machine/fleet-costs'){
  if(req.method!=='POST'){res.end(JSON.stringify(view()));return}
  const d=JSON.parse(body);if(d.action!=='todo_ready')posts.push({...d,origin:req.headers.origin});
  if(d.do==='billing'&&d.vat==='XX'){res.statusCode=400;res.end('{"error":"That VAT number does not look right."}');return}
  if(d.do==='ask-pay')asked=true;
  if(d.do==='ask-withdraw')asked=false;
  if(d.do==='create'&&createHop){res.end(JSON.stringify({hop:'fleet_start'}));return}
  if(d.do==='leave'&&leaveWeb){res.end(JSON.stringify({hop:'fleet_leave'}));return}
  if(d.do==='leave')left=d.fleet;
  res.end(JSON.stringify({ok:true,...view()}));return}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const url='http://127.0.0.1:'+server.address().port,shots=process.env.SHOTS;
const posted=async what=>{await settled(()=>posts.at(-1)?.do,what,'the page posts '+what);return posts.at(-1)};
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const errors=[];
const open=async(context)=>{const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto(url);await navClick(page.locator('nav [data-tab="fleet"]'));await page.locator('#fleet-view .fleet-tabs').waitFor();return page};
const pane=(page,id)=>page.locator(`#fleet-view .fleet-pane[data-pane="${id}"]`);
const go=async(page,id,label)=>{const p=id===FA?'family':'fleet-'+id;await page.evaluate(i=>document.querySelector(`[data-fleet-pane="${i}"]`).click(),p);
 await pane(page,p).locator('.fleet-acct button',{hasText:label}).click();await page.locator('#fc-dialog[open] .fc-body > :not(.muted:only-child)').first().waitFor()};
// The window fits the screen, nothing in it runs past its edge, and its rows' amounts line up
const fits=page=>page.evaluate(()=>{const d=document.querySelector('#fc-dialog'),r=d.getBoundingClientRect();
 return r.left>=0&&r.right<=innerWidth&&d.scrollWidth<=d.clientWidth&&[...d.querySelectorAll('.fc-body *')].every(e=>e.getBoundingClientRect().right<=r.right+0.5)});
const shot=async(page,name,width)=>{if(!shots)return;for(const scheme of ['light','dark']){await page.emulateMedia({colorScheme:scheme});await new Promise(r=>setTimeout(r,300));
 await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})}await page.emulateMedia({colorScheme:'light'})};
try{
 for(const width of [1280,390]){
  const context=await browser.newContext({viewport:{width,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  asked=false;leaveWeb=false;createHop=false;
  // The owner: each member's line and the total, today's prices only
  let page=await open(context);await go(page,FL,'What it costs');
  let d=page.locator('#fc-dialog');
  assert.equal(await d.locator('h2').innerText(),'What Acme costs');
  assert.deepEqual(await d.locator('.fc-lines li .fc-amount').allInnerTexts(),['€20 a month','€20 a month','€0','€40 a month']);
  assert.match(await d.locator('.fc-lines li').nth(2).innerText(),/Kim Park\s+On their own plan/);
  assert.match(await d.locator('.fc-total').innerText(),/Total\s+excl\. VAT/);
  assert.doesNotMatch(await d.innerText(),/discount|prorat|list price|was €/i);
  assert.match(await d.innerText(),/Next invoice: €40\.00 on January 1, 2027\./);
  assert.doesNotMatch(await d.innerText(),/with tax|incl\. VAT/);  // every amount without VAT, as the total
  assert.ok(await fits(page),'the costs window fits');
  const amounts=await d.locator('.fc-lines .fc-amount').evaluateAll(es=>es.map(e=>Math.round(e.getBoundingClientRect().right)));
  assert.equal(new Set(amounts).size,1,'amounts line up on the right');
  assert.deepEqual(await d.locator('form[action="/_machine/account-hop"]').evaluateAll(fs=>fs.map(f=>[f.elements.to.value,f.elements.fleet.value,f.querySelector('button').textContent])),
   [['fleet_costs',FL,'Confirm and start paying'],['fleet_costs',FL,'Pay for it myself…'],['fleet_costs',FL,'Card, invoices and canceling']]);
  assert.equal(await d.locator('.fc-main button.primary').count(),1);  // one main button
  await shot(page,'costs-owner',width);
  // Billing details: saved from here; a refusal shows in the window
  await d.locator('input[name="vat"]').fill('XX');await d.locator('.fc-details button').click();
  await d.locator('#fc-error').waitFor();assert.match(await d.locator('#fc-error').innerText(),/VAT number does not look right/);
  await d.locator('input[name="vat"]').fill('BE0123456789');await d.locator('input[name="bill_email"]').fill('billing@acme.example');await d.locator('.fc-details button').click();
  const saved=await posted('billing');await settled(()=>posts.filter(p=>p.do==='billing').length,2,'the second save');
  assert.deepEqual(posts.at(-1),{do:'billing',fleet:FL,bill_email:'billing@acme.example',bill_name:'Acme Inc.',vat:'BE0123456789',origin:url});
  assert.ok(saved);
  // Billing details typed and not saved yet stay when another button in the window is pressed; closing it asks once
  yours={pays:'self',first:true,ask:20};await d.evaluate(e=>e.close());await go(page,FL,'What it costs');
  await d.locator('input[name="vat"]').fill('BE0999');await d.locator('[data-fc-do="ask-pay"]').click();await posted('ask-pay');
  await page.locator('#toast.show',{hasText:'Asked. Its owner confirms it.'}).waitFor();
  assert.equal(await d.locator('input[name="vat"]').inputValue(),'BE0999');
  await leaveAsks(page,d,()=>page.keyboard.press('Escape'));yours={pays:'fleet'};asked=false;await go(page,FL,'What it costs');
  // Confirm and start paying: the account's step, with this Fleet
  hops.length=0;await d.locator('button',{hasText:'Confirm and start paying'}).click();await page.waitForURL(/account-hop/);
  assert.deepEqual(hops,[{to:'fleet_costs',fleet:FL}]);
  // A member: who pays, and asking the Fleet to pay for their Machine
  page=await open(context);d=page.locator('#fc-dialog');await go(page,FA,'What it costs');
  assert.match(await d.innerText(),/Being in this Fleet costs you nothing; Alex Doe pays\./);
  assert.equal(await d.locator('.fc-lines').count(),0);
  assert.match(await d.innerText(),/€20 a month, paid by its owner, who confirms it first\. Your own plan then ends\./);
  assert.ok(await fits(page),'the member window fits');
  await shot(page,'costs-member',width);
  posts.length=0;await d.locator('[data-fc-do="ask-pay"]').click();assert.deepEqual(await posted('ask-pay'),{do:'ask-pay',fleet:FA,origin:url});
  await d.locator('[data-fc-do="ask-withdraw"]').waitFor();assert.match(await d.innerText(),/Asked The Does to pay for it\./);
  await d.locator('[data-fc-do="ask-withdraw"]').click();assert.deepEqual(await posted('ask-withdraw'),{do:'ask-withdraw',fleet:FA,origin:url});
  await d.locator('[data-fc-do="ask-pay"]').waitFor();
  await page.keyboard.press('Escape');assert.equal(await d.evaluate(e=>e.open),false);
  // An answer that fails after the window was closed, or offline: the page stays where it is
  hops.length=0;let held;await page.route('**/_machine/fleet-costs',route=>{held=route});
  const ask=()=>pane(page,'family').locator('.fleet-acct button',{hasText:'What it costs'}).click();
  await ask();await settled(()=>!!held,true,'the window asks');await page.keyboard.press('Escape');await settled(()=>d.evaluate(e=>e.open),false,'closed');
  await held.abort();
  held=null;await ask();await settled(()=>!!held,true,'it asks again');await context.setOffline(true);await held.abort();
  await page.locator('#toast',{hasText:'reach your account'}).waitFor();assert.equal(new URL(page.url()).pathname,'/');assert.deepEqual(hops,[]);
  await context.setOffline(false);await page.unroute('**/_machine/fleet-costs');
  // Leave: free, so here; an owner with others first hands it on
  await go(page,FA,'Leave this Fleet');
  assert.equal(await d.locator('h2').innerText(),'Leave The Does?');
  await shot(page,'leave',width);
  posts.length=0;await d.locator('[data-fc-do="leave"]').click();assert.deepEqual(await posted('leave'),{do:'leave',fleet:FA,origin:url});
  await settled(()=>d.evaluate(e=>e.open),false,'the window closes');
  // The Fleet just left is gone from the tab
  await settled(()=>page.locator('#fleet-view').evaluate(e=>e.textContent.includes('The Does')),false,'The Does is gone');left=known='';page=await open(context);d=page.locator('#fc-dialog');
  await go(page,FL,'Leave this Fleet');
  assert.match(await d.innerText(),/To leave, first make someone else an admin, then its owner\./);
  await page.keyboard.press('Escape');
  // A leave that changes a price: the account's step
  leaveWeb=true;await go(page,FA,'Leave this Fleet');
  assert.match(await d.innerText(),/Leaving changes what you pay\./);
  hops.length=0;await d.locator('button',{hasText:'Review and confirm'}).click();await page.waitForURL(/account-hop/);
  assert.deepEqual(hops,[{to:'fleet_leave',fleet:FA}]);
  // Start another Fleet: here, with its billing details folded away
  leaveWeb=false;page=await open(context);d=page.locator('#fc-dialog');await go(page,FL,'Start another Fleet');
  assert.equal(await d.locator('h2').innerText(),'Start a Fleet');
  assert.equal(await d.locator('details.fc-fold').evaluate(e=>e.open),false);
  assert.ok(await fits(page),'the start window fits');
  await shot(page,'start',width);
  await d.locator('input[name="name"]').fill('Side project');posts.length=0;await d.locator('.fc-start button.primary').click();
  assert.deepEqual(await posted('create'),{do:'create',kind:'work',name:'Side project',bill_email:'',bill_name:'',vat:'',origin:url});
  await settled(()=>d.evaluate(e=>e.open),false,'the window closes');
  await pane(page,'manage').and(page.locator(':not([hidden])')).waitFor();  // Manage next, to invite people
  // One the account has to confirm (a paid Network): its step
  createHop=true;await go(page,FL,'Start another Fleet');await d.locator('input[name="name"]').fill('Paid one');
  hops.length=0;await d.locator('.fc-start button.primary').click();await page.waitForURL(/account-hop/);
  assert.deepEqual(hops,[{to:'fleet_start'}]);
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser.close();server.close()}
console.log('fleet costs dashboard ok');
