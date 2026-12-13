import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdirSync,writeFileSync} from 'node:fs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Stay in touch's card (dashboard/routines-page.js rtTouch): after the suggested people, Someone else opens the Graph's
// own search in the card (pickerFind, as a new to-do's Person). Only people the server lets in show (never Work, a
// colleague, a teammate's, someone only seen, an organization, or someone already in it); a pick adds them like a
// suggested one. Enter adds the top one (also when typed before the results came), Esc closes. On a phone the field and
// its results stay above the keyboard. Run with SHOTS=<dir> for screenshots. Made-up people only.
const dashboard=await dashboardPage();
const now=new Date().toISOString(),ID='d7'.repeat(16);
let touch,adds,looks,slow=0;
const reset=()=>{touch={people:[{id:'wa:1',name:'Sam Rivera'}],suggested:[{id:'wa:2',name:'Kim Park'},{id:'wa:3',name:'Ann Lee'}]};adds=[];looks=[]};
const routine=()=>({id:ID,name:'Stay in touch',template:'touch',instructions:'Stay in touch',rule:{unit:'week',n:1},anchor:'2026-11-13',at:'09:00',state:'on',next_due:'2026-11-13',
 runs:[{id:'r1',state:'nothing',started_at:now,why:'Nothing specific to say to anyone today'}],touch});
const FOUND=[{id:'wa:1',kind:'person',name:'Sam Rivera',ids:['sam@mail.example'],side:'personal'},  // already in it
 {id:'wa:7',kind:'person',name:'Robin Vale',ids:['robin@mail.example'],side:'personal'},
 {id:'wa:8',kind:'person',name:'Rob Work',ids:['rob@firm.example'],side:'work'},
 {id:'wa:9',kind:'person',name:'Roz Desk',ids:['roz@firm.example'],colleague:true},
 {id:'wa:10',kind:'person',name:'Roy Team',ids:['roy@team.example'],owner:'u_team'},
 {id:'wa:11',kind:'person',name:'Rory Cc',ids:['rory@list.example'],seen_only:true},
 {id:'org:1',kind:'org',name:'Robinson Ltd',domain:'robinson.example'},
 {id:'wa:12',kind:'person',name:'Rosa Lind',ids:['+15550112']},
 {id:'wa:13',kind:'person',name:'Rowan Moor',ids:['rowan@mail.example'],side:'personal'}];
const state=()=>({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:true,fleets:[]},
 locale:{locale:'en-BE',region:'BE',language:'en',language_set:true,clock:'auto',hour12:false,auto_hour12:false,date_locale:'en-BE',languages:{en:'English'},saveable:true}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/routines'){res.end(JSON.stringify({routines:[routine()],suggested:[],trying:[]}));return}
 if(url.pathname==='/api/graph'&&url.searchParams.get('q')){const q=url.searchParams.get('q').toLowerCase();looks.push(q);if(slow)await new Promise(r=>setTimeout(r,slow));
  res.end(JSON.stringify({found:FOUND.filter(n=>n.name.toLowerCase().includes(q)),next:null}));return}
 if(url.pathname==='/api/action'){const {action,args}=JSON.parse(body||'{}');if(action==='touch_people'&&args.add){adds.push(args.add);const n=FOUND.find(x=>x.id===args.add)||touch.suggested.find(x=>x.id===args.add);
   touch={people:[...touch.people,{id:n.id,name:n.name}],suggested:touch.suggested.filter(x=>x.id!==n.id)}}res.end(JSON.stringify({saved:true,touch}));return}
 if(url.pathname.startsWith('/i18n/')){res.end('{}');return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const shots=process.env.SHOTS;if(shots)mkdirSync(shots,{recursive:true});
const errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const open=async(width,height,scheme,scale=1)=>{reset();const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-BE',deviceScaleFactor:scale,hasTouch:width<600,isMobile:width<600});
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port+'/#routines');await page.locator(`[data-rt="${ID}"] .rt-touch`).waitFor();return {context,page}};
const names=page=>page.locator('#rt-touch-hits [data-hit] span').allTextContents();
try{
 for(const [width,height] of [[1440,900],[390,844]])for(const scheme of ['light','dark']){const at=`${width} ${scheme}`;
  const {context,page}=await open(width,height,scheme,shots?3:1),card=page.locator(`[data-rt="${ID}"]`);
  // Someone else comes after the suggested people, on their line, as one of them
  const line=card.locator('.rt-touch-line').nth(1),chips=line.locator('.rt-chip-add');
  assert.deepEqual(await chips.allTextContents(),['+Kim Park','+Ann Lee','+Someone else'],`${at}: Someone else after the suggested`);
  const find=line.locator('[data-touch-find]');assert.equal(await find.getAttribute('aria-expanded'),'false');
  const box=async l=>l.evaluate(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return {h:r.height,mid:r.top+r.height/2,dash:s.borderTopStyle,font:s.fontSize,color:s.color}});
  const ref=await box(chips.nth(1)),mine=await box(find),row=mine.mid-ref.mid;  // on their line, or wrapped onto the next one (a phone)
  assert.ok(Math.abs(ref.h-mine.h)<0.5&&(Math.abs(row)<0.5||Math.abs(row-ref.h-6)<0.5),`${at}: the same height and center line as the suggested (${JSON.stringify([ref,mine])})`);
  assert.deepEqual([mine.dash,mine.font,mine.color],[ref.dash,ref.font,ref.color],`${at}: drawn as the suggested`);
  if(shots){await card.locator('.rt-touch').screenshot({path:`${shots}/touch-${width}-${scheme}-closed.png`});  // and where each chip is in it, for an ink check
   writeFileSync(`${shots}/touch-${width}-${scheme}-chips.json`,JSON.stringify(await card.locator('.rt-touch').evaluate(t=>{const o=t.getBoundingClientRect();
    return [...t.querySelectorAll('.rt-chip-add')].map(c=>{const r=c.getBoundingClientRect();return {name:c.textContent,x:r.left-o.left,y:r.top-o.top,w:r.width,h:r.height}})})))}
  // Opened: the field, focused; under two letters nothing is asked
  await find.click();const input=card.locator('#rt-touch-find input');await input.waitFor();
  assert.equal(await page.evaluate(()=>document.activeElement?.name),'who',`${at}: the field has the focus`);assert.equal(await find.getAttribute('aria-expanded'),'true');
  await input.pressSequentially('r');await input.pressSequentially('o');await page.locator('#rt-touch-hits [data-hit]').first().waitFor();
  assert.deepEqual(looks,['ro'],`${at}: one letter asks nothing`);
  assert.deepEqual(await names(page),['Robin Vale','Rosa Lind','Rowan Moor'],`${at}: only people outside work, not in it yet, no organizations`);
  assert.deepEqual(await page.locator('#rt-touch-hits [data-hit] small').allTextContents(),['robin@mail.example','+15550112','rowan@mail.example'],`${at}: each with their address, as the Person picker`);
  if(width<600){  // the keyboard takes the lower half: the field and its results move into what is left
   // nothing over them either (the top bar): what is drawn at the field's top and the last result's bottom is theirs
   const look=()=>{const e=document.querySelector('#rt-touch-find'),b=e.getBoundingClientRect(),v=visualViewport,x=b.left+b.width/2,mine=y=>e.contains(document.elementFromPoint(x,y));
    return {top:b.top-v.offsetTop,bottom:b.bottom-v.offsetTop,h:v.height,shown:mine(b.top+2)&&mine(b.bottom-2)}};
   await page.setViewportSize({width,height:420});
   const shown=await page.waitForFunction(()=>{const e=document.querySelector('#rt-touch-find'),b=e.getBoundingClientRect(),v=visualViewport,x=b.left+b.width/2,mine=y=>e.contains(document.elementFromPoint(x,y));
    return v.height<=420&&b.top>=v.offsetTop&&b.bottom<=v.offsetTop+v.height+0.5&&mine(b.top+2)&&mine(b.bottom-2)},null,{timeout:5000}).then(()=>true,()=>false);
   assert.ok(shown,`${at}: the field and its results stay in view above the keyboard (${JSON.stringify(await page.evaluate(look))})`)}
  if(shots)await (width<600?page:card).screenshot({path:`${shots}/touch-${width}-${scheme}-search${width<600?'-keyboard':''}.png`});
  if(width<600)await page.setViewportSize({width,height});
  // Esc closes, back on Someone else
  await input.press('Escape');assert.equal(await card.locator('#rt-touch-find').count(),0,`${at}: Esc closes`);
  assert.equal(await page.evaluate(()=>document.activeElement?.dataset.touchFind),'',`${at}: the focus is back on Someone else`);
  assert.equal(await page.locator(`[data-rt="${ID}"]`).count(),1,`${at}: Esc leaves the page where it was`);
  // Enter adds the top one, as a suggested one is added
  await find.click();await input.fill('ro');await page.locator('#rt-touch-hits [data-hit]').first().waitFor();await input.press('Enter');
  await card.locator('.rt-touch-line').first().getByText('Robin Vale').waitFor();
  assert.deepEqual(adds,['wa:7'],`${at}: Enter adds the top one`);assert.equal(await card.locator('#rt-touch-find').count(),0,`${at}: and closes the search`);
  assert.deepEqual(await card.locator('.rt-touch-line').first().locator('.rt-chip').allInnerTexts().then(x=>x.map(s=>s.replace(/×/,'').trim())),['Sam Rivera','Robin Vale']);
  if(shots)await card.locator('.rt-touch').screenshot({path:`${shots}/touch-${width}-${scheme}-added.png`});
  // Enter typed before the results came: the top one once they do; nobody found says so
  slow=400;await find.click();await input.fill('rosa');await input.press('Enter');await card.locator('.rt-touch-line').first().getByText('Rosa Lind').waitFor();slow=0;
  assert.deepEqual(adds,['wa:7','wa:12'],`${at}: Enter before the results adds the top one when they come`);
  await find.click();await input.fill('zz');await page.locator('#rt-touch-hits .nc-read').waitFor();assert.equal(await page.locator('#rt-touch-hits').innerText(),'No one outside work by that name');
  await input.press('Enter');
  // Someone already in it isn't offered again; a tap on a row adds them too
  await input.fill('ro');await page.locator('#rt-touch-hits [data-hit]').first().waitFor();assert.deepEqual(await names(page),['Rowan Moor'],`${at}: those in it aren't offered`);
  assert.equal(adds.length,2,`${at}: Enter with nobody found added nobody`);
  await page.locator('#rt-touch-hits [data-hit="0"]').click();await card.locator('.rt-touch-line').first().getByText('Rowan Moor').waitFor();
  assert.deepEqual(adds,['wa:7','wa:12','wa:13'],`${at}: a tap adds them`);
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('routines Stay in touch: Someone else searches the Graph outside work, Enter and Esc, at 1440 and 390, light and dark');
}finally{await browser.close();server.close()}
