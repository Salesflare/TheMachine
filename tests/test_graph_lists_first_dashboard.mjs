import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The Graph's People and Organizations open without the boards (a megabyte on a big Graph): only Projects asks for them,
// says Loading until they are in, and shows the ones it had while it asks again. A project's dialog asks for what it
// picks from and no more.
const dashboard=await dashboardPage();
const stages=[{name:'Contacted'},{name:'Agreed'}],at=new Date().toISOString();
const tile=(i,name)=>({id:'project:'+i,name,stage:'Contacted',at,days:1,no_reply_days:0,org:null});
const boards=[{id:1,name:'Partner listings',stages,stuck:0,projects:[tile(1,'Paperkite')]}],list=boards.map(({projects,stuck,...b})=>b);
const people=[{id:'email:ivy@globex.example',kind:'person',name:'Ivy Park',strength:3}];
const lists={projects:[],people,quiet:[],new:[],orgs:[],board_list:list};
let asked=[],hold=null,away=false;
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/graph'&&url.searchParams.has('node')){res.statusCode=404;res.end('{}');return}  // the pointer rests on a person
 if(url.pathname==='/api/graph'){const part=url.searchParams.get('part')||'all';asked.push(part);
  if(part==='pick'){res.end(JSON.stringify({board_list:list,person_names:[{id:people[0].id,name:'Ivy Park'}]}));return}
  if(part==='lists'){res.end(JSON.stringify(lists));return}
  if(away){req.socket.destroy();return}
  if(hold)await hold;res.end(JSON.stringify({...lists,boards,board_suggestions:[],project_names:[],person_names:[]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:1280,height:900},locale:'en-GB'});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto('http://127.0.0.1:'+server.address().port+'/');
 const sub=id=>page.evaluate(id=>document.querySelector(`[data-graph-sub="${id}"]`).click(),id),panel=id=>page.locator(`#people-view [data-graph-panel="${id}"]:not([hidden])`);
 await page.evaluate(()=>document.querySelector('nav [data-tab="people"]').click());
 await panel('people').getByText('Ivy Park').first().waitFor();
 await sub('orgs');await panel('orgs').waitFor();await sub('people');await panel('people').waitFor();
 assert.ok(asked.length&&asked.every(p=>p==='lists'),'People and Organizations never ask for the boards: '+asked);
 // A new project from here: the boards and people to pick from come by themselves
 await page.evaluate(()=>pjOpen());await page.locator('#project-dialog[open]').waitFor();
 assert.deepEqual(await page.locator('#project-form [name="board"] option').allTextContents(),['No board','Partner listings','+ New board']);
 assert.ok(asked.includes('pick')&&!asked.includes('all'));
 await page.evaluate(()=>document.querySelector('#project-dialog').close());
 // The palette knows the boards by name before Projects was opened
 assert.deepEqual(await page.evaluate(()=>crmBoards().map(b=>b.name)),['Partner listings']);
 // Out of reach before its boards ever came: it says so in place of Loading, and comes by itself on the next visit
 away=true;await sub('projects');await panel('projects').getByText('Can’t reach your Machine right now.').waitFor();
 assert.equal(await panel('projects').getByText('Loading…').count(),0);
 away=false;asked=[];await sub('people');await panel('people').waitFor();await page.evaluate(()=>people('',true));await panel('people').getByText('Ivy Park').first().waitFor();asked=[];
 // Projects: Loading until its boards are in
 let go;hold=new Promise(r=>go=r);await sub('projects');await panel('projects').getByText('Loading…').waitFor();
 go();hold=null;await panel('projects').getByText('Paperkite').first().waitFor();
 assert.equal(asked.filter(p=>p==='all').length,1);
 // Back on People nothing asks for them, and Projects shows them at once while it asks again
 await sub('people');await panel('people').waitFor();await page.evaluate(()=>people('',true));
 hold=new Promise(r=>go=r);await sub('projects');
 assert.ok(await panel('projects').getByText('Paperkite').first().isVisible(),'the boards it had, at once');
 assert.equal(await panel('projects').getByText('Loading…').count(),0);
 const again=page.waitForResponse(r=>{const u=new URL(r.url());return u.pathname==='/api/graph'&&(u.searchParams.get('part')||'all')==='all'});
 go();hold=null;await(await again).finished();await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
 assert.equal(asked.filter(p=>p==='all').length,2);assert.ok(await panel('projects').getByText('Paperkite').first().isVisible());
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
