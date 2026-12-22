// The page's one way out: the host it is drawn in (machine/ai/apps.py). MCP Apps' own bridge (io.modelcontextprotocol/ui,
// JSON-RPC over postMessage with the parent frame) first; ChatGPT's window.openai when the host never answers
// ui/initialize. Nothing here fetches or holds a token: a button's tool call goes to the host, which calls the
// Machine on its own connection. Each app sees one interface:
//   kit.on('data', fn)     a tool's result to draw: fn({structuredContent, _meta, content})
//   kit.on('host', fn)     the host's context changed (theme, locale, …): kit.host has it
//   kit.call(tool, args)   calls one of the Machine's tools through the host, its result back (as 'data' gets it)
//   kit.context(text)      tells the AI in a line what happened here, so it doesn't repeat or claim it
//   kit.open(url)          opens a link outside the chat (the host may ask first)
//   kit.mode(mode)         'inline' or 'fullscreen', where the host offers it
//   kit.host               {theme, locale, timeZone, platform, displayMode, modes, insets}
const kit=(()=>{
 const VERSION='2026-01-26',WAIT_MS=1500,subs={data:[],host:[]},waits=new Map();
 const host={theme:matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light',locale:navigator.language||'en',timeZone:'',platform:'web',displayMode:'inline',modes:['inline'],insets:null,via:''};
 let next=0;
 const emit=(what,v)=>{for(const fn of subs[what])try{fn(v)}catch(e){console.error(e)}};
 // the host's origin is the parent frame's, unknown to a sandboxed page: every message goes to the parent only,
 // and only the parent's are read (event.source), as the standard does
 const post=m=>parent.postMessage({jsonrpc:'2.0',...m},'*');
 const ask=(method,params)=>new Promise((ok,no)=>{const id=++next,timer=setTimeout(()=>{waits.delete(id);no(Error('timeout'))},60000);
  waits.set(id,{ok,no,timer});post({id,method,params})});
 const tell=(method,params)=>post({method,params});
 // Its theme and its look: the host's own variables (--color-*, --font-*, --border-radius-*) where it sends them
 const apply=ctx=>{if(!ctx||typeof ctx!=='object')return;
  if(ctx.theme==='light'||ctx.theme==='dark')host.theme=ctx.theme;
  if(typeof ctx.locale==='string')host.locale=ctx.locale;
  if(typeof ctx.timeZone==='string')host.timeZone=ctx.timeZone;
  if(typeof ctx.platform==='string')host.platform=ctx.platform;
  if(typeof ctx.displayMode==='string')host.displayMode=ctx.displayMode;
  if(Array.isArray(ctx.availableDisplayModes))host.modes=ctx.availableDisplayModes;
  if(ctx.safeAreaInsets)host.insets=ctx.safeAreaInsets;
  const vars=ctx.styles?.variables;if(vars&&typeof vars==='object')for(const [k,v] of Object.entries(vars))if(/^--[a-z0-9-]+$/.test(k)&&typeof v==='string'&&!/[;{}]|url\(/i.test(v))document.documentElement.style.setProperty(k,v);
  draw()};
 const draw=()=>{const r=document.documentElement;r.dataset.theme=host.theme;r.dataset.mode=host.displayMode;r.dataset.platform=host.platform;
  const i=host.insets;if(i)for(const s of ['top','right','bottom','left'])r.style.setProperty('--inset-'+s,(+i[s]||0)+'px');emit('host',host)};
 addEventListener('message',e=>{if(e.source!==parent||via==='openai')return;const m=e.data;if(!m||m.jsonrpc!=='2.0')return;
  if(m.id!=null&&!m.method&&waits.has(m.id)){const w=waits.get(m.id);waits.delete(m.id);clearTimeout(w.timer);m.error?w.no(new Error(m.error.message||'Refused')):w.ok(m.result);return}
  if(m.method==='ui/notifications/tool-result')emit('data',m.params||{});
  else if(m.method==='ui/notifications/host-context-changed')apply(m.params);
  else if(m.method==='ui/resource-teardown'||m.method==='ping'){if(m.id!=null)post({id:m.id,result:{}})}});
 let via='';
 const openai=()=>window.openai;
 const fromOpenai=()=>{const o=openai();if(!o)return;host.via=via='openai';
  apply({theme:o.theme,locale:o.locale,displayMode:o.displayMode,safeAreaInsets:o.safeArea?.insets,platform:o.userAgent?.device?.type==='mobile'?'mobile':'web'});
  const out=()=>{if(o.toolOutput)emit('data',{structuredContent:o.toolOutput,_meta:o.toolResponseMetadata||{}})};
  addEventListener('openai:set_globals',e=>{const g=e.detail?.globals||{};if('theme' in g||'locale' in g||'displayMode' in g)apply({theme:g.theme,locale:g.locale,displayMode:g.displayMode});if('toolOutput' in g||'toolResponseMetadata' in g)out()});
  out()};
 const start=ask('ui/initialize',{protocolVersion:VERSION,appInfo:{name:'the-machine',version:'1'},
  appCapabilities:{availableDisplayModes:['inline','fullscreen']}});
 const late=setTimeout(()=>{if(!via)fromOpenai()},WAIT_MS);
 start.then(r=>{if(via)return;clearTimeout(late);host.via=via='mcp';apply(r?.hostContext);tell('ui/notifications/initialized',{})},()=>{});
 draw();
 // its height as it changes, so the host fits the frame to it (no scroll inside the card)
 let tall=0;new ResizeObserver(()=>{const h=Math.ceil(document.documentElement.getBoundingClientRect().height);if(h===tall)return;tall=h;
  if(via==='openai')openai()?.notifyIntrinsicHeight?.(h);else tell('ui/notifications/size-changed',{width:Math.ceil(document.documentElement.clientWidth),height:h})}).observe(document.documentElement);
 const ready=()=>via?Promise.resolve():new Promise(ok=>{const t=setInterval(()=>{if(via){clearInterval(t);ok()}},50)});
 return {host,
  on:(what,fn)=>{subs[what].push(fn);if(what==='host')fn(host)},
  last:()=>openai()?.widgetState?.todo,
  remember:id=>{if(via==='openai')openai()?.setWidgetState?.({...(openai().widgetState||{}),todo:id})},
  call:async(name,args)=>{await ready();if(via==='openai'){const r=await new Promise((ok,no)=>{
    const timer=setTimeout(()=>no(Error('timeout')),60000);openai().callTool(name,args||{}).then(ok,no).finally(()=>clearTimeout(timer))});
   return {structuredContent:r?.structuredContent??r,_meta:r?._meta||r?.meta||{},content:r?.content,isError:r?.isError}}
   return ask('tools/call',{name,arguments:args||{}})},
  context:async(text,id)=>{await ready();if(via==='openai'){openai()?.setWidgetState?.({...(openai().widgetState||{}),...id&&{todo:id},said:String(text).slice(0,200)});return}
   return ask('ui/update-model-context',{content:[{type:'text',text:String(text)}]}).catch(()=>{})},
  open:async url=>{await ready();if(!/^https:\/\//.test(url))return;if(via==='openai')return openai()?.openExternal?.({href:url});return ask('ui/open-link',{url}).catch(()=>{})},
  mode:async mode=>{await ready();if(via==='openai')return openai()?.requestDisplayMode?.({mode});return ask('ui/request-display-mode',{mode}).then(r=>{if(r?.mode){host.displayMode=r.mode;draw()}},()=>{})}};
})();
