import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A connection card's Work or personal menu (Details) lists what the Machine offers (names.scope_choices): each company,
// Personal, and Work, another company…. Sources with a personal boundary of their own kind (personal:whatsapp,
// personal:obsidian) read Personal there and are no choices; a family member's calendar keeps its own only on its own
// card. SHOTS=<folder> saves the menu at 1440x900 and 390x844, unfolded as a list so its options show.
const dashboard=await dashboardPage();
const now=new Date().toISOString(),works=[['work:Acme','Work · Acme'],['work:Globex','Work · Globex']];
const card=(id,service,group,title,boundary,extra={})=>({id,service,group,boundary,card_title:title,card_subtitle:'Personal',last_success:now,total:12,
 scope_options:[...works,['personal:me','Personal']],scope_current:'personal:me',...extra});
const connectors=[
 card('obsidian','obsidian','docs','Notes vault','personal:obsidian',{display_name:'Notes vault'}),
 card('robin-cal','calendar','calendar','Robin’s calendar','personal:Robin',{card_subtitle:'Personal · Robin',
  scope_options:[...works,['personal:me','Personal'],['personal:Robin','Personal · Robin']],scope_current:'personal:Robin'}),
 card('acme-gmail','gmail','mail','sam@acme.example','work:Acme',{card_subtitle:'Work · Acme',scope_current:'work:Acme'}),
 {id:'gateway',service:'gateway',group:'health',boundary:'owner:system',card_title:'Machine health',last_success:now}];
const IMAGES={'.png':'image/png','.svg':'image/svg+xml','.webp':'image/webp','.ico':'image/x-icon'};
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const kind=IMAGES[/\.\w+$/.exec(url.pathname)?.[0]];  // the logos and icons as the Machine serves them (machine/config.py), from the repository
 if(kind&&/^\/brand\/[\w./-]+$/.test(url.pathname)&&!url.pathname.includes('..')){
  const file=url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname.replace(/^\/brand\/logos\//,'/dashboard/logos/');
  try{const body=await readFile(new URL('..'+file,import.meta.url));res.setHeader('Content-Type',kind);res.end(body)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors,review_runs:[],
  work_labels:{'work:Acme':'Work · Acme','work:Globex':'Work · Globex'}}));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const options=sel=>sel.evaluate(s=>[...s.options].map(o=>[o.value,o.textContent,o.selected]));
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,tag] of shots?[[390,844,'phone'],[1440,900,'desktop']]:[[390,844,'phone']]){
  const mobile=width<600,context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US'}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const open=async(pane,id)=>{await page.goto('about:blank');await page.goto(`http://127.0.0.1:${server.address().port}/#connections=${pane}`);
   const card=page.locator(`#connectors article[data-conn="${id}"]`);await card.locator('[data-conn-open]').click();
   await page.locator(`#sync-details-${id}`).evaluate(d=>{d.open=true})};
  await open('docs','obsidian');
  const sel=page.locator('#connectors select[data-scope="obsidian"]');await sel.waitFor();
  assert.deepEqual(await options(sel),[['work:Acme','Work · Acme',false],['work:Globex','Work · Globex',false],['personal:me','Personal',true],['','Work, another company…',false]],tag);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),tag+': nothing runs off the side');
  if(shots){await sel.evaluate(s=>s.scrollIntoView({block:'center'}));
   await page.waitForFunction(()=>[...document.images].filter(i=>i.offsetParent).every(i=>i.complete&&i.naturalWidth));
   await page.screenshot({path:`${shots}/scope-picker-${tag}-closed.png`});
   await sel.evaluate(s=>{s.size=s.options.length});await page.screenshot({path:`${shots}/scope-picker-${tag}.png`})}
  await open('calendar','robin-cal');
  const own=page.locator('#connectors select[data-scope="robin-cal"]');await own.waitFor();
  assert.deepEqual((await options(own)).map(o=>o[1]),['Work · Acme','Work · Globex','Personal','Personal · Robin','Work, another company…'],tag);
  assert.equal(await own.evaluate(s=>s.selectedOptions[0].textContent),'Personal · Robin');
  if(shots){await own.evaluate(s=>{s.scrollIntoView({block:'center'});s.size=s.options.length});await page.screenshot({path:`${shots}/scope-picker-${tag}-family.png`})}
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
