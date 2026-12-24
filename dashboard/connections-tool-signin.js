// Connections, Sign-ins: The Machine's own sign-ins to the owner's tools (machine/app/tool_sign_ins.py), once it works without OpenClaw, which keeps
// its own. The tool's page opens in a tab of its own and comes back to 127.0.0.1 of this device: the Machine itself on its own computer, else
// the owner pastes the address.
document.head.append(Object.assign(document.createElement('style'),{textContent:`
#tool-signins{margin-bottom:var(--sp-5)}
#tool-signins .settings-list>div{flex-wrap:wrap}#tool-signins .settings-list>div>.grow{flex:1 1 200px}
#tool-signins .ts-paste{display:block;margin-top:12px}#tool-signins .ts-paste input{width:100%;margin-top:8px}`}));
let tsBusy=false,tsPaste=false,tsTimer=null,tsPage='';const tsHere=['127.0.0.1','localhost'].includes(location.hostname);
const tsName=n=>{const s=n.replace(/[-_]+/g,' ').trim()||n;return s[0].toUpperCase()+s.slice(1)};  // maton-extra-1: Maton extra 1
function toolSigninDraw(){const tools=state.tool_sign_ins,saved=$('#saved-logins-block');if(!saved)return;let box=$('#tool-signins');
 if(!tools){box?.remove();return}
 if(!box){box=document.createElement('div');box.id='tool-signins';saved.before(box)}
 if(box.contains(document.activeElement)&&document.activeElement.value)return;  // a paste under way
 const dis=tsBusy?raw(' disabled'):'',go=(what,label,x,cls='')=>html`<button type="button" class="${cls}" data-ts="${what}" data-ts-name="${x.name}"${dis}>${label}</button>`;
 const h=html`<div class="section-head"><h2>${t('Your AI’s tools')}</h2><p>${tools.every(x=>x.state==='ok')?t('All signed in. You’re done here.'):t('Only if you want to-dos to use them. One time per tool.')}</p></div><div class="list settings-list">${tools.map(x=>{
  const paste=x.waiting&&(x.away||tsPaste),line=x.waiting?t('Waiting for the tool’s page…'):x.problem||(x.state==='ok'?t('Signed in'):x.state==='ended'?t('This sign-in ended. Sign in again.'):x.works?t('Sign in once more, so to-dos can keep using it.'):t('To-dos can’t use it until you sign in.'));
  return html`<div><span class="grow"><strong>${x.title||tsName(x.name)}</strong><small>${line}</small>${paste?html`<label class="ts-paste"><small>${tsPage?html`<a href="${tsPage}" target="_blank" rel="noopener">${t('Open the tool’s page')}</a><br>`:''}${t('The last page doesn’t open. Copy its address and paste it here.')}</small><input type="text" data-ts-address autocomplete="off" spellcheck="false" placeholder="http://127.0.0.1…" aria-label="${t('The address of the last page')}"></label>`:''}</span>${
   x.waiting?html`${paste?'':go('paste',t('Paste the address'),x,'ghost')}${go('cancel',t('Cancel'),x,'ghost')}`:x.state==='ok'?go('sign_out',t('Sign out'),x,'ghost'):go('sign_in',t('Sign in'),x)}</div>`})}</div>`;
 if(box.dataset.shown!==h.s){box.dataset.shown=h.s;setHTML(box,h)}
 clearTimeout(tsTimer);if(tools.some(x=>x.waiting))tsTimer=setTimeout(()=>refresh().catch(()=>{}),3000)}
async function tsDo(args,tab){if(tsBusy)return;tsBusy=true;toolSigninDraw();
 try{const r=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'tool_sign_in',args})});state.tool_sign_ins=r.tool_sign_ins;tsPage='';if(r.url){if(tab)tab.location.href=r.url;else if(args.origin&&!r.home)tsPage=r.url;else location.assign(r.url)}}
 catch(err){errCaught(err);tab?.close();toast(err.message,true)}finally{tsBusy=false;toolSigninDraw()}}
$('#health').addEventListener('click',e=>{const b=e.target.closest('[data-ts]');if(!b||tsBusy)return;const what=b.dataset.ts,server=b.dataset.tsName;
 if(what==='paste'){tsPaste=true;toolSigninDraw();$('#tool-signins [data-ts-address]')?.focus();return}
 if(what==='sign_out'&&!confirm(t('Sign out of {} here? To-dos can’t use it until you sign in again.',state.tool_sign_ins?.find(x=>x.name===server)?.title||tsName(server))))return;
 tsPaste=false;
 // opened in the press itself, so the browser allows it
 // where the dashboard has an address of its own the tool's page comes back to it, in this same tab
 const app=DEV.phoneApp||window.machineDesktop||window.machinePhone,home=what==='sign_in'&&location.protocol==='https:'&&!app,tab=what==='sign_in'&&!app&&!home?window.open('about:blank','_blank'):null;if(tab)tab.opener=null;
 tsDo(what==='sign_in'?{do:what,server,...(tsHere?{}:{away:true}),...(location.protocol==='https:'?{origin:location.origin}:{})}:what==='cancel'?{do:what}:{do:what,server},tab)});
// What the browser came back with holds a one-time code: only to the Machine, never shown again
for(const on of ['input','change'])$('#health').addEventListener(on,e=>{const f=e.target.closest('[data-ts-address]'),text=f?.value.trim();if(text&&(on==='change'||text.includes('state='))){f.value='';f.blur();tsDo({do:'answer',address:text})}});
