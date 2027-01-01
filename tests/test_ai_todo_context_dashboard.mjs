import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {chromium} from './browser.mjs';

const dashboard=await dashboardPage();
const id='b2b2b2b2b2b2b2b2', now=new Date().toISOString();
const cards=[{id,title:'Review the batch import plan',body:'Check that the import is ready for the next dry run.',status:'pending',
 scope:'work',created_at:now,event_ids:[1]}];
const note={kind:'you',via:'context',private_context:'Private note via Claude',
 text:'Use the dry-run numbers, not the original estimate.\nhttps://docs.example/batch-import',at:Date.parse(now)+1000};
const assets={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2',
 '/brand/sans.woff2':'brand/fonts/inter-latin.woff2'};
let items=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const asset=url.pathname==='/api/chat-file'?'brand/app-icon-192.png':assets[url.pathname];
 if(asset){res.setHeader('Content-Type',asset.endsWith('png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+asset,import.meta.url)));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],
  deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},facts:[],moved:[]}));return}
 if(url.pathname==='/api/action'){
  let body='';for await(const chunk of req)body+=chunk;
  const {action,args}=JSON.parse(body);
  if(action==='chat_upload'||action==='chat_file_remove'){
   assert.equal(args.private,true);assert.equal(args.suggestion_id,id);
   items=action==='chat_upload'?[{...note,files:[{id:'cf_12345678901234567890',type:'image/png',name:args.name,size:2400}]}]:[note];
  }
  if(action==='card_chat'){res.end(JSON.stringify({session:true,status:'ok',active:false,items,cursor:'chat'}));return}
 }
 res.end('{}');
});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
const shots=process.env.TODO_CONTEXT_SHOTS;
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox']});
 for(const [width,height] of [[1440,900],[1440,700],[390,844]])for(const scheme of ['light','dark']){
  const context=await browser.newContext({viewport:{width,height},hasTouch:width<600,colorScheme:scheme});
  const page=await context.newPage(), errors=[], external=[];
  page.on('pageerror',error=>errors.push(error.message));
  await context.route('**/*',route=>{
   if(new URL(route.request().url()).hostname==='127.0.0.1')return route.continue();
   external.push(route.request().url());
   return route.abort();
  });
  const prefix=`${shots}/context-${width}x${height}-${scheme}`;
  items=[];
  await page.goto(`http://127.0.0.1:${server.address().port}/#chat=${id}`);
  await page.locator('#chat-log').getByText('Check that the import is ready for the next dry run.').waitFor();
  if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:prefix+'-before.png'})}
  items=[note];
  await page.reload();
  const bubble=page.locator('#chat-log .chat-msg.you').filter({hasText:note.private_context});
  await bubble.waitFor();
  assert.match(await bubble.textContent(),/https:\/\/docs.example\/batch-import/);
  assert.equal(await bubble.locator('a,img').count(),0);
  assert.ok(await page.locator('#chat-log').evaluate(e=>e.scrollWidth<=e.clientWidth));
  if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:prefix+'.png'})}
  // A private file, as a connected AI saves one: shown with its note, and it can be taken away
  await page.evaluate(async data=>{await chatUpload({suggestion_id:chatId,private:true},'Preview.png','data:image/png;base64,'+data);chat.cursor=null;await chatPoll()},(await readFile('brand/app-icon-192.png')).toString('base64'));
  const remove=bubble.locator('[data-private-remove]');
  await remove.waitFor({timeout:5000});
  await bubble.locator('img').evaluate(img=>img.decode());
  if(shots)await page.screenshot({path:prefix+'-file.png'});
  await remove.click();
  await remove.waitFor({state:'detached',timeout:5000});
  await bubble.waitFor();
  assert.deepEqual(errors,[]);
  assert.deepEqual(external.filter(url=>url.includes('docs.example')),[]);
  await context.close();
 }
}finally{
 await browser?.close();
 server.close();
}
