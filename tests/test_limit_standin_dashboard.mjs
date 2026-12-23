import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Included AI standing in at a hosted Machine's usage limit, any time (state.model_pause `standin`, from
// model_pacing.standin_offer): where the account offers Included AI (GET /_machine/ai) and its month isn't used up, the
// limit banner asks in one line, with Use Included AI, which posts {source:'standin', until} once; then it says it is
// setting up, and once Included AI answers (`included`), until when it stands in. Not offered, used up, on Included AI
// or self-hosted: the limit banner as before. Over a first look halfway, in light and dark at 1440 and 390 wide.
// Made-up data only. SHOTS=<dir> for screenshots.
const dashboard=await dashboardPage(),shots=process.env.SHOTS;
const NOW=Date.parse('2026-11-03T12:00:00-05:00'),soon=(NOW/1000|0)+5*3600+1800;  // the reset: 5:30 PM in New York
let ai=null,pause=null,over=null,hosted=true;const posted=[];
const at=m=>new Date(NOW+m*6e4).toISOString();
const card={id:'c1',title:'Reply to Mila about the launch date',body:'Made-up message.',status:'pending',event_ids:[1],scope:'work',created_at:at(-20)};
const live=()=>({runs:[],queue:null,first_look:null,first_dig:{read:40,total:132,todos:1,goal:3,days:7,pace:6,unit:'message',names:['Mila'],first:{id:'c1',title:card.title}},
 first_eta:null,cards:{count:1,newest:at(-20)}});
const status=()=>({suggestions:[card],promises:[],connectors:[{id:'work',display_name:'Work mail',service:'gmail'}],suggestion_counts:{},decisions:[],analyses:[],
 deliveries:[],review_health:{},review_runs:[],reviews_on:true,review_live:live(),model_pause:pause,review_pause:null,included_over:over,
 ...(hosted?{manage_url:'https://account.example/setup',account_url:'https://account.example/account'}:{})});
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');let body='';for await(const c of req)body+=c;
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(/^\/brand\/[\w.-]+\.(webp|png)$/.test(url.pathname)){readFile(new URL('..'+(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname),import.meta.url))
  .then(b=>{res.setHeader('Content-Type','image/'+url.pathname.split('.').pop());res.end(b)},()=>{res.statusCode=404;res.end()});return}
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/status'){res.end(JSON.stringify(status()));return}
 if(url.pathname==='/api/reviews/live'){res.end(JSON.stringify(live()));return}
 if(url.pathname==='/_machine/ai'){if(!ai){res.statusCode=404;res.end('');return}
  if(req.method==='POST'){const b=JSON.parse(body);if(b.action!=='todo_ready')posted.push(b);ai=b.source==='over'?{...ai,over:{...ai.over,state:'back'}}:{...ai,standin:{until:b.until}}}
  res.end(JSON.stringify(ai));return}
 res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const view=(over={})=>({offered:true,source:'own',want:'own',used:0,cap:10,unit:'usd',resets_at:(NOW/1000|0)+20*86400,
 models:{main:'gpt-6-luna',drafts:'gpt-6.1-terra'},own:true,error:null,...over});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of shots?[[1440,900,'light'],[1440,900,'dark'],[390,844,'light'],[390,844,'dark']]:[[390,844,'dark']]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,isMobile:width<600,hasTouch:width<600,locale:'en-US',timezoneId:'America/New_York'}),page=await context.newPage();
  await context.clock.setFixedTime(NOW);
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const limit={window:'5h',until:soon,name:'ChatGPT',standin:true};
  ai=view();pause=limit;hosted=true;
  await page.goto('http://127.0.0.1:'+server.address().port+'/');await page.waitForFunction(()=>typeof renderLimitBanner==='function');
  await page.evaluate(()=>applyLocale({date_locale:'en-US',hour12:true}));
  const show=async(p,on=true)=>{pause=p;hosted=on;await page.evaluate(async()=>{if(typeof sti!=='undefined')Object.assign(sti,{v:null,at:0});await refresh()});
   // The line as it settles: its lazy part loaded, then its draw awaited (the account's view read)
   if(on&&(p?.standin||p?.included)){await page.waitForFunction(()=>typeof standinDraw==='function');
    await page.evaluate(async()=>{await standinDraw(document.querySelector('#limit-banner'),state.model_pause)})}
   if(p)await page.waitForFunction(()=>{const b=document.querySelector('#limit-banner');return !b.hidden&&b.getBoundingClientRect().height>0});
   return page.evaluate(()=>{const b=document.querySelector('#limit-banner');return {shown:!b.hidden&&b.getBoundingClientRect().height>0,text:b.textContent,
    wide:document.documentElement.scrollWidth>innerWidth,button:!!b.querySelector('[data-standin]')}})};
  const shot=async name=>{if(shots){await page.waitForFunction(()=>[...document.images].every(i=>i.complete));await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})}};
  // Offered: one line, one button
  let r=await show(limit);
  assert.equal(r.text,'Your ChatGPT limit is reached. Continue on Included AI until it resets?Use Included AI');
  assert.ok(r.shown&&r.button&&!r.wide,`${width}: the offer fits`);await shot('offer');
  // The tap: the owner's choice for this limit, posted once, with the reset it shows
  posted.length=0;await page.click('#limit-banner [data-standin]');
  await page.waitForFunction(()=>document.querySelector('#limit-banner').textContent.includes('Setting up Included AI…'));
  assert.deepEqual(posted,[{source:'standin',until:soon}]);await shot('setting-up');
  // Standing in (its fallback answers): until the reset, in the viewer's time
  r=await show({window:'limit',until:soon,name:'ChatGPT',fallback:true,included:true});
  assert.equal(r.text,'Using Included AI until your ChatGPT limit resets at 5:30 PM.');
  assert.ok(r.shown&&!r.wide&&!r.button);await shot('standin');
  r=await show({window:'limit',until:null,name:'Claude',fallback:true,included:true});
  assert.equal(r.text,'Using Included AI until your Claude limit resets.');
  // Not offered, used up, on Included AI already, or self-hosted: the limit as today
  const today=/^ChatGPT 5-hour limit reached\. Resets at 5:30 PM\. Nothing is lost/;
  ai=null;r=await show(limit);assert.match(r.text,today);assert.ok(!r.button);
  ai=view({used:9.96,used_up:true});r=await show(limit);assert.match(r.text,today);
  ai=view({source:'included',want:'included'});r=await show(limit);assert.match(r.text,today);
  ai=view();r=await show(limit,false);assert.match(r.text,today);assert.ok(!r.button);
  r=await show({window:'5h',until:soon,name:'ChatGPT'});assert.match(r.text,today);  // no offer from the Machine: none
  // Included AI used up, their own AI does the work until the month's reset: one line, one press that stops it
  const reset=NOW/1000+12*86400,takes=async(state,name='ChatGPT')=>{pause=null;over={until:reset,name};ai=view({source:'included',want:'included',resets_at:reset,over:{state,name}});
   await page.evaluate(async()=>{Object.assign(sti,{v:null,at:0});await refresh();await overDraw(document.querySelector('#limit-banner'))})};
  const line=()=>page.evaluate(()=>{const b=document.querySelector('#limit-banner');return b.hidden?'':b.textContent}),said='Included AI is used up until Nov 15. Your ChatGPT is doing the work until then.Stop using ChatGPT';
  await takes('on');assert.equal(await line(),said);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('over');
  posted.length=0;await page.click('#limit-banner [data-over-stop]');await page.waitForFunction(()=>document.querySelector('#limit-banner').textContent==='Switching to Included AI…');
  assert.deepEqual(posted,[{source:'over',on:false}]);
  await takes('on','your own AI');assert.equal(await line(),'Included AI is used up until Nov 15. Your own AI is doing the work until then.Stop using your own AI');
  await takes('ready');assert.equal(await line(),'');  // the account knows better than the last budget: nothing
  await takes('on');assert.equal(await line(),said);
  over=null;await page.evaluate(()=>refresh());assert.equal(await line(),'');  // Included AI is back
  await takes('on');r=await show(limit);assert.match(r.text,today);  // their own AI at its limit too: that comes first
  over=null;
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('limit stand-in dashboard ok');
}finally{await browser?.close();server.close()}
