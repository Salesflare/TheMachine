// A screen's last data: on the first look this page, what the device kept (at once) while the live answer loads, then
// `fresh` once it is in; later, live first and the kept copy only while the Machine can't be reached.
const liveSeen=new Set(),liveNext=new Map();
// delta: the path answers ?since=<its last _token> with only what changed (machine/web/status_delta.py), see deltaGet
// The Graph without its boards (?part=lists) opens from the whole answer when only that was kept: a copy from before the
// lists came apart (December 2026), or the last visit to Projects
// now (with delta): a press, so what this page holds shows at once and `fresh` follows when the live answer differs, however
// long the Machine takes; not after a change made here meanwhile (deltaNow)
async function cachedGet(path,fresh,delta,now){const get=delta?deltaGet:request,name='get:'+path,keep=v=>{localCache.put(name,v);return v},kept=async()=>await localCache.read(name)||localCache.read(name.split(/[?&]part/)[0]);
 if(liveNext.has(path)){const v=liveNext.get(path);liveNext.delete(path);return v}
 if(now&&deltaNow.has(path)){const was=deltaCopy(deltaHeld.get(path)),at=deltaNow.get(path);get(path).then(v=>{keep(v);if(JSON.stringify(v)===JSON.stringify(was))return;liveNext.set(path,v);fresh?.()},e=>{if(e.offline)staleMark(at)});return was}
 if(!localCache.on)return get(path);
 if(!liveSeen.has(path)){liveSeen.add(path);const hit=await kept();
  if(hit){get(path).then(v=>{keep(v);if(JSON.stringify(v)===JSON.stringify(hit.value))return;liveNext.set(path,v);fresh?.()},e=>{if(e.offline)staleMark(hit.at)});return hit.value}}
 try{return keep(await get(path,{restartWait:false}))}
 catch(e){if(e.offline){const hit=await kept();if(hit){staleMark(hit.at);return hit.value}if(e.restarting)return keep(await get(path))}throw e}}  // nothing kept: wait for the restart
// A GET whose answer comes as the changes since the one this page holds (its _token sent back as ?since=), put together
// again (deltaJoin): the Graph tab's overview, asked on each visit and mostly the same. The answer held stays as the
// server sent it; each caller gets its own copy, without the token. One that doesn't fit is asked again whole.
const deltaHeld=new Map();  // deltaNow (shell-network.js): when each came in, for those a press may show at once (cachedGet)
const deltaCopy=out=>{const v=JSON.parse(JSON.stringify(out));delete v._token;return v};
async function deltaGet(path,opt){const held=deltaHeld.get(path);
 let out=await request(held?path+(path.includes('?')?'&':'?')+'since='+encodeURIComponent(held._token):path,opt);
 if(out._since)out=deltaJoin(held,out)||await request(path,opt);
 if(out._token){deltaHeld.set(path,out);deltaNow.set(path,Date.now())}else{deltaHeld.delete(path);deltaNow.delete(path)}
 return deltaCopy(out)}
// A link to another pane that is drawn (#graph=projects just followed, its hashchange still to come) is left for
// openTabLink: a redraw that started before it never puts the old pane back in the address. A pane the owner
// switches to (switched) always goes in, so a reload opens it
function graphHashSync(switched){if($('#people').hidden||graphNode||!graphShown)return;const h=location.hash;if(h&&!/^#(graph|people)(=[a-z]+)?$/.test(h))return;const to=/^#graph=([a-z]+)$/.exec(h)?.[1];if(!switched&&to&&to!==graphShown&&graphPaneOk(to)&&$('#people-view').querySelector(`[data-graph-panel="${to}"]`))return;const want='#graph='+graphShown;if(h!==want)history.replaceState(null,'',location.pathname+location.search+want)}
