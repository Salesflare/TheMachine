import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdirSync,readFileSync} from 'node:fs';
import {chromium} from './browser.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {readCatalog} from './i18n-catalog.mjs';
import {quiet} from './page-calls.mjs';

const dashboard=await dashboardPage(),en=await readCatalog('en'),shots=process.env.PHONE_AHEAD_SHOTS;
if(shots)mkdirSync(shots,{recursive:true});
const at=i=>new Date(Date.UTC(2026,11,16,10,i)).toISOString();
const chat={kind:'LinkedIn',chat:'Mira Vale',from:'Mira Vale',event_id:1,occurred_at:at(0),body:'Can you check the connection?'};
const phone={phone:2,chat:chat.chat,from:chat.from,occurred_at:at(20)};
const previews=[{...phone,body:'The test finished.'},{...phone,body:'The connection failed…'}];
const native=[{...chat,event_id:3,occurred_at:at(19),body:'The test finished.'},
              {...chat,event_id:4,occurred_at:at(20),body:'The connection failed after the update.'}];
const locale={locale:'en-US',region:'US',language:'en',language_set:true,languages:{en:'English'}};
let arrived=false,canReply=false;
const server=createServer((req,res)=>{
 const u=new URL(req.url,'http://fixture.invalid');
 const json=value=>res.writeHead(200,{'Content-Type':'application/json'}).end(JSON.stringify(value));
 if(u.pathname==='/')return res.writeHead(200,{'Content-Type':'text/html'}).end(dashboard);
 if(u.pathname==='/api/status')return json({inbox:true,suggestions:[],promises:[],connectors:[],decisions:[],analyses:[],deliveries:[],check:{},fleet:{on:false},locale});
 if(u.pathname==='/api/action'&&canReply)return json({kind:'linkedin',to:'Mira Vale'});
 if(u.pathname==='/api/originals'){
  if(u.searchParams.has('after'))return json({after:arrived?native.filter(o=>o.event_id>+u.searchParams.get('after')):[],
   phone:arrived?[]:previews,phone_matches:arrived?{3:[2],4:[2]}:{}});
  return json({originals:[{...chat,reply:canReply?'reply':undefined},...(u.searchParams.has('id')?[{event_id:2,kind:'Android',body:'3 new messages: Mira Vale - The test finished. The connection failed…'}]:[])],
   around:{event_id:1,before:[],after:[],earlier:false,phone:previews,phone_matches:{}}});
 }
 const assets={'/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2','/brand/avatar.png':'app-icon-192.png'};
 if(assets[u.pathname])return res.end(readFileSync(new URL('../brand/'+assets[u.pathname],import.meta.url)));
 if(/^\/brand\/[-a-z]+\.webp$/.test(u.pathname)){
  try{return res.writeHead(200,{'Content-Type':'image/webp'}).end(readFileSync(new URL('..'+u.pathname,import.meta.url)))}catch{}
 }
 if(u.pathname.startsWith('/brand/logos/mono/')){
  try{return res.writeHead(200,{'Content-Type':'image/svg+xml'}).end(readFileSync(new URL('../dashboard/logos/mono/'+u.pathname.split('/').at(-1),import.meta.url)))}catch{}
 }
 json({});
});
let browser;
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,reply] of [[1440,900,false],[1440,700,true],[390,844,true]]){
  arrived=false;canReply=reply;
  const context=await browser.newContext({viewport:{width,height},deviceScaleFactor:3,locale:'en-US'});
  const page=await context.newPage();
  await page.clock.setFixedTime(Date.parse(at(21)));
  await page.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await page.goto('http://127.0.0.1:'+server.address().port);
  await page.waitForFunction(()=>state?.inbox);
  const opened=page.waitForResponse(r=>new URL(r.url()).searchParams.has('phone_open'));
  await page.evaluate(()=>openEmail('fixture'));
  const view=page.locator(reply?'#send-dialog #send-ctx':'#email-dialog #email-content'),note=view.locator('.convo-say').filter({hasText:'The connection failed…'});
  await note.waitFor();
  await (await opened).finished();
  const caption=en['Phone notification. Full message to follow.'];
  assert.ok(caption,'the preview is labeled in the catalog');
  assert.equal(await view.getByText(caption,{exact:true}).count(),2);
  assert.equal(await view.locator('.convo-turn.me').count(),0);
  assert.match(await view.locator('.convo-main').textContent(),/The connection failed…/);
  assert.equal(await view.getByText('This to-do',{exact:true}).count(),1);
  assert.doesNotMatch(await view.innerText(),/3 new messages|com\.linkedin\.android/);
  await quiet(page);
  if(shots){await page.screenshot({path:shots+'/preview-'+width+'x'+height+'.png',scale:'css'});
   await view.locator('.convo-main').screenshot({path:shots+'/bubble-'+width+'x'+height+'-3x.png',scale:'device'});}
  arrived=true;
  await page.evaluate(()=>self.threadRefresh());
  await view.getByText('The connection failed after the update.',{exact:true}).waitFor();
  assert.equal(await view.getByText('The test finished.',{exact:true}).count(),1);
  assert.equal(await view.getByText(caption,{exact:true}).count(),0);
  assert.equal(await note.count(),0);
  assert.match(await view.locator('.convo-main').textContent(),/The connection failed after the update/);
  assert.equal(await page.locator('.thread-new:visible').count(),0);
  await quiet(page);
  if(shots)await page.screenshot({path:shots+'/caught-up-'+width+'x'+height+'.png',scale:'css'});
  await context.close();
 }
 console.log('phone previews dashboard ok');
}finally{await browser?.close();server.close()}
