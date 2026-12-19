import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Feedback, What I've learned: one block per kind with a heading and count, channels show 2 lines with More,
// long blocks fold after 5 with Show all, Edit rewrites a fact in place (on a phone Remove sits in its editor), and Remove still works. All mocked; LEARNED_SHOTS=dir saves screenshots.
const dashboard=await dashboardPage();
const goal={id:1,text:'Find three landscape architects',area:'personal',status:'active',success:'Compare three proposals and propose visits'};
const goals={items:[goal],sources:[{id:'home',label:'Home',area:'personal'}]};
const shots=process.env.GOAL_SHOTS;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const asset={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type',asset.endsWith('png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({goals,suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],facts:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const {args}=JSON.parse(body);
  if(args.op==='delegate')goal.care={mode:args.mode,source:args.source,limits:args.limits,state:'active',plan:'Check access before suggesting visit times.',next:'2027-01-08T10:00:00Z',
   rows:['Birch: $3,200 including a survey','Elm: $3,500 including a survey','Ash: $3,100 excluding a survey'].map((text,i)=>({text,quote:['Survey included at $3,200','Our $3,500 covers the survey','Survey extra'][i]})),tasks:[{id:'abc',title:'Ask Ash for a survey price'}]};
  else if(args.op==='pause')goal.care.state='paused';
  else if(args.op==='stop')delete goal.care;
  res.end(JSON.stringify({goals}));return}
 res.statusCode=404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[1440,700],[1280,650],[390,844]])for(const scheme of ['light','dark']){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,deviceScaleFactor:shots?3:1}),page=await context.newPage();
  page.setDefaultTimeout(6000);
  await page.goto('http://127.0.0.1:'+server.address().port+'/#learning=learned');
  await navClick(page.locator('[data-tab="feedback"]').first());
  const box=page.locator('[data-group="goals"]');
  const shot=async name=>{await box.scrollIntoViewIfNeeded();await page.evaluate(()=>document.fonts.ready);
   assert.ok(await box.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
   if(shots)await page.screenshot({path:shots+'/'+name+'-'+width+'-'+height+'-'+scheme+'.png'})};
  await box.locator('[data-goal-edit="1"]').waitFor();
  await shot('before');
  if(!process.env.BASELINE_GOAL){
   await box.locator('[data-goal-edit="1"]').click();
   await box.locator('[name=mode]').selectOption('finite');
   await box.locator('[name=limits]').fill('Weekday visits only.');
   await shot('edit');
   await box.locator('[type=submit]').click();
   await box.locator('[data-goal-op=pause]').waitFor();
   assert.equal(await box.locator('a[href="#card=abc"]').count(),1);
   await shot('after');
   await box.locator('[data-goal-op=pause]').click();
   await box.locator('[data-goal-op=resume]').waitFor();
   await box.locator('[data-goal-op=stop]').click();
   await box.locator('[data-goal-op=stop]').waitFor({state:'detached'});
  }
  await context.close();
 }
}finally{await browser?.close();server.close()}
