import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {settled} from './page-calls.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');

// Connections: an expired Google sign-in names the problem with a Reconnect button that runs the sign-in from here,
// and keeps the exact terminal command (the file keyring, by its password file's path) as a fallback with a copy button.
// Each card's Details can reconnect or disconnect it; a hosted machine sends Google and Microsoft to its account page,
// and never shows a terminal command. All mocked.
const dashboard=await dashboardPage();
const en=await readCatalog('en');
const command='GOG_KEYRING_BACKEND=file GOG_KEYRING_PASSWORD="$(cat /home/owner/private/keyring-password)" gog auth add owner@example.com --client existing';
let statusCalls=0,manage=null,paired=false;const actions=[];
const connectors=[{id:'work-gmail',service:'gmail',group:'mail',email:'owner@example.com',boundary:'work:Example',boundary_by:'guess',display_name:'owner@example.com',
 scope_options:[['work:Example','Work · Example'],['personal:me','Personal']],scope_current:'work:Example',
 error:'gmail:google_signin_expired_run_gog_auth_add',retry_at:new Date(Date.now()+3600e3).toISOString(),failures:2,sign_in_command:command,connect_name:'gmail',
 sync_activity:[{at:new Date().toISOString(),status:'failed',error:'gmail:google_signin_expired_run_gog_auth_add'}]}];
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){statusCalls++;res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors,review_runs:[],manage_url:manage}));return}
 if(url.pathname==='/api/action'){let body='';req.on('data',d=>body+=d);req.on('end',()=>{const {action,args}=JSON.parse(body);actions.push([action,args]);
  if(action==='connect_start'){res.end(JSON.stringify({session:'s1',state:'running',label:'Gmail',source:args.name,reconnect:args.account,lines:['Checking what this Google sign-in may do now, to ask for the same again...'],question:null}));return}
  if(action==='connect_poll'){res.end(JSON.stringify({session:'s1',state:'running',label:'Gmail',source:'gmail',reconnect:'work-gmail',lines:['Open this address'],question:{id:1,kind:'ask',prompt:'The address Google sent you to',default:''}}));return}
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,paired,sources:[{name:'gmail',label:'Gmail',service:'gmail',group:'mail',what:'Your email.',connected:1,...paired?{signin:'google'}:{}}]}));return}
  if(action==='connect_remove'){res.end(JSON.stringify({removed:args.account,restarting:true}));return}
  res.end('{}')});return}
 res.statusCode=404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844}}),page=await context.newPage();
 await context.grantPermissions(['clipboard-read','clipboard-write'],{origin:'http://127.0.0.1:'+server.address().port});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);
 await navClick(page.locator('nav [data-tab="health"]'));
 await page.locator('#health-tabs [data-health-pane="mail"]').click();  // a phone: the kinds first, then Email
 const pre=page.locator('#connectors .signin-command');await pre.waitFor({state:'attached'});
 assert.equal(await pre.textContent(),command);
 const card=await page.locator('#connectors').textContent();
 assert.match(card,/Google sign-in for Gmail expired\. Reconnect/);
 assert.doesNotMatch(card,/Please reconnect this account/);
 assert.equal(await pre.isVisible(),false,'the command waits behind "Or use a terminal"');
 await page.locator('#connectors .signin-fallback summary').click();
 await page.locator('#connectors [data-copy-command]').click();
 await page.locator('#toast',{hasText:'Copied.'}).waitFor();
 assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),command);
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 // Reconnect runs the same sign-in as adding one, for this account, in its kind.
 await page.locator('#connectors .alert [data-reconnect]').click();
 await page.locator('#connect-add .connect-run').waitFor();
 assert.deepEqual(actions.find(a=>a[0]==='connect_start')[1],{name:'gmail',account:'work-gmail'});
 assert.ok(await page.locator('#connect-add').isVisible());
 await page.locator('#connect-answer').waitFor();
 // Details: Reconnect and Disconnect (asks first). Back stops the sign-in and shows the kinds; Email shows its card again.
 await page.locator('[data-conn-back]').click();await page.locator('#health-tabs [data-health-pane="mail"]').click();
 await page.locator('#connectors details[id^="sync-details-"] summary').click();
 await page.locator('#connectors [data-disconnect="work-gmail"]').click();
 await page.locator('#cd-title',{hasText:'Disconnect owner@example.com?'}).waitFor();
 assert.match(await page.locator('#cd-body').textContent(),/^It stops syncing\./);await page.locator('#cd-ok').click();
 await page.locator('#toast',{hasText:'Disconnected.'}).waitFor();
 assert.deepEqual(actions.find(a=>a[0]==='connect_remove')[1],{account:'work-gmail'});
 // Details: Work (with its company) or Personal, the owner's own marking (a guess until then). Another company asks its name.
 assert.equal(await page.locator('#connectors select[data-scope="work-gmail"]').evaluate(s=>s.selectedOptions[0].textContent),'Work · Example');
 assert.match(await page.locator('#connectors .conn-scope').textContent(),/Guessed/);
 await page.locator('#connectors select[data-scope="work-gmail"]').selectOption('personal:me');
 await page.locator('#toast',{hasText:'Saved.'}).waitFor();
 assert.deepEqual(actions.find(a=>a[0]==='connect_scope')[1],{account:'work-gmail',boundary:'personal:me'});
 // the list is drawn anew half a second after a save, its select usable again
 await page.locator('#connectors select[data-scope="work-gmail"]:not([disabled])').waitFor();
 page.once('dialog',d=>{assert.equal(d.message(),'Company name');d.accept('Other Co')});
 await page.locator('#connectors select[data-scope="work-gmail"]').selectOption('');
 await settled(()=>actions.filter(a=>a[0]==='connect_scope').length,2,'the second scope is saved');
 assert.deepEqual(actions.filter(a=>a[0]==='connect_scope')[1][1],{account:'work-gmail',boundary:'work:Other Co'});
 const connection=connectors[0],failure=connection.sync_activity[0];
 Object.assign(connection,{error:null,retry_at:null,failures:0,last_success:new Date().toISOString(),last_sync_signals:1,total:247});
 delete connection.sign_in_command;
 connection.sync_activity.unshift({at:new Date().toISOString(),status:'success',signals:1});
 connection.last_failure={at:failure.at,error:failure.error};
 const before=statusCalls;
 await page.evaluate(()=>{dispatchEvent(new PageTransitionEvent('pageshow',{persisted:true}));dispatchEvent(new Event('online'));document.dispatchEvent(new Event('visibilitychange'))});
 await page.waitForFunction(()=>document.querySelector('#connectors .connection-status')?.textContent==='Connected');
 assert.equal(statusCalls,before+1,'resume events share one status request');
 assert.equal(await page.locator('#connectors .signin-command').count(),0);
 assert.equal(await page.locator('#connectors [data-copy-command]').count(),0);
 assert.equal(await page.locator('#connectors .state-dot.t-mint').count(),1);
 assert.match(await page.locator('#connectors').textContent(),/Last failure: Google sign-in/);
 // Hosted: no terminal, ever; Google and Microsoft sign in again, and out, from the card.
 manage='https://cp.example.org/setup';
 Object.assign(connection,{error:'gmail:google_broker',failures:3,account_page:manage+'#google',hosted_signin:'google',disconnect_here:true,disconnect_with:'signin'});delete connection.connect_name;
 await page.evaluate(()=>refresh());
 await page.waitForFunction(()=>document.querySelector('#connectors [data-disconnect][data-hosted]'));
 assert.equal(await page.locator('#connectors .signin-command').count(),0);
 assert.equal(await page.locator('#connectors a[href^="https://cp.example.org"]').count(),0,'nothing sends them to the account page');
 assert.doesNotMatch(await page.locator('main').innerText(),/terminal/i);
 // A paired Machine that has no Gmail grant takes the owner into the cloud's Google sign-in directly.
 manage=null;paired=true;
 Object.assign(connection,{error:'gmail:not_set_up',failures:0,connect_name:'gmail',signin:'google'});
 for(const k of ['account_page','hosted_signin','disconnect_here','disconnect_with'])delete connection[k];
 await page.evaluate(()=>refresh());
 const connectGmail=catalogText(en,'Connect {}',en.Gmail),connect=page.locator('#connectors .alert').getByRole('button',{name:connectGmail});
 await connect.waitFor();
 assert.equal(await page.locator('#connectors .connection-status').textContent(),en['Not set up yet']);
 assert.equal(await page.locator('#needs-you').getByRole('button',{name:connectGmail}).count(),1);
 await connect.click();
 await page.locator('#connect-add').getByRole('button',{name:catalogText(en,'Sign in with {}',en.Google)}).waitFor();
 assert.equal(actions.filter(([action])=>action==='connect_start').length,1,'only the own-app flow opens the local setup');
 assert.deepEqual(errors,[]);
 console.log('signin command dashboard ok');
}finally{await browser?.close();server.close()}
