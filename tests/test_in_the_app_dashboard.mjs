import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// What a hosted Machine's dashboard does itself where it sent people to the account's setup page: Turn on checks, and
// Missing a source? Ask for it. With an account from before that (404), each link still goes where it always went.
const dashboard=await dashboardPage(),shots=process.env.SHOTS;
const manage='https://control.example/setup';
let on=false,old=false,checks='off',asks=[],source={needs:null,github:false,requests:[]},refuse='',turned=0;
const conns=[{id:'work-gmail',service:'gmail',group:'mail',display_name:'Gmail',email:'sam@acme.example',last_success:new Date().toISOString()}];
const state=()=>({suggestions:[],promises:[],connectors:conns,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
 review_live:{runs:[],queue:null,first_look:null},reviews_on:on,manage_url:manage});
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid'),json=(d,s=200)=>{res.statusCode=s;res.setHeader('Content-Type','application/json');res.end(JSON.stringify(d))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 let body='';req.on('data',x=>body+=x).on('end',()=>{
  if(url.pathname.startsWith('/_machine/')&&old)return json({error:'not found'},404);
  if(url.pathname==='/_machine/checks'){if(req.method==='POST'){turned++;checks='turning on'}return json({state:checks})}
  if(url.pathname==='/_machine/ask-source'){if(req.method==='POST'){if(refuse)return json({error:refuse},409);const b=JSON.parse(body);asks.push(b);
    source={...source,requests:[{name:b.name,service:'airtable',status:'building',said:'Being built'}]}}return json(source)}
  if(url.pathname==='/api/status')return json(state());
  json({})})});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,colorScheme] of [[390,844,'light'],[1440,900,'light'],[390,844,'dark']]){
  const tag=`${width}-${colorScheme}`,context=await browser.newContext({viewport:{width,height},colorScheme,deviceScaleFactor:shots?2:1});let left='';
  await context.route('**/*',route=>{const u=new URL(route.request().url());if(u.hostname==='127.0.0.1')return route.continue();if(u.hostname==='control.example')left=u.href;return route.fulfill({contentType:'text/html',body:'account'})});
  const open=async()=>{const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto('http://127.0.0.1:'+server.address().port);
   await page.waitForFunction(()=>typeof drawnWhole!=='undefined'&&drawnWhole);return page};
  const shot=async(page,name)=>{if(shots){await page.evaluate(()=>document.querySelector('#toast')?.classList.remove('show'));await page.waitForFunction(()=>{const t=document.querySelector('#toast');return !t||getComputedStyle(t).visibility==='hidden'||getComputedStyle(t).opacity==='0'});await page.screenshot({path:`${shots}/${name}-${tag}.png`})}};
  Object.assign(source,{requests:[]});on=old=false;checks='off';asks=[];turned=0;refuse='';

  // Turn on checks: right here, once, and the line says so until the Machine says they are on
  let page=await open(),line=page.locator('#needs-you li',{hasText:'Checks are off'});await line.waitFor();await shot(page,'checks');
  await line.getByRole('link',{name:'Turn on checks'}).click();await line.getByText('Turning on…').waitFor();assert.equal(turned,1);await shot(page,'checks-turning');
  await page.evaluate(()=>refresh());assert.ok(await line.getByText('Turning on…').isVisible(),'still, after a refresh');
  checks='on';on=true;await page.waitForFunction(()=>!document.querySelector('#needs-you').innerText.includes('Checks are off'),null,{timeout:20000});
  on=false;await page.close();page=await open();line=page.locator('#needs-you li',{hasText:'Checks are off'});
  checks='off';await page.locator('#needs-you').getByRole('link',{name:'Turn on checks'}).click();await line.getByText('Turning on…').waitFor();
  checks='failed';await line.getByRole('link',{name:'Turn on checks'}).waitFor({timeout:20000});
  assert.match(await page.locator('#toast').innerText(),/Try again/);on=true;

  // Ask for a source: sent, and said so; a refusal keeps what was typed
  await page.evaluate(()=>{location.hash='#connections=mail'});await page.locator('.connect-ask').click();const box=page.locator('#here-dialog');await box.waitFor();
  assert.equal(await box.locator('.primary').count(),1);assert.ok(await box.locator('[name=share]').isChecked());await shot(page,'source');
  await box.locator('[name=name]').fill('Airtable');await box.locator('[name=details]').fill('Records assigned to me');
  refuse='There is already a Airtable source. Connect that one.';await box.locator('.primary').click();await box.getByText(refuse).waitFor();assert.equal(await box.locator('[name=details]').inputValue(),'Records assigned to me');
  refuse='';await box.locator('[name=share]').uncheck();await box.locator('.primary').click();await box.getByRole('heading',{name:'Sent'}).waitFor();
  assert.deepEqual(asks,[{name:'Airtable',details:'Records assigned to me',share:false}]);assert.ok((await box.innerText()).includes('Your AI is building Airtable.'));await shot(page,'source-sent');
  assert.ok(await box.evaluate(d=>d.scrollWidth<=d.clientWidth),'nothing sticks out');
  await box.getByRole('button',{name:'Done'}).click();assert.equal(await box.isVisible(),false);
  await page.locator('.connect-ask').click();await box.getByText('One is being built.').waitFor();assert.equal(await box.locator('form').count(),0);await page.keyboard.press('Escape');
  source={...source,requests:[{name:'Airtable',service:'airtable',status:'ready',said:'Ready'},{name:'Basecamp',service:'basecamp',status:'question',said:'Needs your answer'}]};
  await page.locator('.connect-ask').click();await box.getByRole('link',{name:'Answer ↗'}).waitFor();await shot(page,'source-requests');
  assert.equal(await box.getByRole('link',{name:'Connect'}).getAttribute('href'),'#connect=airtable');await page.keyboard.press('Escape');
  source={...source,needs:'model',requests:[]};await page.locator('.connect-ask').click();await box.getByText('Connect your AI first.').waitFor();source.needs=null;await page.close();

  // An account from before: the links go where they went
  old=true;page=await open();await page.evaluate(()=>{location.hash='#connections=mail'});await page.locator('.connect-ask').click();await page.waitForURL('https://control.example/**');assert.equal(left,'https://control.example/connectors');await page.close();
  on=false;page=await open();await page.locator('#needs-you').getByRole('link',{name:'Turn on checks'}).click();await page.waitForURL('https://control.example/**');assert.equal(new URL(page.url()).hash,'#turn-on');
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('in the app dashboard ok');
