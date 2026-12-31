// On a phone an open message slides in from the right and back out as it was read: at its full width, its title, words
// and buttons in their place, never squeezed into a column (a window that closes loses its [open] layout while it still
// slides). An email, a chat and a message to read only in the Inbox, by the arrow and the phone's back, 390 and 430 px wide, light and dark.
// And Back out of a to-do's chat shows the to-dos, where they stood: after an email whose person's page was opened, then
// back, the arrow, To-dos and Chat, the Inbox came back with that email over it.
// Made-up messages, a stand-in server. SHOTS=<folder> saves the slide halfway.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

const root=fileURLToPath(new URL('..',import.meta.url)),shots=process.env.SHOTS;
const data=JSON.parse(execFileSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder))`],{cwd:root,encoding:'utf8',maxBuffer:1<<26}));
const rows=data.inbox.items,mail=rows.find(r=>r.channel==='email'),chat=rows.find(r=>r.channel==='whatsapp');
data.reply[mail.id].subject='Re: The booth quote for the spring fair and who brings the banner';
data.reply[mail.id].nodes={'mila@north.example':{node:'p:mila'}};
// a note, nothing to answer: the message viewer
const viewer={...mail,id:mail.id+9000,thread:'v'+mail.id,reply:false,why:'read_only'};rows.push(viewer);data.originals['event='+viewer.id]={originals:[{kind:'note',view:'note',source:'granola.note',event_id:viewer.id,from:'Notes',occurred_at:'2026-12-08T14:00:00Z',title:'Notes on the booth for the spring fair',body:'The booth has to be up by nine. '.repeat(20)}]};
const state={suggestions:Array.from({length:12},(_,i)=>({id:String(i+1).padStart(16,'0'),title:'To-do number '+(i+1),body:'Someone asked about this one on Monday.',status:'pending',scope:'work',created_at:new Date().toISOString(),event_ids:[i+1]})),promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]}};
const page0=await dashboardPage(),errors=[];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid'),J=x=>res.end(JSON.stringify(x));res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(page0);return}
 if(url.pathname==='/api/status')return J(state);
 if(url.pathname==='/api/inbox')return J(data.inbox);
 if(url.pathname==='/api/originals')return J(data.originals['event='+url.searchParams.get('event')]||{});
 if(url.pathname==='/api/email')return J({html:''});
 if(url.pathname==='/api/graph')return J(url.searchParams.get('node')?{id:'p:mila',kind:'person',name:'Mila Under',strength:2,last_at:'2026-12-08T14:00:00Z',signals:3,ids:[],side:'work',side_by:'messages',edited:[],emails:[],phones:[],profile:{},links:[],recent:[],around:[],open:{}}:{projects:[],people:[],quiet:[],new:[],orgs:[]});
 if(url.pathname==='/api/graph/timeline')return J({items:[],next:null,sources:{},total:0});
 if(url.pathname==='/api/action'){const b=JSON.parse(body||'{}');if(b.action==='card_chat')return J({session:true,status:'ok',active:false,cursor:'k',items:[{kind:'reply',text:'Done it.',at:Date.now()-6e4}]});
  const a=b.action==='message_reply'?data.reply[b.args?.event]:{};if(!a)res.statusCode=400;return J(a||{error:'Nothing to reply to'})}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
// Each part of the window on screen, from the window's own left edge
const parts=d=>{const D=d.getBoundingClientRect(),out={window:[0,Math.round(D.width)],scroll:Math.round(d.scrollTop),words:d.innerText.replace(/\s+/g,' ').trim()};
 for(const [i,e] of [...d.children].entries())if(e.checkVisibility()&&e.offsetHeight){const r=e.getBoundingClientRect();out[i+' '+(e.id||e.className||e.tagName)]=[r.left-D.left,r.top,r.width,r.height].map(Math.round)}
 return out};
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,colorScheme] of [[390,'light'],[390,'dark'],[430,'light'],[430,'dark']]){
  const context=await browser.newContext({viewport:{width,height:844},isMobile:true,hasTouch:true,colorScheme,locale:'en-US',serviceWorkers:'block'});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const p=await context.newPage();p.on('pageerror',e=>errors.push(e.message));
  await p.goto(`http://127.0.0.1:${server.address().port}/#conversations`);await p.locator('#ib-list .ib-row').first().waitFor();
  // Every slide stops halfway
  await p.evaluate(()=>{self.half=null;document.addEventListener('transitionrun',e=>{const d=e.target;if(!d.matches?.('dialog')||e.propertyName!=='translate')return;
   for(const a of d.getAnimations()){a.pause();a.currentTime=125}self.half=d.id},true)});
  const halfway=async id=>{await p.waitForFunction(id=>self.half===id,id,{timeout:6000});const m=await p.locator('#'+id).evaluate(parts);m.at=await p.locator('#'+id).evaluate(d=>Math.round(d.getBoundingClientRect().left));return m};
  const go=()=>p.evaluate(()=>{self.half=null;for(const a of document.getAnimations())if(a.playState==='paused')a.finish()});
  for(const [row,id,name] of [[mail,'send-dialog','email'],[chat,'send-dialog','chat'],[viewer,'email-dialog','viewer']])for(const by of ['arrow','back']){
   const why=`${name} by ${by} at ${width} ${colorScheme}`,shot=n=>shots&&p.screenshot({path:`${shots}/${name}-${by}-${n}-${width}-${colorScheme}.png`});
   await p.locator(`[data-ib-event="${row.id}"]`).tap();const into=await halfway(id).catch(async e=>{throw new Error(why+' '+await p.evaluate(()=>[self.half,location.hash,...[...document.querySelectorAll('dialog[open]')].map(d=>d.id+d.className),document.querySelector('#toast').textContent].join()))});await shot('in');
   assert.equal(into.window[1],width,why+': comes in at full width');await go();
   await p.waitForFunction(id=>{const d=document.getElementById(id);return d.open&&!document.getAnimations().some(a=>a.playState==='running'&&a.effect?.target===d)&&!d.querySelector('[aria-busy=true]')},id);await p.waitForTimeout(400);
   const was=await p.locator('#'+id).evaluate(parts);await shot('open');
   if(by==='arrow')await p.locator(`#${id} .snooze-heading>button:last-child`).tap();else await p.evaluate(()=>history.back());
   const {at,...out}=await halfway(id);await shot('out');assert.ok(at>0&&at<width,why+': slides out '+at);
   assert.deepEqual(out,was,why+': slides out as it was');
   await go();await p.waitForFunction(id=>!document.getElementById(id).checkVisibility(),id);await p.waitForTimeout(400)}
  await context.close()}
 for(const by of ['arrow','back']){
  const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,locale:'en-US',serviceWorkers:'block',reducedMotion:'reduce'});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const p=await context.newPage(),win=p.locator('#send-dialog[open]');p.on('pageerror',e=>errors.push(e.message));
  const tab=async t=>{await p.locator('#drawer-open').tap();await p.locator(`nav button[data-tab="${t}"]`).tap();await p.waitForFunction(t=>!document.getElementById(t).hidden&&!history.state?.drawer,t);await p.waitForTimeout(300)};
  await p.goto(`http://127.0.0.1:${server.address().port}/`);await p.locator('#suggestions .card').first().waitFor();
  await tab('conversations');await p.locator(`[data-ib-event="${mail.id}"]`).tap();await win.locator('a.cp-person').first().tap();
  await p.waitForFunction(()=>!document.querySelector('#people').hidden&&!document.querySelector('#send-dialog').open);
  await p.goBack();await win.locator('#send-thread').waitFor();await p.waitForTimeout(300);  // the email again, as it was
  await win.locator('.snooze-heading>button:last-child').tap();await win.waitFor({state:'detached'});
  await tab('inbox');await p.locator('#suggestions .card .more-actions>summary').first().tap();await p.waitForTimeout(100);await p.locator('#suggestions .card .more-actions>summary').first().tap();  // a menu opened at the top and closed again
  const link=p.locator('#suggestions .card-chat-link').nth(6);await link.scrollIntoViewIfNeeded();await p.waitForTimeout(100);const at=await p.evaluate(()=>scrollY);
  await link.tap();await p.locator('#chat-log .chat-msg').first().waitFor();
  if(by==='arrow')await p.locator('[data-chat-back]').tap();else await p.goBack();
  await p.waitForFunction(()=>!document.querySelector('#chat-log'));await p.waitForTimeout(700);
  const now=await p.evaluate(()=>({tab:[...document.querySelectorAll('main>section')].find(x=>!x.hidden).id,windows:[...document.querySelectorAll('dialog[open]')].map(d=>d.id),y:scrollY}));
  assert.deepEqual([now.tab,now.windows],['inbox',[]],`out of a chat by ${by}: the to-dos`);assert.ok(Math.abs(now.y-at)<=2,`where they stood ${at} ${now.y}`);
  await context.close()}
 assert.deepEqual(errors,[]);console.log('ok inbox phone back');
}finally{await browser?.close();server.close()}
