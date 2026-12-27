import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {spacingAudit} from './spacing_audit.mjs';
const {chromium}=await import('./browser.mjs');

// The shared menus, pickers and rows on a phone, measured (spacing_audit.mjs): words and icons in the middle of their row,
// equal steps, the same room above the first row and below the last, no word at a button's edge, no menu at the screen's,
// and room for a finger. One fixture, each opened once; nothing here waits for a fixed time.
// SHOTS=<folder> saves a screenshot of each.
const dashboard=await dashboardPage(),now=new Date().toISOString(),j=JSON.stringify,id=n=>String(n).repeat(16);
const cards=[{id:id(1),title:'Send the weekly numbers',body:'To the whole team.',status:'pending',scope:'work',created_at:now,event_ids:[1],due:'2026-11-02',
  repeats:{series:'s1',rule:{unit:'week',n:1},anchor:'2026-11-02',due:'2026-11-02',missed:0,next:'2026-11-09'}},
 {id:id(2),title:'Book the train',body:'Two seats.',status:'pending',scope:'personal',created_at:now,event_ids:[2]}];
const state={suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},inbox:true,
 locale:{locale:'en-US',language:'en',language_set:true,clock:'24'}};
const rows=['Dana Vale','Marin Lake','Ellis Reed'].map((who,i)=>({id:i+1,thread:'t'+i,kind:'whatsapp.message',account:'chat',channel:'whatsapp',who,what:'See you there',at:now,state:'unchecked',conversation_state:'open',waits:[]}));
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(j(state));return}
 if(url.pathname==='/api/inbox'){res.end(j({channels:[['whatsapp','WhatsApp']],next:null,items:rows,counts:{me:14,them:3,snoozed:0}}));return}
 if(url.pathname==='/api/action'&&JSON.parse(body).action==='card_chat'){res.end(j({session:false,active:false,status:null,items:[],cursor:null}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],shots=process.env.SHOTS;let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // One size and one theme: no rule here depends on the theme but a control's own ground, and dark has the most of those
 const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,colorScheme:'dark',reducedMotion:'reduce',locale:'en-US'});
 await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 const home='http://127.0.0.1:'+server.address().port,faults=[];
 const open=async(hash='')=>{await page.goto('about:blank');await page.goto(home+'/'+hash);await page.waitForFunction(()=>document.documentElement.classList.contains('on-touch'))};
 // what is measured: the box, and how many rows it has at least (an empty box finds no fault)
 const look=async(name,box,least)=>{await page.locator(box).first().waitFor();
  const {rows,found}=await page.evaluate(spacingAudit,box);
  if(shots)await page.screenshot({path:`${shots}/spacing-${name}.png`});
  assert.ok(found>=least,`${name}: ${found} rows and buttons measured, at least ${least} expected`);
  faults.push(...rows.map(r=>`${name}: ${r}`))};

 await open();await page.locator('#task-'+id(1)).waitFor();
 await look('to-do','#task-'+id(1),5);
 await page.locator(`#task-${id(1)} .more-actions>summary`).tap();await look('to-do menu',`#task-${id(1)} .more-menu`,2);
 await open();await page.locator(`#task-${id(1)} [data-repeat]`).tap();await page.locator('[data-repeat-skip]').waitFor();
 await look('repeat','.project-picker:has(.rp-list)',8);
 await open();await page.evaluate(i=>openSnooze(i),id(1));await look('snooze','#snooze-dialog[open]',5);
 await open();await page.locator('#drawer-open').tap();await page.waitForFunction(()=>document.querySelector('.app-side').getBoundingClientRect().left===0);
 await look('side menu','.app-side',10);
 // every count in it ends on one line, the pages' and the groups'
 const ends=await page.evaluate(()=>[...document.querySelectorAll('.app-side nav button>:last-child,.side-head .count')].filter(e=>/^\d+$/.test(e.textContent.trim())&&e.checkVisibility()).map(e=>e.getBoundingClientRect().right));
 assert.ok(ends.length>1&&Math.max(...ends)-Math.min(...ends)<=1.5,'counts end at '+ends);
 await open('#chat='+id(1));await page.locator('#chat-menu>summary').tap();await look('chat menu','#chat-menu .chat-menu-list',5);
 await open('#conversations');await page.locator('.ib-more>summary').tap();await look('inbox menu','.ib-more [role=menu]',2);
 await look('inbox','#ib-bar',3);
 assert.deepEqual(faults,[]);assert.deepEqual(errors,[]);
 // and the measure sees what it is for: a row with its words at the top, a word at a button's edge, a small button
 await page.evaluate(()=>{const s=document.createElement('style');s.textContent='.ib-more [role=menuitemradio]{align-items:start!important}#ib-bar .scope-filter>button{width:20px!important;padding:0!important;overflow:hidden}#ib-bar .scope-filter>button::before{content:none!important}';document.head.append(s)});
 const seen=(await page.evaluate(spacingAudit,'#ib-bar')).rows.join('\n');
 for(const rule of ['middle','edge','tap'])assert.match(seen,new RegExp('^'+rule,'m'),seen);
 console.log('Shared menus, pickers and rows on a phone: words in the middle, equal steps, room at the edges and for a finger');
}finally{await browser?.close();server.close()}
