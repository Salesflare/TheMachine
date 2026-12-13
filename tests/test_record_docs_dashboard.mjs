import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Documents on a record's page (doc_links.for_record): a person's, an organization's and a project's page list their
// docs under Documents, newest first, each a link that opens in a new tab with when it was last edited; a long title
// stays on one line; no docs, no section. At 390, 1440 and 2560 nothing is wider than the screen. SHOTS=<folder>
// saves each page, light and dark, and a 3x crop of the section. A fixture server: nothing reaches a real Machine.
const dashboard=await dashboardPage();
const day=n=>new Date(Date.now()-n*864e5).toISOString();
const docs=[{id:5,title:'Pilot plan',at:day(0.1),url:'https://docs.google.com/document/d/abc/edit',source:'google_doc_page'},
 {id:6,title:'Rollout checklist for the second site, with the open questions from the kickoff call',at:day(3),url:'https://docs.google.com/document/d/def/edit',source:'google_doc_page'},
 {id:7,title:'Budget',at:day(40),url:null,source:'word_page'}];
const person={id:'email:ann@client.example',kind:'person',name:'Ann Example',strength:2,last_at:day(1),signals:4,ids:['ann@client.example'],side:'work',
 edited:[],emails:[{value:'ann@client.example',by:'messages'}],phones:[],profile:{title:'Head of operations'},links:[],recent:[],around:[],open:{},documents:docs};
const org={id:'org:client.example',kind:'org',name:'Client Co',domain:'client.example',strength:1,last_at:day(1),signals:1,profile:{},links:[],recent:[],around:[],open:{},
 people_roles:[],projects:[{id:'project:1',name:'Pilot',board:null,stage:null,open:true}],documents:docs.slice(0,2)};
const project={id:'project:1',kind:'project',name:'Pilot',strength:1,last_at:day(2),signals:3,state:'active',ids:[],links:[],recent:[],around:[],open:{},documents:docs};
const bare={...person,id:'email:lee@client.example',name:'Lee Park',documents:[]};
const nodes={[person.id]:person,[org.id]:org,[project.id]:project,[bare.id]:bare};
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const logo=/^\/brand\/logos\/mono\/([a-z_]+\.svg)$/.exec(url.pathname);  // the source marks, from dashboard/logos/mono
 if(logo){res.setHeader('Content-Type','image/svg+xml');try{res.end(await readFile(new URL('../dashboard/logos/mono/'+logo[1],import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){const n=url.searchParams.get('node');res.end(JSON.stringify(n?nodes[n]||{}:{projects:[],people:[person],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[390,844],[1440,900],[2560,1440]])for(const colorScheme of shots?['light','dark']:['light']){const mobile=width<600;
  const context=await browser.newContext({viewport:{width,height},colorScheme,isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'UTC'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  for(const [name,node,count] of [['person',person.id,3],['org',org.id,2],['project',project.id,3]]){
   await page.goto(base+'#graph/'+encodeURIComponent(node));
   const section=page.locator('#people-view .record-docs');await section.waitFor();
   assert.equal(await section.locator('h4').textContent(),'Documents');
   assert.equal(await section.locator('li').count(),count);
   const first=section.locator('li a').first();
   assert.equal(await first.textContent(),'Pilot plan');
   assert.equal(await first.getAttribute('target'),'_blank');
   assert.equal(await first.getAttribute('rel'),'noreferrer');
   assert.match(await section.locator('li small').first().textContent(),/^edited /);
   if(count===3)assert.equal(await section.locator('li').nth(2).locator('a').count(),0);  // no link to give: the title alone
   // each row starts with its source's mono icon, centered on its title's line, the title just after it
   for(const li of await section.locator('li').all()){const g=await li.evaluate(l=>{const i=l.querySelector(':scope>.via-ico'),t=l.querySelector(':scope>a,:scope>span');if(!i||!t)return null;
     const a=i.getBoundingClientRect(),b=t.getBoundingClientRect();return {mid:Math.abs((a.top+a.bottom)/2-(b.top+b.bottom)/2),gap:b.left-a.right,w:a.width,mask:getComputedStyle(i).maskImage||getComputedStyle(i).webkitMaskImage}});
    assert.ok(g,`${width} ${name}: an icon and a title`);assert.ok(g.mid<=1.5,`${width} ${name}: icon off its title's line by ${g.mid}px`);
    assert.ok(g.gap>=6&&g.gap<=10,`${width} ${name}: icon gap ${g.gap}`);assert.equal(g.w,14);assert.match(g.mask,/url\(/)}
   const long=section.locator('li').nth(1).locator('a');
   const box=await long.evaluate(a=>({h:a.getBoundingClientRect().height,lh:parseFloat(getComputedStyle(a).lineHeight)||20,over:a.scrollWidth>a.clientWidth}));
   assert.ok(box.h<box.lh*1.6,`${width} ${name}: the long title stays on one line`);
   const wide=await page.evaluate(()=>({page:document.documentElement.scrollWidth,vw:innerWidth}));
   assert.ok(wide.page<=wide.vw,`${width} ${name}: wider than the screen ${JSON.stringify(wide)}`);
   if(shots){await section.scrollIntoViewIfNeeded();
    await page.screenshot({path:`${shots}/${name}-${width}-${colorScheme}.png`});
    const crop=await context.browser().newContext({viewport:{width,height},colorScheme,deviceScaleFactor:3,isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'UTC'});
    await crop.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
    const p3=await crop.newPage();await p3.goto(base+'#graph/'+encodeURIComponent(node));const s3=p3.locator('#people-view .record-docs');await s3.waitFor();
    await s3.scrollIntoViewIfNeeded();await s3.screenshot({path:`${shots}/${name}-${width}-${colorScheme}-3x.png`});await crop.close()}}
  // No docs, no section
  await page.goto(base+'#graph/'+encodeURIComponent(bare.id));await page.locator('#people-view .person-page').waitFor();
  assert.equal(await page.locator('#people-view .record-docs').count(),0);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('record docs dashboard ok');
