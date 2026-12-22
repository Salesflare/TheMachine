import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync,writeFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {catalogText,readCatalog} from './i18n-catalog.mjs';

const root=new URL('../',import.meta.url);
const [fixture,dashboard,scripts]=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c',`import json,sys,tempfile
from machine.web.serving import dashboard_files
sys.path.insert(0,'tests')
from test_whatsapp_delivery import dump
with tempfile.TemporaryDirectory() as folder:
    print(json.dumps([json.loads(dump(folder)), *dashboard_files('fixture', 'owner', '/')]))`],
 {cwd:fileURLToPath(root),encoding:'utf8',maxBuffer:1<<26}));
const wa=fixture.newest,mail=fixture.inbox.items.find(r=>r.channel==='email').id;
const unknown='The tools are in the shed.';
const cat=await readCatalog('en'),label=key=>catalogText(cat,key);
const shots=process.env.TICK_SHOTS,preview=process.env.TICK_PREVIEW_HOST;
let receipt=false,receiptReads=0,legacy=false;
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'}}};
const server=createServer(async(req,res)=>{
 const u=new URL(req.url,'http://example.invalid'),a=u.searchParams,send=(data,type='application/json')=>{res.setHeader('Content-Type',type);res.end(type==='application/json'?JSON.stringify(data):data)};
 if(u.pathname==='/')return send(dashboard,'text/html');
 const script=u.pathname.slice(1);if(Object.hasOwn(scripts,script))return send(scripts[script],'text/javascript');
 if(u.pathname==='/api/session')return send({csrf:'c'.repeat(64)});
 if(u.pathname==='/api/status')return send(state);
 if(u.pathname==='/api/inbox')return send(a.get('cursor')&&!['0',''].includes(a.get('cursor'))?{items:[],next:null}:fixture.inbox);
 if(u.pathname==='/api/originals'){
  if(a.has('before'))return send({around:{before:[],earlier:false}});
  if(a.has('after')){if(a.has('receipts'))receiptReads++;return send(receipt&&a.has('receipts')?
   (a.get('event')===String(fixture.channels.linkedin)?fixture.li_changed:fixture.changed):{after:[]})}
  return send(legacy&&a.get('event')===String(wa)?fixture.legacy:fixture.originals[a.get('event')]);
 }
 if(u.pathname==='/api/action'&&req.method==='POST'){
  let body='';for await(const chunk of req)body+=chunk;
  const b=JSON.parse(body);return send(b.action==='message_reply'?fixture.reply[b.args.event]:{});
 }
 if(u.pathname==='/api/email')return send({html:''});
 if(u.pathname==='/api/events')return send([]);
 if(u.pathname==='/api/person-photo')return send('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="#83a6a8" d="M0 0h32v32H0z"/><circle fill="#634735" cx="16" cy="14" r="7"/><path fill="#293c5b" d="M5 32a11 11 0 0 1 22 0"/></svg>','image/svg+xml');
 const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[u.pathname];
 if(brand)return send(readFileSync(new URL('brand/'+brand,root)),brand.endsWith('.png')?'image/png':'font/woff2');
 if(/^\/brand\/logos\/mono\/[a-z0-9_-]+\.svg$/.test(u.pathname)){
  try{return send(readFileSync(new URL('dashboard/logos/mono/'+u.pathname.split('/').at(-1),root)),'image/svg+xml')}catch{}
 }
 return send({});
});
await new Promise((resolve,reject)=>server.once('error',reject).listen(preview?+process.env.TICK_PREVIEW_PORT:0,preview||'127.0.0.1',resolve));
if(preview){console.log('Fixture preview:',Object.fromEntries(Object.entries(fixture.channels).map(([k,i])=>[k,'#conversations/'+i])));await new Promise(resolve=>server.on('close',resolve))}
const {chromium}=await import('./browser.mjs');
const errors=[],results=[],alignment=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[1440,900],[1440,700],[390,844]]:[[1440,900],[390,844]];
 for(const [width,height] of sizes)for(const theme of ['light','dark']){
  receipt=false;
  const c=await browser.newContext({viewport:{width,height},deviceScaleFactor:3,colorScheme:theme,locale:'en-US',timezoneId:'UTC'});
  await c.clock.setFixedTime(Date.parse('2026-12-11T15:00:00Z'));
  await c.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const p=await c.newPage();p.on('pageerror',e=>errors.push(e.message));
  const base=`http://127.0.0.1:${server.address().port}/`,key=`${width}x${height}-${theme}`;
  const open=async id=>{
   await p.goto(`${base}?thread=${id}${legacy?'&bridge=legacy':''}#conversations${width>900?'/'+id:''}`);
   if(width<900){const row=p.locator('#ib-list .ib-item',{has:p.locator(`[data-ib-event="${id}"]`)});await row.locator('[data-ib-reply],.ib-row').first().click()}
  };
  const ctx=p.locator('#send-ctx'),ticks=ctx.locator('.msg-tick');
  const unknownBubble=ctx.locator('.convo-say',{hasText:unknown}),unknownTime=unknownBubble.locator('time');
  await open(wa);
  await ticks.last().waitFor();
  assert.deepEqual(await ticks.evaluateAll(nodes=>nodes.map(n=>[n.getAttribute('aria-label'),n.querySelector('title').textContent,n.querySelector('path').getAttribute('d').split(/M/i).length])),
   ['Read','Delivered','Sent'].map((k,i)=>[label(k),label(k),i===2?2:3]));
  assert.equal(await ctx.locator('.convo-turn:not(.me) .msg-tick').count(),0);
  assert.equal(await unknownBubble.locator('[role=img]').count(),0,'no tick with no delivery evidence');
  assert.ok(await unknownTime.isVisible());
  await p.evaluate(()=>document.fonts.ready);
  if(shots){
   await p.screenshot({path:`${shots}/whatsapp-${key}.png`,scale:'css',animations:'disabled'});
   await ctx.locator('.convo-turn.me').last().screenshot({path:`${shots}/outgoing-3x-${key}.png`,animations:'disabled'});
  }
  const checkInk=async(channel,marks)=>{for(const mark of await marks.all()){
   // Text is drawn snapped to whole pixels and the check is not, so where a row happens to land (a fraction of a pixel
   // down the list) moves the digits up to a pixel against the check, differently on each system. Each row is
   // measured landed on a whole pixel (nudged by that fraction, put back after), so the check is what is measured.
   const turn=mark.locator('xpath=ancestor::*[contains(concat(" ",@class," ")," convo-turn ")][1]');
   await turn.evaluate((el,time)=>{el.style.position='relative';el.style.top='0px';const y=time.getBoundingClientRect().y;el.style.top=(Math.round(y)-y)+'px'},
    await mark.locator('xpath=preceding-sibling::time').elementHandle());
   const name=await mark.getAttribute('data-delivery')||'unknown',time=await mark.locator('xpath=preceding-sibling::time').boundingBox(),box=await mark.boundingBox();
   const x=Math.floor(time.x)-2,y=Math.floor(time.y)-2,w=Math.ceil(box.x+box.width)-x+2,h=Math.ceil(time.y+time.height)-y+2;
   const save=shots?`${shots}/ink-${channel}-${name}-${key}.png`:undefined;
   const png=await p.screenshot({path:save,clip:{x,y,width:w,height:h},animations:'disabled'});
   const ink=await p.evaluate(async({data,split})=>{
    const b=await createImageBitmap(new Blob([Uint8Array.from(atob(data),c=>c.charCodeAt(0))],{type:'image/png'}));
    const c=new OffscreenCanvas(b.width,b.height).getContext('2d',{willReadFrequently:true});
    c.drawImage(b,0,0);const D=c.getImageData(0,0,b.width,b.height).data,at=(x,y)=>(y*b.width+x)*4;
    const rgb=(x,y)=>[...D.slice(at(x,y),at(x,y)+3)],bg=rgb(0,0);
    const luma=p=>p.map(v=>v/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4).reduce((n,v,i)=>n+v*[.2126,.7152,.0722][i],0);
    const bounds=(start,end)=>{
     const diff=(x,y)=>Math.max(...rgb(x,y).map((v,i)=>Math.abs(v-bg[i])));
     let max=0,color=bg,bot=-1,left=b.width,right=-1,top=b.height;
     for(let x=start;x<end;x++)for(let y=0;y<b.height;y++){const d=diff(x,y);if(d>max){max=d;color=rgb(x,y)}}
     for(let x=start;x<end;x++)for(let y=0;y<b.height;y++)if(diff(x,y)>max/2){left=Math.min(left,x);right=Math.max(right,x);top=Math.min(top,y);bot=Math.max(bot,y)}
     const [dark,light]=[luma(bg),luma(color)].sort((a,b)=>a-b);
     return {left,right,top,bot,contrast:(light+.05)/(dark+.05)};
    };
    const t=bounds(2,split),s=bounds(split,b.width-1);
    return s.bot<0?{inkWidth:0}:{bottomDelta:(s.bot-t.bot)/3,centerDelta:(s.bot+s.top-t.bot-t.top)/6,gap:(s.left-t.right-1)/3,contrast:s.contrast,inkWidth:(s.right-s.left+1)/3};
   },{data:png.toString('base64'),split:Math.round(((time.x+time.width+box.x)/2-x)*3)});
   await turn.evaluate(el=>{el.style.position='';el.style.top=''});
   results.push({key,channel,name,...ink});
   if(name==='unknown'){assert.equal(ink.inkWidth,0,`${key}: no painted check mark`);continue}
   const offset=channel==='signal'?ink.centerDelta:ink.bottomDelta;
   if(!(Math.abs(offset)<=.5))alignment.push(`${key}/${channel}/${name}: ${offset}px`);
   assert.ok(ink.contrast>=3,`${key}/${channel}/${name} contrast: ${ink.contrast}`);
  }};
  await checkInk('whatsapp',ctx.locator('[data-delivery-id]'));
  const stable=await ticks.first().evaluate(n=>(window.tickBubble=n.closest('.convo-say'),window.tickBubble.textContent));
  const before=[await unknownBubble.boundingBox(),await unknownTime.boundingBox()];
  const reads=receiptReads;
  receipt=true;
  await p.evaluate(()=>threadRefresh());
  await unknownBubble.locator('.msg-tick[data-delivery="read"]').waitFor();
  assert.equal(await ctx.locator('.msg-tick[data-delivery="read"]').count(),3,'delivered and previously unknown receipts advanced');
  const now=[await unknownBubble.boundingBox(),await unknownTime.boundingBox()],edge=([b,t])=>b.x+b.width-t.x-t.width;
  const [a,b]=[before[0],now[0]];
  assert.ok(Math.abs(b.x+b.width-a.x-a.width)<.6&&b.y===a.y&&b.height===a.height&&Math.abs(b.width-a.width-19)<.6,`the bubble keeps its place and grows by the tick alone: ${JSON.stringify([a,b])}`);
  assert.ok(Math.abs(edge(before)-12)<.6&&Math.abs(edge(now)-31)<.6,`the time ends at the bubble's edge until its tick comes in: ${edge(before)} ${edge(now)}`);
  assert.ok(receiptReads>reads,'existing thread refresh asked for receipt-only changes');
  assert.equal(await p.evaluate(()=>window.tickBubble.isConnected&&window.tickBubble.textContent),stable);
  const pill=ctx.locator('button.thread-new');assert.equal(await pill.isVisible(),false);
  legacy=true;
  await open(wa);
  await unknownTime.waitFor();
  assert.equal(await ticks.count(),0,'an old bridge shows only times');
  assert.equal(await ctx.locator('.convo-turn.me time').count(),4);
  legacy=false;
  await open(mail);
  await p.waitForFunction(()=>document.querySelector('#send-dialog[open] .email,#send-dialog[open] #send-ctx,#email-dialog[open] .email'));
  assert.equal(await p.locator('dialog[open] .msg-tick').count(),0);
  if(shots)await p.screenshot({path:`${shots}/email-${key}.png`,scale:'css',animations:'disabled'});
  for(const [channel,id] of Object.entries(fixture.channels)){
   receipt=false;
   await open(id);
   const style=ctx.locator(`[data-tick-style="${channel}"]`);
   await style.last().waitFor({state:'attached'});
   assert.equal(await ctx.locator('.convo-turn:not(.me) [data-delivery-id]').count(),0);
   // the room for the time is the time's own: its last words never run into it, whatever stands beside the time
   const over=await ctx.locator('.convo-say:has(>.convo-t)').evaluateAll(says=>says.map(s=>{const r=document.createRange();r.selectNodeContents(s.querySelector('.convo-said'));
    const l=[...r.getClientRects()].at(-1),t=s.querySelector('.convo-t time').getBoundingClientRect();return l.bottom>t.top+2&&t.left-l.right<4?s.textContent:''}).filter(Boolean));
   assert.deepEqual(over,[],`${channel}: a time over the words`);
   const states=await style.evaluateAll(nodes=>nodes.map(n=>n.dataset.delivery||null));
   if(channel==='signal'){
    assert.deepEqual(states,['read','delivered','sent',null,'sent']);
    assert.deepEqual(await style.evaluateAll(nodes=>nodes.map(n=>[n.querySelectorAll('circle').length,n.querySelector('circle')?.getAttribute('fill')||null])),
     [[2,'currentColor'],[2,'var(--tick-back)'],[1,'var(--tick-back)'],[0,null],[1,'var(--tick-back)']]);
   }else if(channel==='telegram'){
    assert.deepEqual(states,['read','sent','sent',null,'sent']);
   }else{
    assert.deepEqual(states,['read','sent',null,null]);
    assert.equal(await ctx.locator('.msg-sent').textContent(),label('Sent'));
    const seen=ctx.locator('.msg-seen');
    assert.equal(await seen.getAttribute('aria-label'),label('Seen'));
    await p.waitForFunction(()=>document.querySelector('#send-ctx .msg-seen img')?.naturalWidth>0);
    const [avatar,bubble]=[await seen.boundingBox(),await seen.locator('xpath=ancestor::div[contains(@class,"convo-say")]').first().boundingBox()];
    assert.ok(avatar.y>=bubble.y+bubble.height,'the seen avatar is below the bubble');
   }
   if(shots){
    await p.evaluate(()=>document.fonts.ready);
    await p.screenshot({path:`${shots}/${channel}-${key}.png`,scale:'css',animations:'disabled'});
    await ctx.locator(`.convo-turn.me:has([data-tick-style="${channel}"][data-delivery="read"])`).screenshot({path:`${shots}/${channel}-outgoing-3x-${key}.png`,animations:'disabled'});
   }
   if(channel!=='linkedin')await checkInk(channel,style);
   if(channel==='signal'){
    // Allow for the different last digits in the timestamps and raster rounding.
    const gaps=results.filter(r=>r.key===key&&r.channel===channel&&r.gap!=null).map(r=>r.gap);
    const spread=Math.max(...gaps)-Math.min(...gaps);
    if(spread>1)alignment.push(`${key}/signal timestamp gap spread: ${spread.toFixed(2)}px (expected at most 1px)`);
   }
   if(channel==='linkedin'){
    receipt=true;
    await p.evaluate(()=>threadRefresh());
    await style.last().locator('xpath=self::*[@data-delivery="read"]').waitFor();
    assert.equal(await ctx.locator('.msg-seen').count(),1,'the old Seen marker was removed');
    assert.equal(await ctx.locator('.msg-tick').count(),0);
   }
  }
  await p.goto(base+'?inbox=1#conversations');
  for(const [channel,id] of Object.entries(fixture.channels)){
   const row=p.locator(`[data-ib-event="${id}"]`);
   await row.waitFor();
   const preview=row.locator('.ib-what');
   assert.equal(await preview.evaluate(el=>el.firstElementChild?.getAttribute('data-delivery')||null),channel==='linkedin'?null:'sent');
   if(shots)await row.screenshot({path:`${shots}/${channel}-inbox-3x-${key}.png`,animations:'disabled'});
  }
  await p.waitForFunction(()=>typeof state!=='undefined'&&state);
  await p.evaluate(([title,text])=>lazyRun('whatsnew',()=>whatsNewOpen({entries:[{title,text,art:'ticks'}]})),
   [label('See when your chat messages are read'),label('The Inbox shows check marks for Signal and Telegram and a Seen marker for LinkedIn when those apps report a read.')]);
  await p.locator('#whats-new .wn-art svg path.k').waitFor();
  if(shots)await p.screenshot({path:`${shots}/whats-new-${key}.png`,scale:'css',animations:'disabled'});
  await c.close();
 }
 assert.deepEqual(errors,[]);
 if(shots)writeFileSync(shots+'/ink-results.json',JSON.stringify(results,null,2)+'\n');
 assert.deepEqual(alignment,[],'painted check alignment to timestamps');
 console.log('Four chat styles, unknown and old bridge states, in-place refresh, and email without ticks: OK');
}finally{await browser?.close();server.close()}
