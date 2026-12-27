import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');
const dashboard=await dashboardPage();
let release,fast=false,hosted=true;
const server=createServer((req,res)=>{let body='';req.on('data',c=>body+=c);req.on('end',()=>{
 const path=new URL(req.url,'http://fixture.invalid').pathname;
 if(path==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 res.setHeader('Content-Type','application/json');
 if(path==='/_machine/bug'){const send=()=>res.end(JSON.stringify({sent:true}));if(fast)send();else release=send;return}
 if(path==='/api/status'){res.end(JSON.stringify({...(hosted?{manage_url:'https://fixture.invalid/setup',fleet:{on:false}}:{suggestions:[]})}));return}
 if(path==='/api/action'){const action=JSON.parse(body||'{}').action;
  res.end(JSON.stringify(action==='bug_queued'?{queued:[]}:action==='support_access'?{until:null,hours:24,accesses:[]}:{}));return}
 res.end(path==='/api/events'?'[]':'{}')})});
await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
try{browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(fast of [false,true]){const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
  await page.goto('http://127.0.0.1:'+server.address().port+'/');await page.waitForFunction(()=>state.manage_url);
  await page.evaluate(()=>helpOpen('bug'));await page.fill('#bug-what','Synthetic delayed report');await page.uncheck('#bug-diag');await page.click('#bug-send');
  if(!fast){await page.waitForFunction(()=>document.querySelector('#toast').textContent.includes('Saved. Sending'));
   assert.ok(!(await page.textContent('#toast')).includes('Sent, thanks'));release()}
  await page.waitForFunction(()=>document.querySelector('#toast').textContent.includes('Sent, thanks'));await context.close()}
 // Not linked to an account: said before anything is typed, with only what an email can carry, and Send writes that email
 {hosted=false;const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
  await page.goto('http://127.0.0.1:'+server.address().port+'/');await page.waitForFunction(()=>state?.suggestions);
  await page.evaluate(()=>helpOpen('bug'));await page.locator('#bug-unlinked').waitFor();
  assert.match(await page.textContent('#bug-unlinked'),/isn’t linked to an account.*support@themachine\.computer/);
  assert.equal(await page.textContent('#bug-send'),'Write an email');
  for(const q of ['.bug-shot','.bug-check','#bug-diag-fine'])assert.equal(await page.locator(q).isVisible(),false,q);
  assert.equal(await page.evaluate(()=>bugMail('Line 1\n& more')),'mailto:support@themachine.computer?subject=Report%20a%20bug&body=Line%201%0A%26%20more');
  if(process.env.SHOT_DIR)for(const width of [390,1440]){await page.setViewportSize({width,height:844});await page.screenshot({path:`${process.env.SHOT_DIR}/report-unlinked-${width}.png`})}
  await context.close()}
}finally{await browser?.close();server.close()}
console.log('hosted bug report distinguishes saved from delivered, including immediate receipts');
