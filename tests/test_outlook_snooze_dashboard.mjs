// The send receipt stays recorded when Outlook can't confirm the reply for snoozing. The to-do shows the outcome
// without a success mark or retry button. Fixture server only. SHOTS=<folder> saves screenshots.
import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {chromium} from './browser.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';

const pageSource=await dashboardPage(),en=await readCatalog('en'),shots=process.env.SHOTS;
const note=catalogText(en,'Outlook couldn’t confirm the reply. The thread wasn’t snoozed. Check Outlook before sending again.');
const id='1234567890abcdef',created_at='2026-12-01T09:00:00Z';
const card=(before)=>{const state={status:'sent',message_id:'reply-id',sent_at:created_at,
  ...(before?{snooze_status:'failed',snooze_error:'RuntimeError'}:{snooze_status:'send_unconfirmed',snooze_error:note})};
 const reply={kind:'email',label:'Send reply',account_id:'outlook',revision:'1234567890ab',to:['recipient@example.com'],
  subject:'Re: Workshop',body:'I can make the workshop.',thread_id:'conversation-id',state};
 return {id,title:'Reply about the workshop',body:'The reply is ready.',status:'completed',scope:'work',created_at,event_ids:[1],
  next_action:reply,next_actions:[reply],action_status:state};};
let before=false;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(pageSource);return;}
 if(/^\/brand\/(?:fonts\/)?[\w.-]+\.(png|webp|woff2)$/.test(url.pathname)){
  const asset=url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname;
  const type=asset.endsWith('.woff2')?'font/woff2':asset.endsWith('.webp')?'image/webp':'image/png';
  try{const data=await readFile(new URL('..'+asset,import.meta.url));res.setHeader('Content-Type',type);res.end(data);}
  catch{res.statusCode=404;res.end();}return;
 }
 res.setHeader('Content-Type','application/json');
 res.end(url.pathname==='/api/status'?JSON.stringify({suggestions:[card(before)],suggestion_counts:{completed:1},
  connectors:[{id:'outlook',service:'outlook',display_name:'Work Outlook',status:'ok',last_success:created_at}],
  decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}):'{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
if(shots)await mkdir(shots,{recursive:true});
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[1440,700],[390,844]]){
  const context=await browser.newContext({viewport:{width,height}}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  for(before of shots?[true,false]:[false]){
   await page.goto('http://127.0.0.1:'+server.address().port);
   await page.evaluate(()=>refresh());
   await page.evaluate(()=>{const d=$('#finished-list');if(d&&!d.open){d.open=true;listShow(d)}});
   const task=page.locator('#task-'+id),status=task.locator('.note',{hasText:before?'RuntimeError':note});
   await status.waitFor();
   if(!before){
    assert.equal(await status.textContent(),note);
    assert.equal(await task.locator('.sent-ok,[data-smart]').count(),0);
    assert.ok(!(await task.textContent()).includes('Email sent'));
   }
   if(shots){
    await page.waitForFunction(()=>Array.from(document.images).every(img=>!img.getClientRects().length||img.complete&&img.naturalWidth));
    await page.screenshot({path:`${shots}/${before?'before':'after'}-${width}x${height}.png`,animations:'disabled'});
   }
  }
  await context.close();
 }
}finally{await browser?.close();server.close();}
console.log('Outlook snooze status ok');
