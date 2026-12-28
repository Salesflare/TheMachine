import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Card buttons: the next step, Snooze, Ask for changes (on a decision and on a ready draft), Mark done (on a phone atop the …), and a quiet … with
// Hand off…, Repeat… and Not needed last. A draft's button says it opens the preview ("Review and send to …"), and Not needed is
// one compact choice that hides the card's buttons until it is confirmed or canceled.
const dashboard=await dashboardPage();
const now=new Date().toISOString(),posts=[];
const cards=[{id:'p1',title:'Reply to Sam about pricing',body:'Sam asked for pricing.',status:'pending',scope:'work',created_at:now,event_ids:[1],source_line:'Source: email from Sam · Mon 19 Oct'},
 {id:'r1',title:'Send Noor the contract',body:'Draft ready.',status:'prepared',scope:'work',created_at:now,preparation_status:'done',event_ids:[2],
  next_actions:[{kind:'email',revision:'v1',label:'Send to Noor',to:['noor@example.com'],to_name:'Noor',subject:'Contract',body:'Hi Noor'}]},
 {id:'h1',title:'Personal errand',body:'Buy a gift.',status:'pending',scope:'personal',created_at:now,event_ids:[3]},
 // A step only the owner can do (the review's owner_step): a visit
 {id:'v1',title:'Come by the paint shop this afternoon for the order',body:'You promised Sam on Fri 23 Oct. Nothing shows it done yet.',status:'pending',scope:'personal',owner_step:1,due:now.slice(0,10),created_at:now,event_ids:[4]},
 {id:'v2',title:'Come by the paint shop this afternoon',body:'Added a calendar slot at 15:00.',status:'prepared',scope:'personal',owner_step:1,created_at:now,preparation_status:'done',event_ids:[5],
  outcome:JSON.stringify({state:'needs_you',needs:'go to the shop this afternoon'}),next_actions:[{kind:'open',revision:'o1',label:'Open in Maps',url:'https://www.google.com/maps/search/?api=1&query=paint+shop'}]},
 // The Machine's own to-dos: a problem in the computer's logs (machine_log) and an update's note
 {id:'m1',title:'backup failed 3 times in a day',body:'It waits for your OK.',status:'pending',scope:'personal',origin:'machine',owner_step:1,machine_log:true,created_at:now,event_ids:[6]},
 {id:'m2',title:'Your update kept 1 of your own files',body:'notes.md',status:'pending',scope:'personal',origin:'machine',owner_step:1,created_at:now,event_ids:[7]},
 // a fix an update set aside: Redo it starts the usual self-fix run
 {id:'m3',title:'Redo a fix the update set aside',body:'It no longer fit the newest version, so the update set it aside and moved on. Redo it on the new version, or close this.',status:'pending',scope:'personal',origin:'machine',owner_step:1,parked_redo:'redo',created_at:now,event_ids:[8]}];
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:true,fleets:[]},
 // en-BE: English date words in the day-month order (a source date is shown in the region's order)
 locale:{locale:'en-BE',region:'BE',language:'en',language_set:true,clock:'auto',hour12:false,auto_hour12:false,date_locale:'en-GB',languages:{en:'English'},saveable:true}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 if(req.method==='POST'&&body){const b=JSON.parse(body);posts.push({action:b.action,...b.args});
  if(b.action==='fleet_handoff_draft'){res.end(JSON.stringify({suggestion_id:b.args.suggestion_id,fleets:[{id:'f1',name:'Work',members:[{member_id:'m1',name:'Ann Example (ann@example.com)'}]}],title:'Reply to Sam about pricing for the forty seats',summary:'Sam asked for pricing.',contact:'sam@example.com'}));return}}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [1100,390]){
  const context=await browser.newContext({viewport:{width,height:900}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-p1').waitFor();
  const shown=id=>page.locator(`#task-${id} .actions>:is(button,a.open,.more-actions):not([hidden])`).evaluateAll(n=>n.filter(x=>getComputedStyle(x).display!=='none').map(x=>x.tagName==='DETAILS'?'More':x.textContent.trim()));
  const menu=id=>page.locator(`#task-${id} .more-menu>button`).evaluateAll(n=>n.filter(x=>getComputedStyle(x).display!=='none').map(x=>x.textContent.trim()));  // Snooze waits there while it fits in the row
  const row=width>600?['Mark done']:[],top=width>600?[]:['Mark done'];
  // A decision: Do it, Ask for changes and Snooze; Mark done (done already, by hand) ends the row, on a phone it tops the …; then Hand off, Repeat and
  // Not needed, never above the buttons
  assert.deepEqual(await shown('p1'),['Do it','Ask for changes','Snooze',...row,'More']);
  assert.deepEqual(await menu('p1'),[...top,'Hand off','Repeat…','Not needed']);
  {if(width<600)await page.locator('#task-p1 .more-actions>summary').click();await page.locator('#task-p1 [data-choice="complete"]:visible').click();
   for(let i=0;i<80&&!posts.some(p=>p.action==='decide'&&p.suggestion_id==='p1'&&p.choice==='complete');i++)await page.waitForTimeout(50);
   assert.ok(posts.some(p=>p.action==='decide'&&p.suggestion_id==='p1'&&p.choice==='complete'),'Mark done closes the decision');posts.length=0;
   await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-p1').waitFor()}
  assert.equal(await page.getByText('Hand off to a teammate').count(),0);
  // A ready draft: the button says it opens the preview first
  assert.deepEqual(await shown('r1'),['Review and send to Noor','Ask for changes','Snooze',...row,'More']);
  assert.deepEqual(await menu('r1'),[...top,'Hand off','Repeat…','Not needed']);
  // A step only the owner can do: Mark done leads, Plan it (the help around it) is under …; never Do it
  assert.deepEqual(await shown('v1'),['Mark done','Snooze','More']);
  assert.deepEqual(await menu('v1'),['Plan it','Repeat…','Not needed']);
  assert.equal(await page.locator('#task-v1 .actions>button.primary').innerText(),'Mark done');
  assert.equal(await page.locator('#task-v1 [data-choice="complete"]').getAttribute('data-choice'),'complete');
  assert.ok(!(await shown('v2')).includes('Do it'));
  assert.equal(await page.locator('#task-v2 .actions>button.primary').innerText(),'Mark done');
  assert.ok(await page.locator('#task-v2 .more-menu>a.open').evaluate(a=>a.textContent.trim())==='Open in Maps ↗');
  // A problem in the computer's logs keeps Not needed (it never comes back); an update's note just Mark done and Snooze
  assert.deepEqual(await shown('m1'),['Mark done','Snooze','More']);
  assert.ok((await menu('m1')).includes('Not needed'));
  assert.ok(!(await menu('m2')).includes('Not needed'));
  assert.deepEqual(await shown('m3'),['Redo it','Mark done','Snooze','More']);
  assert.equal(await page.locator('#task-m3 .actions>button.primary').innerText(),'Redo it');
  assert.equal(await page.locator('#task-m3 .actions>button.primary').getAttribute('data-choice'),'accept');
  // A personal card has no Hand off
  assert.ok(!(await menu('h1')).includes('Hand off'));
  // The buttons line up: one row height on a wide screen
  if(width>600){const tops=await page.locator('#task-p1 .actions>:not([hidden])').evaluateAll(n=>n.map(x=>Math.round(x.getBoundingClientRect().top)+':'+Math.round(x.getBoundingClientRect().height)));assert.equal(new Set(tops).size,1,tops.join(' '))}
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  // … opens a menu (a bottom sheet on a phone); tapping elsewhere closes it
  {await page.locator('#task-r1 .more-actions>summary').click();const m=await page.locator('#task-r1 .more-menu').evaluate(e=>({pos:getComputedStyle(e).position,...e.getBoundingClientRect().toJSON()}));
   if(width<600)assert.ok(m.pos==='fixed'&&Math.round(m.bottom)===900&&m.left===0,'a bottom sheet on a phone: '+JSON.stringify(m));else assert.equal(m.pos,'absolute');
   await page.mouse.click(2,2);assert.equal(await page.locator('#task-r1 .more-actions').evaluate(d=>d.open),false)}
  await page.locator('#task-r1 .more-actions>summary').click();await page.locator('#task-r1 .more-menu').getByRole('button',{name:'Not needed'}).waitFor();
  await page.mouse.click(2,2);assert.equal(await page.locator('#task-r1 .more-actions').evaluate(d=>d.open),false);
  // The source line sits on an open to-do, not behind Details; its date never splits over two lines
  {assert.equal(await page.locator('#task-p1 .card-details').isVisible(),false);await page.locator('#task-p1 .card-foot [data-details]').click();
   assert.equal(await page.locator('#task-p1 .card-details .card-source').count(),0);const d=page.locator('#task-p1>.card-source .src-date');assert.equal(await d.innerText(),'Mon 19 Oct');
   assert.equal(await d.evaluate(e=>getComputedStyle(e).whiteSpace),'nowrap');
   assert.equal(await page.locator('#task-p1>.card-source .read-original').textContent(),'Email from Sam · Mon 19 Oct')}
  // Hand off: the sheet sits below the source line, the task and the note full width, and the card's buttons hide meanwhile
  {await page.locator('#task-p1 .more-actions>summary').click();await page.locator('#task-p1 [data-fleet-handoff]').click();
   const form=page.locator('#task-p1 .fleet-handoff-form');await form.waitFor();
   assert.equal(await page.locator('#task-p1 .actions>[data-choice="accept"],#task-p1 .more-actions').count(),0);
   const box=sel=>form.locator(sel).evaluate(e=>e.getBoundingClientRect().toJSON());const task=await box('textarea[name="task"]'),note=await box('textarea[name="note"]'),sheet=await box(':scope');
   assert.ok(Math.abs(task.width-note.width)<2&&task.width>sheet.width-40,'The task and the note take the sheet’s width');
   const foot=await page.locator('#task-p1 .card-foot').evaluate(e=>e.getBoundingClientRect().bottom),top=(await form.evaluate(e=>e.getBoundingClientRect().top));
   assert.ok(foot<=top,'The source line stays with the card body, above the form');
   await page.locator('#task-p1').screenshot({path:`/tmp/card-handoff-${width}.png`});
   await form.getByRole('button',{name:'Cancel'}).click();await page.locator('#task-p1 [data-choice="accept"]').waitFor()}
  // Not needed: reason chips, a note, Confirm; the card's buttons hide meanwhile
  await page.locator('#task-p1 .more-actions>summary').click();await page.locator('#task-p1').getByRole('button',{name:'Not needed',exact:true}).click();
  const card=page.locator('#task-p1');await card.getByText('Why isn’t this needed?').waitFor();
  assert.equal(await card.locator('[data-choice="accept"],.more-actions').count(),0);
  await card.getByRole('button',{name:'Wrong facts'}).click();await card.locator('#dismiss-p1').fill('price is old');
  assert.equal(await card.getByRole('button',{name:'Wrong facts'}).getAttribute('aria-pressed'),'true');
  await card.getByRole('button',{name:'Confirm not needed'}).click();
  await settled(()=>posts.filter(p=>p.choice==='reject').at(-1)?.suggestion_id,'p1');
  const saved=posts.filter(p=>p.choice==='reject').at(-1);assert.equal(saved.suggestion_id,'p1');assert.equal(saved.feedback,'Wrong facts: price is old');
  await page.screenshot({path:`/tmp/card-buttons-${width}.png`,fullPage:true});
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('card buttons ok');
