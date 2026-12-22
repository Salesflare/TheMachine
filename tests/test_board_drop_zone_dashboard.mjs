import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A board's column takes a drop over its full height: a tile dragged from deep in a long column lands on a short or
// empty column at the same height, also with the page scrolled down. On a board that scrolls sideways, holding a tile
// near its edge scrolls it. BOARD_DROP_SHOT=<dir> also writes screenshots.
const dashboard=await dashboardPage();
const stages=[{name:'Contacted'},{name:'Agreed'},{name:'In review'},{name:'Live'},{name:'Stalled or declined',side:true}];
const day=n=>new Date(Date.now()-n*864e5).toISOString();
const proj=(i,stage)=>({id:'project:'+i,name:'Partner '+i,stage,reason:'they asked for a listing',by:'review',at:day(2),event_id:100+i,next:'Wait for their reply',days:2,no_reply_days:0,org:{name:'Partner '+i,logo:null}});
const boards=[{name:'Partner listings',stages,stuck:0,projects:[...Array.from({length:30},(_,i)=>proj(i+1,'Contacted')),proj(40,'Agreed')]}];
let calls=[];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify({projects:[],people:[],quiet:[],new:[],orgs:[],boards}));return}
 if(req.method!=='GET'&&!url.pathname.startsWith('/brand/'))if(!body.includes('"todo_ready"'))calls.push(JSON.parse(body||'{}'));
 if(url.pathname==='/api/action'){const c=JSON.parse(body||'{}');if(c.action==='graph_stage')Object.assign(boards[0].projects.find(x=>x.id===c.args.node_id),{stage:c.args.stage,by:'owner',event_id:null,days:0});res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const errors=[];let browser;
const open=async(width,height)=>{const context=await browser.newContext({viewport:{width,height},locale:'en-GB'});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));await page.goto(base);
 await page.evaluate(()=>document.querySelector('nav [data-tab="people"]').click());await page.locator('#people-view').waitFor({state:'attached'});
 await page.evaluate(()=>document.querySelector('[data-graph-sub="projects"]').click());
 await page.locator('#people-view .proj-board:not([hidden]) .pboard').waitFor();
 const more=page.locator('.lane[data-lane="Contacted"] .lane-more');if(await more.count())await more.click();
 await page.locator('.lane[data-lane="Contacted"] .tile').nth(20).waitFor();
 // a move redraws the board at once, then again from the reload that follows it: counted, so the next drag waits for it
 await page.evaluate(()=>{const load=people;window.boardLoads=0;people=async(...a)=>{try{return await load(...a)}finally{window.boardLoads++}}});
 return {context,page}};
// After a drop: the tile in its new column and the move posted, and the board reloaded after it (the reload redraws
// every tile, so a drag started before it ends would hold a tile that is gone)
const move=async(page,node,lane)=>{const loads=await page.evaluate(()=>boardLoads);await dragAcross(page,node,lane);
 await page.locator(`.lane[data-lane="${lane}"] .tile[data-node="${node}"]`).waitFor();await posted();
 await page.waitForFunction(n=>boardLoads>n,loads);await page.locator(`.lane[data-lane="${lane}"] .tile[data-node="${node}"]`).waitFor()};
const posted=async(n=1)=>{const until=Date.now()+15000;while(calls.length<n&&Date.now()<until)await new Promise(r=>setTimeout(r,20))};
const shot=async(page,name)=>{if(process.env.BOARD_DROP_SHOT)await page.screenshot({path:`${process.env.BOARD_DROP_SHOT}/${name}.png`})};
// Press a tile, then let go over the target column at the tile's own height, with real mouse moves (native drag and drop)
const dragAcross=async(page,node,lane)=>{const tile=page.locator(`.tile[data-node="${node}"]`);await tile.scrollIntoViewIfNeeded();
 const from=await tile.boundingBox(),to=await page.locator(`.lane[data-lane="${lane}"]`).boundingBox(),y=from.y+from.height/2;
 assert.ok(y>to.y,`${lane} starts above the tile`);
 await page.mouse.move(from.x+from.width/2,y);await page.mouse.down();await page.mouse.move(from.x+from.width/2+20,y,{steps:4});
 await page.mouse.move(to.x+to.width/2,y,{steps:8});await shot(page,`over-${lane.replace(/\W/g,'')}`);await page.mouse.up()};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 {const {context,page}=await open(1440,700);
  // Deep in the long column, far below where the other columns' tiles end: a short column and an empty one take it
  calls=[];await move(page,'project:28','Agreed');
  assert.deepEqual(calls.map(c=>[c.action,c.args.node_id,c.args.stage]),[['graph_stage','project:28','Agreed']]);
  calls=[];await move(page,'project:27','In review');
  assert.deepEqual(calls.map(c=>[c.action,c.args.node_id,c.args.stage]),[['graph_stage','project:27','In review']]);
  // The columns of a row stand as tall as the longest one
  const tall=await page.locator('.pboard .lane:not(.side)').evaluateAll(l=>l.map(x=>Math.round(x.getBoundingClientRect().height)));
  assert.equal(new Set(tall).size,1,`columns differ in height: ${tall}`);
  await context.close()}
 {// Narrower than five columns, the board scrolls sideways: holding a tile near its right edge scrolls it there
  const {context,page}=await open(1000,700);const board=page.locator('.pboard');
  assert.ok(await board.evaluate(b=>b.scrollWidth>b.clientWidth+50),'the board scrolls sideways');
  // the tile in the middle of the screen, clear of the sticky top (its height differs with the fonts, as on a Mac)
  const tile=page.locator('.tile[data-node="project:3"]');await tile.evaluate(t=>t.scrollIntoView({block:'center'}));
  const from=await tile.boundingBox(),edge=await board.boundingBox(),y=from.y+from.height/2;
  await page.mouse.move(from.x+from.width/2,y);await page.mouse.down();await page.mouse.move(from.x+from.width/2+20,y,{steps:4});
  assert.equal(await page.locator('.tile.dragging').count(),1,`the press on the tile started no drag (${await page.evaluate(([x,y])=>document.elementFromPoint(x,y)?.className,[from.x+from.width/2,y])} under it)`);
  for(let i=0;i<60&&!await board.evaluate(b=>b.scrollLeft);i++)await page.mouse.move(edge.x+edge.width-6-(i%2),y);
  const left=await board.evaluate(b=>b.scrollLeft);assert.ok(left>0,`the board did not scroll sideways (${left})`);
  await page.mouse.move(edge.x+edge.width/2,y,{steps:2});await page.mouse.up();await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('board drop zone ok');
