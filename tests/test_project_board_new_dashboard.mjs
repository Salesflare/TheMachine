import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Put it on a board, on a project with no board: the Board picker always offers + New board, named inline; Save makes
// the board, then puts the project on its first stage. With no boards yet it opens on + New board, its name field
// focused, never on a lone "No board". Picking + New board puts the cursor in its name, in view, with a hint under it
// until it has one; its stages show as chips: the usual three, the Machine's for that name once one is typed, the
// owner's own once they take one off or add one. Edit's Save stays off until something changes, so a Save that would change
// nothing never looks like it did something. SHOTS=<folder> saves screenshots, light and dark, at 390 and 1440.
const dashboard=await dashboardPage();
const day=n=>new Date(Date.now()-n*864e5).toISOString();
const card={node_id:'project:1',name:'Rollout',board_id:null,stage:null,org:null,org_node:null,value:null,close_date:null,notes:null,people:[],archived:false,outcome:null,outcome_reason:null};
const project={id:'project:1',kind:'project',name:'Rollout',strength:1,last_at:day(2),signals:3,state:'active',ids:[],links:[],recent:[],around:[],open:{},project:card,board:null};
const sales={id:7,name:'Sales',stages:[{name:'Lead'},{name:'Won'},{name:'Stalled or declined',side:true}],default:true,stuck:0,projects:[],maybes:[]};
let boards=[],calls=[],made=[];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){const n=url.searchParams.get('node');
  res.end(JSON.stringify(n?project:{projects:[{id:'project:1',kind:'project',name:'Rollout',strength:1,last_at:day(2),signals:3}],people:[],quiet:[],new:[],orgs:[],boards,person_names:[],project_names:[]}));return}
 if(url.pathname==='/api/action'){const c=JSON.parse(body||'{}'),a=c.args||{};calls.push(c);
  if(c.action==='board_stages'){if(a.name==='Slow')await new Promise(r=>setTimeout(r,400));res.end(JSON.stringify({stages:a.name==='Partners'?['Contacted','Agreed','Listed']:a.name==='Slow'?['Asked','Slowly','Late']:[]}));return}
  if(c.action==='board_save'){made=a.stages.map(s=>s.name);res.end(JSON.stringify({board_id:12,name:a.name,added:0,removed:0,moved:[],visibility:'team'}));return}
  // like the Machine: a stage that is not on the board is refused (after the board is made)
  if(c.action==='project_save'){const on=a.board_id===12?made:a.board_id===7?sales.stages.map(s=>s.name):[];if(a.stage&&!on.includes(a.stage)){res.statusCode=400;res.end(JSON.stringify({error:'No such stage'}));return}
   res.end(JSON.stringify({node_id:a.node_id,name:a.name,created:false}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const errors=[];let browser;
const fits=(page,where)=>page.evaluate(()=>({page:document.documentElement.scrollWidth,vw:innerWidth})).then(s=>assert.ok(s.page<=s.vw,`${where}: wider than the screen ${JSON.stringify(s)}`));
const shot=async(page,name)=>{if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/${name}.png`})};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark'])for(const width of [390,1440]){const mobile=width<600,tag=`${width}-${scheme}`;
  const context=await browser.newContext({viewport:{width,height:mobile?844:900},isMobile:mobile,hasTouch:mobile,locale:'en-US',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(tag+': '+e.message));
  // No boards yet: Put it on a board opens on + New board, its name field focused, Save off until it has a name
  boards=[];await page.goto(base+'#graph/project%3A1');const put=page.locator('#people-view [data-proj-edit][data-proj-board]');await put.waitFor();
  await put.click();const d=page.locator('#project-dialog[open]');await d.waitFor();
  assert.equal(await d.locator('select[name="board"]').inputValue(),'new');
  assert.deepEqual(await d.locator('select[name="board"] option').allTextContents(),['No board','+ New board']);
  assert.equal(await page.evaluate(()=>document.activeElement?.name),'newboard');
  const save=d.locator('button.primary'),hint=d.locator('#pj-nb-hint'),chips=()=>d.locator('[data-pj-stages] li span').allTextContents();
  assert.ok(await save.isDisabled(),'no name yet');assert.ok(await hint.isVisible(),'says what Save waits for');
  assert.deepEqual(await chips(),['Started','In progress','Done'],'the usual stages until a suggestion comes');
  await fits(page,tag+' new board, no name');await shot(page,`board-new-empty-${tag}`);
  await d.locator('input[name="newboard"]').fill('Partners');assert.ok(await save.isEnabled());assert.ok(await hint.isHidden());
  // A name typed: the Machine's stages for it, from the name and the project, replace the usual ones
  await page.waitForFunction(()=>document.querySelector('#project-form [data-pj-stages] li span')?.textContent==='Contacted');
  assert.deepEqual(await chips(),['Contacted','Agreed','Listed']);
  assert.deepEqual(calls.filter(c=>c.action==='board_stages').map(c=>c.args),[{name:'Partners',project:'Rollout'}]);
  await fits(page,tag+' new board');await d.locator('select[name="board"]').scrollIntoViewIfNeeded();await shot(page,`board-new-${tag}`);
  calls=[];await save.click();await page.locator('#project-dialog[open]').waitFor({state:'detached'});
  // The board first, with the stages shown; then the project goes on its first stage
  assert.deepEqual(calls.map(c=>c.action),['board_save','project_save']);
  assert.deepEqual(calls[0].args,{name:'Partners',stages:[{name:'Contacted'},{name:'Agreed'},{name:'Listed'}],side:true,about:''});
  assert.equal(calls[1].args.board_id,12);assert.equal(calls[1].args.stage,'','none: the board\'s first stage');assert.equal(calls[1].args.node_id,'project:1');
  // Back to No board: nothing changed, so Save is off again
  await put.click();await d.waitFor();await d.locator('select[name="board"]').selectOption('');assert.ok(await save.isDisabled(),'No board, as it was');
  page.once('dialog',x=>x.accept());await d.locator('[data-pj-close]').first().click();await d.waitFor({state:'detached'});
  // With boards: + New board is still there, after them; Put it on a board opens on the picker, Save off
  boards=[sales];await page.reload();await put.waitFor();await put.click();await d.waitFor();
  assert.deepEqual(await d.locator('select[name="board"] option').allTextContents(),['No board','Sales','+ New board']);
  assert.equal(await d.locator('select[name="board"]').inputValue(),'');assert.equal(await page.evaluate(()=>document.activeElement?.name),'board');
  assert.ok(await save.isDisabled(),'nothing changed yet');await shot(page,`board-pick-${tag}`);
  await d.locator('select[name="board"]').selectOption('7');assert.ok(await save.isEnabled());assert.equal(await d.locator('select[name="stage"]').inputValue(),'Lead');
  await d.locator('select[name="board"]').selectOption('');assert.ok(await save.isDisabled());
  await d.locator('input[name="name"]').fill('Rollout 2');assert.ok(await save.isEnabled(),'a renamed project');
  await d.locator('input[name="name"]').fill('Rollout');assert.ok(await save.isDisabled(),'back as it was');
  // + New board does something you can see: the cursor in Board name, the hint under it, Save off until it has a name
  await d.locator('select[name="board"]').selectOption('new');await page.waitForFunction(()=>document.activeElement?.name==='newboard');assert.ok(await d.locator('#pj-nb-hint').isVisible());
  assert.ok(await page.evaluate(()=>{const r=document.querySelector('#project-form [name="newboard"]').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}),'in view');
  assert.ok(await save.isDisabled(),'no board name yet');await shot(page,`board-pick-new-${tag}`);
  // The owner's own stages stay: one taken off and one added, then a name typed brings no suggestion over them
  await d.locator('[data-pj-stage-drop="1"]').click();await d.locator('input[name="newstage"]').fill('Live');await d.locator('input[name="newstage"]').press('Enter');
  assert.deepEqual(await d.locator('[data-pj-stages] li span').allTextContents(),['Started','Done','Live']);
  assert.equal(await page.evaluate(()=>document.activeElement?.name),'newstage');
  calls=[];await d.locator('input[name="newboard"]').fill('Partners');await page.evaluate(()=>pjStagesAsk());  // what the typing's timer runs
  assert.deepEqual(calls.map(c=>c.action),[],'no suggestion over the owner\'s own');await shot(page,`board-pick-chips-${tag}`);
  // A stage being typed counts as the owner's; a late reply for a name no longer there never lands
  page.once('dialog',x=>x.accept());await d.locator('[data-pj-close]').first().click();await d.waitFor({state:'detached'});await put.click();await d.waitFor();
  await d.locator('select[name="board"]').selectOption('new');await d.locator('input[name="newboard"]').fill('Slow');
  const slow=page.evaluate(()=>pjStagesAsk());await d.locator('input[name="newboard"]').fill('Partners');await slow;
  assert.deepEqual(await d.locator('[data-pj-stages] li span').allTextContents(),['Started','In progress','Done']);
  await d.locator('input[name="newstage"]').pressSequentially('L');calls=[];await page.evaluate(()=>pjStagesAsk());
  assert.deepEqual(calls.map(c=>c.action),[],'a stage being typed');assert.equal(await d.locator('input[name="newstage"]').inputValue(),'L');
  await d.locator('select[name="board"]').selectOption('7');
  calls=[];await save.click();await page.locator('#project-dialog[open]').waitFor({state:'detached'});
  assert.deepEqual(calls.map(c=>[c.action,c.args.board_id,c.args.stage]),[['project_save',7,'Lead']]);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('project board new ok');
