import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Done on one Inbox conversation after the other while the Machine is still saving the first: each is saved and leaves
// the list at once, the list that loads after the first doesn't bring the others back, and one that couldn't be saved
// comes back with why. The same conversation pressed twice is one change. Made-up data.
const page=(await dashboardPage()).replace('__CSRF__','f'.repeat(64)).replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__','');
const iso=new Date().toISOString();
const state={ui_version:'v1',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],
 inbox:true,check:{},reminders:{},fleet:{on:false}};
const rows=[1,2,3,4].map(i=>({id:i,thread:'th'+i,kind:'whatsapp.message',account:'chat',channel:'whatsapp',who:'Person '+i,what:'Hello '+i,at:iso,state:'unchecked',conversation_state:'open',waits:[],reply:null}));
const calls=[],answer=new Map();let lists=0;
const server=createServer(async(q,s)=>{let raw='';for await(const c of q)raw+=c;const u=new URL(q.url,'http://fixture.invalid');
 const json=(v,code=200)=>{s.statusCode=code;s.setHeader('Content-Type','application/json');s.end(JSON.stringify(v))};
 if(u.pathname==='/'){s.setHeader('Content-Type','text/html');return s.end(page)}
 if(u.pathname==='/api/status')return json(state);
 if(u.pathname==='/api/session')return json({csrf:'f'.repeat(64)});
 if(u.pathname==='/api/inbox'){lists++;return json({channels:[],next:null,items:rows.filter(r=>r.conversation_state==='open'),counts:{}})}
 if(u.pathname==='/api/action'){const {action,args}=JSON.parse(raw||'{}');if(action!=='todo_ready')calls.push({action,args});if(action!=='inbox_change')return json({});
  const ok=await new Promise(r=>answer.set(args.event,r));if(!ok)return json({error:'Not saved.'},400);
  rows.find(r=>r.id===args.event).conversation_state='done';return json({status:'done',undo:'u',linked:0})}
 if(u.pathname.startsWith('/api/'))return json(u.pathname==='/api/events'?[]:{});
 s.statusCode=404;s.end()});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 const context=await browser.newContext({viewport:{width:1300,height:900},locale:'en-US'}),p=await context.newPage();
 p.on('pageerror',e=>errors.push(e.message));
 await p.goto('http://127.0.0.1:'+server.address().port+'/');await p.waitForFunction(()=>state?.suggestions&&drawnWhole);
 await p.evaluate(()=>showTab('conversations'));await p.locator('[data-ib-event="4"]').waitFor();
 const listed=()=>p.locator('#ib-list [data-ib-event]').evaluateAll(b=>b.map(x=>+x.dataset.ibEvent));
 const press=async id=>{await p.evaluate(id=>document.querySelector(`[data-ib-act="done"][data-ib-id="${id}"]`).click(),id);await waitForAction(calls,c=>c.action==='inbox_change'&&c.args.event===id)};
 await press(1);await press(2);await press(3);
 assert.deepEqual(await listed(),[4],'each leaves the list at the press');
 await p.evaluate(()=>{ibSaveNow(2,'done')});  // pressed again while it's being saved
 // the first is saved: the list loads again, from a Machine that doesn't have the other two yet
 const before=lists;answer.get(1)(true);
 for(const end=Date.now()+15000;lists===before;){assert.ok(Date.now()<end,'the list loaded again');await new Promise(r=>setTimeout(r,20))}
 await p.waitForFunction(()=>!ibFreshBusy);assert.deepEqual(await listed(),[4],'the others don’t come back with it');
 answer.get(3)(false);await p.locator('#toast',{hasText:'Not saved.'}).waitFor();
 assert.deepEqual(await listed(),[3,4],'one that wasn’t saved is back');
 answer.get(2)(true);await p.waitForFunction(()=>!Object.keys(ibBusy).length&&!ibFreshBusy);assert.deepEqual(await listed(),[3,4]);
 assert.deepEqual(calls.filter(c=>c.action==='inbox_change').map(c=>c.args.event),[1,2,3]);
 assert.deepEqual(errors,[]);
 console.log('inbox two at once dashboard: ok');
}finally{await browser.close();server.close()}
