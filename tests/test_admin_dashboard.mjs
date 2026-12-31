import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet,settled,trackRequests} from './page-calls.mjs';
import {base} from './head-states.mjs';
import {NOW,billed,empty,household,companies} from './admin-household.mjs';
const {chromium}=await import('./browser.mjs');

// The Admin page (dashboard/admin.js, flag `admin`): nothing of it without the flag; its lists at 390 and 1440, light and dark,
// with every line at most three lines high and its values on one right edge; ✕ only on hover or focus on a computer and never
// on a phone, where the opened line has it behind its …; Undo; a search; the empty page and the first reading. SHOTS=<dir> writes
// screenshots. Made-up purchases only (admin-household.mjs).
const ROOT=new URL('..',import.meta.url),dashboard=await dashboardPage(),SHOTS=process.env.SHOTS;
const ASSET={'/brand/serif.woff2':['font/woff2','brand/fonts/source-serif-4-latin.woff2'],'/brand/sans.woff2':['font/woff2','brand/fonts/inter-latin.woff2'],'/brand/wave.webp':['image/webp','brand/wave.webp'],'/brand/avatar.png':['image/png','brand/app-icon-192.png']};
let on=true,data=household(),fails=false;const posts=[],uploads=[],errors=[];
// The nth request of this kind, once it is here: the page shows a change before it asks
const sent=async(op,n=1)=>{for(const end=Date.now()+15000;;await new Promise(r=>setTimeout(r,20))){const all=posts.filter(p=>p.op===op);if(all.length>=n)return all[n-1];assert.ok(Date.now()<end,`no ${op} was sent`)}};
const status=()=>({...base(),admin_page:on||undefined,inbox:true,locale:{locale:'en',language:'en',language_set:true,clock:'24',hour12:false,date_locale:'en-US',languages:{},saveable:true}});
let off=null;  // what was taken off stays off through a refresh, until Undo or other data
const left=()=>{if(off?.of!==data)return data;const d=structuredClone(data);for(const k of off.kind==='all'?['way','back','all']:[off.kind]){const n=d[k].rows.length;d[k].rows=d[k].rows.filter(r=>r.id!==off.id);if(d[k].n)d[k].n-=n-d[k].rows.length}return d};
const TODAY_='2026-12-28',chose=(d,a)=>{const all=[...d.subs.rows,...d.all.rows],r=all.find(x=>x.id===a.id);if(r.choice==='canceled'){Object.assign(r,r.was);for(const k of['was','canceled','canceled_on','after'])delete r[k];delete r.ends}
 delete r.choice;if(a.choice)r.choice=a.choice;if(a.choice==='canceled'){r.was={next:r.next,change:r.change,yearly:r.yearly};Object.assign(r,{canceled:true,canceled_on:TODAY_,ends:r.next?.day});for(const k of['next','change','yearly'])delete r[k];if(!r.ends){d.subs.rows=d.subs.rows.filter(x=>x!==r);r.bought_on=TODAY_;if(!d.all.rows.includes(r))d.all.rows.unshift(r)}}};
const answer=a=>{if(a.op==='choose')chose(data,a);if(a.op==='off')off={of:data,kind:a.kind,id:a.id};if(a.op==='undo')off=null;if(a.op==='page')return left();if(a.op==='section')return household()[a.kind];if(a.op==='files')return {files:{2001:[{name:'invoice-2026-88.pdf'}]},manuals:data.all.rows.find(r=>r.id===a.id)?.items?.[0].name.includes('Voltaro P9')?[0]:[]};
 if(a.op==='search')return {rows:a.text==='phone'?data.all.rows.filter(r=>r.items[0].name.startsWith('Phone')):[],more:false};
 if(a.op==='list')return {rows:[{...data.all.rows[0],id:'b:old',bought_on:'2025-05-02'}],next:null};if(a.op==='manual')return a.wait?{done:true,manual:{url:'https://support.voltaro.example/p9.pdf',title:'Voltaro P9 user manual'}}:{looking:true};if(['off','arrived','join','apart','waiting','details','unfile','correct','new','same','payer'].includes(a.op))return {undo:7};if(a.op==='receipt')return a.wait?{form:{name:'Tent Fjell 2',supplier:'Kampeerhuis',total:'249.00',currency:'EUR',date:'2024-05-04',more:0}}:{looking:true};if(a.op==='shown'||a.op==='close')return {near:[]};if(a.op==='near')return {rows:data.all.rows.slice(0,3)};if(a.op==='choose')return {choice:a.choice||null,...(a.choice==='cancel'?{draft:{to:'help@streamly.example',subject:'Cancel my Streamly Standard subscription',body:'Hello',link:'https://streamly.example/cancel'}}:{})};return {done:true}};
const server=createServer(async(req,res)=>{const path=new URL(req.url,'http://fixture.invalid').pathname,send=(type,body)=>{res.setHeader('Content-Type',type);res.end(body)};
 if(path==='/')return send('text/html',dashboard.replace('__BASE__','/'));
 if(req.method==='POST'){let s='';for await(const c of req)s+=c;const p=JSON.parse(s||'{}');if(p.action==='chat_upload'){uploads.push([req.headers['x-upload'],p.args]);return send('application/json','{"id":"cf_0123456789abcdef0123"}')}if(p.action!=='admin_page')return send('application/json','{}');posts.push(p.args);
  if(fails){res.statusCode=400;return send('application/json','{"error":"Not now"}')}return send('application/json',JSON.stringify(answer(p.args)))}
 if(path==='/api/status')return send('application/json',JSON.stringify(status()));
 if(ASSET[path])return send(ASSET[path][0],await readFile(new URL(ASSET[path][1],ROOT)));
 send('application/json','{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+server.address().port+'/';
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const width of[390,1440])for(const colorScheme of['light','dark']){
  const phone=width<500,context=await browser.newContext({viewport:{width,height:phone?844:900},hasTouch:phone,isMobile:phone,timezoneId:'UTC',locale:'en-US',colorScheme,reducedMotion:'reduce',deviceScaleFactor:SHOTS?2:1}),page=await context.newPage();
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());page.on('pageerror',e=>errors.push(e.message));await page.clock.setFixedTime(NOW);
  const shot=async(name,full)=>{if(!SHOTS)return;await mkdir(SHOTS,{recursive:true});if(full)await page.setViewportSize({width,height:await page.evaluate(()=>Math.max(innerHeight,document.documentElement.scrollHeight))});await quiet(page);
   await page.screenshot({path:`${SHOTS}/${name}-${width}-${colorScheme}.png`});if(full)await page.setViewportSize({width,height:phone?844:900})};
  const press=l=>phone?l.tap():l.click(),
    // Edit and Remove are behind the … of the opened line, as on a to-do
    more=async(box,name)=>{await press(box.locator('.more-actions>summary'));const b=box.locator('.more-menu').getByText(name,{exact:true});await b.waitFor();await press(b)},
    // a row drawn again while the page scrolls to it: once more, on the new one
    toView=async(l,left=5)=>{try{await l.scrollIntoViewIfNeeded()}catch(e){if(!left||!/not attached/.test(e.message))throw e;await toView(l,left-1)}},line=(kind,name)=>page.locator(`[data-pu^="${kind}:"]`,{hasText:name}),open=async()=>{await page.goto('about:blank');await page.goto(url+'#admin');await page.locator('.pu').first().waitFor()},
    tab=async id=>{const b=page.locator(`[data-pu-tab="${id}"]`);if(await b.getAttribute('aria-selected')!=='true'){await press(b);await page.locator(`[data-pu-tab="${id}"][aria-selected="true"]`).waitFor()}},tabs=()=>page.locator('[data-pu-tab]').evaluateAll(l=>l.map(b=>b.innerText.replace(/\s+/g,' ').trim()));
  // without the flag: no tab, and nothing asked, by its link either
  on=false;posts.length=0;await page.goto(url+'#admin');await page.locator('nav [data-tab="routines"]').waitFor({state:'attached'});await quiet(page);
  assert.equal(await page.locator('#tab-admin').getAttribute('hidden'),'');assert.equal(posts.length,0);assert.ok(await page.locator('#admin').isHidden());
  on=true;data=household();await open();
  assert.equal(await page.locator('#page-head .page-title').innerText(),'Admin');assert.equal(await page.title(),'The Machine · Admin');assert.equal(await page.locator('#tab-admin .nl').textContent(),'Admin');
  assert.deepEqual(await tabs(),['On its way 4','Returns 3','Subscriptions 6','Vouchers 3','All']);assert.equal(new URL(page.url()).hash,'#admin/way');
  // a tab is a step: Back goes to the one before, the last one is there again next time, and none is cut off
  await tab('subs');assert.equal(new URL(page.url()).hash,'#admin/subs');await tab('all');await page.goBack();await line('subs','Notely').waitFor();assert.equal(new URL(page.url()).hash,'#admin/subs');await open();await line('subs','Notely').waitFor();
  await page.goto('about:blank');await page.goto(url+'#admin/docs');await line('docs','Boiler').waitFor();
  const wide=await page.evaluate(()=>{const row=document.querySelector('.pu .sub-tabs');for(const b of row.children)b.firstChild.textContent+=' und Bescheinigungen';const r=[...row.children].map(b=>b.getBoundingClientRect());return r.every(b=>b.left>=0&&b.right<=innerWidth)&&document.documentElement.scrollWidth<=innerWidth});assert.ok(wide,'every tab in view, in long languages too');await open();
  // each line says one thing, one value
  const says=async(kind,name)=>(await line(kind,name).first().innerText()).replace(/·/g,'').replace(/\s+/g,' ').trim();
  await tab('way');assert.equal(await says('way','Floor lamp'),'Floor lamp Nordlys Home At Corner Kiosk, code 4821 Pick up by Sat, Jan 2');
  await tab('way');assert.equal(await says('way','Running shoes'),'Running shoes Stridewell Out for delivery Track at DPD Today');
  await tab('way');assert.equal(await says('way','Coffee grinder'),'Coffee grinder Kettle & Kin Shipped Dec 26 Wed, Dec 30');
  await tab('way');assert.match(await says('way','Bookshelf'),/Delayed on Dec 19 Late was due Dec 17$/);
  await tab('back');assert.equal(await says('back','Wool coat'),'Wool coat Fjordline €189.00 until Wed, Dec 30 2 days left');
  await tab('back');assert.match(await says('back','Desk chair'),/30 days from delivery until Fri, Jan 15 18 days left$/);
  await tab('all');assert.equal(await says('all','Notebooks'),'Notebooks and pens Pine & Paper Dec 21 Paid $24.00');  // the sign the email gives, and no pill
  assert.equal(await page.locator('.pu-q').count(),1);await tab('back');assert.equal(await page.locator('.pu-q').count(),0);  // only where it can be settled: an invoice from a new sender
  await tab('subs');assert.equal(await says('subs','Canvasly'),'Canvasly Pro Trial ends Jan 2 €15.00 a month');
  await tab('subs');assert.equal(await says('subs','Wattly'),'Wattly Comfort Vast Electricity Cancel by Jan 31 €95.00 a month');
  await tab('subs');assert.match(await says('subs','Streamly'),/^Streamly Standard Next charge Jan 5 Goes up to €12\.99 on Feb 1 €9\.99 a month$/);
  await tab('subs');assert.match(await says('subs','Notely'),/Next charge Jan 15 Was \$10\.00 \$12\.00 a month$/);
  // a price that rose has the color on what it was, never on the amount; a few cents more have none, and what is still to come has it too
  {const colors=()=>line('subs','Notely').evaluate(l=>[...l.querySelectorAll('.pu-m b')].map(b=>[b.textContent.replace(/\s+/g,' '),getComputedStyle(b).color!==getComputedStyle(l.querySelector('.pu-m')).color]).concat([getComputedStyle(l.querySelector('.pu-r')).color===getComputedStyle(l.querySelector('.pu-t')).color])),was=data,notely=d=>d.subs.rows.find(r=>r.name.startsWith('Notely'));
   assert.deepEqual(await colors(),[['Was $10.00',true],true]);await shot('rose');
   for(const [put,want] of [[{before:{price:'11.94',on:'2026-12-05',rose:true},rose:1},[true]],[{change:{price:'14.00',currency:'USD',from:'2027-01-15'}},[['Goes up to $14.00 on Jan 15',true],true]]]){data=structuredClone(data);Object.assign(notely(data),put);await open();await tab('subs');assert.deepEqual(await colors(),want)}
   data=was;await open();await tab('subs')}
  // a page kept from before a section was there: everything else shows, and nothing throws
  data=household();for(const k of['bills','docs','maybe'])delete data[k];await open();assert.deepEqual((await tabs()).map(x=>x.replace(/\d+$/,'').trim()),['On its way','Returns','Subscriptions','All']);await tab('subs');assert.ok(await line('subs','Streamly').count());
  // an amount that no email says, one still in a file to be read, and one far above the rest
  data=household();{const quiet=data.subs.rows.find(r=>r.name.startsWith('Streamly'));Object.assign(quiet,{price:undefined,currency:undefined,change:undefined,yearly:undefined,charges:[]})}Object.assign(data.all.rows.find(r=>r.unconfirmed),{odd:true});
  await open();await tab('subs');assert.match(await says('subs','Streamly'),/Amount not found/);await shot('no-amount',true);await tab('all');assert.match(await says('all','Garden'),/Much more than usual/);data.subs.rows.find(r=>r.name.startsWith('Streamly')).waits=true;await open();await tab('subs');assert.doesNotMatch(await says('subs','Streamly'),/Amount not/);
  // All: an invoice nobody could read, with its email; none said of a parcel, one still being read or a return; a refund that names no amount; an amount with no currency
  data=household();{const [a,b,c,d]=data.all.rows;for(const r of[a,b,c])delete r.total;b.waits=true;Object.assign(c,{total:'80.35',currency:undefined});Object.assign(d,{unconfirmed:undefined,canceled:true,refunded:true})}await open();await tab('all');
  assert.equal(await says('all','Coffee grinder'),'Coffee grinder Kettle & Kin Dec 24 Paid Amount not found Open mail');assert.doesNotMatch(await says('all','Running shoes'),/Amount/);assert.match(await says('all','Notebooks'),/ 80\.35$/);assert.match(await says('all','Garden'),/Canceled Refunded/);
  assert.equal(await line('all','Coffee grinder').locator('.pu-links [data-pu-mail]').count(),1);await shot('all-no-amount',true);
  // dollars are written one way: as the sign another line has, as long as only one currency has it
  for(const [codes,want] of[[['USD','$'],['$24.00','$24.00']],[['USD','$','CAD'],['US$24.00|$24.00','$24.00','CA$24.00']]]){data=household();codes.forEach((c,i)=>Object.assign(data.all.rows[i],{total:'24.00',currency:c,unconfirmed:undefined}));await open();await tab('all');const got=await page.locator('#pu-list .pu-r').evaluateAll(l=>l.map(x=>x.firstChild.textContent.trim()));want.forEach((w,i)=>assert.ok(w.split('|').includes(got[i]),`${codes}: ${got}`))}
  // paid each month: twelve bars above a group's list, one amount on a press, by keyboard too; none for a group with too few months
  data=companies();await open();await tab('subs');const bars=page.locator('.pu-bars');assert.equal(await bars.count(),1);const north=page.locator('#pu-list section',{hasText:'Northwind'}),paid=north.locator('.pu-paid p');
  assert.deepEqual(await bars.locator('button').evaluateAll(l=>[l.length,l[2].ariaLabel,l[0].ariaLabel,l[11].ariaLabel]),[12,'March: €861.90','January: €0.00','December so far: €346.00']);assert.equal(await paid.innerText(),'Paid each month');
  assert.deepEqual(await bars.locator('rect').evaluateAll(l=>[l[11],l[10]].map(r=>getComputedStyle(r).strokeDasharray!=='none')),[true,false]);assert.ok(await bars.evaluate(b=>b.getBoundingClientRect().bottom<=b.closest('section').querySelector('.pu-list').getBoundingClientRect().top));
  await press(bars.locator('button').nth(2));assert.equal(await paid.innerText(),'€861.90 March');assert.equal(await bars.locator('[aria-pressed=true]').count(),1);assert.equal(await paid.getAttribute('role'),'status');await shot('graph',true);
  // the line over the graph is what its bars come to: the ones that are finished since the first payment, and all of them
  {const bar=(await bars.locator('button').evaluateAll(l=>l.map(b=>+b.ariaLabel.split('€')[1]))),whole=bar.slice(1,-1),sum=l=>l.reduce((a,b)=>a+b,0),euros=n=>'€'+Math.round(n).toLocaleString('en-US');
  assert.equal(await north.locator('.pu-sum').innerText(),`About ${euros(sum(whole)/whole.length)} a month · ${euros(sum(bar))} in the past year`);}
  if(!phone){await bars.locator('button').nth(11).focus();await page.keyboard.press('Enter');assert.equal(await paid.innerText(),'€346.00 December so far');assert.ok(await page.evaluate(()=>document.activeElement.matches('.pu-bars button:last-child:focus-visible')&&['outlineStyle','boxShadow'].some(k=>getComputedStyle(document.activeElement)[k]!=='none')),'the bar in focus shows it, and keeps it')}
  await press(bars.locator('[aria-pressed=true]'));assert.equal(await paid.innerText(),'Paid each month');
  // bills are a tab of their own, without a count and only when there are any: by who pays, a company opens to its bills, each with its email
  assert.ok(!(await tabs()).includes('Other bills'));data=companies();data.bills=billed();Object.assign(data.subs.rows.find(r=>r.name==='Hostway'&&r.payer==='work:Northwind'),{bills:[{event:7001,at:'2026-08-03',total:'12.00',currency:'EUR'}]});await open();assert.deepEqual((await tabs()).map(x=>x.replace(/\s*\d+$/,'')).slice(2),['Subscriptions','Other bills','Vouchers','All']);assert.match(page.url(),/#admin\//);await tab('bills');const list=page.locator('#pu-list');
  assert.deepEqual((await list.locator('h3').allInnerTexts()).map(x=>x.replace(/\s+/g,' ')),['Bluebird 2','Northwind 2','Personal 2']);assert.equal((await list.locator('li').first().innerText()).replace(/\s+/g,' '),'Tallyworks Accountants 3 bills · Dec 9 €1,235.00');
  assert.deepEqual(await list.locator('.pu-sum').allInnerTexts(),['€2,126 in the past year · 1 not counted','€5,335 in the past year','€637 in the past year · 1 not counted']);assert.match(await list.locator('li').nth(1).innerText(),/2 bills\s+·\s+Nov\s20\s+·\s+1 not counted/);assert.match(await list.locator('li').last().innerText(),/Amount not found/);
  await press(list.locator('.pu-t',{hasText:'Tallyworks'}));assert.equal((await list.locator('.pu-in').innerText()).replace(/\s+/g,' '),'Paid by Bluebird Northwind Personal Bills Dec 9 €420.00 Sep 8 €420.00 Jun 10 €395.00 Dec 10, 2025 €395.00');assert.equal(await list.locator('.pu-in [data-pu-mail]').count(),4);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('bills',true);await press(list.locator('.pu-t',{hasText:'Tallyworks'}));assert.equal(await list.locator('.pu-in').count(),0);assert.equal(await list.locator('.pu-x').count(),0,'a company with its bills has no Not right');if(!phone){const r=list.locator('.pu-r').first(),at=async()=>(await r.boundingBox()).x,was=await at();await list.locator('.pu-line').first().hover();await page.waitForTimeout(300);assert.equal(await at(),was,'so its amount makes no room for one')}
  // no name in the email: the shop, once
  data=household();Object.assign(data.all.rows[0],{items:[],number:'KK-7712'});await open();await tab('all');assert.equal(await says('all','Kettle'),'Kettle & Kin Dec 24 Paid €129.00');data=household();await open();
  // in bounds, a line at most three lines high, the values on one right edge
  let dots=0,outs=0,mores=0;for(const id of['way','back','subs','docs','all']){await tab(id);
  await page.evaluate(()=>document.activeElement.blur());  // the line in focus shows its ✕
  const boxes=await page.evaluate(()=>({wide:document.documentElement.scrollWidth,lines:[...document.querySelectorAll('.pu-line')].map(l=>{const b=l.getBoundingClientRect(),r=l.querySelector('.pu-r').getBoundingClientRect(),t=l.querySelector('.pu-t').getBoundingClientRect(),m=l.querySelector('.pu-m').getBoundingClientRect(),k=l.querySelector('.pu-links')?.getBoundingClientRect(),x=l.querySelector('.pu-x').getBoundingClientRect();
   return {right:Math.round(b.right-r.right),rule:parseFloat(getComputedStyle(document.querySelector('.pu-list li+li'),'::before').right),left:Math.round(t.left-b.left),text:(k||m).bottom-t.top,apart:r.left-t.right,mid:x.height?Math.abs(x.top+x.height/2-b.top-b.height/2):0}})}));
  assert.ok(boxes.wide<=width,`${width}: ${boxes.wide} wide`);assert.equal(new Set(boxes.lines.map(l=>l.right)).size,1);assert.equal(boxes.lines[0].right,boxes.lines[0].rule,'values end where the lines between them do');assert.equal(new Set(boxes.lines.map(l=>l.left)).size,1);
  for(const l of boxes.lines){assert.ok(l.text<=66,`${width}: a line ${l.text} high`);assert.ok(l.apart>=8);assert.ok(l.mid<=1)}
  // no dot at the start or the end of a line; a shop's name whole where two lines hold it; "and 1 more" never cut
  const fit=await page.evaluate(()=>({dots:[...document.querySelectorAll('.pu-m i')].filter(d=>!d.hidden).map(d=>{const b=d.getBoundingClientRect(),m=d.closest('.pu-m').getBoundingClientRect(),n=document.createRange();n.setStartAfter(d);n.setEnd(d.parentNode,d.parentNode.childNodes.length);const a=n.getClientRects()[0];return b.left-m.left>1&&Math.abs(a.top-b.top)<6}),
   out:[...document.querySelectorAll('.pu-m i[hidden]')].map(d=>{const n=document.createRange();n.setStartAfter(d);n.setEnd(d.parentNode,d.parentNode.childNodes.length);const a=n.getClientRects(),m=d.closest('.pu-m').getBoundingClientRect(),b=a[a.length-1];return d.getBoundingClientRect().height===0&&Math.abs(b.left-m.left)<1&&b.top-m.top>12}),
   cut:[...document.querySelectorAll('.pu-m')].filter(m=>m.scrollHeight>m.clientHeight+1).length,shops:[...document.querySelectorAll('.pu-s')].map(s=>[s.textContent,s.dataset.full]),
   more:[...document.querySelectorAll('.pu-t')].filter(b=>/ and 1 more$/.test(b.textContent)).map(b=>{const r=document.createRange();r.selectNodeContents(b.lastChild);return r.getBoundingClientRect().right<=b.getBoundingClientRect().right+1&&b.scrollWidth<=b.clientWidth+1}),
   gaps:[...document.querySelectorAll('.pu-t>span')].map(s=>{const r=document.createRange();r.selectNodeContents(s);return Math.abs(s.getBoundingClientRect().right-r.getBoundingClientRect().right)})}));
  assert.ok(fit.gaps.every(g=>g<1),'no gap after a name that is cut');
  dots+=fit.dots.length;outs+=fit.out.length;mores+=fit.more.length;assert.ok(fit.dots.every(Boolean));assert.ok(fit.out.every(Boolean));assert.equal(fit.cut,0);assert.ok(fit.more.every(Boolean));
  for(const[shown,full]of fit.shops)if(!phone||full.length<30)assert.equal(shown,full);else assert.ok(shown===full||shown.length>=16&&shown.endsWith('…'),shown);
  await shot('tab-'+id,true)}
  assert.ok(dots>20&&mores);if(phone)assert.ok(outs);
  // ✕: a computer on hover and focus, a phone never; the opened line has Remove behind its …
  await tab('back');const coat=line('back','Wool coat').first(),x=coat.locator('.pu-x');
  if(phone)assert.ok(await x.isHidden());else{await page.mouse.move(5,5);assert.equal(await x.evaluate(e=>getComputedStyle(e).opacity),'0');await coat.hover();assert.equal(await x.evaluate(e=>getComputedStyle(e).opacity),'1');assert.ok(await coat.evaluate(l=>l.querySelector('.pu-r').getBoundingClientRect().right<=l.querySelector('.pu-x').getBoundingClientRect().left),'the value makes room for ✕');await shot('hover');
   await page.mouse.move(5,5);await page.keyboard.press('Tab');await coat.locator('.pu-t').focus();assert.equal(await x.evaluate(e=>getComputedStyle(e).opacity),'1')}
  await tab('all');await press(line('all','Phone').first().locator('.pu-t'));const inside=line('all','Phone').locator('.pu-in');await inside.getByText('invoice-2026-88.pdf').waitFor();
  const text=(await inside.innerText()).replace(/\s+/g,' ');for(const part of['356938035643809','BR-1001','€704.95','Delivered Jun 9','until Jun 9, 2028 · 2 years from delivery','Invoice'])assert.ok(text.includes(part),part+' in '+text);
  assert.equal(await inside.locator('button',{hasText:'invoice-2026-88.pdf'}).getAttribute('data-pu-mail'),'2001');
  await tab('all');await toView(line('all','Phone'));await shot('open');await press(line('all','Phone').first().locator('.pu-t'));assert.equal(await page.locator('.pu-in').count(),0);
  // a parcel to pick up says where, the code and until when, with no dot before the first part; two more are offered, one more is shown
  await tab('way');await press(line('way','Floor lamp').first().locator('.pu-t'));const pick=(await line('way','Floor lamp').locator('.pu-in dd').allInnerTexts()).map(x=>x.replace(/\s+/g,' ').trim());
  assert.ok(pick.some(x=>/Corner Kiosk · Code 4821 · by Sat, Jan 2/.test(x)),pick.join('|'));assert.ok(pick.every(x=>!x.startsWith('·')),pick.join('|'));await tab('way');await press(line('way','Floor lamp').first().locator('.pu-t'));
  // off one section only, with Undo; it goes at once
  await tab('back');posts.length=0;if(phone){await press(coat.locator('.pu-t'));await more(coat,'Remove')}else{await coat.hover();await x.click()}
  await tab('back');assert.equal(await line('back','Wool coat').count(),0);await tab('all');assert.equal(await line('all','Wool coat').count(),1);await page.locator('#toast',{hasText:'Wool coat taken off'}).waitFor();assert.match(await page.locator('#toast').innerText(),/^Wool coat taken off\s+Undo$/);await shot('taken-off');
  assert.equal((await sent('off')).kind,'back');await press(page.locator('#toast button'));await tab('back');await line('back','Wool coat').waitFor();assert.deepEqual(await sent('undo'),{op:'undo',undo:7});
  // under All purchases: the purchase, everywhere
  await tab('all');await press(line('all','Wool coat').locator('.pu-t'));await more(line('all','Wool coat'),'Remove');assert.equal(await page.locator('[data-pu]',{hasText:'Wool coat'}).count(),0);assert.equal((await sent('off',2)).kind,'all');
  await press(page.locator('#toast button'));await tab('all');await line('all','Wool coat').waitFor();
  // the manual: looked up only on a press, then a link to the maker's own site, or that there is none
  await tab('all');await press(line('all','Phone').locator('.pu-t'));const tel=line('all','Phone').locator('.pu-in');await tel.getByText('Find the manual').waitFor();assert.ok(!posts.some(p=>p.op==='manual'));
  await press(tel.getByText('Find the manual'));await tel.getByText('Looking…').waitFor();await tel.getByText('Open the manual').waitFor({timeout:9000});
  assert.equal(await tel.getByText('Open the manual').getAttribute('href'),'https://support.voltaro.example/p9.pdf');assert.equal(await tel.getByText('Find the manual').count(),0);
  await tab('all');await line('all','Phone').scrollIntoViewIfNeeded();await shot('manual');await press(line('all','Phone').locator('.pu-t'));
  // what the owner adds: a warranty day, a serial number of one of the things, and the document
  data=household();const last=data.all.rows.find(r=>r.items[0].name.startsWith('Phone'));last.files=[{id:'cf_0123456789abcdef0123',name:'Warranty card.pdf'}];last.warranty={day:'2028-06-09',how:'owner'};await open();

  await tab('all');await press(line('all','Phone').locator('.pu-t'));const mine=line('all','Phone').locator('.pu-in');await press(mine.getByText('Add warranty or serial number'));const form=mine.locator('.pu-form');
  assert.equal(await form.locator('[name=warranty]').inputValue(),'2028-06-09');await form.locator('[name=warranty]').fill('2029-06-09');await form.locator('select').selectOption('1');await form.locator('[name=serial]').fill('SN 1');
  await form.locator('[type=file]').setInputFiles({name:'Card.pdf',mimeType:'application/pdf',buffer:Buffer.from('%PDF-1.4')});await toView(form.locator('.primary'));await shot('add');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await press(form.locator('.primary'));await page.locator('#toast',{hasText:'Saved'}).waitFor();
  assert.equal(uploads.at(-1)[0],'chat-file');assert.deepEqual(posts.find(p=>p.op==='details'),{op:'details',id:last.id,warranty:'2029-06-09',serial:'SN 1',n:1,draft:uploads.at(-1)[1].draft,file:'cf_0123456789abcdef0123'});assert.match(uploads.at(-1)[1].draft,/^[0-9a-f]{16}$/);
  await press(mine.getByRole('button',{name:'Remove: Warranty card.pdf'}));await page.locator('#toast',{hasText:'Removed'}).waitFor();
  await press(mine.getByText('Separate an email'));await press(mine.getByText('Separate',{exact:true}).first());await sent('apart',1);await quiet(page);
  // a parcel no purchase is known of goes with one; one that arrived says so
  data=household();data.way.rows.unshift({id:'b:stray',bought_on:'2026-12-26',supplier:'Tern Tools',parcels:[{carrier:'DPD',number:'05225678901299',state:'shipped',at:'2026-12-27T08:00:00+00:00',event:4001,expected:'2026-12-29'}],papers:[{event:4001,role:'parcel',at:'2026-12-27'}],only_parcel:true,loose:true});data.way.n=5;await open();await tab('way');
  const stray=page.locator('[data-pu="way:b:stray"]');assert.equal(await stray.locator('.pu-t').getAttribute('aria-label'),'Parcel from Tern Tools');assert.match((await stray.locator('.pu-m').innerText()).replace(/\s+/g,' '),/^DPD · Shipped/);await press(stray.locator('.pu-t'));assert.equal(await stray.getByText('Add warranty').count(),0);await press(stray.getByText('Add to a purchase'));await stray.locator('.pu-pick').first().waitFor();await toView(stray);await shot('put-with');
  await press(stray.locator('.pu-pick').first());await page.locator('#toast',{hasText:'Added to the purchase'}).waitFor();assert.deepEqual(await sent('join'),{op:'join',id:'b:stray',with:data.all.rows[0].id});
  // one tap on the line says it came, gone at once, with Undo; and one press for all that should have come
  await tab('way');const came=line('way','Coffee grinder').getByRole('button',{name:'It arrived: Coffee grinder'});assert.ok(await came.isVisible());assert.ok(await came.evaluate(b=>{const r=b.getBoundingClientRect(),e=document.elementFromPoint(r.x+r.width/2,r.y-6);return e===b}),'a finger’s size');
  await press(came);await page.locator('#toast',{hasText:'Coffee grinder arrived'}).waitFor();assert.deepEqual(posts.findLast(p=>p.op==='arrived').ids,[data.all.rows.find(r=>r.items[0].name==='Coffee grinder').id]);await press(page.locator('#toast button'));await quiet(page);assert.equal(posts.findLast(p=>p.op==='undo').undo,7);
  data=household();data.way.rows.push(...['Garden hose','Desk mat'].map((name,n)=>({id:'b:late'+n,bought_on:'2026-12-01',supplier:'Tern Tools',items:[{name}],parcels:[{state:'shipped',at:'2026-12-04T10:00:00+00:00',event:4100+n,expected:'2026-12-0'+(7+n)}],papers:[{event:4100+n,role:'parcel',at:'2026-12-04'}]})));data.way.n=6;await open();await tab('way');
  assert.deepEqual(await page.locator('.pu h3').evaluateAll(l=>l.map(x=>x.innerText.replace(/\s+/g,' ').trim())),['On its way 3','Should be here by now 3 Mark all arrived']);await shot('late',true);
  await press(page.getByText('Mark all arrived'));await page.locator('#toast',{hasText:'3 marked as arrived'}).waitFor();assert.equal(posts.findLast(p=>p.op==='arrived').ids.length,3);
  // what probably arrived stands under the rest, not counted in the tab, and one press puts it back
  data=household();data.maybe.rows.push({id:'b:maybe',bought_on:'2026-12-01',supplier:'Tern Tools',items:[{name:'Garden hose'}],parcels:[{state:'shipped',at:'2026-12-04T10:00:00+00:00',event:4100,expected:'2026-12-08',carrier:'DPD',link:'https://dpd.example/1'}],papers:[{event:4100,role:'parcel',at:'2026-12-04'}]},
   {id:'b:maybe2',bought_on:'2026-11-20',supplier:'Kettle & Kin',items:[{name:'Desk mat'}],parcels:[{state:'out',at:'2026-12-10T10:00:00+00:00',event:4101}],papers:[{event:4101,role:'parcel',at:'2026-12-10'}]});data.maybe.n=2;await open();await tab('way');
  assert.deepEqual(await page.locator('.pu h3').evaluateAll(l=>l.map(x=>x.innerText.replace(/\s+/g,' ').trim())),['On its way 3','Should be here by now 1','Probably arrived 2']);assert.equal((await tabs())[0],'On its way 4');assert.match(await says('maybe','Garden hose'),/^Garden hose Tern To(ols|…) Shipped Dec 4 Track at DPD Still on its way was due Dec 8$/);await shot('maybe',true);
  await press(line('maybe','Garden hose').getByRole('button',{name:'Still on its way'}));await page.locator('#toast',{hasText:'Garden hose is on its way again'}).waitFor();assert.equal(posts.findLast(p=>p.op==='waiting').id,'b:maybe');
  data=household();data.way={rows:[],n:0};data.maybe={rows:[{id:'b:maybe',bought_on:'2026-12-01',supplier:'Tern Tools',items:[{name:'Garden hose'}],parcels:[{state:'shipped',at:'2026-12-04T10:00:00+00:00',event:4100,expected:'2026-12-08'}],papers:[{event:4100,role:'parcel',at:'2026-12-04'}]}],n:1};await open();assert.equal((await tabs())[0],'On its way');await tab('way');await line('maybe','Garden hose').waitFor();
  // one that went back to the shop is still to come
  data=household();data.way.rows=[{id:'b:back',bought_on:'2026-12-01',supplier:'Tern Tools',items:[{name:'Garden hose'}],parcels:[{state:'problem',back:true,at:'2026-12-14T10:00:00+00:00',event:4100}],papers:[{event:4100,role:'parcel',at:'2026-12-14'}]}];data.way.n=1;await open();await tab('way');
  assert.equal(await says('way','Garden hose'),'Garden hose Tern Tools Went back to the shop on Dec 14 Problem');await shot('went-back');
  // the last one gone: the tab stays, and says so
  data=household();data.way.rows=data.way.rows.slice(0,1);data.way.n=1;await open();await tab('way');data=household();data.way={rows:[],n:0};await press(page.getByRole('button',{name:/^It arrived/}));await page.getByText('Nothing here now').waitFor();await tab('subs');
  data=household();await open();
  // by who pays: each its own total and no other, long ones folded, and one choice moves a line
  data=companies();await open();await tab('subs');const heads=()=>page.locator('#pu-list h3').evaluateAll(l=>l.map(h=>h.innerText.replace(/\s+/g,' ').trim())),sums=()=>page.locator('.pu-sum').allInnerTexts();
  assert.deepEqual(await heads(),['Bluebird 4','Northwind 13','Personal 5']);assert.deepEqual(await sums(),['About €89 a month · €1,068 a year','About €684 a month · €7,188 in the past year','About €117 a month · €1,403 a year']);
  const inNorth=page.locator('#pu-list section',{hasText:'Northwind'}).locator('[data-pu]');assert.equal(await inNorth.count(),5);assert.match((await inNorth.first().innerText()).replace(/\s+/g,' '),/^Notely/);assert.match(await says('subs','Adreach'),/last month$/);
  await page.evaluate(()=>scrollTo(0,0));await shot('payers',true);
  // longer words than English, with all six tabs: three rows on a phone at most, and none cut off
  data.bills=billed();await open();await tab('subs');if(phone)for(const [lang,words] of Object.entries({de:['Unterwegs','Rücksendungen','Abonnements','Andere Rechnungen','Gutscheine','Alle'],fr:['En route','Retours','Abonnements','Autres factures','Bons d’achat','Tout'],ru:['В пути','Возвраты','Подписки','Другие счета','Ваучеры','Все']})){const fits=await page.locator('#pu-tabs .sub-tabs').evaluate((box,words)=>{const tabs=[...box.children];tabs.forEach((b,i)=>{b.firstChild.data=words[i]+' '});
    return {rows:new Set(tabs.map(b=>Math.round(b.getBoundingClientRect().top))).size,cut:tabs.filter(b=>b.scrollWidth>b.clientWidth+1||b.getBoundingClientRect().right>innerWidth-15).length,wide:document.documentElement.scrollWidth>innerWidth}},words);await shot('tabs-'+lang);assert.deepEqual({...fits,rows:fits.rows<4},{rows:true,cut:0,wide:false},lang+' '+fits.rows)}
  await page.evaluate(()=>puDraw());await press(page.getByText('Show all 13'));assert.equal(await inNorth.count(),13);
  await press(line('subs','Morning Paper').locator('.pu-t'));const pays=line('subs','Morning Paper').getByLabel('Paid by');assert.deepEqual(await pays.locator('option').allInnerTexts(),['Bluebird','Northwind','Personal']);await toView(pays);await shot('payer');
  await pays.selectOption('work:Bluebird');await page.locator('#toast',{hasText:'Moved to Bluebird'}).waitFor();assert.deepEqual([posts.findLast(p=>p.op==='payer').payer],['work:Bluebird']);
  // the same for a company under Other bills, with every name it has
  data.bills.rows.find(r=>r.name==='Dentist Linde').of=['b:linde2'];await open();await tab('bills');await press(line('bills','Dentist Linde').locator('.pu-t'));const whose=line('bills','Dentist Linde').getByLabel('Paid by');assert.equal(await whose.inputValue(),'personal');await toView(whose);await shot('bills-payer');
  await whose.selectOption('work:Northwind');await page.locator('#toast',{hasText:'Moved to Northwind'}).waitFor();{const sent=posts.findLast(p=>p.op==='payer');assert.deepEqual([sent.payer,sent.of,sent.id],['work:Northwind',['b:linde2'],data.bills.rows.find(r=>r.name==='Dentist Linde').id])}
  // a trial whose price is only what it costs later doesn't go down
  data=household();data.subs.rows[0]={...data.subs.rows[0],name:'Trialo',trial:true,price:'',ends:'2027-01-08',change:{price:'21.99',currency:'EUR',from:'2027-01-08',event:31}};await open();await tab('subs');assert.match((await line('subs','Trialo').innerText()).replace(/\s+/g,' '),/Trial ends Jan 8.*Costs €21.99 a month from Jan 8/);assert.equal(await line('subs','Trialo').locator('b',{hasText:'Costs'}).count(),0);await shot('trial');data=household();await open();
  // a subscription: what it costs and when, Keep or Cancel, and a cancel that only shows the way out
  await tab('subs');await press(line('subs','Streamly').locator('.pu-t'));const film=line('subs','Streamly').locator('.pu-in'),filmText=(await film.innerText()).replace(/\s+/g,' ');
  for(const part of['Price €9.99 a month','New price Goes up to €12.99 on Feb 1','A year €119.88 worked out','Next charge Tue, Jan 5 worked out','Payments Dec 5 €9.99','Keep','Cancel it','Already canceled'])assert.ok(filmText.includes(part),part+' in '+filmText);assert.ok(!filmText.includes('Emails'),'a payment’s receipt stands once');
  await tab('subs');await toView(line('subs','Streamly'));await shot('subscription');const chosen=()=>posts.filter(p=>p.op==='choose').at(-1)?.choice,buttons=async box=>{await quiet(page);const b=await box.locator('.pu-ask').last().evaluate(e=>[...e.children].map(x=>{const b=x.getBoundingClientRect();return {y:(b.top+b.bottom)/2,right:b.right,text:x.matches('details')?x.firstChild.getAttribute('aria-label'):x.innerText,left:b.left,size:getComputedStyle(x).fontSize}}));assert.ok(b.every(x=>Math.abs(x.y-b[0].y)<2&&x.right<=width),'one row: '+JSON.stringify(b));const text=b.filter(x=>x.text!=='More actions');assert.ok(text.every(x=>x.size===text[0].size)&&text.every((x,i)=>!i||Math.abs(x.left-text[i-1].right-(phone?4:8))<1),'one size and even gaps: '+JSON.stringify(b));return b.map(x=>x.text)};
  const M='More actions';assert.deepEqual(await buttons(film),['Keep','Cancel it','Already canceled',M]);
  // one row in German and Dutch too
  for(const words of[['Behalten','Kündigen','Bereits gekündigt'],['Houden','Opzeggen','Al opgezegd']]){await film.locator('.pu-ask').last().evaluate((e,l)=>l.forEach((x,i)=>e.children[i].textContent=x),words);assert.deepEqual(await buttons(film),[...words,M]);await shot('row-'+words[0])}
  await page.evaluate(()=>{setHTML(document.querySelector('#pu-list'),'');puDraw()});
  // … by keyboard: Enter opens it, Tab goes to Edit, Escape is back on it
  const menuDots=film.locator('.more-actions>summary');await menuDots.focus();await page.keyboard.press('Enter');await film.locator('.more-menu').waitFor();await shot('more');assert.deepEqual(await film.locator('.more-menu button').allInnerTexts(),['Edit','Remove']);await page.keyboard.press('Tab');assert.equal(await page.evaluate(()=>document.activeElement.innerText),'Edit');
  assert.ok(await film.locator('.more-menu').evaluate(m=>{const r=m.getBoundingClientRect();return [...m.children].every(b=>{const q=b.getBoundingClientRect();return m.contains(document.elementFromPoint(q.left+q.width/2,q.top+q.height/2))})&&r.left>=0&&r.right<=innerWidth}),'nothing covers or cuts it');
  await page.keyboard.press('Escape');assert.equal(await film.locator('.more-menu').isVisible(),false);assert.ok(await menuDots.evaluate(x=>x===document.activeElement));
  // Cancel it goes straight to the way out
  await press(film.getByText('Cancel it',{exact:true}));await film.getByText('Review and send').waitFor();assert.equal(chosen(),'cancel');assert.deepEqual(await buttons(film),['Already canceled','Undo',M]);
  assert.equal(await film.getByText('Open their cancel page').getAttribute('href'),'https://streamly.example/cancel');await tab('subs');assert.match(await says('subs','Streamly'),/Canceling/);await shot('cancel');
  // canceled already: until the paid day it says when it ends, and Undo stands in the line
  await press(film.getByText('Already canceled'));await film.getByText('Mon, Dec 28').waitFor();assert.equal(chosen(),'canceled');assert.match(await says('subs','Streamly'),/^Streamly Standard Ends Jan 5 €9\.99 a month/);assert.deepEqual(await buttons(film),['Undo',M]);await shot('canceled');
  await press(film.getByText('Undo'));await film.getByText('Keep',{exact:true}).waitFor();await press(film.getByText('Keep',{exact:true}));await film.getByText('Kept',{exact:true}).waitFor();assert.deepEqual(await buttons(film),['Kept','Undo',M]);await shot('kept');await tab('subs');await press(line('subs','Streamly').locator('.pu-t'));
  await tab('subs');await press(line('subs','Wattly').locator('.pu-t'));const wattText=(await line('subs','Wattly').locator('.pu-in').innerText()).replace(/\s+/g,' ');for(const part of['A year €1,184.20 last yearly bill','Contract ends','Contracted power 9.2 kVA','Used 3,480 kWh','771200'])assert.ok(wattText.includes(part),part+' in '+wattText);
  await tab('subs');assert.equal(await line('subs','Wattly').getByText('Keep',{exact:true}).count(),0);await press(line('subs','Wattly').locator('.pu-t'));
  // what counts until a day: a voucher with its worth, and I used it takes it off
  await tab('docs');assert.equal(await says('docs','Boiler'),'Boiler inspection Inspection Morel Heating Check again by Jan 18');assert.equal(await says('docs','Harbor'),'Harbor Books Voucher Valid until Jun 20 €50.00');
  await tab('docs');await press(line('docs','Harbor').locator('.pu-t'));const gift=(await line('docs','Harbor').locator('.pu-in').innerText()).replace(/\s+/g,' ');for(const part of['Worth €50.00','HB-4471','Valid until','I used it'])assert.ok(gift.includes(part),part+' in '+gift);
  await tab('docs');await toView(line('docs','Harbor'));await shot('voucher');await press(line('docs','Harbor').getByText('I used it'));await quiet(page);assert.equal(posts.findLast(p=>p.op==='off').kind,'docs');assert.equal(await line('docs','Harbor').count(),0);await open();
  // a fact put right, on a purchase and on a contract; the amount as this person writes it
  await tab('all');await press(line('all','Wool coat').locator('.pu-t'));await more(line('all','Wool coat'),'Edit');const fix=page.locator('[data-pu-fix]');await toView(fix);assert.equal(await fix.locator('[name=name]').inputValue(),'Wool coat');await shot('correct');
  await fix.locator('[name=total]').fill('90.00');await fix.locator('[name=side]').selectOption('work');await press(fix.locator('.primary'));await quiet(page);const fixed=posts.findLast(p=>p.op==='correct');assert.deepEqual([fixed.name,fixed.total,fixed.side],['Wool coat','90.00','work']);
  await tab('subs');await press(line('subs','Streamly').locator('.pu-t'));await more(line('subs','Streamly'),'Edit');assert.equal(await fix.locator('[name=name]').count(),0);assert.equal(await fix.locator('[name=plan]').count(),1);await press(fix.getByText('Cancel',{exact:true}));await press(line('subs','Streamly').locator('.pu-t'));
  // two senders, maybe one order: the line asks, the opened line shows the other one and takes yes or no
  data=household();const twin=data.all.rows.find(r=>r.supplier==='Fjordline');twin.supplier='Marktplein · Fjordline';twin.number='7741902386';twin.numbers=['FJ-88121'];twin.same={id:'b:other',supplier:'Fjord Retail',items:[{name:'Coat, wool, dark blue'}],bought_on:'2026-12-10',total:'189.00',currency:'EUR'};await open();
  await tab('all');await toView(line('all','Wool coat'));await shot('same');await press(line('all','Wool coat').getByText('Same order?'));const both=(await line('all','Wool coat').locator('.pu-in').innerText()).replace(/\s+/g,' ');for(const part of['7741902386 · FJ-88121','Coat, wool, dark blue Fjord Retail','Yes, one order','No, two orders'])assert.ok(both.includes(part),part+' in '+both);
  await tab('all');await toView(line('all','Wool coat').locator('.pu-same'));await shot('same-open');await press(page.getByText('No, two orders'));await quiet(page);assert.deepEqual(posts.findLast(p=>p.op==='same'),{op:'same',id:twin.id,with:'b:other',yes:false});data=household();await open();
  // a purchase no email tells of: the receipt fills in what is empty, what was typed stays
  await toView(page.locator('[data-pu-add]').first());await press(page.locator('[data-pu-add]').first());const add=page.locator('[data-pu-new]');await add.locator('[name=name]').fill('Tent');
  await add.locator('[name=receipt]').setInputFiles({name:'receipt.pdf',mimeType:'application/pdf',buffer:Buffer.from('%PDF-1.4')});await page.getByText('Check what it says, then save.').waitFor();
  assert.deepEqual(await add.locator('input:not([type=file])').evaluateAll(l=>l.map(x=>x.value)),['Tent','Kampeerhuis','249.00','EUR','2024-05-04']);await toView(add);await shot('add');
  await press(add.locator('.primary'));await quiet(page);const made=posts.findLast(p=>p.op==='new');assert.deepEqual([made.name,made.day,made.file],['Tent','2024-05-04','cf_0123456789abcdef0123']);assert.equal(await add.count(),0);await page.waitForFunction(()=>document.querySelector('#toast')?.textContent.startsWith('Added'));
  // refused: it comes back, with the error
  fails=true;await tab('back');await press(line('back','Desk chair').locator('.pu-t'));await more(line('back','Desk chair'),'Remove');await quiet(page);fails=false;await open();
  // what isn't sure is settled in the opened line
  await tab('all');await press(line('all','Bluetooth').locator('.pu-t'));await line('all','Bluetooth').locator('input[type=date]').fill('2027-01-05');await page.evaluate(()=>puDraw());assert.equal(await line('all','Bluetooth').locator('input[type=date]').inputValue(),'2027-01-05','what is typed stays through a redraw');await toView(line('all','Bluetooth'));await shot('not-sure');await Promise.all([page.waitForResponse(r=>r.request().postData()?.includes('"until"')),press(line('all','Bluetooth').getByText('Save'))]);await quiet(page);
  assert.equal((await sent('until')).day,'2027-01-05');
  await tab('all');await press(line('all','Garden').locator('.pu-t'));await press(line('all','Garden').getByText('This is mine'));await quiet(page);assert.ok(posts.some(p=>p.op==='mine'));
  // the rest of a section, the next purchases, a search that goes on typing through a redraw
  data=household();data.back.rows=data.back.rows.slice(0,2);await open();await tab('back');assert.equal(await page.locator('[data-pu^="back:"]').count(),2);await press(page.getByText('Show all 3'));await page.waitForFunction(()=>document.querySelectorAll('[data-pu^="back:"]').length===3);await tab('all');await press(page.locator('[data-pu-next]'));await page.getByText('May 2025').waitFor();
  // a search is there on every tab, goes over all of it, and a tab ends it
  data=household();await open();await tab('subs');await page.locator('#pu-find').fill('phone');await page.locator('.pu-hits',{hasText:'1 found'}).waitFor();assert.equal(await page.locator('[data-pu-tab][aria-selected="true"]').count(),0);assert.ok(await page.locator('#pu-find').evaluate(e=>e===document.activeElement));await shot('search');await tab('subs');assert.equal(await page.locator('#pu-find').inputValue(),'');await line('subs','Notely').waitFor();
  await page.locator('#pu-find').fill('zebra');await page.getByText('Nothing found').waitFor();await page.locator('#pu-find').fill('');await tab('all');await line('all','Wool coat').waitFor();
  // nothing yet, and while the first reading goes on
  data=empty(null);await open();assert.equal((await page.locator('.pu').innerText()).replace(/\s+/g,' '),'Nothing here yet Orders, parcels, returns and subscriptions from your email show up here by themselves. Add a purchase');await shot('empty');
  data=empty({});await open();assert.match(await page.locator('.pu').innerText(),/^Reading your mail/);
  const reads=(hours,more)=>({to:'2026-11-14',by:new Date(+NOW+hours*36e5).toISOString(),...more});
  for(const[hours,says,more]of[[.4,/follows within the hour\./],[5,/follows today\./],[24,/follows tomorrow\./],[24*6,/follows in about 6 days\./],[24*40,/over the next weeks\./],[5,/when your AI plan has room again\./,{waits:true}]]){
   data={...household(),reading:reads(hours,more)};await open();const said=await page.locator('#pu-top').innerText();assert.match(said,/Back to Nov\s14 so far\. /);assert.match(said,says)}
  // a subscription with nothing to pay stands under All, and opens as one
  data=household();data.all.rows.unshift({id:'c:idle',kind:'subscription',name:'Papero',supplier:'Papero',charges:[],payer:'personal',side:'personal',bought_on:data.all.rows[0].bought_on,papers:[{event:2001,role:'invoice',at:data.all.rows[0].bought_on}]});await open();await tab('all');
  await press(line('all','Papero').locator('.pu-t'));const idle=(await line('all','Papero').locator('.pu-in').innerText()).replace(/\s+/g,' ');for(const part of['Company Papero','Keep','Cancel it','Already canceled'])assert.ok(idle.includes(part),part+' in '+idle);assert.ok(!idle.includes('warranty'));await shot('idle');
  // canceled with no paid day known: at once under All, with Undo in it
  data=household();Object.assign(data.subs.rows.find(r=>r.name==='Cloudvault Family'),{price:undefined,yearly:undefined,next:undefined});await open();await tab('subs');await press(line('subs','Cloudvault').locator('.pu-t'));
  await press(line('subs','Cloudvault').getByText('Already canceled'));await line('subs','Cloudvault').waitFor({state:'detached'});await tab('all');assert.equal(await says('all','Cloudvault'),'Cloudvault Family Cloudvault Dec 28 Canceled');
  await press(line('all','Cloudvault').locator('.pu-t'));await line('all','Cloudvault').getByText('Undo').waitFor();await toView(line('all','Cloudvault'));await shot('canceled-all');
  // charged after it: on top, with the payment, and both ways on
  data=household();const film2=data.subs.rows.find(r=>r.name==='Streamly Standard');Object.assign(film2,{choice:'canceled',canceled_on:'2026-11-20',look:true,after:{on:'2026-12-05',total:'9.99',currency:'EUR',event:1},change:undefined});data.subs.rows=[film2,...data.subs.rows.filter(r=>r!==film2)];await open();await tab('subs');
  assert.equal(await says('subs','Streamly'),'Streamly Standard Charged after you canceled Dec 5 €9.99 a month');await press(line('subs','Streamly').locator('.pu-t'));assert.deepEqual(await buttons(film),['Cancel it','Already canceled','More actions']);assert.match((await film.innerText()).replace(/\s+/g,' '),/Payments Dec 5 €9\.99/);await shot('charged-after');
  data={...household(),reading:{starts:true}};await open();assert.match(await page.locator('#pu-top').innerText(),/^Reading your mail\s+Your Machine starts on it within a day\.$/);
  // on a key paid by use it waits for a press
  for(const[offer,says]of[[{first:42,month:4},/^Reading your mail runs on your own AI key: up to about \$42 for the past year, then about \$4 a month\.\s+Start reading$/],[{},/up to 3\.5 million tokens for the past year/],[{over:true,first:1,month:4},/^Reading new mail runs on your own AI key: about \$4 a month\./]]){
   data={...empty(null),offer};await open();assert.match((await page.locator('.pu-box').innerText()),says);if(offer.first===42)await shot('offer')}
  data={...household(),offer:{first:42,month:4}};await open();{const went=page.waitForRequest(q=>(q.postData()||'').includes('"op":"start"'));await press(page.locator('[data-pu-start]'));await went}
  data={...household(),reading:{sorts:true}};await open();assert.match(await page.locator('#pu-top').innerText(),/^Sorting your subscriptions again\s+Totals may change\.$/);await shot('sorting');
  data={...household(),reading:reads(5)};await open();await shot('reading',true);
  // what it finds shows up by itself while it reads, not under someone who fills something in
  data={...household(),reading:reads(4)};data.all.rows[0]={...data.all.rows[0],id:'b:fresh',items:[{name:'Fresh umbrella',qty:1}]};await page.evaluate(()=>puLoad(true));await tab('all');await line('all','Fresh umbrella').waitFor();
  // and what was opened further stays open meanwhile
  data={...household(),reading:reads(4)};await open();await tab('all');await press(page.locator('[data-pu-next]'));await page.getByText('May 2025').waitFor();const had=await page.locator('[data-pu^="all:"]').count();
  await page.evaluate(()=>puLoad(true));await quiet(page);assert.equal(await page.locator('[data-pu^="all:"]').count(),had);await page.getByText('May 2025').waitFor();
  // it doesn't load: the error stays, with Try again, also when it comes at once
  fails=true;await page.goto('about:blank');await page.goto(url+'#admin');await page.locator('[data-pu-again]').waitFor();await page.evaluate(()=>new Promise(r=>lateShow(r)));assert.equal((await page.locator('#admin').innerText()).replace(/\s+/g,' ').trim(),'Not now Try again');
  fails=false;data=household();await press(page.locator('[data-pu-again]'));await tab('all');await line('all','Wool coat').waitFor();
  // the menu, with the second icon the owner may pick, next to its neighbors
  if(SHOTS){data=household();await open();if(phone)await page.locator('#menu-button, [aria-label="Menu"]').first().tap().catch(()=>{});await quiet(page);const nav=page.locator('nav[aria-label="Sections"]');
   for(const icon of['drawer','receipt']){if(icon==='receipt')await page.evaluate(()=>{document.querySelector('#tab-admin svg').innerHTML='<path d="M6 3.5v17l2-1.5 2 1.5 2-1.5 2 1.5 2-1.5 2 1.5v-17z"/><path d="M9.5 8.5h5M9.5 12.5h5"/>'});
    if(await nav.isVisible())await nav.screenshot({path:`${SHOTS}/menu-${icon}-${width}-${colorScheme}.png`})}}
  await context.close();
 }
 assert.deepEqual(errors,[]);console.log('Admin page: ok');
}finally{await browser.close();server.close()}
