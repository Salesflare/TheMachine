// An Intercom reply on a card: the card shows the exact text, the Send dialog says who it goes to and as whom, Send
// confirms that revision only, and a sent card says "Sent as <name> in Intercom". Synthetic data, a local fixture
// server, nothing sent. SHOT_DIR=<folder> saves screenshots.
import assert from 'node:assert/strict';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage();
const withFile='fedcba0987654321',mailFile='0123456789abcdef',fileRevision='777777777777',mailFileRevision='888888888888';
const sid='1234567890abcdef',done='0011223344556677',viaMail='8899aabbccddeeff',revision='1234567890ab',mailRevision='abcdefabcdef';
const body='Hi Casey,\n\nYes: Settings, then Export. You get a CSV by email.\n\nAlex';
const reply={kind:'intercom',label:'Send reply',revision,account_id:'intercom',conversation_id:'7',to_name:'Casey Customer',as_name:'Alex Example',admin_id:'42',max_length:10000,body};
const sentReply={...reply,revision:'555555555555',state:{status:'sent',message_id:'intercom:7:p2',sent_at:new Date().toISOString()}};
const card=(id,title,a,extra={})=>({id,title,body:'Drafted the reply.',status:'prepared',event_ids:[1],next_action:a,next_actions:[a],
  outcome:JSON.stringify({state:'needs_you',needs:'Check the reply and send it'}),scope:'work',created_at:new Date().toISOString(),...extra});
// Intercom here only reads (shared through the Fleet): the reply goes by email, and the card and its review say why
const fallback={kind:'email',label:'Send by email',revision:mailRevision,account_id:'mail',from:'alex@example.com',to:['casey@example.org'],cc:[],bcc:[],
  subject:'Re: Export question',body,signature:true,intercom_fallback:'shared'};
// The same file on an Intercom draft and on an email draft: one chip, drawn the same
const attachments=[{name:'Example list.pdf',sha256:'a'.repeat(64),size:184320,type:'application/pdf'}];
const fileReply={...reply,revision:fileRevision,attachments},fileMail={...fallback,label:'Send',revision:mailFileRevision,attachments};delete fileMail.intercom_fallback;
const state=()=>({suggestions:[card(withFile,'Send Casey the list',fileReply),card(mailFile,'Email Casey the list',fileMail),card(sid,'Casey asks how to export',reply),card(done,'Casey asked about invoices',sentReply,{status:'completed',outcome:null}),
  card(viaMail,'Casey asks to cancel',fallback,{source_line:'Source: Intercom from Casey Customer · Thu, Oct 22',original_urls:['https://app.eu.intercom.com/a/inbox/ws1/inbox/shared/all/conversation/77'],
    people:[{id:'p1',name:'Casey Customer',org:{id:'o1',name:'Client Co'}}]})],
  connectors:[],suggestion_counts:{prepared:3},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]});
const calls=[],errors=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/action'){let b='';for await(const c of req)b+=c;const call=JSON.parse(b);if(call.action!=='todo_ready')calls.push(call);
  res.end(JSON.stringify(call.action==='connect_sources'?{sources:[{name:'intercom',label:'Intercom',service:'intercom',signin:true,what:'Customer conversations'}],saveable:true,paired:true}:{status:'queued'}));return}
 res.statusCode=url.pathname.startsWith('/api/')?200:404;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOT_DIR;if(shots)await mkdir(shots,{recursive:true});
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,colorScheme] of [[320,'light'],[390,'light'],[390,'dark'],[1280,'light'],[1280,'dark']]){
  const tag=`${width}-${colorScheme}`,context=await browser.newContext({viewport:{width,height:900},colorScheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);
  await page.evaluate(()=>refresh());
  const task=page.locator(`#task-${sid}`);
  await task.waitFor();
  // The card shows the exact reply
  assert.equal(await task.locator('.draft .db').textContent(),body);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll at '+width);
  if(shots)await task.screenshot({path:`${shots}/reply-card-${tag}.png`});
  // Send opens the review: to whom, as whom, the exact text. Nothing goes out before Send now.
  await task.locator(`[data-smart="${revision}"]`).click();
  await page.locator('#send-dialog').waitFor({state:'visible'});
  assert.equal(await page.locator('#send-title').textContent(),'Send this reply in Intercom?');
  assert.equal(await page.locator('#send-preview').textContent(),body);
  const head=await page.locator('#send-head').textContent();
  assert.ok(head.includes('Casey Customer')&&head.includes('Alex Example in Intercom'),head);
  assert.ok(await page.locator('#send-subject-label').isHidden());
  assert.equal(calls.filter(c=>c.action==='confirm_action').length,0);
  if(shots)await page.locator('#send-dialog').screenshot({path:`${shots}/reply-dialog-${tag}.png`});
  await page.locator('#send-confirm').click();
  for(let i=0;i<100&&!calls.some(c=>c.action==='confirm_action');i++)await page.waitForTimeout(20);
  const confirm=calls.find(c=>c.action==='confirm_action');
  assert.equal(confirm.args.suggestion_id,sid);assert.equal(confirm.args.revision,revision);
  calls.length=0;
  // A file on the reply: the chip an email draft has, same size and place, on the card and in the review
  const chip=async(id,rev)=>{const c=page.locator(`#task-${id}`),look=sel=>page.waitForFunction(sel=>{const e=document.querySelector(sel),r=e?.getBoundingClientRect();if(!r?.width)return null;  // (a list drawn again leaves the old one behind)
     const p=e.parentElement.getBoundingClientRect(),s=getComputedStyle(e),b=e.querySelector('svg').getBoundingClientRect(),m=e.querySelector('small').getBoundingClientRect(),mid=x=>(x.top+x.bottom)/2;
     return {text:e.textContent,w:r.width,h:r.height,left:r.left-p.left,gap:p.top-(e.closest('.draft')?.querySelector('.db')||document.querySelector('#send-editor')).getBoundingClientRect().bottom,icon:mid(b)-mid(r),size:mid(m)-mid(r),color:s.color,back:s.backgroundColor,line:s.borderColor,font:s.fontSize,fits:r.right<=p.right+1}},sel).then(h=>h.jsonValue());
   await c.locator('.draft .attachment').waitFor();
   const at=await look(`#task-${id} .draft .attachment`);
   assert.equal(await c.locator('.draft .attachment').getAttribute('href'),`api/draft-attachment?id=${id}&sha=${attachments[0].sha256}`);
   if(shots)await c.screenshot({path:`${shots}/file-card-${id===withFile?'intercom':'email'}-${tag}.png`});
   await c.locator(`[data-smart="${rev}"]`).click();await page.locator('#send-dialog').waitFor({state:'visible'});
   await page.mouse.move(0,0);await page.waitForFunction(()=>!document.querySelector('#send-files .attachment:hover')&&!document.getAnimations().some(a=>a.playState==='running'));  // off the chip: its hover border is not its look
   const review=await page.evaluate(()=>{const f=document.querySelector('#send-files'),p=document.querySelector('#send-preview');return {after:!!(p.compareDocumentPosition(f)&4),shown:f.checkVisibility(),first:document.querySelector('#send-dialog').classList.contains('with-file'),label:document.querySelector('#send-body-label').firstChild.nodeValue}}),
    dialog=await look('#send-files .attachment');
   if(shots)await page.locator('#send-dialog').screenshot({path:`${shots}/file-dialog-${id===withFile?'intercom':'email'}-${tag}.png`});
   await page.locator('#send-dialog .snooze-heading button').click();return {at,review,dialog}};
  const there=await chip(withFile,fileRevision),mailed=await chip(mailFile,mailFileRevision);
  if(shots)console.log(tag,JSON.stringify(there));
  assert.deepEqual(there,mailed,`the same chip on both at ${tag}`);
  assert.deepEqual(there.review,{after:true,shown:true,first:false,label:'Message'});
  assert.match(there.at.text,/^Example list\.pdf180 KB$/);
  assert.ok(there.at.fits&&there.at.left===0&&Math.abs(there.at.icon)<=1&&Math.abs(there.at.size)<=1,JSON.stringify(there.at));
  assert.equal(calls.filter(c=>c.action==='confirm_action').length,0);
  // A sent reply says as whom it went, without "You"
  await page.evaluate(()=>{const d=$('#finished-list');if(d&&!d.open){d.open=true;listShow(d)}});  // Done draws its rows as it opens
  const sent=page.locator(`#task-${done}`);
  const text=await sent.evaluate(n=>n.textContent);
  assert.match(text,/Sent as Alex Example in Intercom( at \d\d:\d\d)?\./);
  assert.ok(!/\bYou (sent|replied)/.test(text));
  // The email fallback: the source links the conversation, the people are on it, and it says why it isn't an Intercom reply
  const mail=page.locator(`#task-${viaMail}`);
  assert.equal(await mail.locator('.draft-why').textContent(),'Intercom is shared with you to read only, so this goes by email. Connect your own Intercom');
  assert.match(await mail.locator('.read-original').textContent(),/Intercom from Casey Customer/);
  assert.equal(await mail.locator('a.chip.who').first().textContent(),'Casey CustomerCasey');
  assert.match(await mail.locator(`[data-smart="${mailRevision}"]`).textContent(),/Review and send by email/);
  if(shots)await mail.screenshot({path:`${shots}/fallback-card-${tag}.png`});
  await mail.locator(`[data-smart="${mailRevision}"]`).click();
  await page.locator('#send-dialog').waitFor({state:'visible'});
  assert.equal(await page.locator('#send-title').textContent(),'Send by email instead?');
  assert.equal(await page.locator('#send-fine').textContent(),'Intercom is shared with you to read only, so this goes by email.');
  assert.equal(calls.filter(c=>c.action==='confirm_action').length,0);  // nothing before Send
  if(shots)await page.locator('#send-dialog').screenshot({path:`${shots}/fallback-dialog-${tag}.png`});
  // "Connect your own Intercom" opens Connections, + Add, at Intercom's sign-in; nothing starts before Continue
  await page.locator('#send-dialog .snooze-heading button').click();
  await mail.locator('.draft-why a[data-connect-open="intercom"]').click();
  await page.locator('#connect-add .connect-signin').waitFor({state:'visible'});
  assert.match(await page.locator('#connect-add').textContent(),/Replies only after you approve them/);
  assert.deepEqual(calls.map(c=>c.action).filter(a=>a!=='connect_sources'&&a!=='confirm_action'&&!/^(seen|view)/.test(a)).filter(a=>/connect|signin/.test(a)),[]);
  if(shots)await page.screenshot({path:`${shots}/fallback-connect-${tag}.png`});
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
