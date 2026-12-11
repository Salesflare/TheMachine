import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {mkdirSync,readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet,trackRequests} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// A to-do and the Inbox open the same email with two long, unnamed addresses. Use the real handlers' answers
// (test_todo_open.py), and no accounts that can send. CONVERSATION_WIDTH_SHOTS saves the page and 3x headers/rows;
// CONVERSATION_WIDTH_PAGE points to a baseline checkout's dashboard.html when recording before the fix.
const baseline=process.env.CONVERSATION_WIDTH_PAGE;
const run=spawnSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',[
 'import json,sys,tempfile',
 'sys.path.insert(0, "tests")',
 'from test_todo_open import dump_long_conversation',
 'from machine.web.serving import dashboard_files',
 'with tempfile.TemporaryDirectory() as folder:',
 '    print(json.dumps([dump_long_conversation(folder)[1], dashboard_files("fixture", "owner", "/") if not sys.argv[1] else [None, {}]]))',
].join('\n'),baseline||''],{encoding:'utf8',maxBuffer:1<<26});
assert.equal(run.status,0,run.stderr);
const [data,[served,scripts]]=JSON.parse(run.stdout),dashboard=served||await dashboardPage(baseline),now='2026-12-08T15:00:00Z';
const state={inbox:true,suggestions:[{id:data.id,title:data.title,body:'Check the proposed times for the hall.',
 status:'pending',scope:'work',created_at:now,event_ids:[data.plain,data.event],source_line:'Email from the venue'}],
 promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
 review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]}};
const mail='<p>The setup schedule is below.</p><table id="schedule" style="min-width:960px;border-collapse:collapse">'+
 '<tr style="background:#edf0f3;text-align:left"><th>Exhibit</th><th>Delivery</th><th>Setup</th><th>Inspection</th><th>Doors</th></tr>'+
 '<tr><td>Lighting</td><td>7:00 AM</td><td>7:20 AM</td><td>7:45 AM</td><td>8:00 AM</td></tr></table>'+
 '<p>Use the east entrance for delivery.</p>';
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');
 const json=o=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(o??{}))};
 const asset=(type,path)=>{try{const file=readFileSync(new URL('../'+path,import.meta.url));res.setHeader('Content-Type',type);res.end(file)}
  catch{res.statusCode=404;res.end()}};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const script=scripts[url.pathname.slice(1)];
 if(typeof script==='string'){res.setHeader('Content-Type','text/javascript');res.end(script);return}
 if(url.pathname==='/api/session')return json({csrf:'fixture'});
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/originals')return json(data.originals[url.search.slice(1)]);
 if(url.pathname==='/api/inbox')return json(url.searchParams.has('event')?{row:data.row}:{items:[data.row],next:null});
 if(url.pathname==='/api/email')return json({html:Number(url.searchParams.get('event'))===data.event?mail:''});
 if(url.pathname==='/api/action'&&req.method==='POST'){
  let s='';for await(const c of req)s+=c;
  const {action}=JSON.parse(s);
  if(action==='message_reply')return json(data.reply);
  if(action==='message_info')return json(data.info);
  res.statusCode=400;return json({error:'Held in this test'});
 }
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark)return asset('image/svg+xml','dashboard/logos/mono/'+mark[1]+'.svg');
 const font={'/brand/sans.woff2':'inter-latin.woff2','/brand/serif.woff2':'source-serif-4-latin.woff2'}[url.pathname];
 if(font)return asset('font/woff2','brand/fonts/'+font);
 const icon={'/brand/avatar.png':'app-icon-192.png','/brand/avatar-blink.png':'avatar-blink.png'}[url.pathname];
 if(icon)return asset('image/png','brand/'+icon);
 return json({});
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const url='http://127.0.0.1:'+server.address().port+'/',shots=process.env.CONVERSATION_WIDTH_SHOTS;
const failures=[],errors=[];
const check=(result,label,measure)=>{if(!result)failures.push(label+': '+JSON.stringify(measure))};
const fits=d=>d.scrollWidth<=d.clientWidth;
const header=d=>{const r=d.getBoundingClientRect(),head=d.querySelector('.snooze-heading'),title=head.querySelector('.reply-name, .ci-top>b');
 const buttons=[...head.querySelectorAll(':scope>button')].filter(b=>b.checkVisibility()).map(b=>{
  const {x,y,width:w,height:h}=b.getBoundingClientRect(),hit=b.contains(document.elementFromPoint(x+w/2,y+h/2));
  return {w,h,hit,inBounds:x>=Math.max(0,r.left)-.5&&x+w<=Math.min(innerWidth,r.right)+.5&&
   y>=Math.max(0,r.top)-.5&&y+h<=Math.min(innerHeight,r.bottom)+.5};
 });
 return {scrollWidth:d.scrollWidth,clientWidth:d.clientWidth,buttons,
  text:title?.textContent,tooltip:title?.title,clipped:title?.scrollWidth>title?.clientWidth};
};
let browser;
try{
 if(shots)mkdirSync(shots,{recursive:true});
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[1440,900,'light'],[1440,900,'dark'],[1440,700,'dark'],[1280,650,'dark'],[390,844,'light'],[390,844,'dark']]:
  [[1440,900,'dark'],[390,844,'light']];
 for(const [width,height,colorScheme] of sizes){
  const phone=width===390,tag=[width+'x'+height,colorScheme].join('-');
  const context=await browser.newContext({viewport:{width,height},colorScheme,locale:'en-US',timezoneId:'UTC',
   isMobile:phone,hasTouch:phone,deviceScaleFactor:shots?3:1});
  await context.clock.setFixedTime(Date.parse(now));
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const page=await context.newPage(),win=page.locator('#send-dialog'),info=page.locator('#conv-info');
  trackRequests(page);page.on('pageerror',e=>errors.push(e.message));
  const shot=async(k,d)=>{if(!shots)return;
   assert.ok(await page.evaluate(async()=>{await document.fonts.ready;return [...document.images].filter(x=>x.checkVisibility()).every(x=>x.complete&&x.naturalWidth)}));
   const file=shots+'/'+k+'-'+tag;
   await page.screenshot({path:file+'.png',scale:'css'});
   await d.locator('.snooze-heading').screenshot({path:file+'-header.png'});
  };
  for(const inbox of [false,true]){
   const where=inbox?'inbox':'todo',label=where+' '+tag,holdFit=!baseline&&!inbox;
   let releaseFit;
   const fitHeld=new Promise(resolve=>releaseFit=resolve);
   if(holdFit)await page.route('**/lazy-mailfit-*.js',async r=>{await fitHeld;await r.continue()},{times:1});
   await page.goto(url+(inbox?'#conversations':''));
   if(inbox)await page.locator('#ib-list [data-ib-event="'+data.event+'"]').click();
   else await page.locator('#task-'+data.id+' [data-original="read"]').click();
   const frame=win.frameLocator('iframe.email-frame');
   await frame.locator('#schedule').waitFor();
   if(holdFit){
    assert.equal(await page.evaluate(()=>lazyIn('mailfit')),false,'the email shows while mailfit is still loading');
    releaseFit();
    await page.waitForFunction(()=>lazyIn('mailfit'));
   }
   await quiet(page);
   await shot(where,win);
   if(shots)await win.locator('.reply-last .mg-top').screenshot({path:shots+'/'+where+'-'+tag+'-sender.png'});
   const head=await win.evaluate(header);
   if(shots)console.log(label,JSON.stringify(head));
   const buttons=head.buttons.length===(inbox&&!phone?1:2)&&head.buttons.every(b=>b.inBounds&&b.hit&&b.w>=32&&b.h>=32);
   check(buttons,label+' header controls',head);
   check(fits(head),label+' dialog width',head);
   check(head.text===data.addresses.join(', ')&&head.tooltip===head.text&&(!phone&&!inbox?head.clipped:true),label+' full title',head);
   const senders=await win.locator('.mg-line b').evaluateAll(names=>names.map(b=>{
    const name=b.querySelector('.cp-person')||b,style=getComputedStyle(name);
    return {text:name.textContent,tooltip:b.title,clipped:b.scrollWidth>b.clientWidth||name.scrollWidth>name.clientWidth,
     ellipsis:style.display!=='inline'&&style.overflowX==='hidden'&&style.whiteSpace==='nowrap'&&style.textOverflow==='ellipsis'};
   }));
   check(senders.some(s=>s.clipped)&&senders.every(s=>s.text===data.addresses[0]&&s.tooltip===s.text&&(!s.clipped||s.ellipsis)),
    label+' truncated senders keep an ellipsis and the full name on hover',senders);
   const table=await win.locator('iframe.email-frame').evaluate(async f=>{
    const d=f.contentDocument.documentElement,t=f.contentDocument.querySelector('#schedule'),p=t.parentElement;
    const mask=()=>getComputedStyle(p).maskImage,atStart=mask();
    const last=t.querySelector('th:last-child'),right=p.getBoundingClientRect().right,hidden=last.getBoundingClientRect().left>=right;
    const scroll=left=>new Promise(resolve=>{
     const prev=p.scrollLeft;p.scrollLeft=left;
     if(p.scrollLeft===prev)resolve();else p.addEventListener('scroll',resolve,{once:true});
    });
    await scroll(p.scrollWidth);
    const x=p.scrollLeft;
    const atEnd=mask(),revealed=last.getBoundingClientRect().right<=right+1;
    await scroll(0);
    return {x,scrollWidth:d.scrollWidth,clientWidth:d.clientWidth,hidden,revealed,atStart,atEnd,backAtStart:mask()};
   });
   check(table.x>0&&fits(table),label+' only the table scrolls',table);
   check(table.hidden&&table.revealed&&table.atStart.startsWith('linear-gradient')&&table.atEnd==='none'&&table.backAtStart===table.atStart,
    label+' fade cues hidden columns until the last column comes into view',table);
   const plain=win.locator('[data-ev="'+data.plain+'"]');
   // It's folded in a thread that opens on the latest message.
   const older=win.locator('details.reply-near:has([data-ev="'+data.plain+'"])');
   if(!await older.evaluate(d=>d.open))await older.locator('summary').click();
   const link=plain.getByRole('link',{name:data.url,exact:true});
   await link.waitFor();
   const wrapped=await link.evaluate(a=>getComputedStyle(a).overflowWrap==='anywhere'&&a.getClientRects().length>1);
   check(wrapped&&(await win.evaluate(d=>d.scrollWidth<=d.clientWidth)),label+' long plain-text link wraps',wrapped);
   await win.evaluate(d=>{d.scrollTop=0;d.scrollLeft=0});
   await quiet(page);
   if(buttons){
    await win.locator('.reply-kebab').click();
    await win.getByRole('menuitem',{name:'Conversation info',exact:true}).click();
   }else await win.locator('.reply-av').click(); // capture the old info panel even when the old menu is out of bounds
   await info.locator('.ci-top>b').waitFor();await quiet(page);
   await shot(where+'-info',info);
   const infoHead=await info.evaluate(header);
   const {text,tooltip}=await info.locator('.ci-top>b').evaluate(b=>({text:b.textContent,tooltip:b.title}));
   check(fits(infoHead)&&infoHead.buttons.length===1&&infoHead.buttons[0].hit&&infoHead.buttons[0].inBounds&&
    text===head.text&&tooltip===text,label+' info title and close control',{infoHead,text,tooltip});
   await info.locator('[data-ci-close]').click();
   await info.waitFor({state:'hidden'});
   if(buttons&&(!inbox||phone)){
    await win.locator('.snooze-heading>button:last-child').click();
    await win.waitFor({state:'hidden'});
   }else if(!inbox){
    await win.evaluate(d=>d.close()); // The baseline's close button is clipped.
    await win.waitFor({state:'hidden'});
   }
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);
 assert.deepEqual(failures,[]);
 console.log('conversation width dashboard ok');
}finally{await browser?.close();server.close()}
