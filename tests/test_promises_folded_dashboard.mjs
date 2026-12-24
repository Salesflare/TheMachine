import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// To-dos' Promises: closed, only its head with the count is on the page; its rows are drawn as it opens, by click, by key
// or by the page itself, before anything paints, stay through a refresh and go as it closes. Only settled promises: no
// list, and Done / dismissed stays as it was. All mocked.
const dashboard=await dashboardPage(),now=new Date().toISOString();
let promises=Array.from({length:40},(_,i)=>({id:i+1,direction:i%2?'mine':'theirs',who:'Robin '+i,what:'Send plan '+i,due:null,check_at:now,made_at:now,state:'open',status:'open',suggestion_id:null})),settled=0;
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 res.setHeader('Content-Type','application/json');
 res.end(url.pathname==='/api/status'?JSON.stringify({suggestions:[],promises,promises_settled:settled,connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],voices:[]}):'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port+'/');
 const list=page.locator('#promises-list'),rows=list.locator('.promise');await list.waitFor();
 assert.equal(await rows.count(),0);assert.equal(await list.locator('summary .count').first().textContent(),'40');
 // the rows are there in the same task as the click
 assert.equal(await page.evaluate(()=>{document.querySelector('#promises-head').click();return document.querySelectorAll('#promises-list .promise').length}),40);
 assert.deepEqual(await list.locator('.promise-head .count').allTextContents(),['20','20']);
 promises=promises.slice(1);await page.evaluate(()=>refresh());
 assert.equal(await rows.count(),39);assert.ok(await list.evaluate(d=>d.open),'open through a refresh');
 await page.locator('#promises-head').click();promises=promises.slice(1);await page.evaluate(()=>refresh());
 assert.equal(await rows.count(),0);assert.equal(await list.evaluate(d=>d.open),false);
 await page.locator('#promises-head').focus();await page.keyboard.press('Enter');await rows.first().waitFor();assert.equal(await rows.count(),38);
 await page.locator('#promises-head').click();await page.evaluate(()=>refresh());
 await page.evaluate(()=>{document.querySelector('#promises-list').open=true});await rows.first().waitFor();
 promises=[];settled=3;await page.evaluate(()=>refresh());
 assert.equal(await list.count(),0);assert.equal(await page.locator('#finished-list').count(),1,'Done / dismissed stays');
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
