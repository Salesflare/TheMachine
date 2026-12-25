import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Examples of routines that run when something happens (machine/routines/examples.py), first under Templates: name, words
// and Add, which tries the words like typed ones (routine_try) and shows the test against history. None sent: no row.
// SHOTS=<dir> saves the page at 390 and 1440, light and dark.
const dashboard=await dashboardPage();
const ALL=[{key:'github',name:'Review requests on GitHub',words:'Whenever someone asks for my review on GitHub, draft my first questions about the change'},
 {key:'stripe',name:'Failed payments in Stripe',words:'Whenever a Stripe payment fails, draft a friendly email to the customer'}];
const tpl=[{key:'newsletters',name:'Newsletter cleanup',what:'Every morning, one to-do with the past day’s newsletters. Keep or unsubscribe each one.',added:false},
 {key:'spam',name:'Spam cleanup',what:'Every hour, a to-do with any new spam that got through. Mark each one as spam or not.',added:false}];
let examples=ALL,trying=[];const posts=[];
const tried={id:'t1',name:'Failed payments in Stripe',instructions:'Draft a friendly email to the customer',rule:{unit:'day',n:1},anchor:'2026-12-25',at:'09:00',state:'trying',runs:[],
 trigger:{when:'a Stripe payment fails',if:null},test:{id:'r1',state:'nothing',dry:true,result:'',why:''}};
const view=()=>({routines:[],suggested:[],trying,templates:tpl,examples:examples.filter(x=>!trying.length||x.key!=='stripe')});
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:true,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/routines'){res.end(JSON.stringify(view()));return}
 if(req.method==='POST'&&body){const got=JSON.parse(body);if(String(got.action).startsWith('routine_')){posts.push(got);trying=[tried];res.end(JSON.stringify({...view(),made:'t1'}));return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,scheme] of [[1440,'light'],[390,'dark'],[1440,'dark'],[390,'light']]){
  examples=ALL;trying=[];posts.length=0;
  const context=await browser.newContext({viewport:{width,height:width===390?844:900},colorScheme:scheme,timezoneId:'Europe/Brussels'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/#routines');
  const cards=page.locator('#routines-view .rt-tpl');await cards.first().waitFor();
  assert.deepEqual(await cards.locator('h3').allInnerTexts(),['Review requests on GitHub','Failed payments in Stripe','Newsletter cleanup','Spam cleanup']);
  assert.equal((await cards.nth(1).locator('.rt-what').innerText()).trim(),ALL[1].words);
  assert.equal(await page.locator('#routines-view .rt-sugg').count(),0,'not a suggestion');
  for(let i=0;i<4;i++)assert.equal(await cards.nth(i).locator('button').count(),1,'one action a row');
  const edges=await cards.locator('button').evaluateAll(bs=>bs.map(b=>Math.round(b.getBoundingClientRect().right)));
  assert.equal(new Set(edges).size,1,'the buttons line up');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/examples-${width}-${scheme}.png`});
  await cards.nth(1).locator('button').click();
  const card=page.locator('#routines-view .rt-try');await card.waitFor();
  assert.equal(posts.length,1);assert.equal(posts[0].action,'routine_try');assert.equal(posts[0].words??posts[0].args?.words,ALL[1].words);
  await page.waitForFunction(()=>document.activeElement?.matches('.rt-try'));
  const box=await card.boundingBox();assert.ok(box.y>=0&&box.y<(width===390?844:900),'its test is on screen');
  assert.equal(await page.locator('[data-rt-example="stripe"]').count(),0,'the row is gone while it is tried');
  if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/examples-added-${width}-${scheme}.png`});
  examples=[];trying=[];await page.reload();await cards.first().waitFor();
  assert.equal(await page.locator('[data-rt-example]').count(),0,'nothing connected: no row');assert.equal(await cards.count(),2);
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('routine examples ok');
}finally{await browser?.close();server.close()}
