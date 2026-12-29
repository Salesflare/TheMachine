import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir,readFile} from 'node:fs/promises';
import {join,basename} from 'node:path';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Inbox Cleanup (todos-inbox-cleanup.js, machine/routines/inbox_cleanup.py): one to-do for every mailbox, grouped by what
// happens to the mail, Keep on a row, a mail read under its row, one press for all, and Undo. Its routine has a switch
// per function, and says where a mailbox can't do it. Made-up mail and a stand-in Machine.
//   SHOTS=<folder> also saves each step at 390 and 1440, light and dark.
const SHOTS=process.env.SHOTS;if(SHOTS)await mkdir(SHOTS,{recursive:true});
const dashboard=await dashboardPage();
const now=new Date().toISOString(),posts=[];
const row=(n,fn,from,title,why,more={})=>({n,fn,from,address:`news@${from.toLowerCase().replace(/\W/g,'')}.example`,title,why,event:100+n,count:1,state:'open',area:n%3?'work':'personal',pick:'go',plan:'one_click',...more});
const items=()=>[
 row(0,'spam','Prize Desk','You have been selected','Promises a prize for your bank details',{plan:'spam'}),
 row(1,'spam','Lead Lists','50,000 verified buyers','Cold sales pitch',{plan:'spam'}),
 row(2,'newsletters','Brightpath Weekly','This week in gardening','Never opened, 12 this month'),
 row(3,'newsletters','Fieldkit Team','New tents are in','Never opened, 8 this month'),
 row(4,'newsletters','Parcelly Deals','48 hours only','Never opened, 21 this month'),
 row(5,'newsletters','Lumen Labels','Custom labels, cut to shape','Not opened'),
 row(6,'newsletters','Harbor Notes','What the tide brought in','Opened 6 of 8 this month',{pick:'keep'}),
 row(7,'rollup','Ledger Letter','Rates and what they mean for small firms','',{sum:['The central bank kept its rate at 2% and hints at a cut in March.','Loans for small firms should get cheaper from the spring.']}),
 row(8,'rollup','Studio Digest','Five offices that work','',{sum:['Five small offices that swapped desks for shared tables.','Quiet rooms mattered more than the furniture.']}),
 row(9,'archive','Buildbot','Nightly build 4417 finished','Never opened, 29 this month'),
 row(10,'archive','Parkwise','Your parking session ended','Never opened, 9 this month'),
 row(11,'archive','Cloudbox','Your weekly storage report','Never opened, 4 this month'),
 row(12,'archive','Teamboard','3 tasks moved to Done','Opened 1 of 14 this month'),
 row(13,'archive','Transit Alerts','Works on line 4 this weekend','Never opened, 6 this month')];
const todo=()=>({id:'ic1',title:'Inbox Cleanup: 26 suggestions',status:'pending',scope:'personal',created_at:now,event_ids:[1],
 body:'Keep what you want, then press Clean up. Nothing changes before that.\n\n- Prize Desk: You have been selected',cleanup:{kind:'inbox',more:12,undo:null,items:items()}});
const SWITCHES=()=>[{fn:'spam',on:true,can:true,not_in:['owner@office.example'],gmail:true},{fn:'newsletters',on:true,can:true,not_in:[]},{fn:'archive',on:true,can:true,not_in:['owner@office.example']},{fn:'rollup',on:false,can:true,not_in:['owner@office.example']}];
const routine=()=>({id:'r1',name:'Inbox Cleanup',instructions:'Find the emails I don’t need and put them in one to-do.',state:'on',rule:{unit:'hour',n:1},at:'07:30',template:'inbox',when:'Every hour',switches,runs:[{id:'x',state:'ready',started_at:now,ended_at:now,result:'Found 26 suggestions.'}]});
const edited=()=>({id:'r2',name:'Boat newsletters',instructions:'List my newsletters about boats.',state:'on',rule:{unit:'day',n:1},at:'07:30',template:'newsletters',edited:true,move_over:moveOver,runs:[]});
let card,switches,moveOver;
const mail=(n,from,title,body)=>({kind:'email',event_id:100+n,from:`${from} <news@list.example>`,to:'owner@example.com',occurred_at:now,title,body});
const ORIGINALS={100:mail(0,'Prize Desk','You have been selected','Claim your prize today.'),102:mail(2,'Brightpath Weekly','This week in gardening','Tomatoes, at last.')};
const remote=n=>`<img src="https://pixel.example/${n}.gif" width="1" height="1">`;
const HTML={100:remote('spam')+'<p>Claim your prize today.</p>',102:remote('news')+'<h2>This week in gardening</h2><p>Tomatoes, at last. Sow them inside now and they are ready to go out in May.</p><p>Also: what to do with a wet lawn, and a simple bed for herbs.</p>'};
const reset=()=>{card=todo();switches=SWITCHES();moveOver=true;posts.length=0};reset();
const state=()=>({suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:true,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'},saveable:true}});
const routines=()=>JSON.stringify({routines:[routine(),...moveOver===null?[]:[edited()]],suggested:[],trying:[],templates:[]});
const DONE={spam:'spam',newsletters:'one_click',archive:'archived',rollup:'archived'};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/routines'){res.end(routines());return}
 if(url.pathname==='/api/originals'){const o=ORIGINALS[url.searchParams.get('event')];res.end(JSON.stringify({originals:o?[o]:[]}));return}
 if(url.pathname==='/api/email'){res.end(JSON.stringify({html:HTML[url.searchParams.get('event')]||''}));return}
 if(url.pathname.startsWith('/brand/')){try{const f=basename(url.pathname)==='avatar.png'?'app-icon-192.png':basename(url.pathname);res.setHeader('Content-Type',f.endsWith('.png')?'image/png':f.endsWith('.webp')?'image/webp':'application/octet-stream');res.end(await readFile(fileURLToPath(new URL('../brand/'+f,import.meta.url))))}catch{res.statusCode=404;res.end()}return}
 if(req.method==='POST'&&body){const b=JSON.parse(body);posts.push({action:b.action,...b.args});
  if(b.action==='inbox_clean'){const p=b.args.picks,go=card.cleanup.items.filter(i=>p[i.n]==='go');
   card.cleanup={...card.cleanup,more:0,undo:'b1',items:card.cleanup.items.map(i=>p[i.n]==='keep'?{...i,state:'kept'}:i.n===12?{...i,state:'failed',how:'busy'}:{...i,state:'done',how:DONE[i.fn]})};
   res.end(JSON.stringify({batch:'b1',n:go.length,unsubscribes:go.filter(i=>i.fn==='newsletters').length}));return}
  if(b.action==='inbox_undo'){card=todo();card.cleanup.items=card.cleanup.items.map(i=>i.fn==='newsletters'&&i.pick==='go'?{...i,state:'done',how:'one_click'}:i).filter(i=>i.state==='open');card.title=`Inbox Cleanup: ${card.cleanup.items.length+card.cleanup.more} suggestions`;res.end('{"saved":true}');return}
  if(b.action==='inbox_switch'){switches=switches.map(x=>x.fn===b.args.fn?{...x,on:b.args.on}:x);res.end(routines());return}
  if(b.action==='inbox_move'){moveOver=null;res.end(routines());return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
const text=async l=>(await l.innerText()).replace(/\s+/g,' ').trim();
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [390,1440])for(const scheme of SHOTS?['light','dark']:['light']){reset();const mobile=width<500;
  const context=await browser.newContext({viewport:{width,height:900},colorScheme:scheme,deviceScaleFactor:SHOTS?3:1,...(mobile?{isMobile:true,hasTouch:true}:{})});
  const outside=[];await context.route('**/*',route=>{const u=new URL(route.request().url());if(u.hostname==='127.0.0.1')return route.continue();outside.push(u.href);return route.abort()});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const shot=async(name,l)=>{if(!SHOTS)return;const path=join(SHOTS,`${name}-${width}-${scheme}.png`);l?await l.screenshot({path}):await page.screenshot({path})};
  await page.goto('http://127.0.0.1:'+server.address().port+'/#todos');
  const at=page.locator('#task-ic1');await at.locator('.ic-row').first().waitFor();
  assert.deepEqual(await at.locator('.ic-group h4').allInnerTexts(),['Mark as spam 2','Unsubscribe 5','Read, sum up, archive 2','Archive 5']);
  assert.equal(await at.getByRole('button',{name:'Do it',exact:true}).count(),0);
  assert.equal(await at.getByText('Read message').count(),0,'each row opens its own');
  const go=at.locator('[data-ic-go]');
  assert.equal(await text(go),'Clean up 13','one the owner reads comes kept');
  assert.equal(await text(at.locator('.cl-fine').first()),'+12 more after these');
  assert.match(await text(at),/You can undo it, except an unsubscribe\./);
  assert.match(await text(at.locator('.ic-row').nth(7)),/Ledger Letter Work The central bank kept its rate at 2% .* from the spring\. Keep/);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  await shot('todo',at);
  // Keep, and back
  await at.locator('[data-ic-keep][data-n="3"]').click();assert.equal(await text(go),'Clean up 12');
  await at.locator('[data-ic-keep][data-n="3"]').click();assert.equal(await text(go),'Clean up 13');
  await at.locator('[data-ic-keep][data-n="4"]').click();
  // a mail read under its row; spam loads nothing from outside, a newsletter does
  await at.locator('[data-ic-mail="ic1:0"]').click();
  await at.frameLocator('[data-ic-body="100"] iframe').getByText('Claim your prize today.').waitFor();
  assert.match(await text(at.locator('[data-ic-body="100"]')),/Pictures are off\./);
  await at.locator('[data-ic-mail="ic1:2"]').click();
  await at.frameLocator('[data-ic-body="102"] iframe').getByText('Tomatoes, at last.').waitFor();
  await page.waitForFunction(()=>true);
  assert.ok(!outside.some(u=>u.includes('spam')),'nothing outside for spam');
  await at.locator('[data-ic-mail="ic1:0"]').click();assert.equal(await at.locator('.ic-mail').count(),1);
  if(SHOTS){await at.frameLocator('[data-ic-body="102"] iframe').getByText('Tomatoes, at last.').waitFor();await page.waitForFunction(()=>document.querySelector('.ic-mail iframe')?.style.visibility==='')}
  await shot('mail-open',at);
  // one press
  await go.click();const toast=page.locator('#toast');
  await toast.filter({hasText:'Cleaning up 12. An unsubscribe can’t be undone.'}).waitFor();
  const press=posts.find(p=>p.action==='inbox_clean');assert.equal(press.picks[4],'keep');assert.equal(press.picks[6],'keep');assert.equal(Object.values(press.picks).filter(x=>x==='go').length,12);
  await at.locator('.cl-end',{hasText:'Unsubscribed'}).first().waitFor();
  assert.equal(await at.locator('.cl-end',{hasText:'Archived'}).count(),6);
  assert.equal(await text(at.locator('.ic-row').nth(12).locator('.cl-end')),'Left in your inbox: something in it is open');
  await shot('after',at);await shot('after-page');
  await toast.getByRole('button',{name:'Undo'}).click();
  await toast.filter({hasText:'Undone.'}).waitFor();
  assert.deepEqual(posts.filter(p=>p.action==='inbox_undo'),[{action:'inbox_undo',suggestion_id:'ic1',batch:'b1'}]);
  await go.waitFor();
  // its routine: the switches, and moving an edited one over
  await page.goto('http://127.0.0.1:'+server.address().port+'/#routines');
  const rt=page.locator('#routines-view article[data-rt="r1"]');await rt.locator('[data-ic-switch]').first().waitFor();
  assert.deepEqual(await rt.locator('.ic-switches label>span').evaluateAll(l=>l.map(x=>x.firstChild.textContent)),['Mark spam','Unsubscribe from newsletters','Archive what needs no attention','Read, sum up, then archive']);
  assert.match(await text(rt.locator('.ic-switches')),/Read-only, so you mark it there yourself: owner@office\.example/);
  if(SHOTS)await toast.waitFor({state:'hidden'});await shot('settings');
  await rt.locator('[data-ic-switch="rollup"]').click();
  await rt.locator('[data-ic-switch="rollup"][aria-checked="true"]').waitFor();
  assert.deepEqual(posts.filter(p=>p.action==='inbox_switch'),[{action:'inbox_switch',fn:'rollup',on:true}]);
  await page.locator('[data-ic-move="r2"]').click();
  await toast.filter({hasText:'Moved to Inbox Cleanup'}).waitFor();
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('Inbox Cleanup: one grouped to-do, Keep, a mail under its row, one press with Undo, and its switches. ok');
}finally{await browser?.close();server.close()}
