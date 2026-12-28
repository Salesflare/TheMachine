import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Take care of this: started from a goal's editor and from a to-do's ⋯ (a sheet over the to-do with its words, every field
// labeled, one main button; the owner stays on the to-do), progress with Pause and Stop under the goal, and Part of: on a to-do its plan made, back to that progress.
// No source to pick: it follows every channel on the goal's side, and a to-do offers it only when its side has one.
// All mocked; GOAL_SHOTS=dir saves screenshots.
const dashboard=await dashboardPage();
const now=new Date().toISOString();
const fresh=()=>({id:1,text:'Find three landscape architects',area:'personal',status:'active',success:'Compare three proposals and propose visits'});
let goals;
const care=args=>({mode:args.mode,limits:args.limits,state:'active',plan:'Check access before suggesting visit times.',next:'2027-01-08T10:00:00Z',
 rows:['Birch: $3,200 including a survey','Elm: $3,500 including a survey','Ash: $3,100 excluding a survey'].map((text,i)=>({text,quote:['Survey included at $3,200','Our $3,500 covers the survey','Survey extra'][i]})),tasks:[{id:'abcabcabcabcabc1',title:'Ask Ash for a survey price'}]});
const todo={id:'f1e2d3c4b5a69788',title:'Get garden design quotes',body:'Three offers before spring.',status:'pending',scope:'personal',created_at:now,event_ids:[2]};
const made={id:'abcabcabcabcabc1',title:'Ask Ash for a survey price',body:'Draft only.',status:'pending',scope:'personal',created_at:now,event_ids:[3],care_goal:{id:1,text:'Find three landscape architects'}};
const shots=process.env.GOAL_SHOTS;
let posted=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 const asset={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'}[url.pathname];
 if(asset){res.setHeader('Content-Type',asset.endsWith('png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({goals,suggestions:[todo,made],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],review_live:{runs:[]},facts:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const {action,args}=JSON.parse(body);if(action==='todo_ready'){res.end('{}');return}posted.push(args);
  const goal=goals.items.find(g=>g.id===args.id);
  if(args.op==='delegate'&&!args.id)goals.items.push({id:2,text:args.text,area:'personal',status:'active',success:args.success,care:care(args)});
  else if(args.op==='delegate')goal.care=care(args);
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
  goals={items:[fresh()],sides:['work']};posted=[];
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,deviceScaleFactor:shots?3:1}),page=await context.newPage();
  page.setDefaultTimeout(6000);page.setDefaultNavigationTimeout(30000);
  const box=page.locator('[data-group="goals"]');
  const shot=async(name,el=box)=>{await el.scrollIntoViewIfNeeded();await page.evaluate(()=>document.fonts.ready);
   assert.ok(await el.evaluate(e=>e.scrollWidth<=e.clientWidth+1));
   if(shots)await page.screenshot({path:shots+'/'+name+'-'+width+'-'+height+'-'+scheme+'.png',timeout:30000})};
  // from a to-do: its ⋯ has Take care of this; the one its plan made says Part of: instead
  await page.goto('http://127.0.0.1:'+server.address().port+'/#todos');
  const card=page.locator('#task-'+todo.id);
  await card.waitFor();
  assert.equal(await card.locator('[data-take-care]').count(),0);  // only Work has mail or chat: not on a Personal to-do
  goals.sides=['personal','work'];
  await page.reload();
  await card.waitFor();
  assert.equal(await page.locator(`#task-${made.id} [data-take-care]`).count(),0);
  assert.equal(await page.locator(`#task-${made.id} [data-goal-show="1"]`).textContent(),'Part of: Find three landscape architects');
  await shot('todo-part-of',page.locator('#task-'+made.id));
  await card.locator('.more-actions>summary').click();
  await shot('todo-menu',card);
  await card.locator('[data-take-care]').click();
  const form=page.locator('#goal-care[open]');
  await form.waitFor();
  assert.equal(await form.locator('h2').textContent(),'Take care of this');
  assert.deepEqual(await form.locator('label').evaluateAll(l=>l.map(x=>x.firstChild.textContent)),['Goal','What would success look like?','How long','Limits','Work or Personal']);
  assert.equal(await form.locator('[name=text]').inputValue(),todo.title);
  assert.equal(await form.locator('[name=mode]').inputValue(),'finite');
  assert.equal(await page.locator('[name=source]').count(),0);
  assert.equal(await form.locator('[name=area]').inputValue(),'personal');
  assert.ok(await form.locator('[name=area]').isDisabled());
  assert.equal(await page.evaluate(()=>document.activeElement.name),'success');
  assert.equal(await form.locator('[type=submit]').textContent(),'Take care of this');
  await form.locator('[name=success]').fill('Three comparable offers and a visit planned');
  await shot('todo-seeded',form);
  await form.locator('[type=submit]').click();
  await form.waitFor({state:'hidden'});
  assert.ok(await card.isVisible(),'back on the to-do');
  await page.locator('#toast.show',{hasText:'Added to your goals.'}).waitFor();
  await page.evaluate(()=>showTab('feedback','learned'));
  await box.locator('#goal-2 [data-goal-op=pause]').waitFor();
  assert.deepEqual([posted.at(-1).op,posted.at(-1).id,posted.at(-1).area,posted.at(-1).mode,'source' in posted.at(-1)],['delegate',null,'personal','finite',false]);
  await shot('todo-started');
  // Part of: opens that goal's progress
  await page.goto('http://127.0.0.1:'+server.address().port+'/#todos');
  await page.locator(`#task-${made.id} [data-goal-show="1"]`).click();
  await box.locator('#goal-1').waitFor();
  // from a goal's own editor
  await box.locator('[data-goal-edit="1"]').click();
  await box.locator('[name=mode]').selectOption('finite');
  await box.locator('[name=limits]').fill('Weekday visits only.');
  await page.evaluate(()=>render());  // news on the Machine meanwhile: what is typed stays
  assert.equal(await box.locator('[name=limits]').inputValue(),'Weekday visits only.');
  await shot('edit');
  await box.locator('[type=submit]').click();
  await box.locator('#goal-1 [data-goal-op=pause]').waitFor();
  assert.equal(await box.locator('#goal-1 a[href="#card=abcabcabcabcabc1"]').count(),1);
  await shot('after');
  await box.locator('#goal-1 [data-goal-op=pause]').click();
  await box.locator('#goal-1 [data-goal-op=resume]').waitFor();
  await box.locator('#goal-1 [data-goal-op=stop]').click();
  await box.locator('#goal-1 [data-goal-op=stop]').waitFor({state:'detached'});
  // a plain Add a goal still just adds
  await box.locator('[data-goal-edit="new"]').click();
  assert.ok(await box.locator('[data-goal-form="new"] [name=success]').evaluate(e=>e.hidden));
  const labels=()=>box.locator('[data-goal-form="new"] label:visible').evaluateAll(l=>l.map(x=>x.firstChild.textContent));  // every field but the goal itself has its name over it
  assert.deepEqual(await labels(),['What should I do with it?','Work or Personal']);
  await box.locator('[data-goal-form="new"] [name=mode]').selectOption('finite');
  assert.deepEqual(await labels(),['What would success look like?','What should I do with it?','Limits','Work or Personal']);
  await box.locator('[data-goal-form="new"] [name=mode]').selectOption('');
  assert.equal(await box.locator('[data-goal-form="new"] [type=submit]').textContent(),'Add');
  await context.close();
 }
}finally{await browser?.close();server.close()}
