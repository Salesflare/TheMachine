import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {createServer} from 'node:http';
const cat=await readCatalog('en'),english=(key,...args)=>catalogText(cat,key,...args);

// Done, Snooze and Undo in the Inbox while the Machine is slow to answer: the row leaves (or comes back) at once and the
// rest of the list stays on screen while it loads again in place. It used to be swapped for a bare "Loading…" until the
// slow reload came back (minutes on a busy Machine). A list that pages (30 rows a page), on a phone and side by side.
// INBOX_DONE_SHOTS=dir saves the list right after Done, in both themes.
const now='2026-12-11T10:00:00Z',shots=process.env.INBOX_DONE_SHOTS;
const [dashboard,scripts]=JSON.parse(execFileSync('python3',['-c','import json; from machine.web.serving import dashboard_files; print(json.dumps(dashboard_files("fixture", "owner", "/")))'],
 {cwd:new URL('../',import.meta.url),encoding:'utf8',maxBuffer:1<<24}));
const state={suggestions:[],promises:[],decisions:[],analyses:[],deliveries:[],connectors:[],inbox:true,check:{},reminders:{},fleet:{on:false},
 locale:{locale:'en-US',language:'en',language_set:true,clock:'24'}};
const make=()=>Array.from({length:70},(_,i)=>({id:i+1,thread:'thread'+(i+1),kind:'gmail.message',account:'mail',channel:'email',
 who:'Sender '+(i+1),what:'Subject '+(i+1),at:new Date(Date.parse(now)-600e3*i).toISOString(),state:'unchecked',conversation_state:'open',
 waits:i%3?[]:['me'],reply:null}));
// held: the Machine slow to answer the list (a promise its reads wait for)
let rows,prior,held=null,release=()=>{};
const hold=()=>{held=new Promise(r=>release=()=>{held=null;r()})};
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;
 const json=r=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(r))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(Object.hasOwn(scripts,url.pathname.slice(1))){res.setHeader('Content-Type','text/javascript');res.end(scripts[url.pathname.slice(1)]);return}
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/api/inbox'){if(q.has('event'))return json({row:rows.find(r=>r.id===+q.get('event'))});
  await held;
  const show=q.get('show'),open=rows.filter(r=>r.conversation_state==='open');
  const sel={inbox:open,me:open.filter(r=>r.waits.includes('me')),done:rows.filter(r=>r.conversation_state==='done'),all:rows}[show]||[];
  const at=+q.get('cursor')||0;
  return json({channels:[],next:at+30<sel.length?String(at+30):null,items:sel.slice(at,at+30),counts:{me:open.filter(r=>r.waits.includes('me')).length,them:0,snoozed:0}})}
 if(url.pathname==='/api/action'&&req.method==='POST'){let body='';for await(const part of req)body+=part;const {action,args}=JSON.parse(body);
  if(action!=='inbox_change')return json({});
  const row=rows.find(r=>r.id===args.event);
  if(args.choice==='times')return json({choices:[['2h',english('2 hours')]],until:null});
  if(args.choice==='undo'){Object.assign(row,prior);return json({status:'open'})}
  prior={...row};row.conversation_state=args.choice==='done'?'done':'snoozed';
  return json({status:row.conversation_state,until:args.choice==='snooze'?'2026-12-11T12:00:00Z':null,undo:'fixture-undo',linked:0})}
 if(url.pathname==='/api/events')return json([]);
 if(url.pathname==='/api/originals'){if(q.has('after'))return json({after:[]});const row=rows.find(r=>r.id===+q.get('event'));
  return json({originals:[{event_id:row.id,view:'email',kind:'email',source:row.kind,occurred_at:row.at,from:`${row.who} <sender@example.com>`,
   to:'owner@example.com',title:row.what,body:'Body of '+row.what,format:'text',attachments:[],reply:null}]})}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 json({});
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const {chromium}=await import('./browser.mjs');
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--disable-dev-shm-usage']});
 // INBOX_DONE_ONLY=390x844-dark: that size and theme alone
 for(const [width,height,theme] of (shots?[[390,844,'dark'],[390,844,'light'],[1440,900,'dark'],[1440,900,'light']]:[[390,844,'dark'],[1440,900,'light']])
  .filter(([w,h,th])=>!process.env.INBOX_DONE_ONLY||process.env.INBOX_DONE_ONLY===`${w}x${h}-${th}`)){
  rows=make();release();
  const mobile=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:theme,hasTouch:mobile,isMobile:mobile,
   locale:'en-US',timezoneId:'UTC',reducedMotion:'reduce',deviceScaleFactor:shots?2:1});
  await context.clock.setFixedTime(new Date(now));
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  const item=id=>page.locator(`#ib-list .ib-item:has([data-ib-event="${id}"])`);
  const listed=()=>page.evaluate(()=>({ids:[...document.querySelectorAll('#ib-list .pager-rows [data-ib-event]')].map(b=>+b.dataset.ibEvent),
   loading:!!document.querySelector('#ib-list .pager-loading')}));
  const toast=text=>page.locator('#toast.show').filter({hasText:english(text)});
  // the list as it stood, less the row (or with it back), and no "Loading…" in its place
  const stays=async(want,why)=>{const l=await listed();assert.equal(l.loading,false,`${why}: no Loading… over the list`);assert.deepEqual(l.ids,want,why)};
  const ids=from=>from.map(r=>r.id);
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.locator('#tab-inbox:not([hidden])').waitFor({state:'attached'});
  await page.locator('#tab-inbox').evaluate(el=>el.click());
  await item(1).waitFor();
  const first=ids(rows.slice(0,30));await stays(first,'the first page');
  // Done while the Machine is slow
  hold();
  if(mobile){const cdp=await context.newCDPSession(page),t0=Date.now()/1e3;let at=0;
   const touch=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}],timestamp:t0+(at+=.016)});
   const b=await item(1).boundingBox(),x=b.x+b.width/2-80,y=b.y+30;
   await touch('touchStart',x,y);for(let i=1;i<=12;i++)await touch('touchMove',x+b.width*.5*i/12,y);await touch('touchEnd')}
  else{await item(1).hover();await item(1).getByRole('button',{name:english('Mark done'),exact:true}).click()}
  const undo=toast('Marked done').getByRole('button',{name:english('Undo')});await undo.waitFor();
  if(shots)await page.screenshot({path:`${shots}/done-${width}x${height}-${theme}.png`,animations:'disabled'});
  await stays(first.slice(1),'Done takes the row out and keeps the rest');
  // Undo, still slow: the row back where it was
  await undo.click();await toast('Back on the list.').waitFor();
  await stays(first,'Undo puts the row back');
  release();await page.waitForFunction(()=>!document.querySelector('#ib-list .pager-loading'));await stays(first,'the reload in place');
  // To do: Done from the open conversation, slow
  await page.locator('[data-ib-show="me"]').click();await item(4).waitFor();
  const mine=ids(rows.filter(r=>r.waits.includes('me')).slice(0,30));await stays(mine,'To do');
  hold();
  await item(4).locator('.ib-row').click();
  await page.locator('#email-dialog[open] .snooze-heading').getByRole('button',{name:english('Mark done'),exact:true}).click();
  await toast('Marked done').waitFor();
  await stays(mine.filter(id=>id!==4),'Done from the open conversation takes its row out');
  release();await page.waitForFunction(()=>!document.querySelector('#ib-list .pager-loading'));
  // Snooze from the open one's Later picker, slow
  await item(7).locator('.ib-row').click();hold();
  await page.locator('#email-dialog[open] .snooze-heading').getByRole('button',{name:english('Snooze'),exact:true}).click();
  const preset=page.locator('#snooze-dialog[open]').getByRole('button',{name:english('2 hours')});await preset.waitFor();await preset.click();
  await toast('Snoozed it').waitFor();
  await stays(mine.filter(id=>id!==4&&id!==7),'Snooze takes the row out');
  release();await page.waitForFunction(()=>!document.querySelector('#ib-list .pager-loading'));
  assert.deepEqual(errors,[]);
  await context.close();
 }
 console.log('inbox done list dashboard ok');
}finally{release();await browser?.close();server.close()}
