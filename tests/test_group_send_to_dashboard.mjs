// A to-do with a private chat and a group of the same name (todos-send.js, to_line): the Send sheet's To line says which
// one it is. A group leads with "WhatsApp group", then its name and size; a Slack thread in a channel shows the channel
// under Where; a private chat shows the person. Send on the group's sheet approves the group's draft only. At
// 1440x900 and 390x844, light and dark. Made-up data, a local fixture server, nothing sent. SHOTS=<folder> saves shots.
import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage();
const sid='1234567890abcdef';
const wa=(revision,chat_id,body,extra={})=>({kind:'whatsapp',label:'Send',revision,account_id:'home-whatsapp',chat_id,to_name:'Team',body,max_length:4000,...extra});
const dm=wa('aaaaaaaaaaaa','32470000001@s.whatsapp.net','Between us: the budget is tight.');
const group=wa('bbbbbbbbbbbb','120363000000000001@g.us','Who brings the slides on Friday?',{group:true,group_size:5,to_line:'WhatsApp group · Team · 5 people'});
// The other chat apps with groups, one draft each with the to_line next_actions.validate gives it, and what To reads
const others=[
 [{kind:'telegram',revision:'cccccccccccc',account_id:'tg',chat_id:'-100',to_name:'Team',group:true,group_size:3,to_line:'Telegram group · Team · 3 people',body:'Hi all'},'Telegram group · Team · 3 people'],
 [{kind:'signal',revision:'dddddddddddd',account_id:'sg',chat_id:'g1',to_name:'Team',group:true,to_line:'Signal group · Team',body:'Hi all'},'Signal group · Team'],
 [{kind:'teams',revision:'eeeeeeeeeeee',account_id:'tm',chat_id:'19:x',to_name:'Team',group:true,group_size:4,to_line:'Teams group · Team · 4 people',body:'Hi all'},'Teams group · Team · 4 people'],
 [{kind:'linkedin',revision:'ffffffffffff',account_id:'li',conversation_id:'c1',to_name:'Team',group:true,group_size:3,to_line:'LinkedIn group · Team · 3 people',body:'Hi all'},'LinkedIn group · Team · 3 people'],
 [{kind:'x',revision:'abababababab',account_id:'x',handle:'me',conversation_id:'c2',to_name:'Team',group:true,to_line:'X group · Team',body:'Hi all'},'X group · Team'],
 [{kind:'slack',revision:'cdcdcdcdcdcd',account_id:'sl',user_id:'U0123456',to_name:'Sam Example',thread:{channel_name:'team',dm:false},body:'On it'},'Sam Example','In thread in #team'],
 [{kind:'telegram',revision:'efefefefefef',account_id:'tg',chat_id:'42',to_name:'Team',body:'Hi'},'Team']];
let actions=[dm,group];
const state=()=>({suggestions:[{id:sid,title:'Answer about the slides',body:'Ready to send.',status:'prepared',event_ids:[1,2],next_action:{kind:'menu',actions},next_actions:actions,outcome:{kind:'needs_you',needs:'check it and send'},scope:'personal',created_at:new Date().toISOString()}],
 connectors:[],suggestion_counts:{prepared:1},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]});
const calls=[],errors=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/action'){let b='';for await(const c of req)b+=c;if(!b.includes('"todo_ready"'))calls.push(JSON.parse(b));res.end('{"status":"queued"}');return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]])for(const colorScheme of ['light','dark']){
  const at=`${width} ${colorScheme}`;
  const context=await browser.newContext({viewport:{width,height},colorScheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);
  actions=[dm,group];await page.evaluate(()=>refresh());
  const to=async(revision,key='To')=>{await page.evaluate(([id,r])=>openSend(id,r),[sid,revision]);await page.locator('#send-dialog').waitFor({state:'visible'});
   const row=await page.evaluate(k=>[...document.querySelectorAll('#send-head > div')].find(d=>d.querySelector('dt').textContent===k)?.querySelector('dd').textContent,key);
   await page.keyboard.press('Escape');await page.locator('#send-dialog').waitFor({state:'hidden'});return row};
  const lines=[await to(dm.revision),await to(group.revision)];
  assert.equal(lines[0],'Team',at+': a private chat shows the person');
  assert.equal(lines[1],'WhatsApp group · Team · 5 people',at+': a group says so, with its name and size');
  // Send on the group's sheet approves the group's draft, nothing else
  await page.evaluate(([id,r])=>openSend(id,r),[sid,group.revision]);await page.locator('#send-dialog').waitFor({state:'visible'});
  if(shots)await page.screenshot({path:`${shots}/group-send-to-${width}-${colorScheme}.png`});
  const sizes=await page.evaluate(()=>({page:document.documentElement.scrollWidth,viewport:innerWidth,head:document.querySelector('#send-head').scrollWidth<=document.querySelector('#send-head').clientWidth}));
  assert.ok(sizes.page<=sizes.viewport&&sizes.head,at+': no overflow '+JSON.stringify(sizes));
  calls.length=0;await page.locator('#send-confirm').click();await page.locator('#send-dialog').waitFor({state:'hidden'});
  const sent=calls.filter(c=>c.action==='confirm_action');
  assert.deepEqual(sent.map(c=>[c.args.suggestion_id,c.args.revision]),[[sid,group.revision]],at+': the group’s draft, as shown');
  if(width===1440&&colorScheme==='light'){
   await page.evaluate(([id,r])=>openSend(id,r),[sid,dm.revision]);await page.locator('#send-dialog').waitFor({state:'visible'});
   if(shots)await page.screenshot({path:`${shots}/private-send-to-${width}-${colorScheme}.png`});
   await page.keyboard.press('Escape');
   for(const [draft,want,where] of others){actions=[draft];await page.evaluate(()=>refresh());assert.equal(await to(draft.revision),want,draft.kind);
    if(where)assert.equal(await to(draft.revision,'Where'),where,draft.kind+': the channel shows under Where')}
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('Group send To: a group reads as one (kind group, name, size), a channel thread shows its channel, a private chat as the person; Send approves the draft shown; 1440 and 390, light and dark.');
}finally{await browser?.close();server.close()}
