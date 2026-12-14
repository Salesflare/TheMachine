// LinkedIn sequences on the LinkedIn card (flag linkedin_sequences): the list, the editor of a "Connect or message,
// thank on accept" sequence and its people, at 390 and 1440 in both themes. Made-up data only.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {join} from 'node:path';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {quiet} from './page-calls.mjs';
import {chromium} from './browser.mjs';

const dashboard=await dashboardPage(),en=await readCatalog('en'),text=(key,...args)=>catalogText(en,key,...args);
const shots=process.env.SHOT_DIR;
const assets=JSON.parse(execFileSync('python3',['-c',
 'import json; from machine.config import BRAND_ASSETS; print(json.dumps({k: str(v) for k, v in BRAND_ASSETS.items()}))'],{encoding:'utf8'}));
const assetType={woff2:'font/woff2',webp:'image/webp',svg:'image/svg+xml'};
const connector={id:'linkedin',service:'linkedin',group:'chat',card_title:'LinkedIn',li_welcome:true};
const soon=h=>new Date(Date.now()+h*3600e3).toISOString();
const limits={invites_day:20,invites_hour:5,messages_day:50,messages_hour:10};
const overview={sequences:[
 {id:1,name:'LinkedIn welcome',area:'work',state:'on',why:null,approved:true,counts:{waiting:4,done:12,stopped:2},next_at:soon(1)},
 {id:2,name:'Partner outreach',area:'work',state:'on',why:null,approved:true,counts:{waiting:3,done:1,stopped:1},next_at:soon(2)},
 {id:3,name:'Event follow-up',area:'work',state:'off',why:null,approved:false,counts:{waiting:0,done:0,stopped:0},next_at:null}],
 limits,limit_max:{invites_day:100,invites_hour:20,messages_day:150,messages_hour:30},has_key:true,connected:true,
 connections:[{id:'zap',name:'Signup workflow'}],
 presets:[{id:'existing',name:'Message existing connections (2 messages)'},{id:'connect',name:'Connect or message, thank on accept'},{id:'welcome',name:'Welcome new sign-ups'}]};
const steps=[
 {key:'a1',type:'message',when:'connected',after:0,unit:'minutes',from:'previous',text:'Hi {first_name}, good to see you at the meetup. Shall we compare notes on {company}?'},
 {key:'b2',type:'invite',when:'not-connected',after:0,unit:'minutes',from:'previous',text:'Hi {first_name}, good to meet you at the meetup. Happy to connect!'},
 {key:'c3',type:'message',when:'always',after:30,unit:'minutes',from:'accept',text:'Thanks for connecting, {first_name}!'}];
const person=(id,name,company,extra)=>({id,slug:name.toLowerCase().replace(' ','-'),name,company,step:'a1',state:'waiting',due_at:soon(-1),started_at:soon(-30),
 invited_at:null,accepted_at:null,why:null,wait:null,wait_at:null,step_type:'message',step_no:1,...extra});
const detail={id:2,name:'Partner outreach',area:'work',preset:'connect',steps,cap:15,hourly:4,hours:null,sources:['zap'],account:'li',revision:3,approved:true,
 state:'on',why:null,counts:{waiting:3,done:1,stopped:1},next_at:soon(2),limits,allowed:[20,5],work_hours:{days:[1,2,3,4,5],start:'09:00',end:'17:30'},
 note_max:200,vars:['first_name','name','company'],connections:[{id:'zap',name:'Signup workflow'}],people:[
  person(1,'Avery Stone','Northwind',{wait:'hour',wait_at:soon(0.5)}),
  person(2,'Jordan Lake','Fabrikam',{step:'accept',step_type:null,step_no:null,invited_at:soon(-20)}),
  person(3,'Riley Brook','Contoso',{wait:'pace',wait_at:soon(0.3),step:'c3',step_no:3}),
  person(4,'Casey Moor',null,{state:'done'}),
  person(5,'Morgan Vale','Tailspin',{state:'stopped',why:'They wrote back'})]};
const server=createServer(async(req,res)=>{
 const path=new URL(req.url,'http://fixture.invalid').pathname;
 res.setHeader('Content-Type',path==='/'?'text/html':'application/json');
 if(path==='/'){res.end(dashboard);return}
 if(path==='/i18n/en.json'){res.end(JSON.stringify(en));return}
 if(Object.hasOwn(assets,path)){
  res.setHeader('Content-Type',assetType[path.split('.').at(-1)]||'image/png');
  res.end(await readFile(assets[path]));return
 }
 if(path==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],decisions:[],connectors:[connector],suggestion_counts:{}}));return}
 if(path==='/api/action'){
  let body='';for await(const chunk of req)body+=chunk;
  const {action}=JSON.parse(body);
  if(action==='linkedin_welcome_view'){res.end(JSON.stringify({sequences:true}));return}
  if(action==='linkedin_sequences_view'){res.end(JSON.stringify(overview));return}
  if(action==='linkedin_sequence_get'){res.end(JSON.stringify(detail));return}
 }
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const origin=`http://127.0.0.1:${server.address().port}`,errors=[];
const inside=async(page,sel)=>page.evaluate(s=>[...document.querySelectorAll(s)].every(e=>{const r=e.getBoundingClientRect(),p=e.closest('dialog,.conn-card,body').getBoundingClientRect();
 return r.width===0||r.left>=p.left-1&&r.right<=p.right+1}),sel);
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[390,844],[1440,900]])for(const colorScheme of ['light','dark']){
  const mobile=width===390,context=await browser.newContext({viewport:{width,height},colorScheme,
   isMobile:mobile,hasTouch:mobile,locale:'en-US',reducedMotion:'reduce',deviceScaleFactor:Number(process.env.SHOT_SCALE)||1}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).origin===origin?route.continue():route.abort());
  page.on('pageerror',err=>errors.push(err.message));
  const tag=`${width}-${colorScheme}`,shot=async name=>{if(shots){await page.evaluate(()=>document.fonts.ready);await page.screenshot({path:join(shots,`${name}-${tag}.png`)})}};
  await page.goto(origin+'/#connections=chat');
  const row=page.locator('[data-conn-open="linkedin"]');
  await row.waitFor();await quiet(page);
  if(await row.getAttribute('aria-expanded')!=='true')await row.click();
  const list=page.locator('.lsq-card');
  await list.waitFor();await quiet(page);
  assert.equal(await list.locator('.lsq-row').count(),3);
  await list.getByText(text('Account limits: {} invites and {} messages a day.',20,50)).waitFor();
  assert.ok(await inside(page,'.lsq-row .head-link'),`${tag}: the list's buttons stay on the card`);
  await list.scrollIntoViewIfNeeded();await shot('list');
  // the editor of the B preset
  await list.locator('[data-lsq="edit"][data-id="2"]').click();
  const dialog=page.locator('#lsq-dialog');
  await dialog.locator('#lsq-form').waitFor();await quiet(page);
  assert.equal(await dialog.locator('.lsq-step').count(),3);
  assert.deepEqual(await dialog.locator('.lsq-step [name=when]').evaluateAll(es=>es.map(e=>e.value)),['connected','not-connected','always']);
  assert.equal(await dialog.locator('[data-count]').textContent(),text('{} / {}','Hi Maximiliana, good to meet you at the meetup. Happy to connect!'.length,200));
  assert.ok(await inside(page,'#lsq-dialog .lsq-step select, #lsq-dialog .lsq-step input, #lsq-dialog .lsq-step textarea'),`${tag}: the steps fit the dialog`);
  // every option of a step's selects reads whole, not cut off (the arrow sits in the right padding)
  const cut=await dialog.locator('.lsq-step select').evaluateAll(es=>{const c=document.createElement('canvas').getContext('2d');
   return es.flatMap(e=>{const st=getComputedStyle(e);c.font=`${st.fontWeight} ${st.fontSize} ${st.fontFamily}`;const room=e.clientWidth-parseFloat(st.paddingLeft)-parseFloat(st.paddingRight);
    return [...e.options].filter(o=>c.measureText(o.text).width>room).map(o=>o.text)})});
  assert.deepEqual(cut,[],`${tag}: the step options fit their selects`);
  await dialog.getByText(text('Add people with your API key (Zapier, Make or your own script)')).waitFor();
  await shot('editor');
  await dialog.locator('.lsq-step').nth(2).scrollIntoViewIfNeeded();await shot('editor-steps');
  await dialog.locator('[data-lsqf="approve"]').scrollIntoViewIfNeeded();await shot('editor-end');
  // reorder in the form only: nothing is sent
  await dialog.locator('.lsq-step').nth(1).locator('[data-lsqf="up"]').click();
  assert.deepEqual(await dialog.locator('.lsq-step [name=type]').evaluateAll(es=>es.map(e=>e.value)),['invite','message','message']);
  await dialog.locator('.snooze-heading button').click();
  // its people
  await list.locator('[data-lsq="people"][data-id="2"]').click();
  await dialog.locator('#lsq-people').waitFor();await quiet(page);
  const lines=await dialog.locator('.lsq-person').allTextContents();
  assert.ok(lines[0].includes(text('Waits for the hourly limit')),lines[0]);
  assert.ok(lines[1].includes(text('Invited, waits for an accept')),lines[1]);
  assert.ok(lines[4].includes('They wrote back'),lines[4]);
  assert.ok(await inside(page,'#lsq-people .head-link'),`${tag}: Stop and Remove stay in the dialog`);
  await shot('people');
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
