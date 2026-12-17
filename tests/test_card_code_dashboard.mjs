import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {chromium} from './browser.mjs';

const pageHTML=await dashboardPage(process.env.CARD_CODE_DASHBOARD);
const now=new Date().toISOString(),id=c=>c.repeat(16),f='```';
const value='DEMO_REF_42\n\n  Example continuation';
const literal='<img src=x onerror="window.codeRan=1">';
const two=`Reference\n${f}text\n${value}\n${f}\n\nLabel\n${f}\n${literal}\n${f}\n\nUse \`DEMO_INLINE\` in the form.`;
const card=(key,title,body,more={})=>({id:id(key),title,body,status:'prepared',scope:'personal',created_at:now,
 event_ids:[1],outcome:'{"state":"done"}',...more});
const cards=[card('a','Check `DEMO_LABEL`',two),
 card('b','Read the fixture key',`${f}\nDEMO_UNCLOSED`),
 card('c','Confirm the sample tag',`Tag\n  ${f}DEMO_ONE_LINE${f}`),
 card('d','Read the briefing',`${f}\nDEMO_BRIEF\n${f}`,{status:'pending',briefing:{}}),
 card('e','Check the finished item',`${f}\nDEMO_DONE\n${f}`,{status:'completed'}),
 card('f','Check the earlier version',`${f}\nDEMO_REDO\n${f}`,{status:'instructions',preparation_status:'running',latest_feedback:{feedback:'Try the other wording.'}})];
const state={suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}};
const server=createServer(async(req,res)=>{const path=new URL(req.url,'http://fixture.invalid').pathname;
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(pageHTML);return}
 const asset={'/brand/avatar.png':'/brand/app-icon-192.png','/brand/serif.woff2':'/brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'/brand/fonts/inter-latin.woff2'}[path]||path;
 if(/^\/brand\/[\w.-]+\.(png|webp|svg|woff2)$/.test(path)){
  try{const content=await readFile(new URL('..'+asset,import.meta.url));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',svg:'image/svg+xml',woff2:'font/woff2'}[path.split('.').pop()]);res.end(content)}catch{res.statusCode=404;res.end()}return}
 res.setHeader('Content-Type','application/json');res.end(JSON.stringify(path==='/api/status'?state:{}))});
const previewPort=process.env.CARD_CODE_PREVIEW_PORT;
await new Promise((resolve,reject)=>server.once('error',reject).listen(Number(previewPort)||0,process.env.CARD_CODE_BIND||'127.0.0.1',resolve));
if(previewPort)console.log(`Fixture on port ${server.address().port}`);
else{
 const shots=process.env.CARD_CODE_SHOTS,before=!!process.env.CARD_CODE_DASHBOARD,errors=[];
 let browser;
 try{
  if(shots)await mkdir(shots,{recursive:true});
  browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
  for(const [width,height] of [[390,844],[1440,900],[1440,700]])for(const theme of ['light','dark']){
   const context=await browser.newContext({viewport:{width,height},colorScheme:theme,reducedMotion:'reduce',permissions:['clipboard-read','clipboard-write']});
   await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
   const page=await context.newPage();page.on('pageerror',err=>errors.push(err.message));
   const url='http://127.0.0.1:'+server.address().port;
   await page.goto(url);
   const task=c=>page.locator('#task-'+id(c)),main=task('a'),body=main.locator('.body'),more=main.locator('[data-more]');
   await main.waitFor();await more.waitFor();await page.evaluate(()=>document.fonts.ready);
   await page.waitForFunction(()=>[...document.images].every(i=>i.complete));
   assert.deepEqual(await page.evaluate(()=>[...document.images].filter(i=>i.getClientRects().length&&!i.naturalWidth).map(i=>i.src)),[]);
   const shot=async (loc,part)=>{if(shots)await loc.screenshot({path:`${shots}/${before?'before':'after'}-${width}x${height}-${theme}-${part}.png`})};
   await shot(main,'folded');
   if(!before){
    assert.equal(await more.getAttribute('aria-expanded'),'false');
    assert.ok(await body.evaluate(el=>el.classList.contains('clamp')&&el.scrollHeight>el.clientHeight));
    assert.doesNotMatch(await main.textContent(),/```|`DEMO_LABEL`/);
    assert.deepEqual(await body.locator('pre code').allTextContents(),[value,literal]);
    assert.equal(await body.locator('pre img').count(),0);
    assert.equal(await page.evaluate(()=>window.codeRan),undefined);
    assert.equal(await body.locator('p code').textContent(),'DEMO_INLINE');
   }
   await more.click();await shot(main,'open');
   if(!before){
    assert.equal(await more.getAttribute('aria-expanded'),'true');
    for(const [i,expected] of [value,literal].entries()){
     await body.getByRole('button',{name:'Copy code'}).nth(i).click();
     assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),expected);
    }
    for(const [key,expected] of [['b','DEMO_UNCLOSED'],['c','DEMO_ONE_LINE'],['d','DEMO_BRIEF'],['f','DEMO_REDO']]){
     assert.equal(await task(key).locator('.body pre code').textContent(),expected);
     assert.equal(await task(key).locator('[data-more]').count(),0,'fence marks do not add rows');
    }
    await task('f').locator('.redo-box').getByText('Making your change…').waitFor();
    await page.locator('#finished-head').click();
    assert.equal(await task('e').locator('.body pre code').textContent(),'DEMO_DONE');
   }
   await context.close();
  }
  assert.deepEqual(errors,[]);
 }finally{await browser?.close();await new Promise(resolve=>server.close(resolve))}
}
