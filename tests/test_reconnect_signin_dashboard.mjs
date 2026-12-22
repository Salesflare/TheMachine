// Reconnect on a source that signs in through the control plane (Intercom, Trello on a paired self-hosted Machine), on
// its card or in Needs you, opens that source's Sign in step in its own category, at a computer's and a phone's width,
// also after an earlier Reconnect and Back; never the Connections list with the step drawn out of sight, and never the
// Machine browser's sign-in dialog. Synthetic data, a local fixture server, nothing signed in.
import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {callAfter,waitForAction} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage();
const now=new Date().toISOString();
const cards=[
 {id:'intercom-1',display_name:'Support',email:'support@example.com',service:'intercom',group:'customers',transport:'api',boundary:'work',events:3,recent_events:3,last_success:now,connect_name:'intercom',signin:'intercom'},
 {id:'trello-1',display_name:'Boards',email:'boards@example.com',service:'trello',group:'work',transport:'api',boundary:'work',events:3,recent_events:3,last_success:now,connect_name:'trello',signin:'trello'}];
const sources=[{name:'intercom',service:'intercom',label:'Intercom',group:'customers',signin:'intercom',connected:1},
 {name:'trello',service:'trello',label:'Trello',group:'work',signin:'trello',connected:1},
 {name:'gmail',service:'gmail',label:'Gmail',group:'mail',signin:'google'}];
const state=()=>({suggestions:[],connectors:cards,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]});
const calls=[],errors=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/action'){let b='';for await(const c of req)b+=c;const call=JSON.parse(b);if(call.action!=='todo_ready')calls.push(call);
  if(call.action==='connect_sources'){res.end(JSON.stringify({sources,manage_url:null,paired:true}));return}
  if(call.action==='connect_signin'){res.end(JSON.stringify({state:'unavailable'}));return}  // no tab opens in the test
  if(call.action==='connect_signin_state'){res.end(JSON.stringify({state:'none'}));return}
  res.end(JSON.stringify({status:'queued'}));return}
 res.statusCode=url.pathname.startsWith('/api/')?200:404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // its Sign in step, on screen in its own category, and its button starts that source's own sign-in
 const shown=async(page,c,where)=>{
  // once its source list is in (the step's way back draws from it), the step is on screen in its source's category
  await waitForAction(calls,'connect_sources');
  await page.waitForFunction(g=>!!document.querySelector('#connect-add .connect-signin')?.offsetParent&&connShown===g,c.group,{timeout:5000})
   .catch(()=>assert.fail(where+': its Sign in step shows, in its own category'));
  assert.equal(await page.evaluate(()=>document.querySelector('#signin-dialog')?.open||false),false,where+': no browser sign-in dialog');
  const step=page.locator('#connect-add .connect-signin');
  const call=await callAfter(page,'connect_signin',()=>step.locator('[data-signin-go]').click());
  assert.equal(call.args.name,c.signin,where+' starts its own sign-in');
  // Response headers can arrive before the page applies the result. Back follows the updated step.
  await step.locator('.signin-off').waitFor();
  await step.locator('[data-connect-back]').click();
  await page.waitForFunction(()=>!connectSignin&&!document.querySelector('#connect-add .connect-signin'))};
 for(const width of [1440,390]){
  const context=await browser.newContext({viewport:{width,height:width>700?900:844}}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);
  await page.evaluate(()=>refresh());
  // each card twice: a second Reconnect after Back as well
  for(const c of [...cards,...cards]){
   await page.evaluate(id=>{document.querySelector('nav [data-tab="health"]').click();cardShow(id)},c.id);
   const conn=page.locator(`[data-conn="${c.id}"]`);await conn.waitFor();
   const button=conn.locator('button[data-reconnect]',{hasText:'Reconnect'}).first();
   if(!await button.isVisible())await conn.evaluate(n=>n.querySelectorAll('details').forEach(d=>d.open=true));  // Details
   assert.equal(await button.getAttribute('data-signin-source'),c.signin);
   calls.length=0;
   await button.click();
   await shown(page,c,width+' '+c.service+' card');
  }
  await context.close();
 }
 // Needs you, for a connection whose sign-in stopped working: the same step, not the browser's sign-in dialog
 cards[0]={...cards[0],error:'intercom:HTTP_401'};
 const context=await browser.newContext({viewport:{width:1440,height:900}}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);
 await page.evaluate(()=>refresh());
 await page.evaluate(()=>document.querySelector('nav [data-tab="health"]').click());
 const line=page.locator('#needs-you button[data-reconnect="intercom"]');
 await line.waitFor();
 assert.equal(await line.getAttribute('data-signin'),null,'Needs you carries no browser sign-in attribute');
 calls.length=0;
 await line.click();
 await shown(page,cards[0],'Needs you');
 await context.close();
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
