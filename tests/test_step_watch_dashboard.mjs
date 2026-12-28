// After the owner presses a step that isn't a message (a calendar change, a document, Linear, Drive), the to-do shows its end
// within seconds, as a message does: the page reads again every 2 s while it goes out, not at the ordinary poll. A merge, which
// takes minutes, isn't polled like that. Made-up data, a local fixture server, nothing sent.
import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage(),now=new Date().toISOString(),ID='1111111111111111';
const STEPS={email:{to:['robin@north.example'],subject:'Hello',body:'Hi Robin!'},
 calendar:{op:'create',title:'Bowling with Robin',when:'Fri, Jan 1, 2027, 20:00 to 21:00',calendar_name:'alex@home.example',start:'2027-01-01T20:00:00+01:00',end:'2027-01-01T21:00:00+01:00',all_day:false,location:'',notes:''},
 doc_write:{op:'append',title:'Plan',text:'A line'},linear:{op:'comment',title:'ABC-1',body:'Done'},drive:{op:'rename',title:'Plan',name:'Plan 2'},merge:{summary:'A fix'}};
let kind='email',errors=[];
const card=()=>{const a={kind,label:'Go',revision:'aaaaaaaaaaa1',account_id:'one',...STEPS[kind],state:{status:'sending'}};
 return {id:ID,title:'A step under way',body:'Agreed.',status:'prepared',scope:'work',origin:'owner',created_at:now,event_ids:[1],action_status:a.state,next_action:a,next_actions:[a]}};
const server=createServer(async(req,res)=>{for await(const _ of req);const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[card()],promises:[],suggestion_counts:{prepared:1},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:true,fleets:[]}}));return}
 res.statusCode=url.pathname.startsWith('/api/')?200:404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(kind of Object.keys(STEPS)){
  const context=await browser.newContext({viewport:{width:1440,height:900},locale:'en-GB'}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(kind+': '+e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);await page.locator('#task-'+ID).waitFor();
  // The next reads of the state: two within seconds while it is watched, at most one for a merge
  const again=async()=>{let n=0;const end=Date.now()+6500;while(n<2&&await page.waitForRequest(r=>new URL(r.url()).pathname==='/api/status',{timeout:Math.max(1,end-Date.now())}).then(()=>true,()=>false))n++;return n};
  await again();const n=await again();
  if(kind==='merge')assert.ok(n<=1,`merge: read ${n} times in 6.5 s`);else assert.equal(n,2,`${kind}: read ${n} times in 6.5 s`);
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('ok');
}finally{await browser?.close();server.close()}
