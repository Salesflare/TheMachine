import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';

// The sidebar's Work or Personal filter (locale_prefs todo_scope) narrows the Inbox too. Its header used to read only
// "All channels", so a scoped Inbox looked like the personal chats were gone. It now says so atop the rows, the same
// line as atop To-dos ("Work only · Personal · Show all"), and Show all brings every conversation back in one tap.
// On a phone and side by side. INBOX_SCOPE_SHOTS=dir saves both themes.
const now='2026-12-11T10:00:00Z',shots=process.env.INBOX_SCOPE_SHOTS;
const dashboard=await dashboardPage();
const locale=()=>({locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},todo_scope:scope,saveable:true});
const state=()=>({suggestions:[],promises:[],decisions:[],analyses:[],deliveries:[],connectors:[],inbox:true,check:{},reminders:{},fleet:{on:false},locale:locale()});
const rows=Array.from({length:6},(_,i)=>({id:i+1,thread:'thread'+(i+1),kind:i%2?'whatsapp.message':'gmail.message',account:i%2?'phone':'mail',
 channel:i%2?'whatsapp':'email',area:i%2?'personal':'work',who:'Sender '+(i+1),what:'Message '+(i+1),at:new Date(Date.parse(now)-600e3*i).toISOString(),
 state:'unchecked',conversation_state:'open',waits:[],reply:null}));
let scope,areas=[],saved=[];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;
 const json=r=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(r))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status')return json(state());
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/api/inbox'){const area=q.get('area')||'';areas.push(area);
  return json({channels:[['email','Email'],['whatsapp','WhatsApp']],next:null,items:rows.filter(r=>!area||r.area===area),counts:{me:0,them:0,snoozed:0}})}
 if(url.pathname==='/api/action'&&req.method==='POST'){let body='';for await(const part of req)body+=part;const {action,args}=JSON.parse(body);
  if(action==='set_locale'){saved.push(args);if('todo_scope' in args)scope=args.todo_scope;return json(locale())}return json({})}
 if(url.pathname==='/api/events')return json([]);
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 json({});
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const {chromium}=await import('./browser.mjs');
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--disable-dev-shm-usage']});
 for(const [width,height,theme] of shots?[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]:[[390,844,'light'],[1440,900,'dark']]){
  scope='work';areas=[];saved=[];
  const mobile=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:theme,hasTouch:mobile,isMobile:mobile,
   locale:'en-US',timezoneId:'UTC',reducedMotion:'reduce',deviceScaleFactor:shots?2:1});
  await context.clock.setFixedTime(new Date(now));
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  const size=`${width}x${height}-${theme}`,note=page.locator('#ib-list .scope-note');
  await page.goto(`http://127.0.0.1:${server.address().port}/#conversations`);
  await page.waitForFunction(()=>document.querySelectorAll('#ib-list .ib-item').length===3,null,{timeout:10000});
  assert.deepEqual(areas,['work'],size+': the Inbox asked for work conversations only');
  // the filter says so atop the rows, the To-dos line itself, with the other area and the way back to all
  assert.equal(await note.count(),1,size+': a scoped Inbox says so');
  assert.equal((await note.innerText()).replace(/\s+/g,' ').trim(),'Work only · Personal · Show all',size);
  assert.ok(await page.evaluate(()=>{const n=document.querySelector('#ib-list .scope-note'),r=document.querySelector('#ib-list .ib-item');
   return n.getBoundingClientRect().bottom<=r.getBoundingClientRect().top},null),size+': above the first row');
  if(shots)await page.screenshot({path:`${shots}/inbox-scope-${size}.png`});
  // Show all: every conversation back, the filter saved on the Machine, the line gone
  await note.locator('[data-scope="all"]').click();
  await page.waitForFunction(()=>document.querySelectorAll('#ib-list .ib-item').length===6,null,{timeout:10000});
  assert.equal(areas.at(-1),'',size+': Show all asks for every conversation');
  assert.ok(saved.some(a=>a.todo_scope==='all'),size+': Show all is kept on the Machine');
  assert.equal(await note.count(),0,size+': no line once all show');
  if(shots)await page.screenshot({path:`${shots}/inbox-all-${size}.png`});
  assert.deepEqual(errors,[],size);
  await context.close();
 }
}finally{await browser?.close();server.close()}
