import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The holiday flakes (base-holiday.js) fade out where the page draws something and fall on where it shows through.
// Once, a closed list's rows counted as drawn: a closed <details> still lays them out, so a folded Promises list on a
// phone hid every flake below it and To-dos with every group folded had almost no snow at all. Here: To-dos with For
// you folded and a long closed Promises list; flakes show in the empty lower part, and none over a group's header row.
const dashboard=await dashboardPage();
const now=Date.now(),iso=ms=>new Date(ms).toISOString();
const cards=Array.from({length:6},(_,i)=>({id:String(i).repeat(16),title:`Painting to-do ${i}`,body:'They asked for a new date for the painting.',status:'pending',scope:'personal',created_at:iso(now-i*60000),event_ids:[i+1]}));
const promises=Array.from({length:40},(_,i)=>({id:i+1,who:'Noor',what:'the floor plan '+i,direction:i%2?'theirs':'mine',state:'open',status:'open',made_at:iso(now-3000),check_at:iso(now+864e5),due:null}));
const state={first_name:'Sam',suggestions:cards,promises,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}};
const server=createServer(async(req,res)=>{for await(const c of req);const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,theme] of [[390,844,'dark'],[1440,900,'light']]){
  const phone=width<500,context=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,deviceScaleFactor:phone?3:1,colorScheme:theme,locale:'en-US'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(theme=>{try{localStorage.setItem('theme',theme);localStorage.setItem('look','holiday');localStorage.setItem('folded-sections','["foryou"]')}catch{}},theme);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#promises-list').waitFor();
  assert.equal(await page.locator('#promises-list').evaluate(d=>d.open),false,'Promises starts closed');
  // the lowest thing the list draws, and the rows of the group headers (where flakes fade out)
  const {bottom,heads}=await page.evaluate(()=>{const shown=[...document.querySelectorAll('#suggestions > *')].filter(e=>e.checkVisibility());
   return{bottom:Math.max(...shown.map(e=>e.getBoundingClientRect().bottom)),heads:[...document.querySelectorAll('#suggestions summary span')].filter(e=>e.checkVisibility()).map(e=>{const r=e.getBoundingClientRect();return[r.left,r.top,r.right,r.bottom]})}});
  assert.ok(bottom<height*.75,`the folded list ends well above the bottom (${bottom} of ${height})`);
  // flakes drawn in the empty part below the list, and over the headers, over three seconds
  const seen=await page.evaluate(async([bottom,heads])=>{const c=document.querySelector('canvas.snow'),x=c.getContext('2d',{willReadFrequently:true}),d=c.width/innerWidth;let below=0,over=0;
   for(let k=0;k<12;k++){await new Promise(r=>setTimeout(r,250));const img=x.getImageData(0,0,c.width,c.height).data;
    for(let y=0;y<c.height;y+=2)for(let i=0;i<c.width;i+=2){if(img[(y*c.width+i)*4+3]<40)continue;const px=i/d,py=y/d;
     if(py>bottom+12)below++;if(heads.some(([l,t,r,b])=>px>l+2&&px<r-2&&py>t+2&&py<b-2))over++}}
   return{below,over}},[bottom,heads]);
  assert.ok(seen.below>0,`flakes fall in the empty part below a folded list with a closed Promises (${width}, ${theme})`);
  assert.equal(seen.over,0,`no flake over a group's header row (${width}, ${theme})`);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok: holiday flakes fall over the empty part of the screen, not behind a closed list');
