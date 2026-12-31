import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Your week (#recap, dashboard/todos-recap.js): from a notification's or the message's link, never a menu row. Every line
// opens what it is about and counts its kind, in the message too (#recap:<kind>:<where>). Its choices work with Undo. All
// mocked. SHOTS=<folder> saves screenshots, WEEKS=<file> takes the weeks to show from a file.
const dashboard=(await dashboardPage()).replaceAll('__BASE__','/').replaceAll('__CSRF__','fixture');
const line=(kind,when,text,to,tail='')=>({kind,when,text,to,tail}),CARD='0123456789abcdef';
const busy={week:'2027-W02',at:'2027-01-15T15:05:00+00:00',span:'Jan 8–15',lead:'A busy week: 31 to-dos done, 9 more than usual. 4 promises kept.',
 needs:[line('late','','Send Alex the revised quote for the lobby','card='+CARD,'promised for Tue, Jan 12'),line('waiting','','Still waiting on Dana Holt: confirm the paint colors','promise/3','was due Mon, Jan 11')],
 also:[line('ready','','Reply to Harbor Hotels','card='+CARD,'ready for your OK')],left:2,next:[line('meeting','Mon 09:30','Northwind lobby: final design review','calendar','prep ready')],later:[],
 rows:[{title:'New people',items:[line('person','','Priya Nair','graph/person%3An0')]}],
 choices:[{id:'r_1',kind:'noise',status:'open',title:'notifications-long-address@builder.example',where:'robin@vale.example',said:'41 messages, no to-dos',note:'Delivery failures are still noticed.'},
  {id:'r_2',kind:'snoozed',status:'open',title:'Order new business cards',where:'',said:'snoozed 3 times',note:'',card:CARD}]};
const weeks=process.env.WEEKS?JSON.parse(await readFile(process.env.WEEKS,'utf8')):{};
let broken=false,week=busy,calls=[],told=()=>{};
const tapped=()=>calls.some(c=>c[0]==='recap_tap')?null:new Promise(ok=>told=ok);  // the tap's call is in
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({manage_url:'',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],connectors:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);
  if(action.startsWith('recap_'))calls.push([action,args.kind||args.choice||'']);
  if(action==='recap_tap')told();
  if(action==='recap_page'){if(broken)res.statusCode=500;res.end(broken?'{"error":"No"}':JSON.stringify(week));return}
  if(action==='recap_decide'){res.end(JSON.stringify({status:{filter:'filtered',undo:'open',keep:'kept',drop:'dropped',now:'started'}[args.choice]}));return}
  res.end('{}');return}
 if(url.pathname==='/api/events'){res.end('[]');return}
 res.statusCode=404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[390,844,'light'],[1440,900,'dark'],...shots?[[390,844,'dark'],[1440,900,'light']]:[]]){
  const phone=width<720,context=await browser.newContext({viewport:{width,height},colorScheme:scheme,...phone?{isMobile:true,hasTouch:true}:{}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const open=async hash=>{const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto(base+'/'+hash);return page};
  for(const hash of ['#recap','#chat=recap-2027-W02']){
   week=busy;calls=[];const page=await open(hash),box=page.locator('#recap');await box.getByText('A busy week').waitFor();
   assert.equal(await page.locator('nav button[aria-current="page"], nav button.active').count(),0,'nothing in the menu is selected');
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
   // a time on one line, and an address never runs into its buttons
   assert.ok(await box.locator('em').first().evaluate(e=>e.getBoundingClientRect().height<30),'the time on one line');
   const say=await box.locator('.rc-say').first().boundingBox(),acts=await box.locator('.rc-pick>div').first().boundingBox();
   assert.ok(phone?acts.y>=say.y+say.height:acts.x>=say.x+say.width,'the choice beside or under what it is about');
   await box.getByRole('button',{name:'Stop checking'}).click();await box.getByText('No longer checked').waitFor();
   await box.getByRole('button',{name:'Undo'}).click();await box.getByRole('button',{name:'Keep checking'}).waitFor();
   await box.getByRole('button',{name:'Not needed'}).click();await box.locator('small[role=status]',{hasText:'Not needed'}).waitFor();  // the button had that name too
   assert.deepEqual(calls.filter(c=>c[0]==='recap_decide').map(c=>c[1]),['filter','undo','drop']);
   await box.locator('a',{hasText:'Northwind'}).click();await page.locator('#calendar:not([hidden])').waitFor();
   await tapped();assert.deepEqual(calls.filter(c=>c[0]==='recap_tap'),[['recap_tap','meeting']]);
   await page.goBack();await box.getByText('A busy week').waitFor();
   if(phone)await page.evaluate(()=>showTab('inbox'));else await page.locator('nav [data-tab="routines"]').click();
   assert.equal(await box.isHidden(),true);assert.equal(await page.evaluate(()=>location.hash.startsWith('#recap')),false,'its address goes with it');
   await page.close()}
  // a line in the message: counted once, then what it is about
  calls=[];const from=await open('#recap:meeting:calendar');await from.locator('#calendar:not([hidden])').waitFor();
  await tapped();assert.deepEqual(calls,[['recap_tap','meeting']]);await from.close();
  // the recap can't be read: said, and Try again reads it
  broken=true;week=busy;const failed=await open('#recap'),again=failed.locator('#recap').getByRole('button',{name:'Try again'});await failed.locator('#recap [role=alert]').getByText('Couldn’t load this page.').waitFor();
  if(shots)await failed.screenshot({path:`${shots}/failed-${width}-${scheme}.png`});
  broken=false;await again.click();await failed.locator('#recap').getByText('A busy week').waitFor();assert.equal(await again.count(),0);await failed.close();
  // before the first recap
  week={};const none=await open('#recap');await none.locator('#recap').getByText('Your first recap').waitFor();await none.close();
  if(shots)for(const [name,w] of Object.entries({test:busy,...weeks})){week=w.page||w;const page=await open('#recap');await page.locator('#recap .rc-lead').waitFor();
   await page.screenshot({path:`${shots}/app-${name}-${width}-${scheme}.png`,fullPage:true});await page.close()}
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('recap: ok');
