import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A plain-text email reads as Gmail shows it (dashboard/events-message-text.js mailText): what it quotes folds behind a
// ••• that opens and closes it (a ">" run with its "On … wrote:", a Dutch reply header with nothing marked under it,
// Outlook's header block under its rule, "-----Original Message-----"), each ">" level a blockquote inside, and a
// forward with nothing written above it shows whole. Plain text's own markup never shows: "<mailto:…>", "<tel:…>",
// "text <https://…>" are links on what is before them, an inline picture's "<….png>" goes. Opened from the check's
// rows, at a phone's width and a desktop's, light and dark. All names and messages are made up. No link is clicked.
// MAIL_TEXT_SHOTS=dir saves screenshots.
const NOW=Date.parse('2026-12-08T10:00:00Z'),at=m=>new Date(NOW-m*6e4).toISOString();
const CHAIN=`Thanks Ann, Friday works. I'll send the deck before then.

\t

Cas
+32 470 12 34 56 <tel:+32470123456>
cas@example.com <mailto:cas@example.com>
See our new pricing <https://example.com/pricing>
<FA520D88-0C1E-4B7A-9F00-123456789ABC.png>

On Mon, 7 Dec 2026 at 14:02, Ann Example <ann@example.com> wrote:
> Could we move the review to Friday?
> Ann
> ann@example.com <mailto:ann@example.com>
>
> Op ma 7 dec 2026 om 10:15 heeft Bo Voorbeeld <bo@example.com> het volgende geschreven:
>> Here is the plan for next week.
>>
>>>> The oldest note in the thread.
>>>> <image001.png>`;
const OUTLOOK=`Sounds good, see you Friday.

________________________________
From: Dee Sample <dee@example.com>
Sent: Monday, 7 December 2026 09:30
To: Cas Sample <cas@example.com>
Subject: Review

Shall we review the slides together?`;
const DUTCH=`Prima, vrijdag past.

Op ma 7 dec 2026 om 10:15 heeft Bo Voorbeeld <bo@example.com> het volgende geschreven:

Kunnen we vrijdag afspreken?`;
const ORIGINAL=`Booked it.

-----Original Message-----
From: Eli Sample
Sent: Monday, 7 December 2026 08:00
Subject: Room

Can you book the room?`;
const FORWARD=`---------- Forwarded message ---------
From: Fay Sample <fay@example.com>
Date: Mon, 7 Dec 2026 at 09:00
Subject: Invoice
To: Cas Sample <cas@example.com>

Please find the invoice attached.`;
const mails={chain:[CHAIN,'Review on Friday'],outlook:[OUTLOOK,'Re: Review'],dutch:[DUTCH,'Re: Afspraak'],original:[ORIGINAL,'RE: Room'],forward:[FORWARD,'Fwd: Invoice']};
const originals=Object.fromEntries(Object.entries(mails).map(([k,[body,title]],i)=>[String(i+1),{kind:'email',from:'Ann Example <ann@example.com>',to:'Cas Sample <cas@example.com>',
 title,occurred_at:at(30+i),body,event_id:i+1,view:'email',source:'gmail.message',app:'Gmail',format:'text',attachments:[]}]));
const ids=Object.fromEntries(Object.keys(mails).map((k,i)=>[k,i+1]));
// Use actual Salesflare feed items, the real converter and store, then the viewer's plain text fallback.
const CRM=JSON.parse(execFileSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',`
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from machine.main import Store
from machine.sources.salesflare import salesflare_email_event

account = {'id': 'crm', 'service': 'salesflare', 'user_id': 1, 'email': 'owner@example.com', 'app_base': 'https://app.example'}
project = {'id': 13, 'name': 'Example Studio'}
forms = {
    'div-lines': '<div dir="ltr"><div>Hi team,</div><div>The booth layout is ready for review.</div>'
                 '<div>Could you check the entrance and the signs?</div><div>Thanks,</div><div>Robin</div></div>',
    'p-paragraphs': '<p>Hi team,</p><p>The booth layout is ready for review. Could you check the entrance and the signs?</p>'
                    '<p>Thanks,<br>Robin</p>',
    'signature-quote': '<p>The booth layout is ready for review.</p>Thanks,<br><span>Robin</span>'
                       '<blockquote>Earlier message: Could you check the entrance and the signs?</blockquote>',
}
with TemporaryDirectory() as folder:
    store = Store(Path(folder) / 'events.sqlite')
    store.accounts = [account]
    events = []
    for key, content in forms.items():
        item = {'id': key, 'time': '2026-12-08T09:23:00Z',
                'email': {'user_id': 2, 'subject': 'Booth layout for review',
                          'addresses': {'from': {'name': 'Robin Example', 'email': 'robin@example.com'},
                                        'to': [{'name': 'Event Desk', 'email': 'events@example.com'}]},
                          'body': [{'type': 'text/html', 'content': content}]}}
        events.append(salesflare_email_event(account, project, {}, item))
    legacy = {**events[1], 'source_id': 'email:legacy'}
    header, text = legacy['body'].split('\\n\\n', 1)
    legacy['body'] = header + '\\n\\n' + text.replace('\\n\\n', '\\n')
    store.commit_page(account['id'], None, [*events, legacy], record_sync=False)
    print(json.dumps(dict(zip([*forms, 'legacy-paragraphs'], store.event_views(range(1, len(events) + 2))))))
`],{cwd:new URL('../',import.meta.url),encoding:'utf8'}));
const shots=process.env.MAIL_TEXT_SHOTS;
for(const [key,item] of Object.entries(CRM)){
 if(key==='legacy-paragraphs'&&!shots)continue;
 const id=Object.keys(ids).length+1;ids[key]=id;originals[id]={...item,event_id:id}
}
const threads=Object.values(originals).map(o=>({from:o.from,subject:o.title,source:'email',kind:o.source,event:o.event_id,at:o.occurred_at}));
const state={suggestions:[{id:'a1'.repeat(8),title:'Send the deck',body:'',status:'pending',scope:'work',created_at:at(10),event_ids:[]}],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],
 review_health:{last_completed:at(9)},review_runs:[],review_live:{runs:[]},connectors:[],check:{reviewed:at(9),waiting:0},fleet:{on:false,fleets:[]},
 mail_check:{at:at(9),read:threads.length,counts:{email:threads.length},todos:0,held:0,held_until:null,more:0,threads},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const dashboard=await dashboardPage();
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state));return}
 if(url.pathname==='/api/originals'){const o=originals[url.searchParams.get('event')];res.end(JSON.stringify({originals:o?[o]:[]}));return}
 if(url.pathname==='/api/email'){res.end('{"html":""}');return}
 if(url.pathname.startsWith('/brand/')){res.statusCode=404;res.end();return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const RAW=/<mailto:|<tel:|<https?:|\.png>|^\s*>/m;
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[390,844,'light'],[390,844,'dark'],[1440,700,'light'],[1440,900,'light'],[1440,900,'dark']]:[[390,844,'dark'],[1440,900,'light']];
 for(const [width,height,scheme] of sizes){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',timezoneId:'UTC'});
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  const dialog=page.locator('#email-dialog'),box=page.locator('#email-content'),text=box.locator('.email-text');
  const shot=async name=>{if(shots)await page.screenshot({animations:'disabled',path:`${shots}/${name}-${width}x${height}-${scheme}.png`})};
  const line=page.locator('#suggestions .mail-check .mc-line');await line.waitFor();await line.click();await page.locator('#suggestions [data-mc-event]').first().waitFor();
  if(await page.locator('#suggestions [data-mc-all]').count())await page.locator('#suggestions [data-mc-all]').click();
  const open=async k=>{if(await dialog.evaluate(d=>d.open))await dialog.evaluate(d=>d.close());
   await page.locator(`#suggestions [data-mc-event="${ids[k]}"]`).click();await page.waitForFunction(()=>document.querySelector('#email-dialog').open);await text.first().waitFor()};
  const shown=async()=>(await text.first().innerText()).trim();

  // The long reply chain: the new reply, its links, and one ••• for the quote under it
  await open('chain');
  const fold=box.locator('.email-trim'),more=fold.locator('summary');
  assert.equal(await fold.count(),1,'one fold for the quote');
  assert.equal((await more.innerText()).trim(),'•••');assert.equal(await more.getAttribute('aria-label'),'Show quoted text');
  let said=await shown();
  assert.match(said,/Friday works/);assert.doesNotMatch(said,/Could we move|wrote:|Here is the plan|oldest note/,'the quote waits behind •••');
  const paragraphs=await text.first().locator(':scope > p').allInnerTexts();
  assert.equal(paragraphs.length,2,'extra blank lines produce one paragraph break');
  assert.match(paragraphs[1],/^Cas\n\+32/,'adjacent lines within the signature stay together');
  assert.doesNotMatch(said,RAW,`raw markup shows: ${said}`);
  const href=async name=>box.locator('.email-text a',{hasText:name}).first().getAttribute('href');
  assert.equal(await href('+32 470 12 34 56'),'tel:+32470123456');
  assert.equal(await href('cas@example.com'),'mailto:cas@example.com');
  assert.equal(await href('pricing'),'https://example.com/pricing');
  assert.match(said,/See our new pricing/);
  // the pill sits at the text's left edge
  const left=await fold.evaluate(d=>Math.abs(d.querySelector('summary').getBoundingClientRect().left-d.closest('.email-text').getBoundingClientRect().left));
  assert.ok(left<=1,`the ••• is ${left}px off the text's edge`);
  assert.ok(await dialog.evaluate(d=>d.scrollWidth<=d.clientWidth+1),'nothing widens the dialog');
  await shot('chain');
  await more.click();
  said=await shown();
  assert.equal(await fold.evaluate(d=>d.open),true);
  assert.match(said,/On Mon, 7 Dec 2026 at 14:02, Ann Example <ann@example\.com> wrote:/);
  assert.match(said,/Could we move the review to Friday\?/);assert.match(said,/The oldest note in the thread\./);
  assert.doesNotMatch(said,RAW,`raw markup shows in the quote: ${said}`);
  assert.equal(await href('ann@example.com'),'mailto:ann@example.com');
  // each ">" level a blockquote: ">>>>" is four deep
  assert.equal(await box.locator('.email-trim blockquote blockquote blockquote blockquote').count(),1);
  assert.match(await box.locator('.email-trim>blockquote>blockquote').first().innerText(),/^Here is the plan/);
  await shot('chain-open');
  await more.click();
  assert.equal(await fold.evaluate(d=>d.open),false,'••• closes it again');
  assert.doesNotMatch(await shown(),/Could we move/);

  // Outlook's header under its rule, a Dutch reply header with nothing marked under it, "-----Original Message-----"
  for(const [k,mine,old] of [['outlook',/see you Friday/,/Dee Sample|Shall we review|_{5}/],['dutch',/vrijdag past/,/geschreven|Kunnen we/],['original',/Booked it/,/Original Message|Can you book/]]){
   await open(k);said=await shown();
   assert.equal(await box.locator('.email-trim').count(),1,k);assert.match(said,mine,k);assert.doesNotMatch(said,old,`${k}: ${said}`);
   await box.locator('.email-trim summary').click();assert.match(await shown(),old,k);
   if(k==='outlook')await shot('outlook-open')}

  // A forward with nothing written above it shows whole
  await open('forward');said=await shown();
  assert.equal(await box.locator('.email-trim').count(),0,'a forward has no fold');assert.match(said,/Please find the invoice attached\./);

  const line1='The booth layout is ready for review.',line2='Could you check the entrance and the signs?';
  const layouts={
   'div-lines':[['Hi team,',line1,line2,'Thanks,','Robin'].join('\n')],
   'p-paragraphs':['Hi team,',line1+' '+line2,'Thanks,\nRobin'],
   'signature-quote':[line1,'Thanks,\nRobin','Earlier message: '+line2],
   'legacy-paragraphs':['Hi team,\n'+line1+' '+line2+'\nThanks,\nRobin']};
  for(const [key,lines] of Object.entries(layouts)){
   if(!ids[key])continue;
   await open(key);
   assert.deepEqual(await text.first().locator(':scope > p').evaluateAll(ps=>ps.map(p=>p.textContent)),lines,key);
   assert.equal(await box.locator('iframe').count(),0,key);
   await shot('salesflare-'+key)}
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('mail text dashboard ok');
