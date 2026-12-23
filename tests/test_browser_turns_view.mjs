import assert from 'node:assert/strict';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
const {chromium}=await import('./browser.mjs');

// The live view's one line about whose turn it is (deploy/browser/machine-view.js, machine/browser_person.py): nothing is
// asked for it before a click or a key; while a run waits it says so; when a run moved the focus it asks for a click first;
// it goes when it is over. It never takes a click. On a computer and a phone, also framed. SHOTS=<folder> keeps pictures.
const shots=process.env.SHOTS||'';if(shots)await mkdir(shots,{recursive:true});
const view=await readFile(new URL('../deploy/browser/machine-view.js',import.meta.url),'utf8');
let person={waits:false,click:false},asked=0;
const work={id:'aaaaaaaaaaaaaaa1',title:'Order the apples',step:'Filling in the address'};
const page=`<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>html,body{margin:0;height:100%;background:#fff}#noVNC_container{position:fixed;inset:0}
canvas{position:absolute;inset:0;width:100%;height:100%;background:linear-gradient(#dfe3e8 0 64px,#fff 64px)}</style><script type="module" src="machine-view.js"></script></head><body><div id="noVNC_container"><canvas tabindex="0"></canvas></div></body></html>`;
const server=createServer((req,res)=>{const path=new URL(req.url,'http://fixture.invalid').pathname,send=(type,text)=>{res.setHeader('Content-Type',type);res.end(text)};
 if(path==='/browser/')return send('text/html',page);
 if(path==='/framed')return send('text/html','<!doctype html><iframe src="/browser/" style="position:fixed;inset:0;width:100%;height:100%;border:0"></iframe>');
 if(path==='/browser/machine-view.js')return send('text/javascript',view);
 if(path==='/browser/app/ui.js')return send('text/javascript','export default {};');
 if(path==='/api/browser-now'){asked++;return send('application/json',JSON.stringify({working:[work],waiting:[],lang:'en',person}))}
 res.statusCode=404;send('application/json','{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const [name,viewport,path] of [['computer',{width:1280,height:800},'/browser/'],['phone',{width:390,height:780},'/browser/'],['framed',{width:900,height:600},'/framed']]){
  person={waits:false,click:false};
  const p=await browser.newPage({viewport});p.on('pageerror',e=>errors.push(e.message));
  await p.goto(base+path);
  const f=name==='framed'?p.frame({url:/\/browser\/$/}):p,line=f.locator('#machine-turn');
  await line.waitFor({state:'attached'});
  if(name==='framed'){const before=asked;await p.waitForTimeout(1500);assert.equal(asked,before,'nothing asked before a click or a key')}
  await p.mouse.click(200,300);await p.waitForTimeout(300);
  assert.equal(await line.isVisible(),false,'nothing to say while no run waits');
  person={waits:true,click:false};
  await f.getByText('The Machine waits while you type',{exact:true}).waitFor();
  const box=await line.boundingBox(),stop=await f.locator('#machine-stop').boundingBox().catch(()=>null);
  assert.ok(box.x>=0&&box.x+box.width<=viewport.width&&box.height<60,'the line fits');
  if(stop)assert.ok(box.y>=stop.y+stop.height+4,'below Stop, not over it');
  assert.equal(await f.evaluate(({x,y})=>document.elementFromPoint(x,y).tagName,{x:box.x+box.width/2,y:box.y+box.height/2}),'CANVAS','a click goes through it');
  if(shots)await p.screenshot({path:`${shots}/${name}-waits.png`});
  person={waits:true,click:true};
  await f.getByText('Click where you want to type',{exact:true}).waitFor();
  if(shots)await p.screenshot({path:`${shots}/${name}-click.png`});
  person={waits:false,click:false};
  await line.waitFor({state:'hidden'});
  await p.close();
 }
 assert.deepEqual(errors,[]);
 console.log('browser turns view ok');
}finally{await browser.close();server.close()}
