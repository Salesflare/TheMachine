import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A notice about a source that stopped (machine/app/source_stopped.py) ends on the right Reconnect: from an email or
// Telegram (#reconnect=<ref>) and from the phone app (#chat=source-<ref>), with two mailboxes of which the second stopped.
// Trouble that isn't theirs is one line in Needs you, only after a day. All mocked. SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const ago=h=>new Date(Date.now()-h*36e5).toISOString(),REF='0123456789ab';
const box=(id,email,more)=>({id,service:'gmail',group:'mail',boundary:'work:Acme',email,display_name:email,hosted_signin:'google',last_success:ago(.05),sync_activity:[],...more});
let connectors=[];
const mixed=()=>[box('one','alex@old.example',{error:'gmail:google_signin_expired',stop_ref:'ba9876543210',last_success:ago(50)}),
 box('two','sam@acme.example',{error:'gmail:google_signin_expired',stop_ref:REF,last_success:ago(30)}),
 {...box('two-cal','sam@acme.example',{error:'calendar:google_signin_expired',stop_ref:REF,last_success:ago(30)}),service:'calendar',group:'calendar'},
 {id:'zoom',service:'zoom',group:'meetings',boundary:'work:Acme',display_name:'Acme Zoom',error:'zoom_http:HTTP_503',stop_ref:'aaaaaaaaaaaa',last_success:ago(27),sync_activity:[]},
 {id:'slack',service:'slack',group:'chat',boundary:'work:Acme',display_name:'Acme Slack',error:'slack_http:HTTP_503',stop_ref:'bbbbbbbbbbbb',last_success:ago(5),sync_activity:[]}];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({manage_url:'https://app.example.test/setup',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],connectors}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action}=JSON.parse(body);
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:'https://app.example.test/setup',sources:[{name:'gmail',service:'gmail',label:'Gmail',group:'mail',what:'Your email.',connected:2,hosted_signin:'google'}]}));return}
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
  for(const hash of ['#reconnect='+REF,'#chat=source-'+REF]){
   connectors=mixed();const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
   await page.goto(base+'/'+hash);
   const pane=page.locator('#connect-add');await pane.getByText('sam@acme.example').first().waitFor();
   assert.doesNotMatch(await pane.innerText(),/alex@old/,'the mailbox that stopped, not the first one');
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
   assert.equal(await page.evaluate(()=>location.hash.includes('reconnect=')),false,'the link is used once');
   if(shots&&hash[1]==='r')await page.screenshot({path:`${shots}/reconnect-${width}-${scheme}.png`});
   await page.close()}
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  connectors=mixed();await page.goto(base);await page.locator('#needs-you li').first().waitFor();
  const lines=await page.locator('#needs-you li').allInnerTexts();
  assert.equal(lines.filter(l=>/Acme Zoom hasn’t answered since .*keeps trying/.test(l)).length,1,lines.join('|'));
  assert.equal(lines.some(l=>/Slack/.test(l)),false,'not before a day has passed');
  assert.equal(lines.filter(l=>/sam@acme/.test(l)).length,1,'one line for one sign-in');
  if(shots)await page.screenshot({path:`${shots}/needs-${width}-${scheme}.png`});
  // solved before they came: Connections, and it says so
  connectors=[box('two','sam@acme.example')];const late=await context.newPage();await late.goto(base+'/#reconnect='+REF);
  await late.locator('#toast.show').getByText('it reads again').waitFor();
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('source stopped: ok');
