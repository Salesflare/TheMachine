import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage();
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const brand={'/brand/avatar.png':'app-icon-192.png','/brand/avatar-blink.png':'avatar-blink.png','/brand/favicon-32.png':'app-icon-192.png'};
const fixture=JSON.parse(await readFile(new URL('../sandbox/fixture.json',import.meta.url)));
const at=new Date().toISOString(),src=fixture.events.find(e=>e.key==='story:pricing:2');
const block=(type,title,rows,extra={})=>({type,title,key:type,rows,sources:[1],updated:at,...extra});
const examples=[
 ['comparison','Landscape architects',[
 block('comparison','Design proposals',[['Fee','$3,200','$3,850'],['Visits','2 included','4 included'],['First plan','May 8','May 16'],['Planting','Separate','Included']],{columns:['Scope','Oak Studio','Fern Works']}),
 block('text','What sets them apart',[['Oak can start a week earlier. Fern includes the planting plan and two more visits.']]),
 block('checklist','Before choosing',[['Confirm the planting budget'],['Schedule a site visit']],{checked:[0],pinned:true})]],
 ['project',fixture.projects[0],[
 block('heading','Current phase',[['Annual pricing under review']]),
 block('timeline','Milestones',[['Now','25 seats with onboarding'],['Month end','Decision expected'],['Next fall','Potential expansion to 40 seats']]),
 block('table','Workstreams',[['Annual rate','€29 per seat'],['Onboarding','Included']],{columns:['Work','Status'],refs:['project:1','event:1']}),
 block('links','Related work',[[fixture.projects[0]],['Reply with annual pricing'],['Northwind Analytics']],{refs:['project:1','todo:123','org:northwind']})]],
 ['metrics','AI visibility',[
 block('metrics','This month',[['Mentions','128'],['Share','32%'],['Citations','47']]),
 block('line','Share of answers (%)',[['Jan','12'],['Feb','21'],['Mar','18'],['Apr','32']]),
 block('bar','Citations by source',[['Guides','24'],['Reviews','15'],['Partners','8']]),
 block('text','Outreach',[['Ask the two partner directories to update their listings.']])]]
].map(([key,name,blocks],i)=>({id:'note:'+(i+1),kind:'living',key,name,blocks,updated_at:at,statuses:{123:'prepared'},
 sources:{1:{id:1,kind:'gmail.message',title:[ 'Garden design proposals',src.title,'April visibility report'][i]}}}));
let enabled=false,posts=[];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({living_pages:enabled,suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){let raw='';for await(const chunk of req)raw+=chunk;posts.push(JSON.parse(raw));res.end(JSON.stringify({items:examples,id:'note:1'}));return}
 if(url.pathname==='/api/graph'&&url.searchParams.has('node')){res.end(JSON.stringify(examples.find(x=>x.id===url.searchParams.get('node'))));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify({list_counts:{people:0,quiet:0,new:0,orgs:0,warmup:0,projects:0,projects_done:0},counts:{person:0,org:0,project:0},boards:[],board_suggestions:[]}));return}
 if(url.pathname==='/api/graph/list'){res.end(JSON.stringify({items:[],next:null,total:0}));return}
 if(brand[url.pathname]){res.setHeader('Content-Type','image/png');res.end(await readFile(new URL('../brand/'+brand[url.pathname],import.meta.url)));return}  // as machine/config.py serves it
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark'])for(const [width,height] of [[390,844],[1280,800],[1440,900],[1440,700]]){const mobile=width<600;
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-GB',colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(width+': '+e.message));
  page.setDefaultTimeout(8000);
  enabled=false;await page.goto(base+'#graph=projects');await page.locator('[data-graph-panel="projects"]').waitFor();
  assert.equal(await page.locator('[data-lp-new]').count(),0);
  if(shots)await page.screenshot({path:`${shots}/before-${width}-${height}-${scheme}.png`});
  enabled=true;await page.reload();await page.locator('[data-lp-new]').click();
  await page.locator('[data-lp-create] textarea').fill('Compare landscape architects');
  await page.evaluate(()=>document.fonts.ready);
  await page.locator('[data-lp-create] button').click();
  for(const x of examples){
   if(x!==examples[0])await page.goto(base+'#graph/'+x.id);
   await page.locator('.lp h2').filter({hasText:x.name}).waitFor();
   for(const b of x.blocks)assert.equal(await page.locator('.lp-'+b.type+' .note-src').count(),1);
   if(x.key==='metrics')assert.equal(await page.locator('.lp svg circle,.lp svg rect').count(),7);
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   await page.evaluate(()=>document.fonts.ready);
   if(shots)await page.screenshot({path:`${shots}/${x.key}-${width}-${height}-${scheme}.png`,fullPage:true});
   if(x.key==='comparison'){
    await page.locator('[data-lp-edit]').first().click();
    await page.locator('[name=cell]').nth(1).fill('$4,000');
    await page.locator('[data-lp-save] button').first().click();
    await page.locator('[data-lp-save]').waitFor({state:'detached'});
    assert.equal(posts.findLast(p=>p.args.op==='edit').args.rows[0][1],'$4,000')}}
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
