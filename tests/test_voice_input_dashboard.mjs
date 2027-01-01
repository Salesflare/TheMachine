import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Voice input (machine/voice/voice_input.py): the mic in the to-do chat's box, New to-do and Help. Tap to talk and tap Done, or hold
// it; the recording bar shows Cancel, the clock and Done; the clip goes to the Machine as 16 kHz mono WAV; the text
// lands in the box and nothing is sent. The first time, the Machine gets its engine ready while the page waits. The
// browser's microphone and MediaRecorder are stand-ins here (window.__mic decides what the microphone does), so the
// test never needs a real one; the Machine's answers are the fixture server's.
const dashboard=await dashboardPage();
const now=new Date().toISOString(),id='c1c1c1c1c1c1c1c1';
const cards=[{id,title:'Reply to Lotte about the paint order',body:'Lotte asked when the order can be picked up.',status:'prepared',scope:'personal',created_at:now,event_ids:[1]}];
const state=()=>({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const PARTS=['Tell her Thursday after two works,','and that the paint is in.','Ask if she wants it delivered.'];let partFails=0;
const actions=[],fetched=[];let azure='',talkNo=null,local={state:'ready'},hold=null,down=false,demo=false,engine='local',said='Tell her Thursday after two works.';
// As voice_view: on Automatic without OpenAI, a tap uses the browser's own speech recognition until this Machine is ready
const voiceView=()=>({engine,model:'small',language:'',local,openai:false,...(azure==='asks'?{ask:'What you say goes to Microsoft Azure to be turned into text. We don’t keep the sound.'}:{}),...(azure?{azure:{agreed:azure==='yes'||azure==='none',left:azure==='none'?0:17940,minutes:300}}:{}),
 in_use:azure==='yes'?'azure':'local',use:azure==='yes'?'azure':local.state==='ready'?'local':engine==='auto'?'browser':'wait',
 talk_voice:'cedar',max_seconds:120,languages:['de','en','es','fr','it','nl','pt'],models:['small','base'],talk:talkNo||{ready:true,limit:600,warn:540}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(down&&url.pathname.startsWith('/api/')){res.statusCode=502;res.setHeader('Content-Type','text/html');res.end('<h1>502</h1>');return}  // the Machine can't be reached (its proxy answers)
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body);if(r.action!=='todo_ready')actions.push({...r,upload:req.headers['x-upload']||''});
  if(demo&&r.action.startsWith('voice_')){res.end(JSON.stringify({ok:true,demo:true}));return}  // the site's demo answers what it doesn't know so
  if(r.action==='voice_status'){res.end(JSON.stringify(voiceView()));return}
  if(r.action==='voice_agree'){azure=r.args.yes?'yes':'no';if(!r.args.yes)engine='local';res.end(JSON.stringify(voiceView()));return}
  if(r.action==='voice_prepare'){if(local.state!=='ready')local={state:'preparing',step:'packages',done:0,total:0};res.end(JSON.stringify(voiceView()));return}
  // As before the fix on the Machine: a saved change answered without Talk live's part (the page keeps what it had)
  if(r.action==='voice_prefs'){const {talk,...v}=voiceView();res.end(JSON.stringify({...v,...r.args}));return}
  if(r.action==='voice_transcribe'){
   if(r.args.part){if(r.args.part===partFails){res.statusCode=400;res.end(JSON.stringify({error:'Voice didn’t answer. Try again.'}));return}
    res.end(JSON.stringify({text:PARTS[r.args.part-1]||'and more',language:'en'}));return}
   if(hold)await hold;
   if(local.state!=='ready'){res.end(JSON.stringify({pending:true,voice:voiceView()}));return}
   res.end(JSON.stringify({text:said,language:'en'}));return}
  res.end(JSON.stringify(r.action==='card_chat'?{session:true,status:'done',active:false,cursor:'k',items:[{kind:'reply',text:'Lotte asked when the order can be picked up. Want me to answer her?',at:Date.now()-60000}]}:{}));return}
 // brand/avatar.png is the app icon, as assistant.py serves it
 if(/^\/brand\/voices\/[a-z]+\.mp3$/.test(url.pathname)){fetched.push(url.pathname);try{res.setHeader('Content-Type','audio/mpeg');res.end(await readFile(new URL('..'+url.pathname,import.meta.url)))}catch{res.statusCode=404;res.end()}return}
 if(/^\/brand\/[\w.-]+\.(png|webp|woff2|svg)$/.test(url.pathname)){try{const f=await readFile(brandFile(url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname));res.setHeader('Content-Type',{png:'image/png',webp:'image/webp',woff2:'font/woff2',svg:'image/svg+xml'}[url.pathname.split('.').pop()]);res.end(f)}catch{res.statusCode=404;res.end()}return}
 res.statusCode=200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const SHOTS=process.env.SHOT_DIR;

// A microphone and recorder that need no device: the recorder hands over a 1.5 s 48 kHz stereo WAV (what a phone's
// recorder would give, in a format Chromium decodes), and Date.now can be moved on (__skew) to reach the 2-minute limit.
const FAKE_MIC=()=>{if(!navigator.mediaDevices)return;window.__mic={mode:'ok',started:0,stopped:0};const real=Date.now;window.__skew=0;Date.now=()=>real()+window.__skew;
 const wav=()=>{const rate=48000,n=rate*1.5,ch=2,v=new DataView(new ArrayBuffer(44+n*ch*2)),w=(o,s)=>[...s].forEach((c,i)=>v.setUint8(o+i,c.charCodeAt(0)));
  w(0,'RIFF');v.setUint32(4,36+n*ch*2,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,ch,true);v.setUint32(24,rate,true);v.setUint32(28,rate*ch*2,true);v.setUint16(32,ch*2,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*ch*2,true);
  for(let i=0;i<n;i++)for(let c=0;c<ch;c++)v.setInt16(44+(i*ch+c)*2,Math.round(Math.sin(i/rate*2*Math.PI*220)*8000),true);return new Blob([v.buffer],{type:'audio/wav'})};
 navigator.mediaDevices.getUserMedia=async()=>{const m=window.__mic.mode;window.__mic.asked=(window.__mic.asked||0)+1;
  // busy-once: the first ask fails, as right after macOS' own question was allowed; busy: it never starts
  if(m==='busy'||m==='busy-once'){if(m==='busy-once')window.__mic.mode='ok';throw new DOMException('Could not start audio source','NotReadableError')}
  if(m==='denied')throw new DOMException('Permission denied','NotAllowedError');if(m==='none')throw new DOMException('Requested device not found','NotFoundError');
  const ac=new AudioContext(),osc=ac.createOscillator(),dest=ac.createMediaStreamDestination();osc.connect(dest);osc.start();return dest.stream};
 window.MediaRecorder=class extends EventTarget{constructor(stream,opts){super();this.stream=stream;this.mimeType=opts?.mimeType||'audio/webm';this.state='inactive'}
  static isTypeSupported(t){return t==='audio/webm;codecs=opus'}
  start(){this.state='recording';window.__mic.started++}
  stop(){if(this.state==='inactive')return;this.state='inactive';window.__mic.stopped++;setTimeout(()=>{this.ondataavailable?.({data:wav()});this.onstop?.()},20)}}};

const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
 for(const [w,h,scheme] of [[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]){
  const phone=w<500,context=await browser.newContext({viewport:{width:w,height:h},isMobile:phone,hasTouch:phone,deviceScaleFactor:2,colorScheme:scheme,locale:'en-US',timezoneId:'Europe/Brussels'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(FAKE_MIC);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const base='http://127.0.0.1:'+server.address().port+'/';
  await page.goto(base+'#chat='+id);await page.locator('#chat-input').waitFor();await page.waitForTimeout(600);
  const tag=`${w}-${scheme}`,shot=async n=>{if(SHOTS)await page.screenshot({path:`${SHOTS}/${n}-${tag}.png`})};
  const box='.chat-compose .chat-box',mic=box+' [data-mic]';
  // Everything in the bar stands on one center line, as it is drawn: a copy of the bar that stands still, with an H for its words
  const level=async at=>{const parts=await page.evaluate(sel=>{const bar=document.querySelector(sel+' .mic-bar'),c=bar.cloneNode(true);c.id='level';c.style.zIndex=9;c.style.background='#fff';bar.after(c);
    const style=document.createElement('style');style.id='level-css';style.textContent='#level *{animation:none!important;color:#000!important}#level .mic-prog{display:none}#level .mic-wave i{background:#000;opacity:1}#level .mic-spin{border-color:#000!important}#level .mic-done,#level .mic-retry{background:none!important;border-color:transparent!important;opacity:1!important}';document.head.append(style);
    for(const n of c.querySelectorAll('.mic-time,.mic-hint'))if(n.textContent)n.textContent='H';
    const box=n=>{const r=n.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}},b=box(c),out={};
    for(const [k,q] of [['x','.mic-x svg'],['done','.mic-done svg'],['dot','.mic-dot'],['spin','.mic-spin'],['wave','.mic-wave'],['time','.mic-time'],['hint','.mic-hint']]){const n=c.querySelector(q);if(n?.checkVisibility()&&(n.textContent||!['time','hint'].includes(k))){const r=box(n);out[k]={x:r.x,width:r.width,y:b.y+3,height:b.height-6}}}
    return {mid:b.y+b.height/2,out}},box);const r={};
   for(const [k,clip] of Object.entries(parts.out)){const png=(await page.screenshot({clip,scale:'device'})).toString('base64');
    const ink=await page.evaluate(async png=>{const i=new Image;i.src='data:image/png;base64,'+png;await i.decode();const c=new OffscreenCanvas(i.width,i.height),x=c.getContext('2d');x.drawImage(i,0,0);const d=x.getImageData(0,0,i.width,i.height).data,rows=[];
     for(let y=0;y<i.height;y++)for(let q=0;q<i.width;q++){const o=(y*i.width+q)*4;if(d[o]+d[o+1]+d[o+2]<540){rows.push(y);break}}return (rows[0]+rows.at(-1)+1)/2/i.height},png);
    r[k]=+(clip.y+ink*clip.height-parts.mid).toFixed(2)}
   await page.evaluate(()=>{document.querySelector('#level').remove();document.querySelector('#level-css').remove()});console.log(tag,at,JSON.stringify(r));
   assert.ok(Object.values(r).every(y=>Math.abs(y)<=.5)&&Object.keys(r).length,`${tag} ${at}: ${JSON.stringify(r)}`)};
  const tap=sel=>phone?page.locator(sel).tap():page.locator(sel).click();
  const sent=()=>actions.filter(a=>a.action==='decide'||a.action==='card_chat_send').length;
  // Idle: the mic sits next to Send, the same size, inside the box
  const m=await page.locator(mic).boundingBox(),b=await page.locator(box).boundingBox();
  assert.ok(m&&m.width>=32&&m.x>=b.x&&m.x+m.width<=b.x+b.width&&m.y>=b.y&&m.y+m.height<=b.y+b.height,'the mic is in the box: '+JSON.stringify({m,b}));
  await shot('1-idle');

  // Tap: it records, with a clock and Done; Cancel throws it away and nothing goes to the Machine
  await page.evaluate(sel=>{const box=document.querySelector(sel);window.__v={box,input:'chat-input',chat:chatId,state:'start',levels:Array(18).fill(0),secs:0};mic=window.__v;micPaint(mic)},box);await level('starting');await shot('1b-starting');await page.evaluate(()=>micCancel());
  await page.locator('#chat-input').fill('Sure.');actions.length=0;
  await tap(mic);await page.waitForSelector(box+'.mic-on .mic-time');await page.waitForTimeout(1300);
  assert.match(await page.locator(box+' .mic-time').textContent(),/^0:0[1-9]$/,'the clock runs');await level('recording');
  assert.ok(await page.locator(box+' [data-mic-stop]').isEnabled(),'Done is there');
  await shot('2-recording');
  await tap(box+' [data-mic-cancel]');await page.waitForSelector(box+':not(.mic-on)');
  assert.equal(await page.locator('#chat-input').inputValue(),'Sure.','Cancel leaves the text as it was');
  assert.equal(actions.filter(a=>a.action==='voice_transcribe').length,0,'a canceled clip never goes to the Machine');

  // Tap, talk, Done: "Writing it down…", then the words join what was typed. Not sent.
  let release;hold=new Promise(r=>release=r);
  await tap(mic);await page.waitForSelector(box+' .mic-time');await page.waitForTimeout(700);await tap(box+' [data-mic-stop]');
  await page.waitForFunction(()=>document.querySelector('.chat-compose .mic-hint')?.textContent==='Writing it down…');
  await shot('3-transcribing');await level('writing');release();hold=null;
  await page.waitForFunction(()=>!document.querySelector('.chat-compose .mic-bar'));
  assert.equal(await page.locator('#chat-input').inputValue(),'Sure. '+said,'the text lands after what was typed');
  assert.ok(await page.locator('[data-chat-send]').isEnabled(),'Send is ready for the owner to press');
  assert.equal(sent(),0,'nothing is sent');
  const clip=actions.find(a=>a.action==='voice_transcribe');assert.equal(clip.upload,'voice');
  const wav=Buffer.from(clip.args.data,'base64');
  assert.equal(wav.toString('latin1',0,4)+wav.toString('latin1',8,12),'RIFFWAVE');
  assert.deepEqual([wav.readUInt16LE(22),wav.readUInt32LE(24),wav.readUInt16LE(34)],[1,16000,16],'16 kHz mono 16-bit');
  assert.ok(Math.abs(wav.readUInt32LE(40)/32000-1.5)<0.05,'the whole clip, resampled');

  if(scheme==='light'){
   // Hold: let go to stop
   await page.locator('#chat-input').fill('');actions.length=0;
   const mb=await page.locator(mic).boundingBox();await page.mouse.move(mb.x+mb.width/2,mb.y+mb.height/2);await page.mouse.down();
   await page.waitForSelector(box+' .mic-time');await page.waitForTimeout(900);await page.mouse.up();
   await page.waitForFunction(()=>document.querySelector('#chat-input').value.length>0);
   assert.equal(await page.locator('#chat-input').inputValue(),said,'held and let go: it stops and writes');

   // A longer talk: what was said so far goes at each pause (here every second: the tone never pauses) and shows in the
   // bar while they talk; after Done only the last bit is left, and the parts land in order. Each tap warms the engine.
   await page.locator('#chat-input').fill('');actions.length=0;
   await page.evaluate(()=>{MIC_PART.min=0.5;MIC_PART.max=1});
   await tap(mic);await page.waitForSelector(box+' .mic-time');
   await page.waitForFunction(()=>/paint is in\.$/.test(document.querySelector('.chat-compose .mic-hint')?.textContent||''),null,{timeout:8000});
   assert.equal(await page.locator(box+' .mic-hint').textContent(),phone?'…and that the paint is in.':'…after two works, and that the paint is in.','the bar shows the end of what it heard');
   await shot('2b-heard');
   await page.waitForTimeout(400);await tap(box+' [data-mic-stop]');
   await page.waitForFunction(()=>!document.querySelector('.chat-compose .mic-bar'));
   const parts=actions.filter(a=>a.action==='voice_transcribe');
   assert.ok(parts.length>=2&&parts.every((a,i)=>a.args.part===i+1),'parts only, numbered: '+parts.map(a=>a.args.part));
   assert.equal(parts[1].args.language,'en','later parts keep the language heard first');
   assert.equal(await page.locator('#chat-input').inputValue(),parts.map((a,i)=>PARTS[i]||'and more').join(' '),'the parts land in order');
   assert.ok(actions.some(a=>a.action==='voice_status'&&a.args.warm),'the tap warms the engine');
   assert.equal(sent(),0,'nothing is sent');
   // A part that fails: the whole clip goes as one instead
   await page.locator('#chat-input').fill('');actions.length=0;partFails=2;
   await tap(mic);await page.waitForSelector(box+' .mic-time');await page.waitForTimeout(2600);await tap(box+' [data-mic-stop]');
   await page.waitForFunction(()=>!document.querySelector('.chat-compose .mic-bar'));
   assert.equal(await page.locator('#chat-input').inputValue(),said,'the whole clip, after a part failed');
   assert.ok(actions.some(a=>a.action==='voice_transcribe'&&!a.args.part),'the whole clip went');
   partFails=0;await page.evaluate(()=>{MIC_PART.min=6;MIC_PART.max=25});

   // The first time: the Machine gets voice ready (packages, then the model with a percentage), then writes it
   local={state:'missing'};await page.locator('#chat-input').fill('');actions.length=0;
   await page.evaluate(()=>{micPrepped=false});
   await tap(mic);await page.waitForSelector(box+' .mic-time');await page.waitForTimeout(600);await tap(box+' [data-mic-stop]');
   await page.waitForFunction(()=>/Getting voice ready/.test(document.querySelector('.chat-compose .mic-hint')?.textContent||''));
   assert.ok(actions.some(a=>a.action==='voice_prepare'),'the first tap asks the Machine to get ready');
   local={state:'preparing',step:'model',done:42,total:100};
   await page.waitForFunction(()=>document.querySelector('.chat-compose .mic-hint')?.textContent==='Getting voice ready… 42%');
   await shot('4-getting-ready');await level('getting ready');
   local={state:'ready'};
   await page.waitForFunction(()=>document.querySelector('#chat-input').value.length>0,null,{timeout:8000});
   assert.equal(await page.locator('#chat-input').inputValue(),said,'then it writes it');

   // The Machine can't be reached: the clip is kept and Try again sends it
   await page.locator('#chat-input').fill('');down=true;
   await tap(mic);await page.waitForSelector(box+' .mic-time');await page.waitForTimeout(600);await tap(box+' [data-mic-stop]');
   // Offline: the clip waits in the box, the offline bar says so with Try now, and it goes when the Machine answers
   await page.waitForFunction(()=>/Kept until you’re back online/.test(document.querySelector('.chat-compose .mic-hint')?.textContent||''));
   await page.waitForSelector('#chat-offline:not([hidden]) [data-net-retry]');
   assert.ok(await page.locator('#chat-offline [data-net-retry]').isVisible(),'the offline bar shows in the chat');
   await shot('5-offline');await level('offline');
   // The Machine answers from the tap on, not before: the app's own retry would otherwise take the bar away first
   const back=page.waitForEvent('console',m=>m.text()==='try now').then(()=>{down=false});
   await page.evaluate(()=>document.querySelector('#chat-offline [data-net-retry]').addEventListener('click',()=>console.log('try now'),{once:true}));
   await tap('#chat-offline [data-net-retry]');await back;await page.waitForFunction(()=>document.querySelector('#chat-input').value.length>0);
   await page.waitForSelector('#chat-offline[hidden]',{state:'attached'});
   assert.equal(await page.locator('#chat-input').inputValue(),said);

   // The microphone is blocked, or there is none: it says so, and × closes it
   await page.locator('#chat-input').fill('');
   for(const [mode,text] of [['denied',/microphone is blocked/],['none',/No microphone found/]]){
    await page.evaluate(m=>{window.__mic.mode=m;window.__mic.asked=0},mode);await tap(mic);await page.waitForSelector(box+' .mic-err');
    assert.match(await page.locator(box+' .mic-err').textContent(),text);await level(mode);assert.equal(await page.evaluate(()=>window.__mic.asked),1,mode+' is asked once');
    assert.ok(await page.evaluate(()=>{const b=document.querySelector('.chat-compose .mic-bar'),e=b.querySelector('.mic-err').getBoundingClientRect(),r=b.getBoundingClientRect();return e.top>=r.top&&e.bottom<=r.bottom}),'the whole message shows');if(mode==='denied')await shot('6-blocked');
    await tap(box+' [data-mic-cancel]');await page.waitForSelector(box+':not(.mic-on)')}
   // The first ask fails (right after the system's own question): asked once more, it records
   await page.evaluate(()=>{window.__mic.mode='busy-once';window.__mic.asked=0;window.__mic.started=0});await tap(mic);
   await page.waitForFunction(()=>window.__mic.started===1);assert.equal(await page.evaluate(()=>window.__mic.asked),2);
   await tap(box+' [data-mic-cancel]');await page.waitForSelector(box+':not(.mic-on)');
   // Canceled while it waits to ask again: no second ask and no error line
   // (the page's clock is Playwright's here, so the 800 ms wait passes when the test says, then runs on again)
   await page.evaluate(()=>{window.__mic.mode='busy';window.__mic.asked=0});await page.clock.install();await tap(mic);
   for(let i=0;i<100&&!await page.evaluate(()=>window.__mic.asked===1);i++)await page.clock.runFor(10);
   await page.evaluate(()=>micCancel());await page.clock.runFor(1000);await page.clock.resume();
   await page.evaluate(()=>{const now=Date.now.bind(Date);Date.now=()=>now()+window.__skew});  // the fake clock's Date: __skew moves it on too
   assert.equal(await page.evaluate(()=>window.__mic.asked),1,'no second ask once canceled');assert.ok(!await page.$(box+' .mic-err'));
   // It never starts: what to do
   await tap(mic);await page.waitForSelector(box+' .mic-err');
   assert.equal(await page.locator(box+' .mic-err').textContent(),'The microphone couldn’t start. Close other apps that use it, then try again.');
   await tap(box+' [data-mic-cancel]');await page.waitForSelector(box+':not(.mic-on)');
   // In the phone app the phone asks: a No just closes it; a No for good is one line with Open settings
   await page.evaluate(()=>{window.__mic.mode='denied';window.__phone={mic:'prompt',opened:0,asked:0};
    window.machinePhone={state:async()=>{window.__phone.asked++;return window.__phone.mic},settings:async()=>{window.__phone.opened++}}});
   await tap(mic);await page.waitForFunction(()=>window.__phone.asked===1&&!document.querySelector('.chat-compose .chat-box.mic-on'));
   await page.evaluate(()=>{window.__phone.mic='blocked'});await tap(mic);await page.waitForSelector(box+' .mic-err');
   assert.equal(await page.locator(box+' .mic-err').textContent(),'The microphone is off for The Machine.');
   assert.equal(await page.evaluate(()=>window.__phone.opened),0,'the tap on the microphone doesn\'t open settings');
   await page.waitForTimeout(700);await shot('6b-blocked-app');await tap(box+' [data-phone-settings]');
   assert.equal(await page.evaluate(()=>window.__phone.opened),1);await page.waitForSelector(box+':not(.mic-on)');
   await page.evaluate(()=>{delete window.machinePhone;window.__mic.mode='ok'});

   // The 2-minute limit: the last 15 seconds count down, then it stops by itself and writes what it has
   await page.locator('#chat-input').fill('');
   await tap(mic);await page.waitForSelector(box+' .mic-time');await page.evaluate(()=>{window.__skew=110000});
   await page.waitForFunction(()=>/left$/.test(document.querySelector('.chat-compose .mic-time')?.textContent||''));await level('near the limit');
   assert.ok(await page.locator(box+' .mic-live.near').count(),'the clock turns orange near the limit');
   await shot('7-near-limit');
   await page.evaluate(()=>{window.__skew=121000});
   await page.waitForFunction(()=>document.querySelector('#chat-input').value.length>0);
   assert.equal(await page.evaluate(()=>window.__mic.stopped>0),true,'it stopped by itself');
   await page.evaluate(()=>{window.__skew=0});
   assert.equal(sent(),0,'still nothing sent');

   // Automatic, before this Machine is ready: the browser's own speech recognition writes it, and the box says so.
   // Nothing waits, and no clip goes to the Machine.
   engine='auto';local={state:'preparing',step:'model',done:10,total:100};await page.locator('#chat-input').fill('');actions.length=0;
   await page.evaluate(()=>{micPrepped=false;window.SpeechRecognition=class{start(){this.timer=setTimeout(()=>this.onresult?.({resultIndex:0,results:[Object.assign([{transcript:'Browser heard this'}],{isFinal:true})]}),200)}
    stop(){setTimeout(()=>this.onend?.(),20)}abort(){clearTimeout(this.timer)}}});
   await tap(mic);await page.waitForSelector(box+' .mic-time');
   await page.waitForFunction(()=>document.querySelector('.chat-compose .mic-hint')?.textContent==='Your browser writes this one down.');
   await shot('4b-browser');await page.waitForTimeout(400);await tap(box+' [data-mic-stop]');
   await page.waitForFunction(()=>document.querySelector('#chat-input').value.length>0);
   assert.equal(await page.locator('#chat-input').inputValue(),'Browser heard this');
   assert.equal(actions.filter(a=>a.action==='voice_transcribe'||a.action==='voice_prepare').length,0,'no clip and no download on a tap');
   // On this Machine picked: never the browser's; the clip waits with the time left
   engine='local';await page.locator('#chat-input').fill('');await page.evaluate(()=>{micPrepped=false});
   await tap(mic);await page.waitForSelector(box+' .mic-time');await page.waitForTimeout(500);await tap(box+' [data-mic-stop]');
   await page.waitForFunction(()=>/Getting voice ready/.test(document.querySelector('.chat-compose .mic-hint')?.textContent||''));
   assert.ok(actions.some(a=>a.action==='voice_transcribe'),'the clip goes to this Machine');
   local={state:'ready'};await page.waitForFunction(()=>document.querySelector('#chat-input').value.length>0,null,{timeout:8000});
   await page.evaluate(()=>{delete window.SpeechRecognition;micPrepped=false});engine='local';
  }

  // New to-do: the mic next to Add; the text lands in the box and Add waits for the owner
  await page.goto(base);await page.waitForTimeout(600);
  await page.evaluate(()=>ncOpen());
  await page.locator('#new-card[open] #nc-text').waitFor();
  await tap('#new-card [data-mic]');await page.waitForSelector('#new-card .mic-time');await page.waitForTimeout(700);
  await shot('8-new-todo-recording');
  await tap('#new-card [data-mic-stop]');await page.waitForFunction(()=>document.querySelector('#nc-text').value.length>0);
  assert.equal(await page.locator('#nc-text').inputValue(),said);assert.ok(await page.locator('#nc-add').isEnabled(),'Add is ready');
  assert.ok(await page.locator('#new-card[open]').count(),'the to-do waits for Add');
  await shot('9-new-todo-text');
  await page.keyboard.press('Escape');

  // Help: the same in the question box
  await page.evaluate(()=>helpOpen('ask'));await page.locator('#help-panel[open] #help-q').waitFor();
  await tap('#help-panel [data-mic]');await page.waitForSelector('#help-panel .mic-time');await page.waitForTimeout(600);
  await tap('#help-panel [data-mic-stop]');await page.waitForFunction(()=>document.querySelector('#help-q').value.length>0);
  assert.equal(await page.locator('#help-q').inputValue(),said);assert.ok(await page.locator('#help-go').isEnabled());
  assert.equal(actions.filter(a=>a.action==='help_ask').length,0,'the question waits for Ask');
  await shot('10-help');
  await page.evaluate(()=>document.querySelector('#help-panel').close());

  // Settings, General, Voice input
  await page.evaluate(()=>showSettings('general'));await page.waitForSelector('#settings-dictation:not([hidden]) #dictation-engine');
  assert.equal(await page.locator('#dictation-engine option[value="openai"]').isDisabled(),true,'With OpenAI needs a key');
  assert.ok(await page.evaluate(()=>{const dev=[...document.querySelectorAll('#settings h2')].find(h=>h.textContent==='This device');return dev.getBoundingClientRect().top<document.querySelector('#settings-dictation').getBoundingClientRect().top}),'Voice input sits below This device');
  // Its dropdowns stay inside the card, at phone width too (a select is as wide as its longest option)
  const outside=await page.evaluate(()=>[...document.querySelectorAll('#settings-dictation .settings-list>div>select')].filter(s=>{const row=s.parentElement,r=s.getBoundingClientRect(),edge=row.getBoundingClientRect().right-parseFloat(getComputedStyle(row).paddingRight);return r.width&&r.right>edge+0.5}).map(s=>s.id));
  assert.deepEqual(outside,[],`Voice input's dropdowns stay inside their row's padding at ${w}px`);
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,'no sideways scroll');
  assert.equal(await page.locator('#dictation-note').textContent(),'Recordings stay on this Machine.');
  // Every dropdown in Voice input lines up: one width, the same left and right edge
  const edges=await page.evaluate(()=>[...new Set([...document.querySelectorAll('#dictation-list select')].map(s=>{const r=s.getBoundingClientRect();return Math.round(r.left)+'-'+Math.round(r.right)}))]);
  assert.equal(edges.length,1,`Voice input's dropdowns line up at ${w}px: ${edges}`);
  assert.equal(await page.locator('#talk-hint').isHidden(),true,'no Talk live hint when it is ready');
  assert.match(await page.locator('#talk-note').textContent(),/^Ready\. Tap Talk in the menu, or the wave/);
  await page.locator('#settings-dictation').scrollIntoViewIfNeeded();await shot('11-settings');
  // Talk can't start: only who has no OpenAI at all is told to get it
  for(const [openai,words] of [[true,'Talk doesn’t work on this Machine right now.'],[false,'Talk live needs OpenAI: a ChatGPT sign-in, or an API key.']]){
   talkNo={ready:false,openai};await page.evaluate(()=>loadDictation(true));
   await page.waitForFunction(x=>document.querySelector('#talk-hint')?.textContent===x,words);
   assert.ok(await page.locator('#talk-hint').isVisible());assert.equal(await page.locator('#talk-voice').count(),0);
   await page.locator('#talk-hint').scrollIntoViewIfNeeded();await shot('11a-settings-talk-'+(openai?'not-now':'needs-openai'))}
  // On their ChatGPT plan the voice is ChatGPT's own: named once Codex said which, and nothing to pick here
  for(const [voice,words] of [[null,'It uses your ChatGPT voice. Change'],[undefined,'It uses your ChatGPT voice. Change'],['Cove','It uses your ChatGPT voice, Cove. Change']]){
   talkNo={ready:true,limit:600,warn:540,plan:'Talking uses your ChatGPT plan. When it’s used up, typing keeps working.',voice};await page.evaluate(()=>loadDictation(true));
   await page.waitForFunction(x=>document.querySelector('#talk-note')?.textContent.includes(x),words);
   assert.equal(await page.locator('#talk-voice,[data-talk-sample]').count(),0);await page.locator('#talk-note').scrollIntoViewIfNeeded();
   await shot('11a-settings-talk-chatgpt-voice'+(voice?'-named':''))}
  talkNo=null;await page.evaluate(()=>loadDictation(true));await page.waitForSelector('#talk-voice');
  engine='auto';local={state:'preparing',step:'model',done:10,total:100};await page.evaluate(()=>loadDictation(true));
  await page.waitForFunction(()=>document.querySelector('#dictation-note')?.textContent==='Getting ready (in the background).');
  await shot('11b-settings-getting-ready');engine='local';local={state:'ready'};
  actions.length=0;await page.selectOption('#dictation-language','nl');await page.waitForFunction(()=>true);
  await page.waitForTimeout(200);assert.deepEqual(actions.find(a=>a.action==='voice_prefs')?.args,{language:'nl'});
  // Talk live's voice: Cedar unless picked, a sample on the play button, and the one just picked plays
  assert.equal(await page.locator('#talk-voice').inputValue(),'cedar');
  assert.equal(await page.locator('#talk-voice option').count(),10);
  fetched.length=0;actions.length=0;await page.selectOption('#talk-voice','marin');
  await page.waitForFunction(()=>true);for(let i=0;i<40&&!fetched.length;i++)await page.waitForTimeout(50);
  assert.deepEqual(actions.find(a=>a.action==='voice_prefs')?.args,{talk_voice:'marin'});
  assert.ok(fetched.includes('/brand/voices/marin.mp3'),'the one picked plays');
  await page.waitForTimeout(150);await page.locator('#settings-dictation').scrollIntoViewIfNeeded();await shot('11c-settings-voice-changed');
  await page.waitForFunction(()=>!document.querySelector('#talk-voice')?.disabled);
  assert.match(await page.locator('#talk-note').textContent(),/^Ready\. Tap Talk in the menu, or the wave/,'the Talk live row stays after a change');
  assert.equal(await page.locator('#talk-voice').inputValue(),'marin','the Voice row stays, with the one picked');
  await page.selectOption('#dictation-language','');await page.waitForTimeout(200);
  assert.equal(await page.locator('#talk-voice').count(),1,'and after any other change in Voice input');
  fetched.length=0;await tap('[data-talk-sample]');for(let i=0;i<40&&!fetched.length;i++)await page.waitForTimeout(50);
  assert.ok(fetched.length>0,'the play button plays a sample');
  await context.close()}

 // The site's demo (a sealed frame: no microphone, and {demo:true} for the voice actions): it says where voice works
 demo=true;
 for(const [w,h] of [[390,844],[1440,900]]){
  const phone=w<500,context=await browser.newContext({viewport:{width:w,height:h},isMobile:phone,hasTouch:phone,deviceScaleFactor:2,locale:'en-US'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(FAKE_MIC);await context.addInitScript(()=>{window.__mic.mode='denied'});
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/#chat='+id);await page.locator('#chat-input').waitFor();await page.waitForTimeout(600);
  const box='.chat-compose .chat-box';actions.length=0;
  await (phone?page.locator(box+' [data-mic]').tap():page.locator(box+' [data-mic]').click());
  await page.waitForSelector(box+' .mic-err');
  assert.equal(await page.locator(box+' .mic-err').textContent(),'Voice input works on your own Machine. This demo can’t listen.');
  if(SHOTS)await page.screenshot({path:`${SHOTS}/12-demo-${w}-light.png`});
  await page.locator(box+' [data-mic-cancel]').click();
  await page.evaluate(()=>showSettings('general'));await page.waitForSelector('#settings-dictation:not([hidden])');
  await page.waitForFunction(()=>/This demo can’t listen/.test(document.querySelector('#dictation-list').textContent));
  assert.equal(actions.filter(a=>a.action==='voice_transcribe').length,0);
  await context.close()}
 // Azure, asked once: No keeps it here and records, OK sends it there; Settings says which, and when the minutes are used up
 demo=false;for(const w of [390,1440]){const context=await browser.newContext({viewport:{width:w,height:w<500?844:900},isMobile:w<500,hasTouch:w<500,deviceScaleFactor:2,locale:'en-US'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());await context.addInitScript(FAKE_MIC);
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));const box='.chat-compose .chat-box',tap=sel=>w<500?page.locator(sel).tap():page.locator(sel).click();
  for(const yes of [false,true]){azure='asks';engine='auto';local={state:'ready'};actions.length=0;
   await page.goto('about:blank');await page.goto('http://127.0.0.1:'+server.address().port+'/#chat='+id);await page.locator(box+' [data-mic]').waitFor();
   await tap(box+' [data-mic]');await page.waitForSelector(box+' .mic-ask');assert.match(await page.locator(box+' .mic-ask').textContent(),/Microsoft Azure/);
   assert.equal(actions.filter(a=>a.action==='voice_transcribe').length,0,'nothing goes out before the answer');
   const fits=await page.evaluate(s=>{const b=document.querySelector(s+' .mic-bar').getBoundingClientRect();return [...document.querySelectorAll(s+' .mic-bar>*')].every(n=>{const r=n.getBoundingClientRect();return r.left>=b.left&&r.right<=b.right&&r.top>=b.top&&r.bottom<=b.bottom+.5})},box);assert.ok(fits,'the question fits its bar');
   if(SHOTS)await page.screenshot({path:`${SHOTS}/13-ask-${w}.png`});
   await tap(box+` [data-mic-answer="${yes?'yes':'no'}"]`);await page.waitForFunction(s=>/0:0[1-9]/.test(document.querySelector(s)?.textContent||''),box+' .mic-time');await tap(box+' [data-mic-stop]');
   await page.waitForFunction(()=>!document.querySelector('.chat-compose .mic-bar'));assert.equal(await page.locator('#chat-input').inputValue(),said);
   assert.deepEqual(actions.filter(a=>a.action==='voice_agree').map(a=>a.args.yes),[yes]);
   await page.evaluate(()=>showSettings('general'));await page.waitForFunction(q=>document.querySelector('#dictation-note')?.textContent.includes(q),yes?'299 min left':'stay on this Machine');
   if(SHOTS){await page.locator('#settings-dictation').scrollIntoViewIfNeeded();await page.screenshot({path:`${SHOTS}/14-settings-${yes?'azure':'here'}-${w}.png`})}}
  azure='none';await page.reload();await page.locator('.settings-shell,#dictation-list,#chat-input').first().waitFor({state:'attached'});await page.evaluate(()=>showSettings('general'));await page.waitForFunction(()=>/used up/.test(document.querySelector('#dictation-note')?.textContent||''));
  await context.close()}
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('voice input dashboard ok');
