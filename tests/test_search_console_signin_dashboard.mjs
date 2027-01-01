import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
import {quiet,settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Google Search Console on a computer linked to an account: + Add, Analytics, Sign in with Google, whose page comes back by
// itself, then the sites; no address to paste anywhere. One signed in with the owner's own Google app gets the same from
// Reconnect, and keeps the own app's step only where there is no link. SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const at=new Date().toISOString(),LINK='https://signin.example/connect/start/x';
const card=more=>({id:'acme-search',service:'search_console',transport:'broker',group:'analytics',display_name:'Google Search Console',card_title:'',email:'sam@acme.example',boundary:'work:Acme',last_success:null,sync_activity:[],failures_24h:0,read_window:{},total:0,signals_24h:0,pending:0,connect_name:'search_console',signin:'search_console',picks:{label:'Sites',n:0},error:'search_console_site_required',failures:1,...more});
const own=card({transport:'gog-search',signin:undefined,card_title:'acme.example +1',last_success:at,total:84,picks:{label:'Sites',n:2},error:null,failures:0});
const sites={session:'s1',state:'running',label:'Google Search Console',source:'search_console',lines:[],question:{id:7,kind:'many',prompt:'Which sites do you want to follow?',default:'',button:['Follow {} site','Follow {} sites'],count:'Clicks, last 28 days',note:'',
 options:[{id:0,name:'acme.example',about:'Domain property, all its addresses',at:'',part_of:'',n:12480,on:true},{id:1,name:'garden.example',about:'URL prefix',at:'https://garden.example/',part_of:'',n:310,on:true}]}};
const pasted={session:'s2',state:'running',label:'Google Search Console',source:'search_console',lines:[],question:{id:1,kind:'ask',prompt:'The address Google sent you to',default:'',google:{url:'https://accounts.google.com/o/oauth2/auth?redirect_uri='+encodeURIComponent('http://127.0.0.1:23456/oauth2/callback')+'&state=abcdefghijklmnopqrstuvwxyz0123456789_-',email:'sam@acme.example',again:true,here:false,why:''}}};
let calls,connectors,linked,signin;
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/')){try{const body=await readFile(url.pathname.startsWith('/brand/logos/')?new URL('../dashboard/logos/'+url.pathname.slice(13),import.meta.url):brandFile(url.pathname));res.setHeader('Content-Type',url.pathname.endsWith('.svg')?'image/svg+xml':url.pathname.endsWith('.woff2')?'font/woff2':'image/png');res.end(body)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);calls.push([action,args]);
  const say=x=>res.end(JSON.stringify(x));
  if(action==='connect_sources')return say({saveable:true,manage_url:null,paired:linked,sources:[{name:'search_console',service:'search_console',label:'Google Search Console',group:'analytics',what:'How your sites do in Google Search.',connected:connectors.length,form:{ask:[]},...(linked?{signin:'search_console'}:{})}]});
  if(action==='connect_signin'){signin={state:'started'};return say({state:'started',url:LINK})}
  if(action==='connect_signin_state')return say(signin);
  if(action==='connect_start')return say(args.change?sites:pasted);
  if(action==='connect_poll')return say(calls.findLast(c=>c[0]==='connect_start')[1].change?sites:pasted);
 }
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const HERE=`http://127.0.0.1:${server.address().port}`,shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark'])for(const [width,height] of [[1440,900],[390,844]]){
  const phone=width<500;
  const open=async(cards,isLinked=true)=>{
   const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,isMobile:phone,hasTouch:phone,locale:'en-US',deviceScaleFactor:shots?2:1}),page=await context.newPage();
   await context.route('**/*',route=>{const host=new URL(route.request().url()).hostname;
    return host==='127.0.0.1'?route.continue():host==='signin.example'?route.fulfill({contentType:'text/html',body:'<title>Google</title>'}):route.abort()});
   page.on('pageerror',e=>errors.push(e.message));calls=[];connectors=cards;linked=isLinked;signin={state:'none'};
   await page.goto(HERE+'/#connections=analytics');
   const pane=page.locator('#connect-add');
   const shot=async name=>{assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
    if(shots){await page.mouse.move(3,height-3);await quiet(page);await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})}};
   return {context,page,pane,shot};
  };
  // Sign in with Google: a tab with our https link, and this page goes on by itself once it is in
  const signsIn=async({context,page,pane,shot},done,name)=>{
   const [tab]=await Promise.all([context.waitForEvent('page'),pane.getByRole('button',{name:'Sign in with Google'}).click()]);
   await tab.waitForURL(LINK);await tab.close();
   await pane.getByText('This updates by itself.').waitFor();if(name)await shot(name);
   assert.equal(await pane.locator('#connect-answer,[data-google="paste"]').count(),0,'nothing to paste');
   connectors=done;signin={state:'done',name:'sam@acme.example'}};

  { // new: under Analytics, one button, then the sites
   const at=await open([]),{context,page,pane,shot}=at;
   const tile=pane.locator('[data-connect-signin="search_console"]');await tile.waitFor();await shot('1-analytics');
   await tile.click();await pane.getByRole('button',{name:'Sign in with Google'}).waitFor();
   assert.doesNotMatch(await pane.innerText(),/own app|paste|localhost|127\.0/i);
   assert.equal(await page.evaluate(()=>connShown),'analytics');await shot('2-sign-in');
   await signsIn(at,[card()],'3-google-is-open');
   await pane.locator('[data-pk-go]').waitFor({timeout:15000});await shot('4-sites');
   assert.deepEqual(calls.filter(c=>c[0]==='connect_start').map(c=>[c[1].account,c[1].change]),[['acme-search',true]]);
   await context.close();
  }
  const reconnect=async({page})=>{const article=page.locator('article[data-conn="acme-search"]');await article.waitFor({state:'attached'});
   await page.evaluate(()=>cardShow('acme-search'));await article.locator('summary',{hasText:'Details'}).click();await article.getByRole('button',{name:'Reconnect'}).click()};
  { // signed in with the own Google app, linked: Reconnect is the same button, says which account, and asks no sites again
   const at=await open([own]),{context,page,pane,shot}=at;await reconnect(at);
   await pane.getByRole('button',{name:'Sign in with Google'}).waitFor();assert.match(await pane.innerText(),/sam@acme\.example/);await shot('5-reconnect');
   await signsIn(at,[{...own,transport:'broker',signin:'search_console'}]);
   await page.locator('#toast.show').getByText('Connected.').waitFor({timeout:15000});assert.equal(await pane.locator('.connect-signin').count(),0,'its card, nothing to close');await page.locator('article[data-conn="acme-search"] .conn-body').waitFor();
   assert.ok(!calls.some(c=>c[0]==='connect_start'),'the sites it follows stay');await context.close();
  }
  { // not linked: the own app's step, as before
   const at=await open([own],false),{context,pane}=at;await reconnect(at);
   await pane.locator('.connect-google').waitFor();
   await settled(()=>calls.some(c=>c[0]==='connect_start'&&c[1].account==='acme-search'),true,'its own step');
   assert.ok(!calls.some(c=>c[0]==='connect_signin'));await context.close();
  }
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('search console sign-in dashboard ok');
