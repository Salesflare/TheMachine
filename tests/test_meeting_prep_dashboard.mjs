import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A briefing before a meeting (machine/briefings/prep.py) is a normal to-do, only for reading (Done, Snooze): its title, two lines of its briefing with Show more,
// then every part with its label (Who, Organization, So far, what came out of earlier meetings (a line each, with its meeting), Open promises, Open questions, Decide or bring), a web source as a link. The meeting's own
// details link to it under To-do, and a tap opens its chat. Nothing is wider than the screen, at 1440 and 390, light
// and dark. MEETING_PREP_SHOT=<dir> writes the to-do and the meeting's details.
const dashboard=await dashboardPage();
const brand={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'};
const NOW=Date.parse('2026-11-09T09:00:00+01:00'),now=new Date(NOW).toISOString();
const ID='c'.repeat(16),TITLE='Prepare for the Globex pilot review';
// A line from the web carries its source link, shown by its site (Who, Organization)
const SOURCE='https://globex.example/about';
const NOTES='https://zoom.example/doc/1';
const PARTS=[['Who:','Sam Rivera, head of operations at Globex. Earlier ran pilots at Initech.'],
 ['Organization:',`Globex builds logistics software for mid-size retailers. ([globex.example](${SOURCE}))`,'Globex builds logistics software for mid-size retailers. (globex.example)'],
 ['So far:','On Nov 2 Sam asked whether the pilot can start in December; the plan was offered on Nov 5.'],
 ['Agreed earlier:',`\n• The pilot runs in two stores first ([Scope call, Oct 14](${NOTES}))\n• Weekly check-in on Mondays ([Oct 14](${NOTES}))`,
  '• The pilot runs in two stores first (Scope call, Oct 14)\n• Weekly check-in on Mondays (Oct 14)'],
 ['Changed since:','The start moved from January to December (Sam Rivera, Nov 2)'],
 ['Still open:','Sam Rivera to send the list of store managers (Oct 14)'],
 ['Open promises:','Promised Sam the pilot plan by Tuesday.'],['Open questions:','Who signs the order form on their side.'],
 ['Decide or bring:','The pilot plan; decide on the start date.']];
const card={id:ID,title:TITLE,body:PARTS.map(([k,v])=>`**${k}** ${v}`).join('\n\n'),status:'pending',scope:'work',created_at:now,event_ids:[41,43],
 source_line:'Source: calendar · Tue, Nov 10 (+1 more)',expires_at:'2026-11-10T09:00:00+00:00',origin:'review',briefing:true,practice:Date.parse('2026-11-10T09:00:00Z')};
// The to-do that covers the meeting instead: a normal one, with Practice as a link in its Details row, after Read result
const COVER={id:'d'.repeat(16),title:'Decide the pilot terms with Sam',body:'Sam asks who trains the store managers. The terms for the pilot are still open.',status:'pending',scope:'work',created_at:now,event_ids:[41,43],
 source_line:'Source: Gmail · Mon, Nov 9 (+1 more)',origin:'review',practice:card.practice};
let cards=[card],lang='en';
const meeting={id:41,account_id:'work',title:'Pilot review with Globex',start:'2026-11-10T09:00:00Z',end:'2026-11-10T10:00:00Z',all_day:false,location:'https://meet.google.com/abc-defg-hij',
 guests:1,with:[{name:'Sam Rivera',email:'sam@globex.example',node_id:'email:sam@globex.example'}],people:['Sam Rivera'],shared:null,url:null};
const notes={event_id:41,title:meeting.title,start:meeting.start,end:meeting.end,notes:null,transcript:null,zoom:null,google_meet:null,writing:null};
const errors=[],practice=[],talks=[];let live='';
const ASK='Your voice goes to Microsoft Azure, with what’s needed to answer you, such as to-dos and messages. We don’t keep the sound.',USED_UP='Talk’s minutes for this month are used up. There are new ones on the 1st. Until then you can use the microphone in a chat.',
 USED_UP_HERE='Talk’s minutes for this month are used up. There are new ones on the 1st.',TYPE='You can still practice by typing.';
const question='Can we launch in December without the list of managers?';
const server=createServer(async(req,res)=>{let data='';for await(const chunk of req)data+=chunk;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(brand[url.pathname]){res.setHeader('Content-Type',url.pathname.endsWith('.png')?'image/png':'font/woff2');res.end(await readFile(new URL('../'+brand[url.pathname],import.meta.url)));return}
 if(url.pathname==='/api/action'&&JSON.parse(data).action==='meeting_practice'){
  const {args}=JSON.parse(data);practice.push(args);
  res.end(JSON.stringify(args.finish?{answer:args.pairs.at(-1).answer,missed:'The list still has no deadline.',stronger:'Can we agree on a date for the list before we commit?',quote:'Sam Rivera to send the list of store managers'}:{question}));return}
 if(url.pathname==='/api/action'&&/^talk_/.test(JSON.parse(data).action)){const {action,args}=JSON.parse(data);talks.push([action,args]);
  if(live==='ask'&&action==='talk_start'&&!args.agreed){res.statusCode=400;res.end(JSON.stringify({error:ASK,field:'talk_consent'}));return}
  if(live==='gone'&&action==='talk_start'&&args.old){res.statusCode=400;res.end(JSON.stringify({error:'No OpenClaw here.'}));return}
  if(live==='gone'&&action==='talk_offer'){res.end(JSON.stringify({fallback:true,why:USED_UP}));return}
  if(action==='talk_end'&&args.closed){res.end(JSON.stringify({ok:true,why:USED_UP}));return}
  res.end(JSON.stringify(action==='talk_start'&&live&&!args.old?{id:'t2',gpt:true,begin:'Begin now, in English',limit:600}:action==='talk_offer'&&live==='down'&&args.id==='t2'?{fallback:true}:action==='talk_start'?{id:'t1',tools:[],instructions:'Fictional practice only',limit:600}:action==='talk_offer'?{sdp:'v=0 answer'}:{ok:true}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({talk_ready:true,suggestions:cards,locale:{locale:lang==='en'?'en-US':lang,language:lang,language_set:true,languages:{},clock:'auto',hour12:false},promises:[],connectors:[{id:'work',email:'owner@example.com',service:'calendar',status:'ok'}],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},fleet:{on:false,fleets:[]}}));return}
 const cat=/^\/i18n\/([\w-]+)\.json$/.exec(url.pathname);if(cat){res.end(await readFile(new URL(`../i18n/${cat[1]}.json`,import.meta.url)));return}
 if(url.pathname==='/api/meeting'){res.end(JSON.stringify({meeting}));return}
 if(url.pathname==='/api/meeting-notes'){res.end(JSON.stringify(notes));return}
 if(url.pathname==='/api/calendar'){res.end(JSON.stringify({meetings:[meeting],calendars:[]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end(url.pathname==='/api/events'?'[]':'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const shots=process.env.MEETING_PREP_SHOT;
const fits=page=>page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth);
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[1440,700],[390,844]])for(const scheme of ['light','dark']){const mobile=width<600;
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'Europe/Brussels',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.clock.install({time:NOW});
  // Talk live without a microphone or OpenAI: a silent stream, and a connection whose data channel the test speaks through
  await context.addInitScript(()=>{navigator.mediaDevices.getUserMedia=async()=>new AudioContext().createMediaStreamDestination().stream;
   window.RTCPeerConnection=class{addTrack(){}createDataChannel(){const dc={sent:[],readyState:'open',send:m=>dc.sent.push(JSON.parse(m)),close(){}};return window.practiceDc=dc}
    async createOffer(){return{sdp:'v=0 offer'}}async setLocalDescription(){}async setRemoteDescription(){window.practiceDc.up=true;setTimeout(()=>window.practiceDc.onopen())}iceGatheringState='complete';close(){}}});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  await page.goto(base);const todo=page.locator('#task-'+ID);await todo.locator('.body').waitFor();
  assert.equal(await todo.locator('h3').innerText(),TITLE);
  // Only for reading, like the Daily digest: its line in place of the To read chip, Done first but plain (nothing leads),
  // no Do it or Ask for changes; counted in To-dos as For you counts it
  assert.equal(await todo.locator('[data-practice]').count(),1);
  assert.equal(await todo.locator('.card-badges .chip',{hasText:/^(To read|Needs you)$/}).count(),0,'the line, not a chip');
  assert.equal(await todo.locator('.actions button[data-choice]').first().innerText(),'Done');
  assert.equal(await todo.locator('.actions button.primary').count(),0,'nothing to do, so no button leads');
  assert.equal(await todo.locator('[data-choice="accept"],[data-choice="change"]').count(),0,'nothing to do it with or change');
  assert.ok(await todo.locator('.actions [data-choice="snooze"]').first().isVisible(),'Snooze in sight');
  assert.equal(await page.locator('#badge-inbox').textContent(),'1','To-dos counts it, as For you does');
  // Short by default: the first lines, then Show more opens the whole briefing, each part with its label in bold
  const more=todo.locator('button.more[data-more]');assert.equal(await more.innerText(),'Show more');
  assert.ok(await todo.locator('.body.clamp').count(),'the briefing starts folded');
  await more.click();await todo.locator('.body:not(.clamp)').waitFor();
  const parts=await todo.locator('.body p').evaluateAll(ps=>ps.map(p=>[p.querySelector('strong')?.textContent||'',p.innerText.replace(/^[^:]*:\s*/,'')]));
  assert.deepEqual(parts,PARTS.map(([k,v,shown])=>[k,shown||v]));
  const source=todo.locator(`.body a[href="${SOURCE}"]`);
  assert.equal(await source.innerText(),'globex.example');
  assert.equal(await source.getAttribute('target'),'_blank');
  assert.equal(await todo.locator(`.body a[href="${NOTES}"]`).count(),2,'each line from notes links to them');
  const box=await todo.boundingBox();assert.ok(box.x>=0&&box.x+box.width<=width+1,'the to-do fits the screen');
  assert.ok(await fits(page),'no sideways scroll');
  if(shots){await todo.scrollIntoViewIfNeeded();await page.screenshot({path:`${shots}/todo-${width}x${height}-${scheme}.png`})}
  await todo.locator('[data-practice]').click();
  const d=page.locator('#practice[open]');
  await d.locator('textarea').fill('Get a launch date');
  await d.locator('[data-next]').click();await d.getByText(question).waitFor();
  assert.equal(practice.at(-1).goal,'Get a launch date');
  assert.ok(await d.locator('[data-mic]').isVisible());
  assert.ok(await d.evaluate(el=>el.scrollWidth<=el.clientWidth+1));
  if(shots)await page.screenshot({path:`${shots}/practice-${width}x${height}-${scheme}.png`});
  await d.locator('textarea').fill('Yes, send it.');
  await d.locator('[data-finish]').click();await d.getByText(/The list still/).waitFor();
  assert.deepEqual(practice.at(-1).pairs,[{question,answer:'Yes, send it.'}]);
  if(shots)await page.screenshot({path:`${shots}/feedback-${width}x${height}-${scheme}.png`});
  assert.equal(await d.getByText('Sam Rivera').count(),0,'no loose quote under the advice');
  // Once more, from the same goal, with nothing of the first round in it
  await d.getByRole('button',{name:'Practice again'}).click();assert.equal(await d.locator('textarea').inputValue(),'Get a launch date');
  await d.locator('[data-next]').click();await d.getByText(question).waitFor();assert.deepEqual(practice.at(-1).pairs,[]);
  await d.locator('[data-exit]').click();await page.locator('#practice').waitFor({state:'detached'});
  // By voice: Talk live plays the other side; its lines stay in this dialog, labeled, and only feedback goes back
  talks.length=0;await todo.locator('[data-practice]').click();
  await d.locator('textarea').fill('Get a launch date');
  if(shots)await page.screenshot({path:`${shots}/start-${width}x${height}-${scheme}.png`});
  await d.locator('[data-live]').click();await d.getByText('Live',{exact:true}).waitFor();
  const {client,...began}=talks[0][1];assert.match(client,/^[a-f0-9]{32}$/);assert.deepEqual([talks[0][0],began],['talk_start',{suggestion_id:ID,practice:true,goal:'Get a launch date',languages:['en-US']}]);
  assert.deepEqual((await page.evaluate(()=>practiceDc.sent)).map(m=>m.type),['session.update','response.create']);
  assert.deepEqual(await page.evaluate(()=>practiceDc.sent[0].session.tools),[]);
  const say=(type,transcript)=>page.evaluate(m=>practiceDc.onmessage({data:JSON.stringify(m)}),{type,transcript});
  await say('response.output_audio_transcript.done',question);
  await say('conversation.item.input_audio_transcription.completed','We start with two stores.');
  await d.getByText('You: We start with two stores.').waitFor();
  assert.equal(await d.getByText('Simulation: '+question).count(),1);
  assert.ok(await d.evaluate(el=>el.scrollWidth<=el.clientWidth+1));
  if(shots)await page.screenshot({path:`${shots}/live-${width}x${height}-${scheme}.png`});
  await d.locator('[data-next]').click();await d.getByText(/The list still/).waitFor();
  assert.deepEqual(practice.at(-1),{suggestion_id:ID,goal:'Get a launch date',pairs:[{question,answer:'We start with two stores.'}],finish:true});
  assert.deepEqual(talks.map(([a])=>a),['talk_start','talk_offer','talk_end'],'never talk_line: nothing is kept');
  await d.locator('[data-exit]').click();await page.locator('#practice').waitFor({state:'detached'});
  // On GPT-Live: the session is the service's, the voice is told to begin, and pieces of speech make the lines
  const voice=async()=>{talks.length=0;await todo.locator('[data-practice]').click();await d.locator('textarea').fill('Get a launch date');await d.locator('[data-live]').click();await d.getByText('Connecting…').or(d.getByText('Live',{exact:true})).waitFor()};
  live='up';await voice();await page.waitForFunction(()=>window.practiceDc?.onmessage&&!practiceDc.sent.length);
  const tell=e=>page.evaluate(m=>practiceDc.onmessage({data:JSON.stringify(m)}),e),piece=(who,delta)=>tell({type:`session.${who}_transcript.delta`,delta});
  await page.waitForFunction(()=>true);await tell({type:'session.started'});await d.getByText('Live',{exact:true}).waitFor();
  assert.deepEqual(await page.evaluate(()=>practiceDc.sent),[{type:'session.instructions.append',delegation_id:null,content:'Begin now, in English'}]);
  for(const [who,...said] of [['output','When do ','you ','open?'],['input','In ','May.'],['output','Why ','then?']])for(const x of said)await piece(who,x);
  for(const line of ['Simulation: When do you open?','You: In May.','Simulation: Why then?'])await d.getByText(line,{exact:true}).waitFor();
  if(shots)await page.screenshot({path:`${shots}/gpt-${width}x${height}-${scheme}.png`});
  await d.locator('[data-next]').click();await d.getByText(/The list still/).waitFor();
  assert.deepEqual(practice.at(-1).pairs,[{question:'When do you open?',answer:'In May.'}]);
  assert.equal(await page.evaluate(()=>practiceDc.sent.at(-1).type),'session.close');
  assert.deepEqual(talks.map(([a])=>a),['talk_start','talk_offer','talk_end']);
  await d.locator('[data-exit]').click();await page.locator('#practice').waitFor({state:'detached'});
  // A start that stays silent, also after a "hello?", is said within seconds, with a way to start over
  live='up';await page.evaluate(()=>{window.practiceDc=null});await voice();await page.waitForFunction(()=>window.practiceDc?.up);await tell({type:'session.started'});await d.getByText('Live',{exact:true}).waitFor();
  await page.clock.fastForward(4000);await piece('input','Hello?');await page.clock.fastForward(4000);assert.equal(await d.getByText('The simulation stayed silent.').count(),0);
  await page.clock.fastForward(2500);await d.getByText('The simulation stayed silent.').waitFor();assert.ok(await fits(page));assert.equal(await d.locator('button.primary').count(),1);
  if(shots)await page.screenshot({path:`${shots}/silent-${width}x${height}-${scheme}.png`});
  await page.evaluate(()=>{window.practiceDc=null});await d.getByRole('button',{name:'Try again'}).click();await page.waitForFunction(()=>window.practiceDc?.up);await tell({type:'session.started'});await piece('output','When do you open?');
  await page.clock.fastForward(20000);assert.equal(await d.getByText('Live',{exact:true}).count(),1,'once it spoke, a pause is the person thinking');
  const over=talks.length;await d.locator('[data-exit]').click();await page.locator('#practice').waitFor({state:'detached'});while(talks.length===over)await new Promise(r=>setTimeout(r,20));
  live='down';await voice();await d.getByText('Live',{exact:true}).waitFor();  // it couldn't start: the other voice, without a word about it
  assert.deepEqual(talks.map(([a,x])=>a+(x.old?' old':'')),['talk_start','talk_offer','talk_end','talk_start old','talk_offer']);
  await d.locator('[data-exit]').click();await page.locator('#practice').waitFor({state:'detached'});
  // On a hosted Machine: the question about Azure first, and nothing starts before the answer. Ended from there, it says why
  live='ask';talks.length=0;await todo.locator('[data-practice]').click();await d.locator('[data-live]').click();await d.getByText(ASK).waitFor();
  assert.ok(!talks.some(([a])=>a==='talk_offer'));assert.ok(await fits(page));assert.equal(await d.locator('[data-next]').count(),0);if(shots)await page.screenshot({path:`${shots}/ask-${width}x${height}-${scheme}.png`});
  await page.evaluate(()=>{window.practiceDc=null});await d.locator('[data-ok]').click();await page.waitForFunction(()=>window.practiceDc?.onmessage);await tell({type:'session.started'});await d.getByText('Live',{exact:true}).waitFor();
  assert.equal(talks.find(([a,x])=>a==='talk_start'&&x.agreed)?.[1].practice,true);
  // The month runs out after something was said: feedback stays open, and no word about typing
  // Both at once for a moment, as they do: each one's sentence stays whole, so the feedback is on the whole answer
  const line=(who,delta,start_ms,end_ms)=>tell({type:`session.${who}put_transcript.delta`,delta,start_ms,end_ms});
  await line('out','What about the list?',0,1500);await line('in','It is',2000,2400);await line('out','Fine,',2300,2600);await line('in',' ready.',2500,2900);await line('out',' go on.',2900,3300);
  await line('in','Now?',9000,9400);
  assert.deepEqual(await d.locator('p[translate=no]').allInnerTexts(),['Simulation: What about the list?','You: It is ready.','Simulation: Fine, go on.','You: Now?']);
  await tell({type:'session.closed'});await d.getByText(USED_UP_HERE,{exact:true}).waitFor();assert.ok(await d.locator('[data-next]').isEnabled());assert.equal(await d.locator('[data-type]').count(),0);
  await d.locator('[data-exit]').click();await page.locator('#practice').waitFor({state:'detached'});
  live='gone';await todo.locator('[data-practice]').click();await d.locator('textarea').fill('Agree on a date');await d.locator('[data-live]').click();await d.getByText(`${USED_UP_HERE} ${TYPE}`,{exact:true}).waitFor();
  assert.equal(await d.locator('[data-next]').count(),0);assert.ok(await fits(page));if(shots)await page.screenshot({path:`${shots}/none-${width}x${height}-${scheme}.png`});
  await d.locator('[data-type]').click();assert.equal(await d.locator('textarea').inputValue(),'Agree on a date');await d.getByRole('button',{name:'Start practice'}).waitFor();
  await d.locator('[data-exit]').click();await page.locator('#practice').waitFor({state:'detached'});live='';
  // The meeting's details link to its to-do; a tap opens that to-do's chat
  await page.evaluate(()=>openMeeting(41,''));await page.locator('#cal-view[open]').waitFor();
  const link=page.locator('#cal-v-rows [data-cal-todo]');
  assert.equal(await link.innerText(),TITLE);
  assert.equal(await link.evaluate(a=>a.closest('div').querySelector('dt').textContent),'To-do');
  assert.ok(await page.evaluate(()=>{const d=document.querySelector('#cal-view');return d.scrollWidth<=d.clientWidth+1}),'the details fit');
  if(shots){await page.waitForTimeout(150);await page.screenshot({path:`${shots}/meeting-${width}x${height}-${scheme}.png`})}
  await link.click();
  await page.waitForFunction(id=>location.hash==='#chat='+id,ID);
  assert.equal(await page.locator('#cal-view').evaluate(d=>d.open),false);
  await context.close()}
 cards=[COVER,{...COVER,id:'e'.repeat(16),title:'Send Kim the training plan',body:'Kim asks for the plan before the training call on Thursday.',event_ids:[44,45],practice:card.practice+2*864e5,status:'prepared',outcome:JSON.stringify({state:'needs_you',needs:'Which date do you want to offer?'})},
  {...COVER,id:'f'.repeat(16),practice:NOW-1},{...COVER,id:'a'.repeat(16),status:'completed',completed_at:now}];
 for(const [width,height] of [[1440,900],[390,844]])for(const scheme of ['light','dark']){
  const mobile=width<600,context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'Europe/Brussels',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.clock.install({time:NOW});const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  await page.goto(base);const todo=page.locator('#task-'+COVER.id);await todo.locator('.body').waitFor();
  assert.ok(await todo.locator('.actions button.primary').count(),'still its own to-do, with Do it');
  assert.deepEqual(await page.locator('[data-practice]').evaluateAll(x=>x.map(b=>b.dataset.practice[0])).then(x=>x.sort()),['d','e'],'none once the meeting began or it is done');
  assert.match(await page.locator('#task-'+'e'.repeat(16)).innerText(),/Which date do you want to offer\?/,'its own line stays');
  assert.ok(await fits(page));
  assert.equal(await page.locator('.status-line [data-practice]').count(),0,'a link in the Details row, no line of its own');
  assert.deepEqual(await page.locator('#task-'+'e'.repeat(16)+' .foot-links button').allInnerTexts(),['Read result','Practice this meeting']);
  const look=b=>b.evaluate(x=>{const c=getComputedStyle(x);return [c.color,c.fontSize,c.fontWeight,c.borderTopWidth,c.backgroundColor,c.minHeight,c.padding]});
  assert.deepEqual(await look(todo.locator('[data-practice]')),await look(page.locator('[data-result="read"]').first()),'looks as Read result does');
  if(shots)await page.screenshot({path:`${shots}/cover-${width}-${scheme}.png`});
  await todo.locator('[data-practice]').click();const d=page.locator('#practice[open]');await d.locator('[data-next]').click();
  await d.locator('textarea').fill('Yes, send it.');await d.locator('[data-next]').click();await d.getByText('of 3').waitFor();
  await d.locator('textarea').fill('We train them.');await d.locator('[data-finish]').click();
  await d.getByRole('button',{name:'Practice again'}).waitFor();assert.equal(await d.getByText('Sam Rivera').count(),0);
  if(shots)await page.screenshot({path:`${shots}/cover-feedback-${width}-${scheme}.png`});
  assert.equal(practice.at(-1).suggestion_id,COVER.id);await context.close()}
 // In every language the row's links stay whole, clear of Chat, and one that doesn't fit goes on a line of its own under Details
 for(lang of ['en','de','fr','es','it','nl','pt-BR','ru','ja','ko','zh-CN'])for(const width of [390,360]){
  const context=await browser.newContext({viewport:{width,height:844},isMobile:true,hasTouch:true,locale:'en-US',timezoneId:'Europe/Brussels',colorScheme:'dark'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.clock.install({time:NOW});const page=await context.newPage();page.on('pageerror',e=>errors.push(lang+': '+e.message));
  const word=JSON.parse(await readFile(new URL(`../i18n/${lang}.json`,import.meta.url),'utf8'))['Practice this meeting'];
  await page.goto(base);await page.locator('#task-'+COVER.id+' [data-practice]').getByText(word,{exact:true}).waitFor();await page.evaluate(()=>document.fonts.ready);
  for(const id of [COVER.id,'e'.repeat(16)]){
   const row=await page.locator('#task-'+id+' .card-foot').evaluate(f=>{const box=x=>{const r=x.getBoundingClientRect();return {left:r.left,right:r.right,top:r.top,bottom:r.bottom,h:r.height,line:parseFloat(getComputedStyle(x).lineHeight)||20,cut:x.scrollWidth>x.clientWidth+1,name:x.textContent}};
    return {links:[...f.querySelectorAll('.foot-row button')].map(box),chat:box(f.querySelector('.card-chat-link')),foot:box(f)}});
   const at=`${lang} ${width} ${JSON.stringify(row)}`,[first]=row.links;
   for(const [i,l] of row.links.entries()){assert.ok(l.h<first.h*1.6&&!l.cut,'on one line, whole: '+at);assert.ok(l.right<=row.chat.left-8||l.top>=row.chat.bottom,'clear of Chat: '+at);
    const p=row.links[i-1];if(p)assert.ok(Math.abs(l.top-p.top)<3&&l.left>=p.right+8||l.top>=p.bottom+4&&Math.abs(l.left-first.left)<2,'beside the one before, or under Details: '+at)}
   assert.ok(row.foot.bottom>=row.links.at(-1).bottom-1,'nothing hangs out of the row: '+at)}
  assert.ok(await fits(page),lang);
  if(shots&&width===390&&['de','ru'].includes(lang))await page.screenshot({path:`${shots}/cover-390-dark-${lang}.png`});
  await context.close()}
 lang='en';
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
