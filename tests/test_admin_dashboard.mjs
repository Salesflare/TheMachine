import assert from 'node:assert/strict';
import {quiet} from './page-calls.mjs';
import {billed,household,companies} from './admin-household.mjs';
import {SHOTS,eachPage,fx,posts,sent} from './admin-page.mjs';

// The Admin page (dashboard/admin.js, flag `admin`), what it shows: nothing of it without the flag; its lists at 390 and 1440,
// with every line at most three lines high and its values on one right edge, the colors in dark too; ✕ only on hover or focus
// on a computer and never on a phone, where the opened line has it behind its …; Undo. What a press does further is in
// test_admin_actions_dashboard.mjs. Made-up purchases only (admin-household.mjs).
await eachPage(['light','dark'],async({page,width,phone,colorScheme,shot,press,more,toView,line,open,tab,tabs,says})=>{
  // without the flag: no tab, and nothing asked, by its link either
  fx.on=false;posts.length=0;await page.goto(fx.url+'#admin');await page.locator('nav [data-tab="routines"]').waitFor({state:'attached'});await quiet(page);
  assert.equal(await page.locator('#tab-admin').getAttribute('hidden'),'');assert.equal(posts.length,0);assert.ok(await page.locator('#admin').isHidden());
  fx.on=true;fx.data=household();await open();
  assert.equal(await page.locator('#page-head .page-title').innerText(),'Admin');assert.equal(await page.title(),'The Machine · Admin');assert.equal(await page.locator('#tab-admin .nl').textContent(),'Admin');
  assert.deepEqual(await tabs(),['On its way 4','Returns 3','Subscriptions 6','Vouchers 3','All']);assert.equal(new URL(page.url()).hash,'#admin/way');
  // a tab is a step: Back goes to the one before, the last one is there again next time, and none is cut off
  await tab('subs');assert.equal(new URL(page.url()).hash,'#admin/subs');await tab('all');await page.goBack();await line('subs','Notely').waitFor();assert.equal(new URL(page.url()).hash,'#admin/subs');await open();await line('subs','Notely').waitFor();
  await page.goto('about:blank');await page.goto(fx.url+'#admin/docs');await line('docs','Boiler').waitFor();
  const wide=await page.evaluate(()=>{const row=document.querySelector('.pu .sub-tabs');for(const b of row.children)b.firstChild.textContent+=' und Bescheinigungen';const r=[...row.children].map(b=>b.getBoundingClientRect());return r.every(b=>b.left>=0&&b.right<=innerWidth)&&document.documentElement.scrollWidth<=innerWidth});assert.ok(wide,'every tab in view, in long languages too');await open();
  // each line says one thing, one value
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
  {const colors=()=>line('subs','Notely').evaluate(l=>[...l.querySelectorAll('.pu-m b')].map(b=>[b.textContent.replace(/\s+/g,' '),getComputedStyle(b).color!==getComputedStyle(l.querySelector('.pu-m')).color]).concat([getComputedStyle(l.querySelector('.pu-r')).color===getComputedStyle(l.querySelector('.pu-t')).color])),was=fx.data,notely=d=>d.subs.rows.find(r=>r.name.startsWith('Notely'));
   assert.deepEqual(await colors(),[['Was $10.00',true],true]);await shot('rose');
   for(const [put,want] of [[{before:{price:'11.94',on:'2026-12-05',rose:true},rose:1},[true]],[{change:{price:'14.00',currency:'USD',from:'2027-01-15'}},[['Goes up to $14.00 on Jan 15',true],true]]]){fx.data=structuredClone(fx.data);Object.assign(notely(fx.data),put);await open();await tab('subs');assert.deepEqual(await colors(),want)}
   fx.data=was;await open();await tab('subs')}
  if(colorScheme==='dark'&&!SHOTS)return;  // the rest is the same in dark
  // a page kept from before a section was there: everything else shows, and nothing throws
  fx.data=household();for(const k of['bills','docs','maybe'])delete fx.data[k];await open();assert.deepEqual((await tabs()).map(x=>x.replace(/\d+$/,'').trim()),['On its way','Returns','Subscriptions','All']);await tab('subs');assert.ok(await line('subs','Streamly').count());
  // an amount that no email says, one still in a file to be read, and one far above the rest
  fx.data=household();{const quiet=fx.data.subs.rows.find(r=>r.name.startsWith('Streamly'));Object.assign(quiet,{price:undefined,currency:undefined,change:undefined,yearly:undefined,charges:[]})}Object.assign(fx.data.all.rows.find(r=>r.unconfirmed),{odd:true});
  await open();await tab('subs');assert.match(await says('subs','Streamly'),/Amount not found/);await shot('no-amount',true);await tab('all');assert.match(await says('all','Garden'),/Much more than usual/);fx.data.subs.rows.find(r=>r.name.startsWith('Streamly')).waits=true;await open();await tab('subs');assert.doesNotMatch(await says('subs','Streamly'),/Amount not/);
  // All: an invoice nobody could read, with its email; none said of a parcel, one still being read or a return; a refund that names no amount; an amount with no currency
  fx.data=household();{const [a,b,c,d]=fx.data.all.rows;for(const r of[a,b,c])delete r.total;b.waits=true;Object.assign(c,{total:'80.35',currency:undefined});Object.assign(d,{unconfirmed:undefined,canceled:true,refunded:true})}await open();await tab('all');
  assert.equal(await says('all','Coffee grinder'),'Coffee grinder Kettle & Kin Dec 24 Paid Amount not found Open mail');assert.doesNotMatch(await says('all','Running shoes'),/Amount/);assert.match(await says('all','Notebooks'),/ 80\.35$/);assert.match(await says('all','Garden'),/Canceled Refunded/);
  assert.equal(await line('all','Coffee grinder').locator('.pu-links [data-pu-mail]').count(),1);await shot('all-no-amount',true);
  // dollars are written one way: as the sign another line has, as long as only one currency has it
  for(const [codes,want] of[[['USD','$'],['$24.00','$24.00']],[['USD','$','CAD'],['US$24.00|$24.00','$24.00','CA$24.00']]]){fx.data=household();codes.forEach((c,i)=>Object.assign(fx.data.all.rows[i],{total:'24.00',currency:c,unconfirmed:undefined}));await open();await tab('all');const got=await page.locator('#pu-list .pu-r').evaluateAll(l=>l.map(x=>x.firstChild.textContent.trim()));want.forEach((w,i)=>assert.ok(w.split('|').includes(got[i]),`${codes}: ${got}`))}
  // paid each month: twelve bars above a group's list, one amount on a press, by keyboard too; none for a group with too few months
  fx.data=companies();await open();await tab('subs');const bars=page.locator('.pu-bars');assert.equal(await bars.count(),1);const north=page.locator('#pu-list section',{hasText:'Northwind'}),paid=north.locator('.pu-paid p');
  assert.deepEqual(await bars.locator('button').evaluateAll(l=>[l.length,l[2].ariaLabel,l[0].ariaLabel,l[11].ariaLabel]),[12,'March: €861.90','January: €0.00','December so far: €346.00']);assert.equal(await paid.innerText(),'Paid each month');
  assert.deepEqual(await bars.locator('rect').evaluateAll(l=>[l[11],l[10]].map(r=>getComputedStyle(r).strokeDasharray!=='none')),[true,false]);assert.ok(await bars.evaluate(b=>b.getBoundingClientRect().bottom<=b.closest('section').querySelector('.pu-list').getBoundingClientRect().top));
  await press(bars.locator('button').nth(2));assert.equal(await paid.innerText(),'€861.90 March');assert.equal(await bars.locator('[aria-pressed=true]').count(),1);assert.equal(await paid.getAttribute('role'),'status');await shot('graph',true);
  // the line over the graph is what its bars come to: the ones that are finished since the first payment, and all of them
  {const bar=(await bars.locator('button').evaluateAll(l=>l.map(b=>+b.ariaLabel.split('€')[1]))),whole=bar.slice(1,-1),sum=l=>l.reduce((a,b)=>a+b,0),euros=n=>'€'+Math.round(n).toLocaleString('en-US');
  assert.equal(await north.locator('.pu-sum').innerText(),`About ${euros(sum(whole)/whole.length)} a month · ${euros(sum(bar))} in the past year`);}
  if(!phone){await bars.locator('button').nth(11).focus();await page.keyboard.press('Enter');assert.equal(await paid.innerText(),'€346.00 December so far');assert.ok(await page.evaluate(()=>document.activeElement.matches('.pu-bars button:last-child:focus-visible')&&['outlineStyle','boxShadow'].some(k=>getComputedStyle(document.activeElement)[k]!=='none')),'the bar in focus shows it, and keeps it')}
  await press(bars.locator('[aria-pressed=true]'));assert.equal(await paid.innerText(),'Paid each month');
  // bills are a tab of their own, without a count and only when there are any: by who pays, a company opens to its bills, each with its email
  assert.ok(!(await tabs()).includes('Other bills'));fx.data=companies();fx.data.bills=billed();Object.assign(fx.data.subs.rows.find(r=>r.name==='Hostway'&&r.payer==='work:Northwind'),{bills:[{event:7001,at:'2026-08-03',total:'12.00',currency:'EUR'}]});await open();assert.deepEqual((await tabs()).map(x=>x.replace(/\s*\d+$/,'')).slice(2),['Subscriptions','Other bills','Vouchers','All']);assert.match(page.url(),/#admin\//);await tab('bills');const list=page.locator('#pu-list');
  assert.deepEqual((await list.locator('h3').allInnerTexts()).map(x=>x.replace(/\s+/g,' ')),['Bluebird 2','Northwind 2','Personal 2']);assert.equal((await list.locator('li').first().innerText()).replace(/\s+/g,' '),'Tallyworks Accountants 3 bills · Dec 9 €1,235.00');
  assert.deepEqual(await list.locator('.pu-sum').allInnerTexts(),['€2,126 in the past year · 1 not counted','€5,335 in the past year','€637 in the past year · 1 not counted']);assert.match(await list.locator('li').nth(1).innerText(),/2 bills\s+·\s+Nov\s20\s+·\s+1 not counted/);assert.match(await list.locator('li').last().innerText(),/Amount not found/);
  await press(list.locator('.pu-t',{hasText:'Tallyworks'}));assert.equal((await list.locator('.pu-in').innerText()).replace(/\s+/g,' '),'Paid by Bluebird Northwind Personal Bills Dec 9 €420.00 Sep 8 €420.00 Jun 10 €395.00 Dec 10, 2025 €395.00');assert.equal(await list.locator('.pu-in [data-pu-mail]').count(),4);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('bills',true);await press(list.locator('.pu-t',{hasText:'Tallyworks'}));assert.equal(await list.locator('.pu-in').count(),0);assert.equal(await list.locator('.pu-x').count(),0,'a company with its bills has no Not right');if(!phone){const r=list.locator('.pu-r').first(),at=async()=>(await r.boundingBox()).x,was=await at();await list.locator('.pu-line').first().hover();await page.waitForTimeout(300);assert.equal(await at(),was,'so its amount makes no room for one')}
  // no name in the email: the shop, once
  fx.data=household();Object.assign(fx.data.all.rows[0],{items:[],number:'KK-7712'});await open();await tab('all');assert.equal(await says('all','Kettle'),'Kettle & Kin Dec 24 Paid €129.00');fx.data=household();await open();
  // on a narrow phone the pick-up code stays whole: a third line comes where two can't hold it
  if(phone){const size=page.viewportSize();await page.setViewportSize({width:320,height:size.height});await open();await tab('way');
   const quiet=await page.evaluate(()=>[...document.querySelectorAll('.pu-m')].map(m=>({text:m.textContent,cut:m.scrollHeight>m.clientHeight+1,more:m.classList.contains('pu-more')})));
   assert.deepEqual(quiet.filter(m=>m.cut),[]);assert.ok(quiet.some(m=>m.more&&/code/i.test(m.text)),JSON.stringify(quiet));
   await page.setViewportSize(size);await open()}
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
});
console.log('Admin page: ok');
