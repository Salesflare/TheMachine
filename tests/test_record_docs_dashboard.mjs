import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Documents on a record's page (doc_links.for_record): a person's, an organization's and a project's page list their
// exchanged documents (who shared it and when; without a name, the subject it came in) and their kept ones (when it was
// last edited; on a phone the time alone), newest first, each a link that opens in a new tab; a long title stays on one line; no docs, no section. At 390, 1440 and 2560 nothing is wider than the screen. SHOTS=<folder>
// saves each page, light and dark, and a 3x crop of the section. A fixture server: nothing reaches a real Machine.
const dashboard=await dashboardPage();
const NOW=new Date(new Date().toISOString().slice(0,11)+'12:00:00Z'); // noon: two hours ago is today, also when it runs just after midnight
const day=n=>new Date(NOW-n*864e5).toISOString();
const docs=[{id:5,title:'Pilot plan',at:day(0.1),url:'https://docs.google.com/document/d/abc/edit',source:'google_doc_page'},
 {id:6,title:'Rollout checklist for the second site, with the open questions from the kickoff call',at:day(3),url:'https://docs.google.com/document/d/def/edit',source:'google_doc_page'},
 {id:7,title:'Budget',at:day(40),url:null,source:'word_page'}];
const link=n=>'https://docs.google.com/document/d/'+n+'/edit';
const full=[{id:21,title:'Pilot plan',at:day(0.1),url:link(1),source:'google_doc_page',by:'Ann Example'},{id:22,title:null,in:'Q1 renewal',at:day(1),url:link(2),source:'sheet_file',by:'Ann Example'},
 {id:23,title:'Offer 2027 signed.pdf',at:day(2),url:null,source:'pdf_file',by:''},{id:24,title:'Booth sketches for the spring fair, with the changes from the second round',at:day(3),url:link(3),source:'figma',by:'Alexandrina Example'},
 {id:25,title:'First call',at:day(5),url:null,source:'obsidian'},{id:26,title:'Launch plan',at:day(6),url:link(4),source:'notion',by:'Ann Example'},{id:27,title:'Kickoff',at:day(9),url:link(5),source:'slides_file',by:''},
 {id:28,title:'Budget.xlsx',at:day(20),url:null,source:'sheet_file',by:'Ann Example'},{id:29,title:'Contract.docx',at:day(33),url:null,source:'word_page',by:'Ann Example'},
 {id:30,title:'Price list.pdf',at:day(50),url:link(6),source:'dropbox',by:'Ann Example'},{id:31,title:'Agenda',at:'',url:link(7),source:'google_doc_page',by:'Ann Example'},{id:32,title:null,in:'#pilot',at:day(400),url:link(8),source:'googledrive',by:null}];
const person={id:'email:ann@client.example',kind:'person',name:'Ann Example',strength:2,last_at:day(1),signals:4,ids:['ann@client.example'],side:'work',
 edited:[],emails:[{value:'ann@client.example',by:'messages'}],phones:[],profile:{title:'Head of operations'},links:[],recent:[],around:[],open:{},documents:docs};
const org={id:'org:client.example',kind:'org',name:'Client Co',domain:'client.example',strength:1,last_at:day(1),signals:1,profile:{},links:[],recent:[],around:[],open:{},
 people_roles:[],projects:[{id:'project:1',name:'Pilot',board:null,stage:null,open:true}],documents:docs.slice(0,2)};
const project={id:'project:1',kind:'project',name:'Pilot',strength:1,last_at:day(2),signals:3,state:'active',ids:[],links:[],recent:[],around:[],open:{},documents:docs};
const busy={...person,id:'email:kim@client.example',name:'Kim Lane',documents:full};
const bare={...person,id:'email:lee@client.example',name:'Lee Park',documents:[]};
const near={...project,id:'project:2',name:'Kitchen',documents:[docs[0],{id:41,title:'Cabinets and next steps',at:day(2),url:link(9),source:'notion',why:{near:3,names:['Ann Example','Kim Lane']}},{id:42,title:'Measures',at:day(3),url:link(10),source:'notion',why:{near:3,names:[],beside:'Kitchen',by:'folder'}}]},posts=[];
const nodes={[person.id]:person,[near.id]:near,[org.id]:org,[project.id]:project,[bare.id]:bare,[busy.id]:busy};
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const logo=/^\/brand\/logos\/mono\/([a-z_]+\.svg)$/.exec(url.pathname);  // the source marks, from dashboard/logos/mono
 if(logo){res.setHeader('Content-Type','image/svg+xml');try{res.end(await readFile(new URL('../dashboard/logos/mono/'+logo[1],import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){const n=url.searchParams.get('node');res.end(JSON.stringify(n?nodes[n]||{}:{projects:[],people:[person],quiet:[],new:[],orgs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const q=JSON.parse(body);if(q.action==='doc_off')posts.push(q.args);res.end('{}');return}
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
  await context.clock.setFixedTime(NOW);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  for(const [name,node,count] of [['person',person.id,3],['org',org.id,2],['project',project.id,3],['full',busy.id,12]]){
   await page.goto(base+'#graph/'+encodeURIComponent(node));
   const section=page.locator('#people-view .record-docs');await section.waitFor();
   assert.equal(await section.locator('h4').textContent(),'Documents');
   assert.equal(await section.locator('li').count(),count);
   const first=section.locator('li a').first();
   assert.equal(await first.textContent(),'Pilot plan');
   assert.equal(await first.getAttribute('target'),'_blank');
   assert.equal(await first.getAttribute('rel'),'noreferrer');
   if(name!=='full')assert.match(await section.locator('li small').first().innerText(),mobile?/^2 hours/:/^edited /);
   else{const said=await section.locator('li').evaluateAll(l=>l.map(x=>[x.querySelector('a,button').textContent,x.querySelector('small').innerText]));
    assert.match(said[0][1],/^Ann · /);assert.equal(said[1][0],'In: Q1 renewal');assert.match(said[2][1],/^sent /);assert.match(said[4][1],mobile?/^5 days/:/^edited /);assert.equal(said[10][1],'Ann');assert.doesNotMatch(said[11][1],/·|null/);
    assert.equal(await section.locator('li button[data-quote-event="23"]').count(),1)}
   if(count===3)assert.equal(await section.locator('li').nth(2).locator('button[data-quote-event="7"]').count(),1);  // no link to give: it opens here
   // each row starts with its source's mono icon, centered on its title's line, the title just after it
   for(const li of await section.locator('li').all()){const g=await li.evaluate(l=>{const i=l.querySelector(':scope>.via-ico'),t=l.querySelector(':scope>a,:scope>button');if(!i||!t)return null;
     const a=i.getBoundingClientRect(),b=t.getBoundingClientRect();return {mid:Math.abs((a.top+a.bottom)/2-(b.top+b.bottom)/2),gap:b.left-a.right,w:a.width,mask:getComputedStyle(i).maskImage||getComputedStyle(i).webkitMaskImage}});
    assert.ok(g,`${width} ${name}: an icon and a title`);assert.ok(g.mid<=1.5,`${width} ${name}: icon off its title's line by ${g.mid}px`);
    assert.ok(g.gap>=6&&g.gap<=10,`${width} ${name}: icon gap ${g.gap}`);assert.equal(g.w,14);assert.match(g.mask,/url\(/)}
   const long=section.locator('li').nth(name==='full'?3:1).locator('a');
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
  // On a project by meaning only: why, and off in one press, with Undo
  await page.goto(base+'#graph/'+encodeURIComponent(near.id));const guessed=page.locator('#people-view .record-docs li',{hasText:'Cabinets'}),whyLine=guessed.locator('.doc-why');await whyLine.waitFor();
  assert.match(await whyLine.innerText(),/^Similar to 3 messages on this project, and mentions Ann Example and Kim Lane · Take off$/);
  assert.match(await page.locator('#people-view .record-docs li',{hasText:'Measures'}).locator('.doc-why').innerText(),/^In the same folder as “Kitchen” · Take off$/);
  const put=await guessed.evaluate(l=>{const a=l.querySelector('a,button.inline-node').getBoundingClientRect(),w=l.querySelector('.doc-why'),r=document.createRange();r.selectNodeContents(w);const b=r.getBoundingClientRect();return {left:b.left-a.left,gap:b.top-a.bottom}});
  assert.ok(Math.abs(put.left)<=1&&put.gap>=0&&put.gap<=6,`${width}: the reason under its title ${JSON.stringify(put)}`);
  if(shots)await page.locator('#people-view .record-docs').screenshot({path:`${shots}/near-${width}-${colorScheme}.png`});
  posts.length=0;await whyLine.getByRole('button',{name:'Take off'}).click();const undo=page.locator('#toast button',{hasText:'Undo'});await undo.waitFor();await undo.click();
  await settled(()=>posts.length>=2,true,'both presses arrive');
  assert.deepEqual(posts,[{node_id:near.id,event_id:41},{node_id:near.id,event_id:41,back:true}]);
  // An attachment opens the message it came in
  if(width===1440){await page.goto(base+'#graph/'+encodeURIComponent(busy.id));const file=page.locator('#people-view .record-docs button[data-quote-event="23"]');await file.waitFor();
   const asked=page.waitForRequest(r=>/\/api\/.*\b23\b/.test(r.url())||/\b23\b/.test(r.postData()||''),{timeout:10000});await file.click();await asked}
  // No docs, no section
  await page.goto(base+'#graph/'+encodeURIComponent(bare.id));await page.locator('#people-view .person-page').waitFor();
  assert.equal(await page.locator('#people-view .record-docs').count(),0);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('record docs dashboard ok');
