import {readFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {chromium} from './browser.mjs';

const dashboard=await dashboardPage(),cards=[],shots=process.env.ROUTINE_SHOTS;
const routines=['Weekly summary','Review new reports','Find a used bike'].map((name,i)=>({
 id:String(i+1).repeat(32),name,instructions:name,rule:{unit:'week',n:1},anchor:'2026-11-09',at:'09:00',state:'on',
 runs:[{state:'failed',why:['Get data didn’t work.','Its skill is off or gone. Turn it on in Learning, Skills.','It has no search page. Stop it and add the template again.'][i],started_at:new Date().toISOString()}],
 ...[{steps:{get:{command:'weekly-summary'}},waiting:'Waiting for Get data. Check the command and its folder in Advanced: script steps.'},
 {skill:{name:'Report review',on:false},waiting:'Waiting for the skill. Turn it on in Learning, Skills.'},
 {template:'secondhand',search:{url:'',filters:''},waiting:'Waiting for a search page. Choose Change search and paste the page address.'}][i]}));
if(!process.env.ROUTINE_BEFORE)for(const r of routines)r.runs[0].why=r.waiting;
else for(const r of routines){delete r.waiting;delete r.search}
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:true,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'},saveable:true}});
const server=createServer(async(req,res)=>{for await(const _ of req);const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/routines'){res.end(JSON.stringify({routines,suggested:[],trying:[]}));return}
 if(url.pathname==='/brand/avatar.png'){res.setHeader('Content-Type','image/png');res.end(await readFile('brand/app-icon-192.png'));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});

 for(const [width,height] of shots?[[390,844],[1440,900],[1440,700],[1280,650]]:[[390,844]])for(const colorScheme of shots?['light','dark']:['light']){
  const context=await browser.newContext({viewport:{width,height},colorScheme,isMobile:width===390,hasTouch:width===390,deviceScaleFactor:shots?3:1});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/#routines');
  const first=page.locator('[data-rt]').first();
  await first.waitFor();
  if(shots){
   const prefix=shots+'/'+width+'x'+height+'-'+colorScheme;
   await page.evaluate(()=>document.fonts.ready);
   await page.screenshot({path:prefix+'.png',scale:'css'});
   await first.locator('.actions').screenshot({path:prefix+'-row.png'});
   if(process.env.ROUTINE_BEFORE){await context.close();continue}
  }
  assert.equal(await page.locator('[data-rt] a[href="#learning=skills"]').count(),1);
  await first.locator('.actions>button[data-rt-do="steps"]').click();
  await first.locator('.rt-form [data-step]').first().waitFor();
  await page.locator('[data-rt-search-edit]').click();
  await page.locator('[data-rt-search] [name=url]').waitFor();
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth));
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
