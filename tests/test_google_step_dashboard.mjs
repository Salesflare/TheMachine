import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
import {quiet,settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Google's page in a setup with the owner's own Google app (dashboard/connections-google.js): a phone's browser reads
// first that the page won't open, then pastes its address in one press; The Machine's app and a browser on the Machine's
// own computer show no paste step; closing Google's page, a dropped connection or a wrong address keep the setup open.
// SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const EMAIL='jules@moreaudesign.example',STATE='abcdefghijklmnopqrstuvwxyz0123456789_-',BACK='http://127.0.0.1:23456/oauth2/callback';
const LINK='https://accounts.google.com/o/oauth2/auth?'+new URLSearchParams({client_id:'x',redirect_uri:BACK,state:STATE});
const run=(id,more={})=>({session:'s1',state:'running',label:'Google Search Console',source:'search_console',lines:[],question:{id,kind:'ask',prompt:'The address Google sent you to',default:'',
 google:{url:LINK,email:EMAIL,again:false,here:false,why:'',...more}}});
let now,answers,polls,drop,stores={};
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname.startsWith('/brand/')){try{const body=await readFile(url.pathname.startsWith('/brand/logos/')?new URL('../dashboard/logos/'+url.pathname.slice(13),import.meta.url):brandFile(url.pathname));res.setHeader('Content-Type',url.pathname.endsWith('.svg')?'image/svg+xml':url.pathname.endsWith('.woff2')?'font/woff2':'image/png');res.end(body)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],...stores}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);
  if(drop&&/^connect_(poll|answer)$/.test(action)){drop--;req.socket.destroy();return}
  if(action==='connect_poll')polls++;
  if(action==='connect_answer'){answers.push(args.value);const next=args.value.startsWith('http://127.0.0.1:')?{...run(0),question:null}:run(args.question+1,{...now.question.google,why:'address'});now=next;res.end(JSON.stringify(now));return}
  if(action==='connect_cancel')now={};  // as the Machine: nothing is running then
  if(/^connect_(running|poll)$/.test(action)){res.end(JSON.stringify(now));return}
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:null,paired:false,sources:[{name:'search_console',service:'search_console',label:'Google Search Console',group:'analytics',form:{ask:[]}}]}));return}
 }
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const port=server.address().port,HERE=`http://127.0.0.1:${port}`,AWAY=`http://machine.localhost:${port}`;  // another name: not this computer, still a page that may read the clipboard
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--host-resolver-rules=MAP machine.localhost 127.0.0.1']});
 for(const scheme of ['light','dark'])for(const [width,height] of [[1440,900],[390,844]]){
  const open=async(at,first,app)=>{
   const phone=width<500,context=await browser.newContext({viewport:{width,height},colorScheme:scheme,isMobile:phone,hasTouch:phone,deviceScaleFactor:shots?2:1}),page=await context.newPage();
   // as in the app: an address elsewhere leaves for the browser, and the page stays
   if(app)await context.addInitScript(([name,flags])=>{window[name]=flags;window.went=[];navigation.addEventListener('navigate',e=>{if(!e.destination.url.startsWith(location.origin)){went.push(e.destination.url);e.preventDefault()}})},app);
   await context.route('**/*',route=>{const u=new URL(route.request().url());if(['127.0.0.1','machine.localhost'].includes(u.hostname))return route.continue();
    return route.fulfill({contentType:'text/html',body:'<title>Google</title>'})});
   page.on('pageerror',e=>errors.push(e.message));
   now=first;answers=[];polls=0;drop=0;
   await page.goto(at+'/#connections');
   const pane=page.locator('#connect-add');await pane.locator('.connect-google').waitFor();
   const text=async()=>(await pane.innerText()).replace(/\s+/g,' ');
   const shot=async name=>{if(!shots)return;await page.mouse.move(3,height-3);await quiet(page);await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`});
    const at=await pane.evaluate(el=>[...el.querySelectorAll('h3,.alert,.connect-google p,.connect-google li>span,.connect-google label,.connect-google input,.connect-google button,.connect-google a,[data-connect-stop]')].map(e=>{const r=e.getBoundingClientRect();return [e.tagName+' '+e.textContent.trim().slice(0,22),...[r.left,r.right,r.top,r.bottom].map(x=>Math.round(x*10)/10)]}));
    console.log(name,width,scheme,JSON.stringify(at))};
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
   return {context,page,pane,text,shot};
  };

  { // a browser elsewhere: what will happen is said before Google opens; then one press pastes
   const {context,page,pane,text,shot}=await open(AWAY,run(2));
   await context.grantPermissions(['clipboard-read','clipboard-write'],{origin:AWAY});
   assert.match(await text(),/Sign in as jules@moreaudesign\.example and allow read-only access\. Your browser then shows a page that doesn’t open\. That’s right\. Open Google ↗ Copy that page’s address, come back here and paste it\./);
   await shot('1-before');
   const [google]=await Promise.all([context.waitForEvent('page'),pane.locator('[data-google="open"]').click()]);
   await google.waitForURL(LINK);await google.close();
   await pane.getByText('Open Google again').waitFor();
   await shot('2-back');
   await page.evaluate(()=>navigator.clipboard.writeText('a note'));
   await pane.locator('[data-google="paste"]').click();
   await pane.getByText('That isn’t the address of that page.').waitFor();
   await shot('3-wrong');
   drop=1;  // the phone was away: its connection is back a moment later
   await page.evaluate(v=>navigator.clipboard.writeText(v),`${BACK}?state=${STATE}&code=c`);
   await pane.locator('[data-google="paste"]').click();
   await pane.getByText('Working…').waitFor({timeout:15000});
   assert.deepEqual(answers,['a note',`${BACK}?state=${STATE}&code=c`]);
   await context.close();
  }
  { // another browser, where The Machine's app is to be had: the app first, the address behind a link
   stores={phone_app_store:{ios:'https://apps.example/ios',android:'https://apps.example/android',phones:1},desktop_app:{on:'linux',get:'https://apps.example/desktop'}};
   const {context,page,pane,text,shot}=await open(AWAY,run(2),['wentTo',true]),phone=width<500;
   const first=pane.getByRole('button',{name:'Open in The Machine’s app'});await first.waitFor();
   assert.match(await text(),/allow read-only access\. In The Machine’s app this goes on by itself\. Open in The Machine’s app Get the app ↗ ?Paste an address instead/);
   assert.equal(await pane.locator('#connect-answer').count(),0);assert.equal(await pane.locator('.connect-google .primary').count(),1);
   assert.equal(await pane.getByRole('link',{name:'Get the app'}).getAttribute('href'),'https://apps.example/'+(phone?'android':'desktop'));
   await shot('9-hand');await first.click();await pane.getByText('Go on in the app.').waitFor();
   assert.deepEqual(await page.evaluate(()=>went),[phone?'computer.themachine.app://connected?h=connect%3Dsearch_console':'computer.themachine.desktop://open?connect=search_console']);
   assert.deepEqual(answers,[]);await shot('10-hand-sent');
   now={...run(0),question:null};await pane.getByText('Working…').waitFor({timeout:15000});  // answered in the app: this page follows
   await context.close();
   { // the app doesn't open, or they come back from it without a sign-in: this page goes on by itself
    const {context,page,pane,shot}=await open(AWAY,run(2),['wentTo',true]),app=pane.getByRole('button',{name:'Open in The Machine’s app'});
    await app.click();await pane.getByText('The app didn’t open. You can sign in here.').waitFor();await pane.locator('#connect-answer').waitFor();
    assert.match(await pane.locator('[data-google="open"]').innerText(),/^Open Google ↗/);assert.equal(await app.count(),0);assert.equal(await pane.getByRole('link',{name:'Get the app'}).count(),1);await shot('11-did-not-open');
    await context.close();
    const back=await open(AWAY,run(2),['wentTo',true]);await back.page.evaluate(()=>{window.away=true;window.looks=0;const has=document.hasFocus.bind(document);document.hasFocus=()=>{looks++;return !window.away&&has()}});
    await back.pane.getByRole('button',{name:'Open in The Machine’s app'}).click();await back.page.evaluate(()=>{looks=0});await back.page.waitForFunction(()=>looks>7);  // it looked every half second whether they are back
    assert.equal(await back.pane.locator('#connect-answer').count(),0);
    await back.page.evaluate(()=>{window.away=false});await back.pane.getByText('Not signed in yet. You can also do it here.').waitFor();await back.pane.locator('#connect-answer').waitFor();await back.shot('12-came-back');await back.context.close();
    if(phone){stores.phone_app_store.phones=0;const none=await open(AWAY,run(2));await none.pane.locator('#connect-answer').waitFor();assert.equal(await none.pane.getByRole('button',{name:'Open in The Machine’s app'}).count(),1);await none.shot('13-steps-first');await none.context.close();stores.phone_app_store.phones=1}
   }
   const other=await open(AWAY,run(2));  // no app here: the address, and a wrong one keeps that way open
   await other.pane.getByRole('button',{name:'Paste an address instead'}).click();await other.pane.locator('#connect-answer').fill('a note');await other.pane.locator('#connect-answer').press('Enter');
   await other.pane.getByText('That isn’t the address of that page.').waitFor();assert.equal(await other.pane.locator('#connect-answer').count(),1);
   await other.context.close();
   stores={};
  }
  { // a poll lost while the phone was on Google's page doesn't end the setup
   const {context,page,pane}=await open(AWAY,run(2));
   drop=1;const before=polls;
   await settled(()=>!drop&&polls>=before+2,true,'it asks again after a lost poll');
   assert.equal(drop,0);assert.equal(await pane.locator('.connect-google').count(),1);assert.equal(await pane.locator('.alert').count(),0);
   await context.close();
  }
  { // no clipboard to read: the field and Continue; pasting sends it by itself
   const {context,page,pane}=await open(AWAY,run(2));
   await page.evaluate(()=>{navigator.clipboard.readText=()=>Promise.reject(new Error('no'))});
   await pane.locator('[data-google="paste"]').click();
   await pane.getByRole('button',{name:'Continue'}).waitFor();
   await pane.locator('#connect-answer').fill(`${BACK}?state=${STATE}&code=c`);await pane.getByRole('button',{name:'Continue'}).click();
   await pane.getByText('Working…').waitFor();assert.equal(answers.length,1);
   await context.close();
  }
  for(const app of ['machinePhone','machineDesktop']){ // The Machine's app hears it: no paste step at all
   const {context,page,pane,text,shot}=await open(AWAY,run(2),[app,{signIn:true,googleSignIn:true}]);
   assert.match(await text(),/allow read-only access\. This goes on by itself once you’re in\. Open Google ↗/);
   const none=async()=>{assert.equal(await pane.locator('#connect-answer').count(),0);assert.doesNotMatch(await text(),/paste|copy/i)};
   await none();if(app==='machinePhone')await shot('4-app');
   await pane.locator('[data-google="open"]').click();await pane.getByText('Waiting for Google…').waitFor();await none();
   assert.deepEqual(await page.evaluate(()=>went),[LINK]);
   if(app==='machinePhone')await shot('5-app-waiting');
   await page.evaluate(()=>dispatchEvent(new CustomEvent('machinegoogle',{detail:''})));  // closed there
   await pane.getByText('Google’s page was closed. Open it again to go on.').waitFor();await none();assert.deepEqual(answers,[]);
   if(app==='machinePhone')await shot('6-app-closed');
   await page.evaluate(q=>dispatchEvent(new CustomEvent('machinegoogle',{detail:q})),`state=${STATE}&code=c`);
   await pane.getByText('Working…').waitFor();
   assert.deepEqual(answers,[`${BACK}?state=${STATE}&code=c`]);
   await context.close();
  }
  { // the app no longer listens (too late), or never could (its port taken): Google again, or the address
   const {context,page,pane,text,shot}=await open(AWAY,run(2),['machinePhone',{signIn:true,googleSignIn:true}]);
   await pane.locator('[data-google="open"]').click();await pane.getByText('Waiting for Google…').waitFor();
   await page.evaluate(()=>dispatchEvent(new CustomEvent('machinegoogle',{detail:null})));
   await pane.getByText('Nothing comes back? Paste the address').waitFor();assert.doesNotMatch(await text(),/Waiting for Google/);
   assert.equal(await pane.locator('[data-google="open"].primary').innerText(),'Open Google again ↗');await shot('8-app-gone');
   await pane.locator('[data-google="open"]').click();await pane.getByText('Waiting for Google…').waitFor();  // again: it listens again
   assert.equal(await pane.getByText('Paste the address').count(),0);
   await page.evaluate(()=>dispatchEvent(new CustomEvent('machinegoogle',{detail:null})));
   await pane.locator('[data-google="field"]').click();await pane.locator('#connect-answer').fill(`${BACK}?state=${STATE}&code=c`);await pane.locator('#connect-answer').press('Enter');
   await pane.getByText('Working…').waitFor();assert.deepEqual(answers,[`${BACK}?state=${STATE}&code=c`]);
   await context.close();
  }
  { // Cancel: the app hears it, so it stops listening; without Google opened there is nothing to stop
   for(const opened of [false,true]){
    const {context,page,pane}=await open(AWAY,run(2),['machineDesktop',{signIn:true,googleSignIn:true}]);
    if(opened){await pane.locator('[data-google="open"]').click();await pane.getByText('Waiting for Google…').waitFor()}
    await pane.locator('[data-connect-stop]').click();await pane.locator('.connect-google').waitFor({state:'detached'});
    assert.deepEqual(await page.evaluate(()=>went),opened?[LINK,'computer.themachine.app://sign-in-stopped']:[]);await context.close();
   }
  }
  { // an app from before this one can't hear Google: it pastes
   const {context,pane}=await open(AWAY,run(2),['machinePhone',{signIn:true}]);
   assert.equal(await pane.locator('#connect-answer').count(),1);await context.close();
  }
  { // the Machine's own computer: by itself, with the address as a way out
   const {context,pane,text,shot}=await open(HERE,run(2,{here:true}));
   assert.match(await text(),/This goes on by itself once you’re in\./);assert.equal(await pane.locator('#connect-answer').count(),0);
   const [google]=await Promise.all([context.waitForEvent('page'),pane.locator('[data-google="open"]').click()]);await google.close();
   await pane.getByText('Waiting for Google…').waitFor();await shot('7-here');
   await pane.locator('[data-google="field"]').click();await pane.locator('#connect-answer').waitFor();
   await context.close();
  }
  for(const [at,more] of [[AWAY,{home:true}],[HERE,{here:true}]]){ // another service's page (Trakkr) comes back by itself: never an address to paste
   const {context,pane,text}=await open(at,run(2,{name:'Example',...more}));
   assert.match(await text(),/Example’s page\. This goes on by itself once you’re in\./);
   const [other]=await Promise.all([context.waitForEvent('page'),pane.locator('[data-google="open"]').click()]);await other.close();
   await pane.getByText('Waiting for Example…').waitFor();assert.doesNotMatch(await text(),/paste|copy/i);assert.equal(await pane.locator('input').count(),0);
   await context.close();
  }
  { // listening there means nothing to a browser on another device
   const {context,pane}=await open(AWAY,run(2,{here:true}));
   assert.equal(await pane.locator('#connect-answer').count(),1);await context.close();
  }
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
