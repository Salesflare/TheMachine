import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const cat=await readCatalog('en'),english=key=>catalogText(cat,key);

const now='2026-12-11T10:00:00Z',until='2026-12-11T12:00:00Z',dashboard=await dashboardPage();
const state={suggestions:[],promises:[],decisions:[],analyses:[],deliveries:[],inbox:true,check:{},reminders:{},fleet:{on:false},
 locale:{locale:'en-US',language:'en',language_set:true,clock:'24'}};
const messages=[
 ['Dana Vale','Can you confirm Thursday?','whatsapp','me'],['Marin Lake','I’ll send the updated floor plan.','email','them'],
 ['Oak Studio','The workshop agenda is ready','email','me'],['Ellis Reed','Thanks for checking in','whatsapp'],
 ['Robin Cole','Updated delivery estimate','email'],['Avery Moss','The studio opens at nine.','whatsapp']
].map(([who,what,channel,side],i)=>({id:i+1,thread:'thread'+(i+1),kind:channel==='email'?'gmail.message':'whatsapp.message',
 account:channel==='email'?'mail':'chat',channel,who,what,at:new Date(Date.parse(now)-3600e3*i).toISOString(),
 state:'unchecked',conversation_state:'open',waits:side?[side]:[]}));
const channels=[['email','Email'],['whatsapp','WhatsApp']],shots=process.env.INBOX_ACTION_SHOTS;
let rows,prior,posted=[];
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),q=url.searchParams;
 const json=r=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(r))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/inbox'){if(q.has('event'))return json({row:rows.find(r=>r.id===+q.get('event'))});
  const show=q.get('show'),selected=rows.filter(r=>!q.get('channel')||q.get('channel')===r.channel),open=selected.filter(r=>r.conversation_state==='open');
  const sides=Object.fromEntries(['me','them'].map(k=>[k,open.filter(r=>r.waits.includes(k))])),snoozed=selected.filter(r=>r.conversation_state==='snoozed');
  return json({channels,next:null,items:({inbox:open,...sides,snoozed,done:selected.filter(r=>r.conversation_state==='done'),all:selected})[show]||[],
   counts:{me:sides.me.length,them:sides.them.length,snoozed:snoozed.length}})}
 if(url.pathname==='/api/action'&&req.method==='POST'){
  let body='';for await(const part of req)body+=part;const {action,args}=JSON.parse(body);
  if(action!=='inbox_change')return json({});
  posted.push([args.choice,args.event]);assert.ok(req.headers['x-csrf-token']!==undefined);
  const row=rows.find(r=>r.id===args.event);
  if(args.choice==='times')return json({choices:[['2h',english('2 hours')],['tomorrow',english('Tomorrow')]],until:row.snoozed_until});
  if(args.choice==='undo'){Object.assign(row,prior);return json({status:'open'})}
  if(args.choice==='reopen'){row.conversation_state='open';return json({status:'open'})}
  prior={...row};row.conversation_state=args.choice==='done'?'done':'snoozed';row.snoozed_until=args.choice==='snooze'?until:null;
  return json({status:row.conversation_state,until:row.snoozed_until,undo:'fixture-undo',linked:0})}
 const asset={'/brand/avatar.png':'../brand/app-icon-192.png','/brand/sans.woff2':'../brand/fonts/inter-latin.woff2',
  '/brand/serif.woff2':'../brand/fonts/source-serif-4-latin.woff2'}[url.pathname];
 const mark=url.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark||asset){try{res.setHeader('Content-Type',mark?'image/svg+xml':asset.endsWith('.png')?'image/png':'font/woff2');res.end(readFileSync(new URL(asset||`../dashboard/logos/mono/${mark[1]}.svg`,import.meta.url)));return}catch{}}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 if(url.pathname==='/api/events')return json([]);
 if(url.pathname==='/api/originals')return json({originals:[{event_id:+q.get('event'),view:'chat',kind:'whatsapp.message',at:now,title:'Workshop',body:'The schedule is ready.'}]});
 json({});
});
const preview=process.env.INBOX_PREVIEW_HOST;
await new Promise(r=>server.listen(preview?+process.env.INBOX_PREVIEW_PORT:0,preview||'127.0.0.1',r));
if(preview){
 rows=structuredClone(messages);rows[4].conversation_state='snoozed';rows[4].snoozed_until=until;
}else{
 const {chromium}=await import('./browser.mjs');
 let browser;
 try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--disable-dev-shm-usage']});
 for(const [width,height,theme] of shots?[[1440,900,'dark'],[1440,900,'light'],[1440,700,'dark'],[390,844,'light']]:[[1440,900,'dark'],[390,844,'light']]){
  rows=structuredClone(messages);posted=[];rows[4].conversation_state='snoozed';rows[4].snoozed_until=until;
  const mobile=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:theme,hasTouch:mobile,isMobile:mobile,locale:'en-US',timezoneId:'UTC'});
  await context.clock.setFixedTime(new Date(now));
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  const item=id=>page.locator(`.ib-item:has([data-ib-event="${id}"])`);
  const chip=id=>page.locator(`[data-ib-show="${id}"]`);
  const menu=page.locator('.ib-more summary');
  const shot=async name=>{if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:`${shots}/${name}-${width}x${height}-${theme}.png`})}};
  const fit=()=>page.evaluate(()=>{const b=document.querySelector('#ib-bar'),c=b.querySelector('.scope-filter'),s=b.querySelector('select');const a=c.getBoundingClientRect(),z=s.getBoundingClientRect(),m=b.querySelector('summary');return a.right<=z.left&&z.right<=innerWidth&&Math.abs(a.top-z.top)<6&&getComputedStyle(m,'::before').content==='none'});
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  await page.locator('#tab-inbox:not([hidden])').waitFor({state:'attached'});
  await page.locator('#tab-inbox').evaluate(el=>el.click());
  await item(1).waitFor();await page.locator('.ib-channel').waitFor();
  if(mobile)assert.ok(await fit(),'filters and channel fit in one line');
  assert.equal(await chip('me').locator('small').textContent(),'2');
  assert.equal(await chip('them').locator('small').textContent(),'1');
  await shot('inbox');
  await chip('me').click();await item(3).waitFor();assert.equal(await page.locator('#ib-list .ib-item').count(),2);await shot('to-do');
  await chip('them').click();await item(2).waitFor();assert.equal(await page.locator('#ib-list .ib-item').count(),1);
  await menu.click();assert.equal(await chip('snoozed').locator('small').textContent(),'1');await shot('menu');
  await chip('snoozed').click();await item(5).waitFor();assert.match(await menu.innerText(),/Snoozed/);
  if(mobile)assert.ok(await fit(),'active Snoozed chip and channel fit in one line');
  await page.mouse.move(10,100);await shot('snoozed');
  await chip('inbox').click();await item(1).waitFor();
  if(mobile){
   await item(1).locator('.ib-row').dispatchEvent('pointerdown',{pointerType:'touch',clientX:210,clientY:220});
   await item(1).locator('.ib-row').dispatchEvent('pointermove',{pointerType:'touch',clientX:150,clientY:223});
   await item(1).locator('.ib-row').dispatchEvent('pointerup',{pointerType:'touch'});
   assert.ok((await item(1).getAttribute('class')).includes('ib-reveal'));
  }else await item(1).hover();
  await page.waitForFunction(()=>getComputedStyle(document.querySelector('.ib-item .ib-actions')).opacity==='1');
  await shot('row-actions');
  await item(1).getByRole('button',{name:english('Snooze'),exact:true}).click();
  await page.locator('#snooze-dialog[open]').getByRole('button',{name:english('2 hours')}).click();
  await item(1).waitFor({state:'detached'});
  await page.locator('#toast').getByRole('button',{name:english('Undo')}).click();await item(1).waitFor();
  if(!mobile)await item(1).hover();else await item(1).locator('.ib-row').focus();
  await item(1).getByRole('button',{name:english('Mark done'),exact:true}).click();await item(1).waitFor({state:'detached'});
  await item(2).locator('.ib-row').click();
  await page.locator('#email-dialog[open] .snooze-heading').getByRole('button',{name:english('Mark done'),exact:true}).click();
  await item(2).waitFor({state:'detached'});
  assert.deepEqual(posted,[['times',1],['snooze',1],['undo',1],['done',1],['done',2]]);
  assert.deepEqual(errors,[]);
  await context.close();
 }
  console.log('inbox actions dashboard ok');
 }finally{await browser?.close();server.close()}
}
