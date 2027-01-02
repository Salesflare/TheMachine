import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFileSync} from 'node:fs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Capture in the box of a line in Chat (dashboard/main-chat-capture.js): what is hidden is in none of the picture's pixels, whatever its length, and nothing leaves the
// page by itself. What starts hidden is the Machine's to say (tests/test_chat_capture.py). Made-up people.
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),EXCHANGES=JSON.parse(readFileSync(new URL('capture_exchanges.json',import.meta.url),'utf8'));
const at=new Date().toISOString(),line=(id,who,text)=>({id,ident:'line-'+id,at,via:'app',who,text});
let on=true,lines=[],asked=[],capture=null,refuse='';
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname.startsWith('/brand/')){try{res.setHeader('Content-Type',url.pathname.endsWith('webp')?'image/webp':'application/octet-stream');res.end(readFileSync(new URL('..'+url.pathname,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');asked.push(r.action);
  if(r.action==='main_chat_view'){const mark='m'+lines.length+on;res.end(JSON.stringify((r.args||{}).mark===mark?{same:true,mark}:{lines,older:false,todos:{},thinking:false,working:null,mark,...(on?{capture:true}:{})}));return}
  if(r.action==='main_chat_capture'){if(refuse){res.statusCode=409;res.end(JSON.stringify({error:refuse}));return}res.end(JSON.stringify(capture));return}
  res.end('{"ok":true}');return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],away=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const open=async(phone,more={})=>{const context=await browser.newContext({viewport:{width:phone?390:1440,height:844},isMobile:phone,hasTouch:phone,locale:'en-US',serviceWorkers:'block',reducedMotion:'reduce',acceptDownloads:true,...more}),page=await context.newPage();
 page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(!r.url().startsWith(base)&&!/^(data|blob):/.test(r.url()))away.push(r.url())});await page.goto(base+'#chat');await page.locator('#mc-log').getByText(lines.at(-1).text).waitFor();return {context,page}};
// A text as the Machine hands it, with these words hidden
const units=(text,secrets)=>{let p=[[text,0]];for(const s of secrets)p=p.flatMap(([t,h])=>h?[[t,h]]:t.split(new RegExp('('+s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','i')).map((x,i)=>[x,i%2]).filter(([x])=>x));return [{p}]};
const shot=(page,name)=>process.env.SHOTS&&page.screenshot({path:process.env.SHOTS+'/'+name+'.png'});
try{
 lines=[line(1,'owner','How long did I spend on that logo?'),line(2,'machine','Six weeks. It is a circle, says Marnix.')];
 const logo=()=>({ids:[1,2],lines:[{who:'owner',units:units(lines[0].text,[])},{who:'machine',units:[{p:[['Six weeks.',0]]},{p:[['It is a circle, says ',0],['Marnix',1],['.',0]]},{p:[['so very round, Ottoline',2,[['so very round, ',0],['Ottoline',1]]]]}]}]});
 // Off: the box is as it was
 on=false;{const {context,page}=await open(false);await page.locator('#mc-log').getByText('Six weeks').click();await page.locator('.rx-line').waitFor();assert.equal(await page.locator('[data-rx-capture]').count(),0);await context.close()}
 on=true;
 // In the pixels: the same picture whatever stood under the bars, and none of it was ever given to the canvas
 {const {context,page}=await open(false);await page.evaluate(()=>Promise.all([lazyPart('milestone'),lazyPart('capture')]));
  for(const [n,x] of EXCHANGES.entries()){const secrets=[...x.secrets].sort((a,b)=>b.length-a.length);
   const sent=swap=>({ids:[1],lines:[['owner',x.owner],['machine',x.machine]].map(([who,text])=>({who,units:units(text,secrets).map(u=>({p:u.p.map(([t,h])=>[h&&swap?swap:t,h])}))}))});
   const got=await page.evaluate(async([list,size,dark])=>{const out=[],told=[],was=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(s,...a){told.push(s);return was.call(this,s,...a)};
    for(const d of list){const {cv}=await captDraw(captTake(d),size,dark);out.push(cv.toDataURL('image/png'))}CanvasRenderingContext2D.prototype.fillText=was;return [out.every(u=>u===out[0]),told.join(''),out[0].length]},
    [[sent(''),sent('x'),sent('Somebody with a very long name indeed')],n%2?'tall':'square',n%3>0]);
   assert.ok(got[0],`the picture of ${n} tells what is hidden`);assert.ok(got[2]>50000);
   for(const s of secrets)assert.ok(!got[1].toLowerCase().includes(s.replace(/\s/g,'').toLowerCase()),`${n}: ${s}`)}
  // A chart whose amounts are hidden has bars in five steps, so one amount doesn't give the others
  const chart=v=>({ids:[1],lines:[],part:{kind:'chart',title:[],rows:v.map(h=>({name:[['Jul',0]],cells:[[['$'+h,1]]],from:0,high:h}))}});
  assert.ok(await page.evaluate(async([a,b])=>{const d=async x=>(await captDraw(captTake(x),'square',false)).cv.toDataURL();return await d(a)===await d(b)},[chart([.41,.77,1]),chart([.58,.62,1])]));
  // However much there is, it stays in the picture and clear of him
  const much=Array.from({length:60},(_,i)=>({p:[[`This is sentence ${i} about nothing at all. `,0]],go:i%5>0})),rows=Array.from({length:12},(_,i)=>({name:[['Something '+i,0]],cells:[[['some',0]]]}));
  for(const size of ['square','tall'])for(const part of [null,{kind:'rows',title:[['Things',0]],rows,more:true}]){
   const m=await page.evaluate(async([d,size])=>{const {scene}=await captDraw(captTake(d),size,true);return {cut:scene.cut,low:Math.max(...scene.items.map(o=>o.y+(o.h||(o.f?captHigh(o.f):0)))),H:scene.H,him:scene.him.y,on:!!scene.on,small:Math.min(...scene.items.filter(o=>o.f).map(o=>o.f.px))}},[{ids:[1],lines:[{who:'machine',units:much}],...(part?{part}:{})},size]);
   assert.ok(m.cut&&m.low<(m.on?m.H-20:m.him+60)&&m.small>=28,JSON.stringify([size,m]))}
  // Shown again, a name in Arabic is drawn in whole words (its letters join), from the right
  assert.deepEqual(await page.evaluate(async()=>{const s=captTake({ids:[1],lines:[{who:'machine',units:[{p:[['نعم، فاطمة الزهراني ردت أمس من جدة.',1]]}]}]});s.lines[0].units[0].tok[0].hid=false;
   const {scene}=await captDraw(s,'square',true),f=scene.items.find(o=>o.f).f;return [f.rtl,f.lines.flatMap(l=>l.items.map(i=>i.text)).join(' ')]}),[true,'نعم، فاطمة الزهراني ردت أمس من جدة.']);
  await context.close()}
 // From the line's own box to the file
 for(const phone of [false,true]){capture=logo();asked=[];const {context,page}=await open(phone),press=l=>phone?l.tap():l.click(),box=page.locator('#ms-share[open]');
  await press(page.locator('#mc-log').getByText('Six weeks'));await shot(page,'box-'+phone);await press(page.locator('[data-rx-capture]'));await box.waitFor();await page.locator('.capt-word').first().waitFor();await shot(page,'dialog-'+phone);
  assert.ok(await box.getByText('Check it before you share.').isVisible());assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
  assert.ok(await box.evaluate(d=>d.scrollWidth<=d.clientWidth+1));
  assert.equal(await page.locator('.capt-word[aria-pressed="true"]').count(),2);
  const src=()=>page.locator('.ms-preview').getAttribute('src'),after=async act=>{const was=await src();await act();await page.waitForFunction(w=>document.querySelector('.ms-preview').src!==w&&!document.querySelector('.ms-acts button').disabled,was)};
  // A word hides and shows; what somebody else wrote asks once
  await after(()=>press(page.getByRole('button',{name:'Hide “circle”'})));assert.equal(await page.locator('.capt-word[aria-pressed="true"]').count(),3);
  const bars=page.locator('.capt-word[aria-pressed="true"]');let said=0;page.on('dialog',d=>{said++;said===1?d.dismiss():d.accept()});
  const no=page.waitForEvent('dialog');await press(bars.last());await no;assert.equal(said,1);assert.equal(await bars.count(),3,'no stays no');
  await after(()=>press(bars.last()));assert.equal(said,2);await page.getByRole('button',{name:'Hide “very”'}).waitFor();assert.equal(await bars.count(),3,'the name in it stays hidden');assert.equal(await page.getByRole('button',{name:/Ottoline/}).count(),0);
  // A line goes out and comes back, he takes another pose, and there is a tall one
  const count=await page.locator('.capt-x').count();await after(()=>press(page.locator('.capt-x').first()));assert.equal(await page.locator('.capt-x').count(),count-1);
  await after(()=>press(page.getByRole('button',{name:'Put the lines back'})));assert.equal(await page.locator('.capt-x').count(),count);
  await after(()=>press(page.getByRole('button',{name:'Another pose'})));
  await after(()=>press(page.getByRole('button',{name:'Tall'})));await page.waitForFunction(()=>document.querySelector('.ms-preview').naturalHeight===1920);await shot(page,'tall-'+phone);
  const [file]=await Promise.all([page.waitForEvent('download'),press(page.getByRole('button',{name:'Download image'}))]);assert.equal(file.suggestedFilename(),'the-machine-chat-tall.png');
  // Only pixels in the file: no text, time or other notes
  const bytes=readFileSync(await file.path()),chunks=[];for(let i=8;i<bytes.length;i+=12+bytes.readUInt32BE(i))chunks.push(bytes.toString('latin1',i+4,i+8));
  assert.deepEqual([...new Set(chunks)].filter(c=>!['IHDR','sRGB','gAMA','cHRM','pHYs','iCCP','sBIT','IDAT','IEND'].includes(c)),[]);
  assert.deepEqual([...new Set(asked)].filter(a=>/capture|upload|share/.test(a)),['main_chat_capture']);assert.equal(asked.filter(a=>a==='main_chat_capture').length,1);
  // Deleted meanwhile: it goes nowhere any more
  await page.evaluate(()=>{mc.d.lines=mc.d.lines.filter(l=>l.id!==2)});await press(page.getByRole('button',{name:'Download image'}));await page.waitForFunction(()=>!document.querySelector('#ms-share[open]'));await page.getByText('This message is gone.').waitFor();
  await context.close()}
 // One that can't be captured says why, and the new robot changes nothing here
 refuse='This one can’t be captured: there’s a draft with it.';{const {context,page}=await open(false);await page.locator('#mc-log').getByText('Six weeks').click();await page.locator('[data-rx-capture]').click();await page.getByText(refuse).waitFor();assert.equal(await page.locator('#ms-share[open]').count(),0);await context.close()}
 assert.deepEqual(errors,[]);assert.deepEqual(away,[],'nobody else is asked');console.log('ok')
}finally{await browser.close();server.close()}
