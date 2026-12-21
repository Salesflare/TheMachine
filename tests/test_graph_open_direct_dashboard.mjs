import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A link to a person, organization or project opens that page straight away, from anywhere (a to-do's chip, a reply's
// header, search, another Graph page, the address bar): the Graph's lists never show on the way, not even for a
// frame, while the page loads. Every state the page could paint is recorded (a MutationObserver runs before the paint)
// and none may be a list or the search box. Back from the page returns to where the link was, not to People.
const dashboard=await dashboardPage();
const day=n=>new Date(Date.now()-n*864e5).toISOString();
const person=(i,name,extra={})=>({id:'email:p'+i+'@client.example',kind:'person',name,strength:2,closeness:'regular',last_at:day(i%9+1),signals:4,ids:['p'+i+'@client.example'],links:[],recent:[],around:[],open:{},...extra});
const list=Array.from({length:30},(_,i)=>person(i,'Person '+String(i).padStart(2,'0')));
const org={id:'org:example.example',kind:'org',name:'Example Materials',strength:2,last_at:day(1),signals:3,ids:[],links:[{id:list[3].id,kind:'person',name:list[3].name}],recent:[],around:[],open:{}};
const project={id:'project:1',kind:'project',name:'Second line rollout',state:'active',strength:2,last_at:day(1),signals:3,ids:[],links:[],recent:[],around:[],open:{}};
const nodes=Object.fromEntries([...list,org,project].map(n=>[n.id,n]));
const DELAY=400;  // a Machine that takes a moment to answer: long enough for anything drawn meanwhile to paint
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'){const n=url.searchParams.get('node');
  if(n){await new Promise(r=>setTimeout(r,DELAY));if(!nodes[n]){res.statusCode=404;res.end('{"error":"Not in the graph"}');return}res.end(JSON.stringify(nodes[n]));return}
  res.end(JSON.stringify({projects:[],people:list,quiet:[],new:[],orgs:[org],boards:[],person_names:[],project_names:[]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
// What the page shows: the section on screen and, on the Graph, a list, a page (by its name) or a loading page
const RECORDER=()=>{window.seen=[];const vis=el=>!!el&&el.checkVisibility();
 const now=()=>{const sec=[...document.querySelectorAll('main>section')].find(s=>!s.hidden)?.id||'';if(sec!=='people')return sec;
  const v=document.querySelector('#people-view'),bits=[];if(vis(document.querySelector('#people .people-search')))bits.push('search');
  if([...v.querySelectorAll('[data-graph-panel],.graph-found')].some(vis))bits.push('list');
  const cur=v.querySelector('.graph-crumbs [aria-current]');bits.push(cur?'page:'+cur.textContent.trim():v.querySelector('.graph-crumbs,[role="status"]')?'loading':v.textContent.trim()?'other':'blank');
  return 'people:'+bits.join('+')};
 const note=()=>{if(!document.querySelector('#people-view'))return;const s=now();if(window.seen.at(-1)!==s)window.seen.push(s)};
 new MutationObserver(note).observe(document,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden','class'],characterData:true})};
const open=async(width,hash='')=>{const mobile=width<600,context=await browser.newContext({viewport:{width,height:mobile?844:900},isMobile:mobile,hasTouch:mobile,locale:'en-US'}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(`${width}: ${e.message}`));await page.addInitScript(RECORDER);await page.goto(base+hash);await page.waitForFunction(()=>typeof people==='function');
 return {context,page}};
const tab=(page,name)=>page.evaluate(name=>document.querySelector(`nav [data-tab="${name}"]`).click(),name);
const pageOf=(page,name)=>page.locator('#people-view .graph-crumbs [aria-current]',{hasText:name}).waitFor({state:'attached'});
const reset=page=>page.evaluate(()=>{window.seen=[window.seen.at(-1)]});
const seen=page=>page.evaluate(()=>window.seen);
const straight=(states,name,tag)=>{const bad=states.filter(s=>/search|list/.test(s)||s.startsWith('people:page:')&&s!=='people:page:'+name);
 assert.deepEqual(bad,[],`${tag}: went straight to ${name}, no list or other page on the way ${JSON.stringify(states)}`);assert.equal(states.at(-1),'people:page:'+name,`${tag}: ends on the page ${JSON.stringify(states)}`)};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [390,1440]){const tag=String(width);
  // A link from To-dos (a to-do's chip, a reply's header, search) with the Graph never opened, then again after People
  // was open and left: the list drawn then waits behind the hidden section
  let {context,page}=await open(width);
  for(const [visited,target] of [[false,list[5]],[true,list[7]],[true,org],[true,project]]){
   if(visited){await page.evaluate(()=>{location.hash='#graph=people'});await page.locator('#people-view [data-graph-panel="people"] .graph-list').waitFor();await tab(page,'inbox');await page.waitForFunction(()=>!document.querySelector('#inbox').hidden)}
   const label=`${tag} from To-dos${visited?' after People':''} to ${target.kind}`;
   await reset(page);await page.evaluate(id=>{location.hash='#graph/'+encodeURIComponent(id)},target.id);await pageOf(page,target.name);
   straight((await seen(page)).slice(1),target.name,label);
   // One way back, to where it was opened (a person's leads to People), and one heading: the record's name
   assert.deepEqual(await page.locator('#page-head a:visible,.graph-crumbs a:visible').allTextContents(),[target.kind==='person'?'People':'To-dos'],`${label}: one way back`);
   assert.equal(await page.locator('#page-head').isVisible(),false,`${label}: no second heading`);
   // Back returns to To-dos, not the list
   await reset(page);await page.goBack();await page.waitForFunction(()=>!document.querySelector('#inbox').hidden);
   assert.deepEqual((await seen(page)).slice(1).filter(s=>s.startsWith('people')&&/list|search/.test(s)),[],`${label}: back goes to To-dos without the list ${JSON.stringify(await seen(page))}`);
   assert.equal((await seen(page)).at(-1),'inbox',`${label}: back is on To-dos`)}
  // From a Graph page to another (an organization's person): that page next, back to the organization
  await page.evaluate(id=>{location.hash='#graph/'+encodeURIComponent(id)},org.id);await pageOf(page,org.name);
  await reset(page);await page.locator(`#people-view a[href="#graph/${encodeURIComponent(list[3].id)}"],#people-view [data-node="${list[3].id}"]`).first().click();await pageOf(page,list[3].name);
  straight((await seen(page)).slice(1),list[3].name,`${tag} organization to person`);
  await reset(page);await page.goBack();await pageOf(page,org.name);straight((await seen(page)).slice(1),org.name,`${tag} back to the organization`);
  // A person tapped in the People list: their page next (no list held on screen while it loads), back to the list
  await page.evaluate(()=>{location.hash='#graph=people'});await page.locator('#people-view [data-graph-panel="people"] .graph-list').waitFor();
  await reset(page);await page.locator(`#people-view [data-node="${list[11].id}"] button.node`).click();await pageOf(page,list[11].name);
  straight((await seen(page)).slice(1),list[11].name,`${tag} People list to person`);
  await page.goBack();await page.locator('#people-view [data-graph-panel="people"] .graph-list').waitFor();
  await context.close();
  // The address opened as is (a reload, a link from outside)
  ({context,page}=await open(width,'#graph/'+encodeURIComponent(list[9].id)));await pageOf(page,list[9].name);
  straight((await seen(page)).filter(s=>s.startsWith('people')),list[9].name,`${tag} opened at the address`);
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('ok graph links open their page straight away');
}finally{await browser?.close();server.close()}
