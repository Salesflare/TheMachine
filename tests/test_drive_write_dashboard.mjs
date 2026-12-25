import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// A change in Google Drive on a to-do (machine/sending/drive_writes.py): the card and the review say what, from where, to where, with which
// account and who else gets to see it; only the press in the review confirms it. Made-up data; SHOT_DIR=<folder> keeps screenshots.
const dashboard=await dashboardPage(),now=new Date().toISOString();
const base={kind:'drive',account_id:'work',account:'owner@example.com'},file={file_id:'f1',file_name:'Invoice March.pdf',folder:false,url:'https://drive.google.com/open?id=f1'};
const CHANGES=[
 [{...base,op:'move',label:'Move in Drive',...file,from_name:'My Drive',to:'Taxes 2026',to_url:'https://drive.google.com/drive/folders/f2',shared:true,who:['*','@acme.example','robin@example.org']},['File: Invoice March.pdf','From: My Drive','To: Taxes 2026','Google account: owner@example.com'],'Move this in Drive?','Move',/Who can open it there: anyone with the link, everyone at acme\.example, robin@example\.org\./],
 [{...base,op:'upload',label:'Add to Drive',to:'Taxes 2026',same_name:['scan.pdf'],attachments:[{name:'scan.pdf',sha256:'a'.repeat(64),size:1200,type:'application/pdf'}]},['File: scan.pdf','In: Taxes 2026','Google account: owner@example.com'],'Add this to Drive?','Add',/There already, and stays: scan\.pdf/],
 [{...base,op:'folder',label:'Make folder',name:'Taxes 2026',to:'My Drive'},['Folder: Taxes 2026','In: My Drive','Google account: owner@example.com'],'Make this folder?','Make folder',/only if it is still as shown/],
 [{...base,op:'rename',label:'Rename in Drive',...file,name:'Invoice 2026-03.pdf'},['File: Invoice March.pdf','New name: Invoice 2026-03.pdf','Google account: owner@example.com'],'Rename this in Drive?','Rename',/Only this changes/],
 [{...base,op:'reply',label:'Review and post',...file,comment_by:'Robin',comment_text:'Is this right?',body:'Yes, it is.'},['File: Invoice March.pdf','Comment: Robin: Is this right?','Google account: owner@example.com'],'Post this reply?','Post',/Posted as you/]];
const cards=CHANGES.map(([a],i)=>({id:'abcdef012345678'+i,title:'File it '+i,body:'Ready.',status:'prepared',scope:'work',created_at:now,event_ids:[],next_action:{...a,revision:'a1b2c3d4e5f'+i},next_actions:[{...a,revision:'a1b2c3d4e5f'+i}],
 outcome:JSON.stringify({state:'needs_you',needs:'Put it in Drive'})}));
let calls=[];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:cards,promises:[],connectors:[],suggestion_counts:{prepared:cards.length},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');calls.push(r);res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'ok',active:false,items:[]}:{status:'queued'}));return}
 res.statusCode=url.pathname.startsWith('/api/')?200:404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOT_DIR;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const rows=(where,row)=>where.locator(row).evaluateAll(r=>r.map(x=>x.querySelector('dt').textContent+': '+x.querySelector('dd').textContent));
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[1440,900,'light'],[390,844,'dark']]){
  const context=await browser.newContext({viewport:{width,height},isMobile:width<600,hasTouch:width<600,colorScheme:scheme,locale:'en-GB'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/');
  for(const [i,[,shown,title,button,fine]] of CHANGES.entries()){
   const task=page.locator('#task-'+cards[i].id);await task.waitFor();calls=[];
   if(shots&&!i)await page.screenshot({path:`${shots}/list-${width}.png`});
   await task.locator('.draft.cal-change').waitFor();
   assert.deepEqual(await rows(task,'.draft.cal-change .cal-rows > div'),shown);
   if(shots)await page.screenshot({path:`${shots}/drive-card-${i}-${width}.png`});
   await task.locator(`[data-smart="${cards[i].next_action.revision}"]`).click();await page.locator('#send-dialog').waitFor({state:'visible'});
   assert.equal(await page.locator('#send-title').textContent(),title);assert.deepEqual(await rows(page,'#send-head > div'),shown);
   if(!i)assert.equal(await page.locator('#send-head a').last().getAttribute('href'),'https://drive.google.com/drive/folders/f2');
   assert.equal(await page.locator('#send-confirm').textContent(),button);assert.match(await page.locator('#send-fine').textContent(),fine);
   assert.equal(await page.locator('#send-files a').count(),i===1?1:0);assert.equal(await page.locator('#send-preview').isVisible(),i===4);assert.equal(await page.locator('#send-edit').isVisible(),false);
   assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
   if(shots)await page.screenshot({path:`${shots}/drive-review-${i}-${width}.png`});
   assert.equal(calls.filter(c=>c.action==='confirm_action').length,0,'nothing before the press');
   await page.locator('#send-confirm').click();await waitForAction(calls,'confirm_action');
   assert.deepEqual(calls.filter(c=>c.action==='confirm_action').map(c=>[c.args.suggestion_id,c.args.revision]),[[cards[i].id,cards[i].next_action.revision]]);
   await page.locator('#send-dialog').waitFor({state:'hidden'})}
  await context.close()}
 assert.deepEqual(errors,[]);console.log('ok drive change on a to-do');
}finally{await browser?.close();server.close()}
