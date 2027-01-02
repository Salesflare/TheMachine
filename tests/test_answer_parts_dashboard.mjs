import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Rows under an answer in Chat that they can change (dashboard/main-chat-rows.js): remove, order, pick and undo by tap and by keyboard, what a screen
// reader gets, what stays in place, and nothing wider than a phone. The server here stands in for the Machine. Made-up data.
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),DAYS=['Tuesday, January 5','Wednesday, January 6','Thursday, January 7'];
let lines,calls,n,refuse,was;
const at=new Date().toISOString(),line=x=>({id:++n,ident:'line-'+n,at,via:'app',text:'',...x});
const reset=()=>{n=0;calls=[];refuse='';was=[];lines=[];
 lines.push(line({who:'owner',text:'Compare the quotes'}),line({who:'machine',text:'Birch is cheapest.'}));
 lines[1].part={id:2,kind:'table',name:'Quotes',cols:['Who','Price','Design'],picks:true,rows:[[1,'Aster Print and Packaging Cooperative of the Northern Provinces','€1,180','Included'],[2,'Birch','€990','']].map(([k,name,...cells])=>({n:k,name,line:'',event:k,cells})),say:''};
 lines.push(line({who:'owner',text:'When can I meet Robin?'}),line({who:'machine',text:'These fit.'}));
 lines[3].part={id:4,kind:'slots',name:'Meeting times',about:'Free in your calendar, your time',picks:true,rows:DAYS.map((name,i)=>({n:i+1,name:name+', 10:00 to 10:30',day:name,time:'10:00 to 10:30',line:''})),say:''};
 lines.push(line({who:'owner',text:'What first?'}),line({who:'machine',text:'In this order.'}));
 lines[5].part={id:6,kind:'todos',name:'Today',rows:Array.from({length:7},(_,i)=>({n:i+1,name:'To-do '+(i+1),line:'',todo:'d'.repeat(15)+i,...(i===1?{state:'Done'}:{})})),say:''}
 lines.push(line({who:'machine',text:'$570 in December.'}),line({who:'machine',text:'Robin said so.'}),line({who:'machine',text:'Notice is longer.'}));
 lines[6].part=chart(1,12);
 lines[7].part={id:8,kind:'messages',name:'Messages',rows:[{n:1,name:'Robin Vale',line:'Dec 29 · Gmail',event:77,quote:['Mornings are best, and ','not on Wednesdays',' this month.']}],say:''};
 lines[8].part={id:9,kind:'differences',name:'Lease',about:'Since Dec 3',rows:[{n:1,name:'',line:'',marks:[['','Notice is '],['-','30'],['+','90'],['',' days.']]},{n:2,name:'',line:'',marks:[['+','No pets.']]}],say:''}};
const MONTHS=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const chart=(a,b)=>({id:7,kind:'chart',name:'Hosting costs',years:true,last:12,span:a,spans:[[10,'Last 3 months'],[7,'Last 6 months'],[1,'12 months']],rows:MONTHS.map((name,i)=>({n:i+1,name:name+' 2026',short:name,...(i+1===a?{year:2026}:{}),...(i>9?{said:true}:{}),cells:['$'+(300+i*i*2)],...(i===10?{exact:'$500.25'}:{}),value:300+i*i*2,event:60+i})).slice(a-1,b),say:''});
reset();
const change=a=>{const p=lines.find(l=>l.id===a.id).part;
 if(a.do==='period'){lines[6].part={...chart(...a.rows),undo:'Oct to Dec'};return}
 if(a.do==='undo'){Object.assign(p,was.pop());if(was.length)p.undo='Removed';else delete p.undo;delete p.undoes;return}
 was.push({rows:p.rows,pick:p.pick});
 if(a.do==='remove')p.rows=p.rows.filter(r=>!a.rows.includes(r.n));
 if(a.do==='order')p.rows=a.rows.map(k=>p.rows.find(r=>r.n===k));
 if(a.do==='pick')p.pick=a.rows[0];
 p.undo={remove:'Removed '+DAYS[a.rows[0]-1],order:'New order',pick:'Picked '+DAYS[a.rows[0]-1]}[a.do];if(a.do==='pick')p.undoes='pick';else delete p.undoes};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}'),a=r.args||{};
  if(r.action==='main_chat_view'){const out={lines,older:false,todos:{},thinking:false,working:null},mark=JSON.stringify(out);res.end(JSON.stringify(a.mark===mark?{same:true,mark}:{...out,mark}));return}
  if(r.action==='main_chat_part'){calls.push(a);if(refuse){res.statusCode=400;res.end(JSON.stringify({error:refuse}));return}change(a)}
  res.end('{"ok":true}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{for(const [width,motion] of [[1440,'no-preference'],[390,'no-preference'],[390,'reduce']]){reset();const phone=width<600;
 const context=await browser.newContext({viewport:{width,height:844},isMobile:phone,hasTouch:phone,locale:'en-US',serviceWorkers:'block',reducedMotion:motion});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 const press=l=>phone?l.tap():l.click(),box=k=>page.locator(`.rw[data-rw="${k}"]`),nrs=k=>box(k).locator('.rw-row').evaluateAll(r=>r.map(x=>+x.dataset.n));
 const shows=(k,want)=>page.waitForFunction(([k,want])=>{const el=document.querySelector(`.rw[data-rw="${k}"]`);return !el.busy&&!el.wait&&[...el.querySelectorAll('.rw-row')].map(x=>x.dataset.n).join()===want},[k,want]);
 await page.goto(base+'#chat');await box(6).locator('.rw-row').first().waitFor();
 // What a screen reader gets: a named list or table, and a button that says which row it is for
 assert.equal(await page.getByRole('list',{name:'Meeting times'}).getByRole('listitem').count(),3);
 const table=page.getByRole('table',{name:'Quotes'});assert.equal(await table.getByRole('row').count(),3);assert.equal(await table.getByRole('rowheader').count(),2);
 assert.equal(await page.getByRole('button',{name:'Pick Wednesday, January 6, 10:00 to 10:30'}).count(),1);
 // Long names wrap: nothing is wider than the screen, and no text leaves its row
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('.rw-row')].filter(r=>{const b=r.getBoundingClientRect();return [...r.children].some(c=>{const x=c.getBoundingClientRect();return x.width&&(x.right>b.right+.5||x.left<b.left-.5||x.bottom>b.bottom+.5)})}).length),0);
 // To-dos: the first five, then all; one that was done since says so and has no button
 assert.deepEqual(await nrs(6),[1,2,3,4,5]);await press(box(6).locator('[data-rw-all]'));assert.equal((await nrs(6)).length,7);
 assert.match(await box(6).locator('[data-n="2"]').textContent(),/Done/);assert.equal(await box(6).locator('[data-rw-do=pick]').count(),0);
 // A chart: every amount is there for a screen reader, its period changes in place, and nothing is added under it
 const bars=()=>box(7).getByRole('listitem').count(),span=box(7).getByRole('combobox',{name:'Period'});assert.equal(await bars(),12);
 assert.equal(await box(7).getByRole('button',{name:'Dec 2026: $542'}).count(),1);assert.equal(await span.evaluate(s=>s.selectedOptions[0].textContent),'12 months');
 assert.ok(await box(7).evaluate(el=>{const h=[...el.querySelectorAll('.rw-plot i')].map(i=>i.getBoundingClientRect().height);return Math.abs(h[0]/h[11]-300/542)<.02}),'the bars start at zero');
 assert.ok(await box(7).evaluate(el=>{const b=[...el.querySelectorAll('.says b')].map(x=>x.getBoundingClientRect()),c=el.getBoundingClientRect();return b.length>0&&b.every((x,i)=>x.right<=c.right&&(!i||x.left>=b[i-1].right))}),'the amounts are apart');
 assert.deepEqual(await box(7).locator('.rw-year').allTextContents().then(x=>x.filter(Boolean)),['2026']);assert.ok(await box(7).locator('.says').count()>=2,'both amounts the answer names');
 // A chart is drawn again when its width settles while the page loads: only then is a tap on a bar for good
 await page.waitForFunction(()=>{const el=document.querySelector('.rw[data-rw="7"]'),now=performance.now();if(el.seen!==el.key){el.seen=el.key;el.since=now}return now-el.since>600});
 // Whole amounts on the bars, the exact one on a tap (on a phone) or under the pointer, and always for a screen reader
 const nov=box(7).getByRole('button',{name:'Nov 2026: $500.25'}),amount=want=>page.waitForFunction(([el,want])=>el.innerText===want,[nov7,want]),nov7=await nov.locator('b').elementHandle();await amount('$500');
 if(phone)await nov.tap();else await nov.hover();await amount('$500.25');assert.equal(await nov.locator('b').evaluate(b=>getComputedStyle(b).opacity),'1');
 const edge=await nov.evaluate(b=>b.querySelector('b').getBoundingClientRect().right<=b.closest('.rw').getBoundingClientRect().right);assert.ok(edge);await page.mouse.move(0,0);
 const tall=await box(7).evaluate(el=>el.offsetHeight);await span.selectOption({label:'Last 3 months'});await page.waitForFunction(()=>document.querySelectorAll('.rw[data-rw="7"] .rw-chart>div').length===3);
 assert.deepEqual(calls.at(-1),{id:7,do:'period',rows:[10,12]});assert.equal(await box(7).evaluate(el=>el.offsetHeight),tall,'nothing jumps');assert.equal(await box(7).getByRole('button',{name:'Undo'}).count(),0);
 assert.equal(await span.evaluate(s=>s.selectedOptions[0].textContent),'Last 3 months');
 // A message with its words marked, and a change with what went and what came
 assert.equal(await box(8).locator('mark').textContent(),'not on Wednesdays');assert.equal(await box(8).locator('.rw-title').count(),0);assert.equal(await box(8).getByRole('button',{name:'Robin Vale'}).count(),1);
 assert.equal(await box(9).locator('[data-n="1"] .rw-marks').textContent(),'Notice is Removed: 30Added: 90 days.');assert.equal(await box(9).locator('[data-rw-edit]').count(),0);
 // Remove by tap: the other rows keep their numbers and the element stays the same one
 await box(4).evaluate(el=>{el.same=1});await press(box(4).locator('[data-rw-edit]'));
 if(phone)assert.deepEqual(await box(4).locator('button').evaluateAll(b=>b.map(x=>x.getBoundingClientRect()).filter(r=>r.height<44||r.width<44).length),0,'a thumb fits');
 const top=await box(4).locator('[data-n="1"]').evaluate(r=>Math.round(r.getBoundingClientRect().top-r.closest('.rw').getBoundingClientRect().top));
 await press(page.getByRole('button',{name:'Remove Wednesday, January 6, 10:00 to 10:30'}));await shows(4,'1,3');
 assert.deepEqual(calls.at(-1),{id:4,do:'remove',rows:[2]});assert.equal(await box(4).evaluate(el=>el.same),1);
 assert.equal(await box(4).locator('[data-n="1"]').evaluate(r=>Math.round(r.getBoundingClientRect().top-r.closest('.rw').getBoundingClientRect().top)),top,'the rows above stay where they were');
 assert.match(await box(4).getByRole('status').textContent(),/Removed Wednesday/);
 assert.equal(await box(4).evaluate(el=>el.contains(document.activeElement)),true,'the focus stays in the list');
 // Undo, by keyboard; then order by keyboard
 await box(4).locator('[data-rw-do=undo]').focus();await page.keyboard.press('Enter');await shows(4,'1,2,3');
 await box(4).locator('[data-n="3"] [data-rw-do=order]').focus();await page.keyboard.press('Enter');await shows(4,'1,3,2');assert.deepEqual(calls.at(-1),{id:4,do:'order',rows:[1,3,2]});
 assert.equal(await page.evaluate(()=>document.activeElement.closest('.rw-row')?.dataset.n),'3','the focus goes along with the row');
 await page.keyboard.press('Enter');await shows(4,'3,1,2');
 await press(box(4).locator('[data-rw-edit]'));
 // Pick
 await press(box(4).locator('[data-n="1"] [data-rw-do=pick]'));await box(4).locator('.rw-on').waitFor();assert.deepEqual(calls.at(-1),{id:4,do:'pick',rows:[1]});
 // It says so once, on its row, with Undo there; a screen reader hears what was picked
 const row=box(4).locator('[data-n="1"]'),undo=row.getByRole('button',{name:'Undo'});assert.match(await box(4).getByRole('status').textContent(),/Picked Tuesday/);
 await page.waitForFunction(()=>!document.querySelector('.rw[data-rw="4"] .rw-foot').offsetHeight);assert.equal(await box(4).getByRole('button',{name:'Undo'}).count(),1);
 if(phone)assert.ok(await undo.evaluate(b=>{const r=b.getBoundingClientRect();return r.height>=44&&r.width>=44}),'a thumb fits');
 await press(undo);await box(4).locator('.rw-on').waitFor({state:'detached'});assert.equal(calls.at(-1).do,'undo');
 await press(box(4).locator('[data-n="1"] [data-rw-do=pick]'));await undo.waitFor();
 // Refused: the rows come back as they were, and it says why
 refuse='These rows changed meanwhile. Try again.';await press(box(4).locator('[data-rw-edit]'));await press(box(4).locator('[data-n="3"] [data-rw-do=remove]'));
 await page.getByText(refuse).first().waitFor();await shows(4,'3,1,2');refuse='';
 // Changed elsewhere (by voice, in Telegram): it changes here too, and the earlier place of the same rows is only a name
 lines[3].part.rows=lines[3].part.rows.filter(r=>r.n!==2);await shows(4,'3,1');
 lines.push(line({who:'machine',text:'Here they are again.',part:{...lines[3].part}}));await page.locator('.chat-result.earlier').first().waitFor();assert.equal(await box(4).count(),1);
 await context.close()}
 assert.deepEqual(errors,[])}
finally{await browser.close();server.close()}
console.log('ok');
