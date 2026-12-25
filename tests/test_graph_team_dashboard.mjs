import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Mine or Team, with a Machine that takes 2.5 s to answer the team's (mail coming in): the first press shows what was fetched
// ahead, a later one what the page holds, both at once, and the live answer follows only as what changed. After a change made
// here a press waits for the live one. The first press ever says it is loading, never Mine's list under Team.
const dashboard=await dashboardPage(),SLOW=2500,AT_ONCE=1200;  // well under the Machine's answer; a busy test server needs a few tenths just to draw
const day=new Date().toISOString().slice(0,10);
const person=(i,name,more)=>({id:'email:p'+i+'@example.org',kind:'person',name,strength:3-i/1000,closeness:'regular',last_at:day,signals:4,ids:['p'+i+'@example.org'],...more});
const sharing=[{fleet:'fl_1',name:'Acme',confirmed:true,started:true,teammates:4,prompts:[],people:[],connections:[]}];
const mine={people:[person(1,'Mine Only')],quiet:[],new:[],orgs:[],warmup:[],projects:[],boards:[],sharing,teammates:[]};
let team,asked,answered,slow;
const reset=()=>{team={team:true,people:[person(2,'Team Tess',{via:'via Sam'}),person(3,'Team Theo',{via:'via Kim'})],orgs:[],quiet:[],new:[],warmup:[],held:[],counts:{person:2},sharing};asked=[];answered=0;slow=0};
const boards=[{name:'Team sales',team:true,stages:[{name:'Talks'}],projects:[{id:'team:project:1',name:'Team Deal',stage:'Talks',by:'review',days:1,yours:true,needs_you:false,team_only:true,via:'via Sam'}],stuck:0}];
const server=createServer(async(req,res)=>{for await(const _ of req);const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'&&q.get('view')==='team'){const token='t'+JSON.stringify(team).length,since=q.get('since'),lists=q.get('part')==='lists';asked.push(since?'since':lists?'lists':'whole');
  const whole={...team,...(lists?{}:{projects:[{id:'team:project:1',kind:'project',name:'Team Deal',state:'active',last_at:day,signals:1,people:[],team_only:true,yours:true}],boards})};
  setTimeout(()=>{answered++;res.end(JSON.stringify(since===token?{_token:token,_since:since}:{...whole,_token:token}))},slow);return}
 if(url.pathname==='/api/graph'){res.end(JSON.stringify(mine));return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',shots=process.env.GRAPH_TEAM_SHOT,errors=[];let browser;
const until=async f=>{for(const end=Date.now()+8000;!f()&&Date.now()<end;)await new Promise(r=>setTimeout(r,20));assert.ok(f(),f+'')};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]]){const phone=width<600,context=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,locale:'en-US'});
  const open=async()=>{const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));await page.goto(base+'#graph=people');await shown(page,'Mine Only');return page};
  const shown=(page,name)=>page.locator('#people-view [data-graph-panel="people"]',{hasText:name}).waitFor();
  const press=async(page,to,name)=>{const b=page.locator(`#page-head [data-graph-team="${to}"]`);await b.waitFor();const t=Date.now();await (phone?b.tap():b.click());await shown(page,name);return Date.now()-t};
  // The first time ever: nothing fetched ahead, nothing held. It says so at once, and Mine's list is gone
  reset();slow=SLOW;let page=await open();await page.evaluate(()=>lazyIdle().then(()=>lazyIdle()));assert.equal(await page.evaluate(()=>teamAsked),false);assert.deepEqual(asked,[],width+': not fetched ahead for who never pressed it');
  const first=press(page,'team','Team Tess');await page.locator('#people-view .pager-loading').waitFor({timeout:1000});
  assert.equal(await page.locator('#people-view',{hasText:'Mine Only'}).count(),0);
  if(shots)await page.screenshot({path:`${shots}/first-${width}.png`});await first;
  if(shots)await page.screenshot({path:`${shots}/team-${width}.png`});
  // Back and again: held by the page, the live answer behind it, with the token
  await press(page,'mine','Mine Only');asked.length=answered=0;let ms=await press(page,'team','Team Tess');assert.ok(ms<AT_ONCE,`${width}: ${ms} ms`);await until(()=>asked.length===1);assert.deepEqual(asked,['since']);
  // A teammate's record went meanwhile: at once what is held, then the live one by itself
  await press(page,'mine','Mine Only');await until(()=>answered===1);await page.evaluate(()=>lazyIdle());team.people=team.people.slice(0,1);ms=await press(page,'team','Team Theo');assert.ok(ms<AT_ONCE,`${width}: ${ms} ms`);
  await page.locator('#people-view',{hasText:'Team Theo'}).waitFor({state:'detached',timeout:SLOW+3000}).catch(()=>{});
  await page.waitForFunction(()=>!document.querySelector('#people-view').textContent.includes('Team Theo'),null,{timeout:SLOW+3000});await shown(page,'Team Tess');
  // After a change made here, only the live answer: what was just kept private is never shown again
  await press(page,'mine','Mine Only');await page.evaluate(()=>request('api/action',{method:'POST',body:'{}'}));team.people=[person(4,'Team Uma',{via:'via Sam'})];
  await press(page,'team','Team Uma');
  // Projects: the boards come when it opens, then stay
  slow=0;await page.evaluate(()=>showGraphPane('projects'));await page.locator('#people-view [data-graph-panel="projects"]',{hasText:'Team Deal'}).waitFor();
  await page.evaluate(()=>showGraphPane('people'));await shown(page,'Team Uma');
  // The app opened again on Mine: fetched ahead once it is quiet, so the first press shows it at once
  await press(page,'mine','Mine Only');await page.close();asked.length=0;slow=0;page=await open();await until(()=>asked.length===1);await page.waitForFunction(()=>deltaHeld.size>0);slow=SLOW;
  ms=await press(page,'team','Team Uma');assert.ok(ms<AT_ONCE,`${width}: ${ms} ms`);
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('graph team dashboard: ok');
}finally{await browser?.close();server.closeAllConnections();server.close()}
