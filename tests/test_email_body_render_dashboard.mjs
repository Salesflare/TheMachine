import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// An email's body reads as its sender meant it, in the Inbox's email window and in the message viewer:
// - HTML a sender put in the text part, with no HTML part (as is, or escaped as "&lt;p&gt;"), renders as formatted
//   text in the sandboxed email frame: headings, bold and links, never a literal tag (events-mail-html.js mailMarkup).
// - A plain-text mail with angle brackets of its own ("a < b", "<ann@x.example>") stays plain text.
// - An HTML card (a support ticket's title, an orange status line, a progress bar, a link and a logo) shows as drawn,
//   centered at its own width, nothing of it folded; in dark mode it keeps its own light colors, never turned.
// - A reply's quoted history ("On … wrote:" over a blockquote) folds behind a ••• that opens it; a box of the mail's
//   own with no quote mark on it never folds.
// Made-up people and mail; nothing is sent. EMAIL_BODY_SHOTS=dir saves screenshots at 1440x900 and 1024x768, light and dark.
const NOW=Date.parse('2026-12-10T09:00:00Z'),at=m=>new Date(NOW-m*6e4).toISOString();
const BRIEF='<p>Good morning Ann!</p>\n<p>Here is your brief for today.</p>\n<h3>Today\'s tasks:</h3>\n<p><strong>Wednesday 17:11 · Quiet account</strong> North Pier has been quiet for 7 days.</p>\n<p><a href="https://app.example/tasks">Show more</a></p>\n<p>Have a good day!<br>Team Example</p>';
const ESCAPED=BRIEF.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const PLAIN='Hi Ann,\n\nIf a < b and b > c, the plan holds. Mail Bo <bo@x.example> for the rest.\n\nCas';
const LOGO='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="56" height="40"><rect x="0" y="0" width="14" height="14" fill="#f59e0b"/><rect x="42" y="0" width="14" height="14" fill="#f59e0b"/><rect x="0" y="13" width="56" height="14" fill="#ea580c"/><rect x="0" y="26" width="56" height="14" fill="#dc2626"/></svg>');
const CARD=`<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;padding:0">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center">
<table id="card" role="presentation" width="456" cellpadding="0" cellspacing="0" style="border:1px solid #e6e6e6;border-radius:4px;background:#ffffff">
<tr><td style="height:44px;border-bottom:1px solid #eeeeee"></td></tr>
<tr><td style="padding:44px 44px 56px;font-family:Helvetica,Arial,sans-serif">
<div id="ticket-title" style="font-size:15px;font-weight:700;color:#1a1a1a;line-height:1.4">#4821: A listing for the Example connector</div>
<div id="ticket-state" style="margin-top:18px;font-size:13px;font-weight:700;color:#b45309">Waiting on you</div>
<div style="font-size:13px;color:#333333">We need more information</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:20px"><tr><td style="border-top:3px solid #b45309"></td><td style="width:6px"></td><td style="border-top:3px solid #b45309"></td><td style="width:6px"></td><td style="border-top:3px solid #dddddd"></td></tr></table>
</td></tr></table>
<table role="presentation" width="456" cellpadding="0" cellspacing="0"><tr><td style="padding-top:14px;font-family:Helvetica,Arial,sans-serif;font-size:13px"><a id="brand" href="https://help.example">help.example</a><br><img id="logo" alt="Example Help" width="56" height="40" src="${LOGO}"></td></tr></table>
</td></tr></table></body></html>`;
const REPLY_HTML=`<div dir="ltr">Just checking back in, let us know if there's anything else we can help with.</div><br>
<div class="gmail_quote"><div dir="ltr" class="gmail_attr">On Wed, 9 Dec 2026 at 01:12, Example Help &lt;help@help.example&gt; wrote:<br></div>
<blockquote class="gmail_quote" style="margin:0 0 0 .8ex;border-left:1px #ccc solid;padding-left:1ex"><div id="quoted">Thanks for clarifying that you're looking for a listing.</div></blockquote></div>`;
// A follow-up with a bordered box of its own repeating the ticket's title and status, no quote mark on it (as a support
// desk sends it): the mail's content, never folded as history.
const BOXED=`<div dir="ltr">Just checking back in, let us know if there's anything else we can help with.</div>
<blockquote style="margin:16px 0;padding:12px 16px;border:1px solid #e6e6e6;border-radius:4px"><b id="boxed-title">#4821: A listing for the Example connector</b> · <span style="color:#b45309">Waiting on you</span></blockquote>`;
const mail=(event_id,from,title,body,m)=>({kind:'email',view:'email',source:'gmail.message',app:'Gmail',format:'text',attachments:[],reply:'reply',event_id,from,to:'Ann Example <ann@work.example>',title,occurred_at:at(m),body});
const ASK=mail(11,'Ann Example <ann@work.example>','A listing for the Example connector','Hi team,\n\nCould the Example connector get a listing? A pointer is welcome too.\n\nAnn',2000);
const TICKET=mail(12,'Example Help <help@help.example>','A listing for the Example connector','#4821: A listing for the Example connector\nWaiting on you\nWe need more information\nhelp.example',1000);
const NUDGE=mail(13,'Example Help <help@help.example>','A listing for the Example connector','Just checking back in, let us know if there\'s anything else we can help with.',60);
const one=o=>({originals:[o],around:null});
const answers={1:one(mail(1,'Ann Example <ann@work.example>','Your brief for today',BRIEF,30)),2:one(mail(2,'Ann Example <ann@work.example>','Your brief for today',ESCAPED,40)),
 3:one(mail(3,'Cas Sample <cas@x.example>','The plan',PLAIN,50)),5:one(mail(5,'Example Help <help@help.example>','A listing for the Example connector','Just checking back in.',55)),4:one({...mail(4,'Ann Example <ann@work.example>','Your brief for tomorrow',BRIEF,45),reply:null}),
 12:{originals:[{...TICKET,own:true}],around:{event_id:12,before:[ASK],after:[NUDGE],rest:[],earlier:false}}};
const views={5:{html:BOXED,images:{}},12:{html:CARD,images:{}},13:{html:REPLY_HTML,images:{}}};
const rows=[1,2,3,4,5,12].map((event,i)=>({event,from:answers[event].originals[0].from.replace(/ <.*/,''),subject:answers[event].originals[0].title,source:'email',kind:'gmail.message',at:at(30+i)}));
const state={suggestions:[{id:'a1'.repeat(8),title:'Send the deck',body:'',status:'pending',scope:'work',created_at:at(10),event_ids:[]}],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],
 review_health:{last_completed:at(9)},review_runs:[],review_live:{runs:[]},connectors:[],check:{reviewed:at(9),waiting:0},fleet:{on:false,fleets:[]},
 mail_check:{at:at(9),read:rows.length,counts:{email:rows.length},todos:0,held:0,held_until:null,more:0,threads:rows},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
// a mail that can be answered opens the Inbox's email window (message_reply); one that can't, the message viewer
const REPLY={message_reply:a=>{const o=answers[a?.event]?.originals[0]||TICKET;return {kind:'email',to:o.from,follow_up:false,subject:'Re: '+o.title,from:'owner@work.example'}}};
const body=req=>new Promise(ok=>{let s='';req.on('data',c=>s+=c);req.on('end',()=>{try{ok(JSON.parse(s))}catch{ok({})}})});
const dashboard=await dashboardPage(),shots=process.env.EMAIL_BODY_SHOTS;
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/originals'){const a=answers[url.searchParams.get('event')];if(!a){res.statusCode=404;res.end('{"error":"Original not available"}');return}res.end(JSON.stringify(a));return}
 if(url.pathname==='/api/email'){res.end(JSON.stringify(views[url.searchParams.get('event')]||{html:''}));return}
 if(req.method==='POST'&&url.pathname==='/api/action'){const b=await body(req);if(REPLY[b.action]){res.end(JSON.stringify(REPLY[b.action](b.args)));return}res.end('{}');return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const TAGS=/<\/?(p|h3|strong|a|br)\b|&lt;|&gt;/;
const rgb=c=>(/rgba?\((\d+), (\d+), (\d+)/.exec(c)||[]).slice(1).map(Number);
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark'])for(const [width,height] of shots?[[1440,900],[1024,768]]:[[1440,900]]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC'});
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}x${height}-${scheme}.png`})};
  const line=page.locator('#suggestions .mail-check .mc-line');await line.waitFor();await line.click();await page.locator('#suggestions [data-mc-event]').first().waitFor();
  if(await page.locator('#suggestions [data-mc-all]').count())await page.locator('#suggestions [data-mc-all]').click();
  const win=page.locator('#send-dialog'),thread=win.locator('#send-thread');
  const open=async event=>{if(await win.evaluate(d=>d.open)){await win.evaluate(d=>d.close());await page.waitForFunction(()=>!document.querySelector('#send-dialog').open)}
   await page.locator(`#suggestions [data-mc-event="${event}"]`).click();await thread.locator('.reply-last').waitFor()};
  // a frame's document once drawn and shown, and the part that folds quotes in (it folds on the frame's load, a task later)
  const drawn=async sel=>{const f=page.locator(sel);await f.waitFor();await page.waitForFunction(s=>{const f=document.querySelector(s);return f?.style.visibility===''&&f.contentDocument?.body?.childElementCount&&typeof foldQuotes==='function'},sel);
   await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));return f};
  const inFrame=(sel,fn,arg)=>page.locator(sel).evaluate((f,[fn,arg])=>new Function('doc','arg',`return (${fn})(doc,arg)`)(f.contentDocument,arg),[fn.toString(),arg]);

  // HTML in the text part, with no HTML part, as is and escaped: formatted, no tag in sight
  for(const [event,name] of [[1,'brief'],[2,'brief-escaped']]){
   await open(event);const sel='#send-thread .reply-last iframe.email-frame';await drawn(sel);
   const got=await inFrame(sel,doc=>({text:doc.body.innerText,h3:doc.querySelectorAll('h3').length,strong:doc.querySelector('strong')?.textContent,href:doc.querySelector('a')?.getAttribute('href')}));
   assert.doesNotMatch(got.text,TAGS,`${name}: literal markup shows: ${got.text}`);
   assert.match(got.text,/Good morning Ann!/);assert.match(got.text,/Team Example/);
   assert.equal(got.h3,1,`${name}: the heading is a heading`);assert.equal(got.strong,'Wednesday 17:11 · Quiet account');assert.equal(got.href,'https://app.example/tasks');
   assert.doesNotMatch(await thread.innerText(),TAGS,`${name}: literal markup in the window`);
   assert.equal(await page.locator(sel).getAttribute('sandbox'),'allow-same-origin allow-popups allow-popups-to-escape-sandbox');
   if(event===1)await shot('brief')}

  // Plain text with angle brackets of its own stays plain text
  await open(3);await thread.locator('.reply-last .email-text').waitFor();
  assert.equal(await thread.locator('.reply-last iframe').count(),0,'plain text is no frame');
  const plain=await thread.locator('.reply-last .email-text').innerText();
  assert.match(plain,/If a < b and b > c, the plan holds\./);assert.match(plain,/Mail Bo <bo@x\.example> for the rest\./);

  // A box of the mail's own under its text, with no quote mark: shown, never behind •••
  await open(5);const boxed='#send-thread .reply-last iframe.email-frame';await drawn(boxed);
  assert.equal(await page.frameLocator(boxed).locator('details').count(),0,'the box is not folded as quoted history');
  assert.ok(await page.frameLocator(boxed).locator('#boxed-title').isVisible(),'the box shows');

  // A ticket's HTML card: drawn whole, centered at its own width, its colors its own; the reply's quote behind •••
  await open(12);
  const card='#send-thread details.reply-near[open] iframe.email-frame';await drawn(card);
  const c=await inFrame(card,doc=>{const r=doc.getElementById('card').getBoundingClientRect(),w=doc.documentElement.clientWidth,cs=e=>getComputedStyle(doc.getElementById(e));
   return {left:r.left,right:w-r.right,folds:doc.querySelectorAll('details').length,text:doc.body.innerText,state:cs('ticket-state').color,cardBg:getComputedStyle(doc.getElementById('card')).backgroundColor,
    body:getComputedStyle(doc.body).backgroundColor,logo:doc.getElementById('logo').getBoundingClientRect().height}});
  assert.equal(c.folds,0,'nothing of the card folds');
  for(const words of ['#4821: A listing for the Example connector','Waiting on you','We need more information','help.example'])assert.ok(c.text.includes(words),`the card shows "${words}"`);
  assert.ok(Math.abs(c.left-c.right)<=2,`the card is centered: ${c.left}px left, ${c.right}px right`);
  assert.deepEqual(rgb(c.state),[180,83,9],`the status line keeps its orange in ${scheme}: ${c.state}`);
  assert.deepEqual(rgb(c.cardBg),[255,255,255],`the card stays light in ${scheme}: ${c.cardBg}`);
  // on the dark page a white card; on the light one the page itself, as a text mail is
  if(scheme==='dark')assert.deepEqual(rgb(c.body),[255,255,255],`the mail is drawn on white in dark: ${c.body}`);
  else assert.match(c.body,/rgba\(0, 0, 0, 0\)|transparent/,`the mail is drawn on the page in light: ${c.body}`);
  assert.ok(c.logo>=39,'the logo shows');
  assert.doesNotMatch(await thread.innerText(),/#4821|Waiting on you/,'the stored text of the card never shows beside it');
  const reply='#send-thread .reply-last iframe.email-frame';await drawn(reply);
  await page.waitForFunction(s=>document.querySelector(s).contentDocument.querySelector('details.quote-fold'),reply);
  const fold=page.frameLocator(reply).locator('details.quote-fold');
  assert.equal(await fold.count(),1,'one fold for the quote');
  assert.equal((await fold.locator('summary').innerText()).trim(),'•••');assert.equal(await fold.locator('summary').getAttribute('aria-label'),'Show quoted text');
  assert.ok(await page.frameLocator(reply).getByText('Just checking back in').isVisible());
  assert.equal(await page.frameLocator(reply).locator('#quoted').isVisible(),false,'the quote waits behind •••');
  assert.equal(await page.frameLocator(reply).getByText('wrote:').isVisible(),false,'and the line that says whose it is');
  await thread.locator('details.reply-near[open]').scrollIntoViewIfNeeded();await shot('ticket');
  // Its look, to a third of a pixel: the head's ⋮ and ✕ right above each message's Reply and ⋮; the card's edge the
  // text's on the light page; the subject as far under the head as above the first rule
  const look=await win.evaluate(d=>{const r=e=>e.getBoundingClientRect(),x=e=>Math.round((r(e).left+r(e).right)/2*3)/3,h=d.querySelector('.snooze-heading'),st=d.scrollTop;
   const [kb,close]=[h.querySelector('.reply-kebab'),h.querySelector(':scope>button:last-child')],ico=[...d.querySelectorAll('#send-thread .reply-last .mg-ico')],card=d.querySelector('#send-thread details.reply-near[open] iframe.email-frame'),
    inside=card.contentDocument.getElementById('card');d.scrollTop=0;const s=r(d.querySelector('.mg-subject')),out={head:[x(kb),x(close)],msg:ico.map(x),
    above:Math.round((s.top-r(h).bottom)*3)/3,below:Math.round((r(d.querySelector('#send-thread .mg-msg')).top-s.bottom)*3)/3,
    card:Math.round((r(card).left+r(inside).left)*3)/3,text:Math.round(r(d.querySelector('#send-thread .reply-last .mg-id')).left*3)/3};d.scrollTop=st;return out});
  assert.deepEqual(look.head,look.msg,`the head's ⋮ and ✕ over each message's Reply and ⋮ in ${scheme}: ${JSON.stringify(look)}`);
  assert.equal(look.above,look.below,`the subject as far under the head as above the first rule in ${scheme}: ${JSON.stringify(look)}`);
  if(scheme==='light')assert.equal(look.card,look.text,`the card's edge is the text's in light: ${JSON.stringify(look)}`);
  if(shots){await win.evaluate(d=>d.scrollTop=0);await shot('ticket-top')}
  await fold.locator('summary').click();
  assert.ok(await page.frameLocator(reply).locator('#quoted').isVisible(),'••• opens it');
  // the frame grows with it: the quote is inside, not cut
  const fits=await page.waitForFunction(s=>{const f=document.querySelector(s);return f.getBoundingClientRect().height+1>=f.contentDocument.getElementById('quoted').getBoundingClientRect().bottom},reply,{timeout:3000}).then(()=>true,()=>false);
  assert.ok(fits,'the opened quote fits the frame');
  await win.evaluate(d=>d.close());await page.waitForFunction(()=>!document.querySelector('#send-dialog').open);

  // The message viewer the same way: a text body that is HTML reads formatted in its frame
  await page.locator('#suggestions [data-mc-event="4"]').click();await page.waitForFunction(()=>document.querySelector('#email-dialog').open);
  const viewer='#email-content iframe.email-frame';await drawn(viewer);
  const v=await inFrame(viewer,doc=>({text:doc.body.innerText,h3:doc.querySelectorAll('h3').length}));
  assert.doesNotMatch(v.text,TAGS,`the viewer shows literal markup: ${v.text}`);assert.equal(v.h3,1);
  assert.doesNotMatch(await page.locator('#email-content').innerText(),TAGS);
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('email body render ok');
