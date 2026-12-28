// Connections, Sign-ins: The Machine's own sign-ins to the owner's tools (machine/app/tool_sign_ins.py), once it works without OpenClaw, which keeps
// its own. The tool's page comes back to the dashboard at its own https address, in the same tab, or to the Machine itself on its own computer.
document.head.append(Object.assign(document.createElement('style'),{textContent:`
#tool-signins{margin-bottom:var(--sp-5)}
#tool-signins .settings-list>div{flex-wrap:wrap}#tool-signins .settings-list>div>.grow{flex:1 1 200px}`}));
let tsBusy=false,tsTimer=null;const tsHere=['127.0.0.1','localhost'].includes(location.hostname);
const tsName=n=>{const s=n.replace(/[-_]+/g,' ').trim()||n;return s[0].toUpperCase()+s.slice(1)};  // maton-extra-1: Maton extra 1
function toolSigninDraw(){const tools=state.tool_sign_ins,saved=$('#saved-logins-block');if(!saved)return;let box=$('#tool-signins');
 if(!tools){box?.remove();return}
 if(!box){box=document.createElement('div');box.id='tool-signins';saved.before(box)}
 const dis=tsBusy?raw(' disabled'):'',go=(what,label,x,cls='')=>html`<button type="button" class="${cls}" data-ts="${what}" data-ts-name="${x.name}"${dis}>${label}</button>`;
 const h=html`<div class="section-head"><h2>${t('Your AI’s tools')}</h2><p>${tools.every(x=>x.state==='ok')?t('All signed in. You’re done here.'):t('Only if you want to-dos to use them. One time per tool.')}</p></div><div class="list settings-list">${tools.map(x=>{
  const line=x.waiting?t('Waiting for the tool’s page…'):x.problem||(x.state==='ok'?t('Signed in'):x.state==='ended'?t('This sign-in ended. Sign in again.'):x.works?t('Sign in once more, so to-dos can keep using it.'):t('To-dos can’t use it until you sign in.'));
  return html`<div><span class="grow"><strong>${x.title||tsName(x.name)}</strong><small>${line}</small></span>${
   x.waiting?html`${go('cancel',t('Cancel'),x,'ghost')}`:x.state==='ok'?go('sign_out',t('Sign out'),x,'ghost'):go('sign_in',t('Sign in'),x)}</div>`})}</div>`;
 if(box.dataset.shown!==h.s){box.dataset.shown=h.s;setHTML(box,h)}
 clearTimeout(tsTimer);if(tools.some(x=>x.waiting))tsTimer=setTimeout(()=>refresh().catch(()=>{}),3000)}
async function tsDo(args,tab){if(tsBusy)return;tsBusy=true;toolSigninDraw();
 try{const r=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'tool_sign_in',args})});state.tool_sign_ins=r.tool_sign_ins;if(r.url){if(tab)tab.location.href=r.url;else location.assign(r.url)}}
 catch(err){errCaught(err);tab?.close();toast(err.message,true)}finally{tsBusy=false;toolSigninDraw()}}
$('#health').addEventListener('click',e=>{const b=e.target.closest('[data-ts]');if(!b||tsBusy)return;const what=b.dataset.ts,server=b.dataset.tsName;
 if(what==='sign_out'&&!confirm(t('Sign out of {} here? To-dos can’t use it until you sign in again.',state.tool_sign_ins?.find(x=>x.name===server)?.title||tsName(server))))return;
 // opened in the press itself, so the browser allows it
 // where the dashboard has an address of its own the tool's page comes back to it, in this same tab
 const app=DEV.phoneApp||window.machineDesktop||window.machinePhone,home=what==='sign_in'&&location.protocol==='https:'&&!app,tab=what==='sign_in'&&!app&&!home?window.open('about:blank','_blank'):null;if(tab)tab.opener=null;
 tsDo(what==='sign_in'?{do:what,server,...(tsHere?{}:{away:true}),...(location.protocol==='https:'?{origin:location.origin}:{})}:what==='cancel'?{do:what}:{do:what,server},tab)});
