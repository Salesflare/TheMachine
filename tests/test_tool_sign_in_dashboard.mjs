import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Connections > Sign-ins: The Machine's own sign-ins to the owner's tools (machine/app/tool_sign_ins.py). No trace of it while OpenClaw signs
// in for both. The tool's page opens in a tab; from another device the owner pastes the address it ended on. A stand-in server: nothing is signed in to.
// SHOT_DIR=<folder> also saves screenshots.
const dashboard=await dashboardPage(process.env.DASHBOARD),posts=[];
const row=(name,state='none')=>({name,state,waiting:false,away:false,problem:null});
let tools,noHome=false;
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/')){const mark=url.pathname.startsWith('/brand/logos/'),name=mark?url.pathname.replace('/brand/','dashboard/'):url.pathname.endsWith('.png')?'brand/app-icon-192.png':'';
  try{const bytes=await readFile(new URL('../'+name,import.meta.url));res.setHeader('Content-Type',mark?'image/svg+xml':'image/png');res.end(bytes)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/tool'){res.setHeader('Content-Type','text/html');res.end('<title>Tool stand-in</title>');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},connectors:[],review_runs:[],...(tools?{tool_sign_ins:tools}:{})}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body),more={};if(action!=='tool_sign_in'){res.end('{}');return}posts.push(args);
  const change=(name,with_)=>{tools=tools.map(x=>x.name===name||!name&&x.waiting?{...x,...with_}:x)};
  if(args.do==='sign_in'){change(args.server,{waiting:true,away:args.away===true,problem:null});more.url='/tool';more.home=!!args.origin&&!noHome}else if(args.do==='answer')change(null,{waiting:false,away:false,state:'ok'});
  else if(args.do==='cancel')change(null,{waiting:false,away:false});else change(args.server,{state:'none'});
  res.end(JSON.stringify({...more,tool_sign_ins:tools}));return}
 res.statusCode=404;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--host-resolver-rules=MAP machine.example 127.0.0.1']});
 for(const [host,width,height,scheme] of [['127.0.0.1',1440,900,'light'],['machine.example',1440,900,'dark'],['machine.example',390,844,'light']]){
  tools=null;posts.length=0;const away=host!=='127.0.0.1';
  const context=await browser.newContext({viewport:{width,height},isMobile:width<600,hasTouch:width<600,locale:'en-US',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname===host?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const box=page.locator('#tool-signins'),read=()=>page.evaluate(()=>refresh()),line=n=>box.locator('.settings-list>div').filter({has:page.locator('strong',{hasText:new RegExp('^'+n[0].toUpperCase()+n.slice(1)+'$')})}),button=(n,label)=>line(n).getByRole('button',{name:label,exact:true});
  const shot=async n=>{if(!process.env.SHOT_DIR)return;await box.scrollIntoViewIfNeeded();await page.screenshot({path:`${process.env.SHOT_DIR}/${n}-${away?'away':'here'}-${width}-${scheme}.png`,animations:'disabled'})};
  await page.goto(`http://${host}:${server.address().port}`);await navClick(page.locator('nav [data-tab="health"]'));
  await page.locator('#health-tabs [role=tab]').first().waitFor();await read();assert.equal(await box.count(),0);
  tools=[row('salesflare'),row('intercom','ended'),{...row('notes'),problem:'This tool doesn’t let new apps sign in by themselves.'}];await read();await page.locator('[data-health-pane="signins"]').click();
  await button('salesflare','Sign in').waitFor();await line('intercom').getByText('This sign-in ended. Sign in again.').waitFor();await line('notes').getByText('This tool doesn’t let new apps').waitFor();await shot('offer');
  const [tab]=await Promise.all([context.waitForEvent('page'),button('salesflare','Sign in').click()]);await tab.waitForURL('**/tool');assert.equal(await tab.evaluate(()=>window.opener),null);await tab.close();
  assert.deepEqual(posts,[{do:'sign_in',server:'salesflare',...(away?{away:true}:{})}]);
  await line('salesflare').getByText('Waiting for the tool’s page…').waitFor();const field=box.locator('[data-ts-address]');
  if(!away){assert.equal(await field.count(),0);await button('salesflare','Paste the address').click()}
  await field.waitFor();await shot('paste');
  const back=`http://127.0.0.1:23456/auth/callback?code=one-time-7391&state=${'s'.repeat(43)}`;
  await field.fill(back);await line('salesflare').getByText('Signed in').waitFor();assert.deepEqual(posts.at(-1),{do:'answer',address:back});
  assert.ok(!(await page.content()).includes('one-time-7391'));await shot('done');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&document.querySelector('#tool-signins').getBoundingClientRect().right<=innerWidth));
  page.once('dialog',d=>d.accept());await button('salesflare','Sign out').click();await button('salesflare','Sign in').waitFor();assert.deepEqual(posts.at(-1),{do:'sign_out',server:'salesflare'});
  tools=tools.map(x=>x.name==='notes'?{...x,waiting:true,away,problem:null}:x);await read();await button('notes','Cancel').click();await button('notes','Sign in').waitFor();
  tools=null;await read();await box.waitFor({state:'detached'});
  await context.close();
 }
 // the dashboard at its own https address, on a phone, opened by the link: the tool's page opens in this same tab and comes back to the list
 for(const scheme of ['light','dark']){
  tools=['salesflare','intercom','maton','maton-extra-1','maton-extra-2'].map(n=>({...row(n),works:true}));posts.length=0;noHome=false;
  const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,locale:'en-US',colorScheme:scheme});
  await context.route('**/*',async route=>{const u=new URL(route.request().url());if(u.host!=='machine.example')return route.abort();route.fulfill({response:await route.fetch({url:`http://127.0.0.1:${server.address().port}${u.pathname}${u.search}`})})});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));const link='https://machine.example/#connections=signins',box=page.locator('#tool-signins');
  await page.goto(link);await box.getByRole('button',{name:'Sign in',exact:true}).nth(4).waitFor();
  if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/link-390-${scheme}.png`,animations:'disabled'});
  await box.getByRole('button',{name:'Sign in',exact:true}).first().click();await page.waitForURL('**/tool');assert.equal(context.pages().length,1);
  assert.deepEqual(posts,[{do:'sign_in',server:'salesflare',away:true,origin:'https://machine.example'}]);
  tools=tools.map(x=>({...x,state:'ok',waiting:false}));await page.goto(link);await box.getByText('All signed in. You’re done here.').waitFor();
  if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/link-done-390-${scheme}.png`,animations:'disabled'});
  // a tool that can't come back here: its page is a link, and the address is pasted
  tools=tools.map(x=>({...x,state:'none',away:false}));noHome=true;await page.evaluate(()=>refresh());await box.getByRole('button',{name:'Sign in',exact:true}).first().click();
  assert.equal(await box.getByRole('link',{name:'Open the tool’s page'}).getAttribute('href'),'/tool');await box.locator('[data-ts-address]').waitFor();
  if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/link-paste-390-${scheme}.png`,animations:'disabled'});
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('ok - tool sign-ins: one row per tool, only without OpenClaw, and the address pasted from another device');
}finally{await browser?.close();server.close()}
