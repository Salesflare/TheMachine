import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// What the page does by itself never costs the owner anything: the poll's redraw of a person's page leaves a field or a
// birthday being edited alone and keeps the timeline's loaded rows and the place on the page; a Graph read that never
// answers doesn't stop To-dos from refreshing; an update waits for Talk, a recording, files on an unsent message and a
// message on its way. Made-up data.
const page=(await dashboardPage()).replace('__CSRF__','f'.repeat(64)).replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__','');
const NODE='email:ann@x.example',now=Date.now(),ago=m=>new Date(now-m*6e4).toISOString();
const state={ui_version:'v1',suggestions:[{id:'a'.repeat(16),title:'First job',body:'It waits.',status:'pending',scope:'work',created_at:ago(5),event_ids:[],next_actions:[]}],promises:[],
 suggestion_counts:{pending:1},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false}};
const mail=i=>({id:100+i,account_id:'m',kind:'gmail.message',occurred_at:ago(1440*(i+1)),title:'Mail '+i,from:'Ann',from_me:false,preview:'x'});
const all=Array.from({length:120},(_,i)=>mail(i));
const soon=Array.from({length:8},(_,i)=>({id:900+i,account_id:'m',kind:'calendar.event',occurred_at:new Date(now+864e5*(i+1)).toISOString(),title:'Meeting '+i}));
const part=(from,n=40)=>({items:all.slice(from,from+n),next:all.length>from+n?String(from+n):null});
const timeline=from=>({total:all.length,sources:{email:all.length},source:'',whose:'team',next:part(from).next,upcoming:from?[]:soon});
let hang=false,hung=0,reads=0,summary='soon';
const server=createServer(async(q,s)=>{for await(const _ of q);const u=new URL(q.url,'http://fixture.invalid'),p=u.pathname;
 const json=v=>{s.setHeader('Content-Type','application/json');s.end(JSON.stringify(v))};
 if(p==='/'){s.setHeader('Content-Type','text/html');return s.end(page)}
 if(p==='/api/status')return json(state);
 if(p==='/api/session')return json({csrf:'f'.repeat(64)});
 if(p==='/api/graph'){if(hang){hung++;return}reads++;if(!u.searchParams.get('node'))return json({people:[],projects:[],orgs:[],quiet:[],new:[]});
  return json({id:NODE,kind:'person',name:'Ann Lee',strength:2,closeness:'close',last_at:ago(60),signals:9,ids:['ann@x.example'],links:[],open:{},
   fields:[{id:4,name:'Renewal',type:'text',value:summary}],birthday:{value:'1990-12-09',source:'you'},recent:part(0).items,timeline:timeline(0)})}
 if(p==='/api/graph/timeline'){const from=+u.searchParams.get('cursor')||0;return json({...timeline(from),...part(from)})}
 if(p.startsWith('/api/'))return json(p==='/api/events'?[]:{});
 s.statusCode=404;s.end()});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 const context=await browser.newContext({viewport:{width:1300,height:900},locale:'en-US'}),p=await context.newPage();
 p.on('pageerror',e=>errors.push(e.message));
 await p.goto('http://127.0.0.1:'+server.address().port+'/#graph/'+encodeURIComponent(NODE));await p.locator('[data-field-edit]').waitFor();
 // The 30 s poll once the page is a minute old, up to where its answer is drawn (or left alone)
 const poll=async()=>{const n=reads;await p.evaluate(()=>{graphLoadedAt=Date.now()-61000;return refreshWhenReady()});
  for(const end=Date.now()+15000;reads===n;){assert.ok(Date.now()<end,'the poll read the page again');await new Promise(r=>setTimeout(r,20))}
  await p.waitForFunction(()=>!refreshes&&graphRequest&&!callsWaiting.size);await p.evaluate(async()=>{for(let i=0;i<6;i++)await new Promise(r=>requestAnimationFrame(r))})};
 const rows=()=>p.locator('.graph-events .graph-event:not([hidden])').count();
 const names=()=>p.locator('.graph-events .graph-event:not([hidden]) h4').allTextContents();

 // Loaded with Show more, scrolled down, all of Coming up opened: as it was after the poll, the new one on top
 const more=async()=>{const was=await rows();await p.locator('[data-ge-more]').click();await p.waitForFunction(n=>document.querySelectorAll('.graph-events .graph-event:not([hidden])').length>n,was)};
 await p.locator('[data-ge-soon]').click();await more();await more();await more();
 const had=await rows();assert.ok(had>40,`more than the first page (${had})`);
 const place=()=>p.evaluate(()=>{const e=document.querySelector('[data-event="150"]');return Math.round(e.getBoundingClientRect().top)});
 await p.evaluate(()=>document.querySelector('[data-event="150"]').scrollIntoView({block:'center'}));const at=await place();
 await poll();assert.equal(await rows(),had,'the rows stay');assert.equal(await place(),at,'and the place on the page');
 assert.equal(await p.locator('.ge-soon .graph-event:not([hidden])').count(),soon.length,'Coming up stays open');
 all.unshift({...mail(0),id:99,occurred_at:ago(30),title:'Fresh mail'});summary='later';
 await poll();assert.equal((await names())[0],'Fresh mail');assert.match(await p.locator('[data-field-edit]').textContent(),/later/,'the rest of the page is fresh');
 while(await p.locator('[data-ge-more]').count())await more();
 assert.deepEqual(await names(),all.map(e=>e.title),'the next pages go on from there: none twice, none left out');

 // Being edited: left alone by the poll; Cancel brings what came in meanwhile
 for(const [open,box,cancel] of [['[data-field-edit]','.field-inline input','[data-field-cancel]'],['[data-bday-edit]','.bday-edit [name=year]','[data-bday-cancel]']]){
  await p.locator(open).click();await p.locator(box).fill('1984');await p.locator(box).blur();summary+='+';
  await poll();assert.equal(await p.locator(box).inputValue(),'1984',box);
  await p.locator(cancel).click();await p.locator(box).waitFor({state:'detached'});await p.locator('[data-field-edit]',{hasText:summary}).waitFor()}

 // A Graph read that never answers: To-dos go on refreshing
 hang=true;await p.evaluate(()=>{graphLoadedAt=Date.now()-61000;refreshWhenReady()});
 for(const end=Date.now()+15000;!hung;){assert.ok(Date.now()<end,'the read went out');await new Promise(r=>setTimeout(r,20))}
 await p.waitForFunction(()=>!refreshes,null,{timeout:5000});
 state.suggestions[0].title='First job, changed';await p.evaluate(()=>{showTab('inbox');refreshWhenReady()});
 await p.locator('#task-'+'a'.repeat(16),{hasText:'First job, changed'}).waitFor();

 // An update waits while something is going on, also with the page hidden or untouched; then it may load
 const safe=what=>p.evaluate(what=>{Object.defineProperty(document,'hidden',{get:()=>true,configurable:true});
  try{if(what==='talk')talk={main:true,state:'live'};if(what==='mic')mic={state:'rec'};if(what==='files')chatPending=[{key:'k',state:'ok',id:'f'}];if(what==='sending')chatSaves.set({},'a');return updateSafe()}
  finally{talk=mic=null;chatPending=[];chatSaves.clear();delete document.hidden}},what);
 assert.deepEqual(await Promise.all(['talk','mic','files','sending',''].map(safe)),[false,false,false,false,true]);
 assert.deepEqual(errors,[]);
 console.log('quiet refresh dashboard: ok');
}finally{await browser.close();server.closeAllConnections();server.close()}
