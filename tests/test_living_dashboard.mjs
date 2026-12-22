import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Pages (living_pages): its own sidebar item, an empty list with New page, and each block kind drawn on a phone and a
// computer, light and dark, from mocked answers. Off: no sidebar item and nothing drawn.
const dashboard=await dashboardPage();
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const brand={'/brand/avatar.png':'app-icon-192.png','/brand/avatar-blink.png':'avatar-blink.png','/brand/favicon-32.png':'app-icon-192.png','/brand/thinking.webp':'thinking.webp'};
const fixture=JSON.parse(await readFile(new URL('../sandbox/fixture.json',import.meta.url)));
const at=new Date(Date.now()-42*60000).toISOString(),src=fixture.events.find(e=>e.key==='story:pricing:2');
const block=(type,title,rows,extra={})=>({type,title,key:type,rows,sources:[1],updated:at,...extra});
const examples=[
 ['comparison','Landscape architects',[
 block('comparison','Quotes',[['Fee','$3,200','$3,850','$4,100'],['Site visits','2 included','4 included','3 included'],['First plan','May 8','May 16','May 12'],['Planting plan','Separate','Included','Included']],{columns:['Scope','Oak Studio','Fern Works','Birch & Co']}),
 block('text','What sets them apart',[['Oak can start a week earlier. Fern includes the planting plan and two more visits.']]),
 block('timeline','Appointments',[['May 2','Site visit with Oak Studio'],['May 6','Call with Fern Works']]),
 block('checklist','Before choosing',[['Confirm the planting budget'],['Ask Birch & Co for references']],{checked:[0],pinned:true})]],
 ['project',fixture.projects[0],[
 block('metrics','Progress',[['Done','7 of 12'],['Open decisions','2'],['Days left','18']]),
 block('timeline','Milestones',[['Now','25 seats with onboarding'],['Month end','Decision expected'],['Next fall','Potential expansion to 40 seats']]),
 block('table','Decisions',[['Annual rate','€29 per seat'],['Onboarding','Included']],{columns:['Decision','Outcome'],refs:['project:1','event:1']}),
 block('links','Outstanding work',[[fixture.projects[0]],['Reply with annual pricing'],['Northwind Analytics']],{refs:['project:1','todo:123','org:northwind']})]],
 ['metrics','AI visibility',[
 block('metrics','This month',[['Mentions','128'],['Share of answers','32%'],['Citations','47']]),
 block('line','Share of answers (%)',[['Jan','12'],['Feb','21'],['Mar','18'],['Apr','32']]),
 block('bar','Citations by source',[['Guides','24'],['Reviews','15'],['Partners','8']]),
 block('checklist','Outreach',[['Ask the two partner directories to update their listings'],['Send the comparison guide to the review sites']])]]
].map(([key,name,blocks],i)=>({id:'note:'+(i+1),kind:'living',key,name,blocks,updated_at:at,statuses:{123:'prepared'},
 sources:{1:{id:1,kind:'gmail.message',title:['Garden design proposals',src.title,'April visibility report'][i]}}}));
// By day for a month, and pages that wait for their source: one line and the one thing to do
const month=Array.from({length:30},(_,i)=>[new Date(Date.UTC(2026,9,17+i)).toISOString().slice(0,10),(18+6*Math.sin(i/4)-i/6).toFixed(1)]);
const numbers={id:'note:4',kind:'living',key:'numbers',name:'Larkspur AI visibility',updated_at:at,statuses:{},sources:{1:{id:1,kind:'rankshift.trend',title:'Larkspur AI visibility, 2026-11-15'}},blocks:[
 block('metrics','Now',[['Visibility',month[29][1]+'%'],['Share of voice','3.1%'],['Citation rate','12.3%'],['Mentions','25']],{moved:[[-11,30],[0.4,7],[0,7],null]}),
 block('line','Visibility, last 30 days (%)',month),
 block('table','Against competitors',[['Harbor Desk','68.2%'],['Finch CRM','41.0%'],['Larkspur','16.5%'],['Tidewell','9.8%']],{columns:['Brand','Average visibility'],own:2}),
 block('table','Failed payments',[['Oak Studio','2026-11-15'],['https://oak.example/2026-11-15/invoice','Since 2026-11-14.']],{key:'dates',columns:['Customer','Date']}),
 block('table','Most cited sources',[['reviews.example','1,246'],['guides.example','812'],['forum.example','377']],{key:'cited',columns:['Site','Answers']})]};
const waits=[['connect','rankshift','Rankshift','Connect Rankshift to see this.','Connect Rankshift'],['reading','rankshift','Rankshift','Rankshift is still reading. This page fills in when it’s done.',null],
 ['stuck','rankshift','Rankshift','Rankshift can’t be read right now. This page fills in when it’s back.','Open Connections'],['nothing',null,null,'Nothing about this yet. This page fills in when something comes in.','Open Connections']
].map(([state,service,name,line,button],i)=>({line,button,page:{id:'note:'+(5+i),kind:'living',name:'AI visibility',updated_at:at,statuses:{},sources:{},blocks:[],wait:{state,service,name}}}));
let enabled=false,pages=[],posts=[];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({living_pages:enabled,suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){let raw='';for await(const chunk of req)raw+=chunk;const p=JSON.parse(raw);if(p.action!=='todo_ready')posts.push(p);
  if(p.args.op==='create')pages=examples;
  res.end(JSON.stringify(p.args.op==='list'?{items:pages.map(x=>({id:x.id,name:x.name,updated_at:x.updated_at})),offer:null}:{id:'note:1'}));return}
 if(url.pathname==='/api/graph'&&url.searchParams.has('node')){res.end(JSON.stringify([...examples,numbers,...waits.map(w=>w.page)].find(x=>x.id===url.searchParams.get('node'))));return}
 if(brand[url.pathname]){res.setHeader('Content-Type',url.pathname.endsWith('.webp')?'image/webp':'image/png');res.end(await readFile(new URL('../brand/'+brand[url.pathname],import.meta.url)));return}  // as machine/config.py serves it
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
// Fonts, pictures and transitions done: what a screenshot shows has settled
const still=page=>page.waitForFunction(()=>[...document.images].every(i=>i.complete)&&document.getAnimations().every(a=>a.playState!=='running'));
const ready=async page=>{await page.evaluate(()=>document.fonts.ready);await still(page)};
// Where text ink starts and ends: a range around the element's text, not its box (padding, hover tint)
const ink=(page,sel)=>page.evaluate(sel=>{const g=document.createRange();g.selectNodeContents(document.querySelector(sel));const b=g.getBoundingClientRect();return [Math.round(b.left),Math.round(b.right)]},sel);
const edge=(page,sel)=>page.evaluate(sel=>Math.round(document.querySelector(sel).getBoundingClientRect().right),sel);
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark'])for(const [width,height] of [[390,844],[1440,900]]){const mobile=width<600,tag=`${width}-${scheme}`,lines={};
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-GB',colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(width+': '+e.message));
  page.setDefaultTimeout(8000);
  // off: no Pages in the sidebar
  enabled=false;pages=[];posts=[];await page.goto(base+'#pages');await page.locator('#suggestions').waitFor();await page.waitForFunction(()=>typeof state==='object'&&state!==null);
  assert.equal(await page.locator('#tab-pages').isHidden(),true);
  assert.equal(await page.locator('#pages').isHidden(),true);
  assert.equal(posts.length,0);
  // on, nothing yet: the sidebar item and the empty list with New page
  enabled=true;await page.reload();await page.locator('.lp-empty [data-lp-new]').waitFor();
  await page.locator('#tab-pages').waitFor({state:mobile?'attached':'visible'});
  assert.equal(await page.locator('#tab-pages').getAttribute('hidden'),null);
  assert.equal(await page.locator('#tab-pages').getAttribute('aria-current'),'page');
  assert.equal(await page.locator('#page-head .page-title').textContent(),'Pages');
  await ready(page);if(shots)await page.screenshot({path:`${shots}/empty-${tag}.png`});
  if(mobile){await page.locator('#drawer-open').click();await page.locator('#tab-pages').waitFor({state:'visible'});await still(page);
   if(shots)await page.screenshot({path:`${shots}/menu-${tag}.png`});await page.keyboard.press('Escape');await page.locator('#tab-pages').waitFor({state:'hidden'});await still(page)}
  // New page: the request in the owner's words, then the page it made
  await page.locator('.lp-empty [data-lp-new]').click();
  await page.locator('[data-lp-create] textarea').fill('Vergelijk de offertes van de tuinarchitecten');
  await ready(page);if(shots)await page.screenshot({path:`${shots}/new-${tag}.png`});
  await page.locator('[data-lp-create] button.primary').click();
  await page.waitForURL(/#pages\/1$/);
  assert.equal(posts.findLast(p=>p.args.op==='create').args.request,'Vergelijk de offertes van de tuinarchitecten');
  for(const x of examples){
   if(x!==examples[0])await page.goto(base+'#pages/'+x.id.slice(5));
   await page.locator('#page-head .page-title').filter({hasText:x.name}).waitFor();
   await page.locator('.lp-block').first().waitFor();
   for(const b of x.blocks)assert.ok(await page.locator('.lp-'+b.type+' .note-src').count()>=1,b.type);
   if(x.key==='metrics')assert.equal(await page.locator('.lp-page svg circle,.lp-page svg rect').count(),7);
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   if(x.key==='metrics'){// each label sits under its point
    const off=await page.evaluate(()=>{const c=[...document.querySelectorAll('.lp-chart circle')].map(e=>e.getBoundingClientRect()),s=[...document.querySelector('.lp-chart+.lp-scale').children].map(e=>e.getBoundingClientRect());
     return Math.max(...c.map((r,i)=>Math.abs(r.left+r.width/2-(s[i].left+s[i].width/2))))});
    assert.ok(off<=1,`a label is ${off}px off its point`);
    // the value, with the title's unit, stands apart from its label, so "Apr 32" can't read as a date
    assert.deepEqual(await page.locator('.lp-line .lp-scale span').first().evaluate(e=>[e.querySelector('b').textContent,e.lastChild.textContent]),['12%','Jan']);
    assert.equal(await page.locator('.lp-bar .lp-scale b').first().textContent(),'24')}
   await page.evaluate(()=>scrollTo(0,0));await ready(page);if(shots)await page.screenshot({path:`${shots}/${x.key}-${tag}.png`,fullPage:true});
   if(x.key==='comparison'){
    // a block's title and the list's names start on one line; Add to-do's text ends on Edit's edge
    lines.title=(await ink(page,'.lp-block h3'))[0];lines.edge=await edge(page,'.lp-block [data-lp-edit]');
    assert.equal((await ink(page,'.lp-check [data-lp-todo]'))[1],lines.edge);
    await page.locator('[data-lp-edit]').first().click();
    await page.locator('[name=cell]').nth(1).fill('$4,000');
    await page.locator('[data-lp-save] button').first().click();
    await page.locator('[data-lp-save]').waitFor({state:'detached'});
    assert.equal(posts.findLast(p=>p.args.op==='edit').args.rows[0][1],'$4,000')
    // Cancel puts a list block back as it was (rows render as one piece of html)
    await page.locator('.lp-checklist [data-lp-edit]').first().click();
    await page.locator('.lp-checklist [data-lp-cancel]').first().click();
    await page.locator('.lp-checklist .lp-check').first().waitFor();
    assert.ok(await page.locator('.lp-checklist [data-lp-edit]').first().isVisible())}}
  // a month of numbers: its line has a dot and a day at its ends only
  await page.goto(base+'#pages/4');await page.locator('#page-head .page-title').filter({hasText:numbers.name}).waitFor();
  assert.equal(await page.locator('.lp-line circle').count(),2);
  assert.deepEqual(await page.locator('.lp-line .lp-scale span').evaluateAll(l=>l.map(e=>e.querySelector('b').textContent)),[month[0][1]+'%',month[29][1]+'%']);
  // no ISO date anywhere but in a link: the owner's own short date, in source names and tables too
  const seen=await page.locator('.lp-page').innerText();
  assert.equal(seen.replace('/2026-11-15/','').match(/\d{4}-\d\d-\d\d/),null);assert.ok(seen.includes('AI visibility, Nov 15')&&seen.includes('Since Nov 14.'),seen);
  assert.deepEqual(await page.locator('.lp-metrics .lp-body small').allTextContents(),['down 11 in 30 days','up 0.4 in 7 days','no change in 7 days']);
  assert.ok(await page.locator('.lp-own td').first().evaluate(e=>e.textContent==='Larkspur'&&+getComputedStyle(e).fontWeight>=600));
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await ready(page);if(shots)await page.screenshot({path:`${shots}/numbers-${tag}.png`,fullPage:true});
  // no content yet: what it waits for and one button at most, never "Last refreshed"
  for(const w of waits){
   await page.goto(base+'#pages/'+w.page.id.slice(5));await page.locator('.lp-empty').filter({hasText:w.line}).waitFor();
   assert.deepEqual(await page.locator('.lp-empty button').allTextContents(),w.button?[w.button]:[]);
   assert.equal(await page.locator('#page-head .page-sub').count(),0);assert.equal(await page.locator('.lp-block').count(),0);
   await ready(page);if(shots)await page.screenshot({path:`${shots}/wait-${w.page.wait.state}-${tag}.png`})}
  // the list, with the sidebar's Pages back to it
  await page.goto(base+'#pages');await page.locator('.lp-list a').first().waitFor();
  assert.equal(await page.locator('.lp-list a').count(),3);
  assert.equal((await ink(page,'.lp-list a span'))[0],lines.title);assert.equal((await ink(page,'.lp-list a small'))[1],lines.edge);
  await ready(page);if(shots)await page.screenshot({path:`${shots}/list-${tag}.png`});
  // the phone's + menu offers New page first on Pages, and it opens the request form
  if(mobile){await page.locator('#new-card-top').click();const first=page.locator('#new-menu [data-new-what]').first();
   assert.equal(await first.getAttribute('data-new-what'),'page');await first.click();await page.locator('[data-lp-create]').waitFor();
   assert.equal(await page.evaluate(()=>document.activeElement?.id),'lp-request')}
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
