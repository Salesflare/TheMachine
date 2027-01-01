// A lazy part (dashboard_parts.LAZY 'googlestep'): Google's page in a setup with the owner's own Google app (Gmail, Google
// Calendar, Search Console; machine/sources/google_step.py). connections-cards.js draws it only once this part is in.
// Google comes back only to 127.0.0.1 of the device with the browser. The Machine listens there on its own computer
// (google.here), another service's page (google.name) always comes back by itself, to the dashboard or there, The Machine's app on its own device (googleSignIn; it says `machinegoogle` with what came back, '' when
// the page was closed, null once it doesn't listen: they open Google again, or paste). Any other browser offers this step
// in the app first (handApp); behind a link, they copy the address of a page that doesn't open and paste it.
// Its style comes with it
document.head.append(Object.assign(document.createElement('style'),{textContent:`
.connect-steps{display:grid;gap:16px;margin:8px 0 0;padding-left:22px}.connect-steps li{padding-left:2px}.connect-steps li>span,.connect-steps label{display:block;margin-bottom:8px;line-height:1.45}.connect-google a.btn-link.primary{background:var(--mint);border-color:var(--mint);color:var(--charcoal)}
.connect-row{display:flex;align-items:center;gap:8px 12px;flex-wrap:wrap}.connect-row input{flex:1 1 180px;min-width:0;margin:0}
.connect-google>p{margin:8px 0 12px;line-height:1.45;text-wrap:pretty}.connect-google .connect-row+p{margin:12px 0 0}
.connect-google .link{min-height:0;padding:4px 0;border:0;background:none;box-shadow:none;color:inherit;font:inherit;text-decoration:underline;text-underline-offset:2px}.alert+div.connect-google{margin-top:16px}`}));
let gStep={};
const gApp=()=>!!(window.machinePhone?.googleSignIn||window.machineDesktop?.googleSignIn),gLocal=['127.0.0.1','localhost'].includes(location.hostname);
const G_WHY={address:()=>t('That isn’t the address of that page. It starts with http://127.0.0.1.'),failed:g=>g.name?t('That sign-in didn’t go through. Open {} again.',g.name):t('That sign-in didn’t go through. Open Google again.'),
 denied:g=>g.name?t('Access wasn’t allowed on {}’s page. Open it again to allow it.',g.name):t('Access wasn’t allowed on Google’s page. Open it again to allow it.'),other:g=>t('That was another Google account. Sign in as {}.',g.email),closed:()=>t('Google’s page was closed. Open it again to go on.')};
const gPaste=()=>!!navigator.clipboard?.readText&&!gStep.noPaste;
function googleStep(r){const g=r.question.google,key=r.session+'/'+r.question.id;if(gStep.key!==key)gStep={key,why:g.why,open:g.why==='address',paste:gStep.key?.startsWith(r.session+'/')&&gStep.paste};
 const app=!g.name&&gApp(),self=g.name||(app||g.here&&gLocal)&&!gStep.paste,open=gStep.open,gone=gStep.gone,hand=handSaid(gStep.why),why=hand||G_WHY[gStep.why]?.(g),clip=gPaste();
 const who=g.name?t('Allow read-only access on {}’s page.',g.name):t(g.again?'Sign in as {} and allow access again.':'Sign in as {} and allow read-only access.',g.email);
 const go=html`<a class="btn-link${open&&!gone?'':' primary'}" href="${safeHref(g.url)}" target="_blank" rel="noopener" data-google="open">${g.name?t(open||why&&!hand?'Open {} again':'Open {}',g.name):t(open||why&&!hand?'Open Google again':'Open Google')} ↗</a>`;
 const said=why?html`<p${hand?'':html` class="alert"`} role="status">${why}</p>`:'';
 if(self)return html`${said}<div class="connect-google"><p>${who} ${t('This goes on by itself once you’re in.')}</p><div class="connect-row">${go}${open&&!gone?html`<span class="muted" role="status">${g.name?t('Waiting for {}…',g.name):t('Waiting for Google…')}</span>`:''}</div>${!g.name&&(gone||open&&!app)?html`<p class="muted">${t('Nothing comes back?')} <button type="button" class="link" data-google="field">${t('Paste the address')}</button></p>`:''}</div>`;
 const get=!app&&handApp(),store=get&&!gStep.paste&&(gStep.sent||handFirst());
 if(store)return html`${said}<div class="connect-google"><p>${who} ${t('In The Machine’s app this goes on by itself.')}</p><div class="connect-row"><button type="button" class="primary" data-google="app">${t('Open in The Machine’s app')}</button>${gStep.sent?html`<span class="muted" role="status">${t('Go on in the app.')}</span>`:''}</div><p class="muted connect-row"><a class="link" href="${safeHref(get)}" target="_blank" rel="noopener">${t('Get the app')} ↗</a><button type="button" class="link" data-google="field">${t('Paste an address instead')}</button></p></div>`;
 return html`${said}<form class="connect-form connect-google" data-google-form><ol class="connect-steps"><li><span>${who} ${t('Your browser then shows a page that doesn’t open. That’s right.')}</span>${go}</li><li><label for="connect-answer">${t('Copy that page’s address, come back here and paste it.')}</label><div class="connect-row"><input id="connect-answer" type="text" inputmode="url" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="http://127.0.0.1…">${clip?html`<button type="button"${open?html` class="primary"`:''} data-google="paste">${t('Paste')}</button>`:html`<button${open?html` class="primary"`:''}>${t('Continue')}</button>`}</div></li></ol>${!get?'':html`<p class="muted connect-row">${gStep.noApp?html`<a class="link" href="${safeHref(get)}" target="_blank" rel="noopener">${t('Get the app')} ↗</a>`:html`<button type="button" class="link" data-google="app">${t('Open in The Machine’s app')}</button>`}</p>`}</form>`}
// The field has the cursor once Google's page has opened; not on a phone, where the keyboard would cover the steps
function googleDraw(){$('#connect-add').dataset.sig='';renderConnectRun();if(gStep.open&&!matchMedia('(pointer:coarse)').matches)$('#connect-answer')?.focus()}
function googleSend(text){text=text.trim();if(text&&connectRun?.question?.google)connectAnswer(text)}
// Cancel: the app stops listening too
document.addEventListener('click',e=>{if(gStep.open&&gApp()&&e.target.closest('[data-connect-stop]')){gStep={};location.assign('computer.themachine.app://sign-in-stopped')}});
document.addEventListener('click',async e=>{const b=e.target.closest('[data-google]'),does=b?.dataset.google,g=connectRun?.question?.google;if(!g)return;
 if(does==='open'){gStep.gone=false;if(!g.name&&gApp()){gStep.paste=false;e.preventDefault();location.assign(g.url)} // as the ChatGPT sign-in: the app sees the address leave
  gStep.open=true;gStep.why='';setTimeout(googleDraw)} // once the link itself has opened
 else if(does==='app'){const step=Object.assign(gStep,{sent:true,paste:false,why:''});googleDraw();  // whatever comes of the app, this page goes on
  handAsk(connectRun.source,was=>{if(gStep!==step||!step.sent||step.paste||!connectRun?.question?.google)return;Object.assign(step,{paste:true,sent:false,noApp:!was,why:was?'back':'gone'});googleDraw()})}
 else if(does==='field'){gStep.paste=true;googleDraw()}
 else if(does==='paste'){let text='';try{text=await navigator.clipboard.readText()}catch{gStep.noPaste=true;googleDraw();$('#connect-answer')?.focus();toast(t('Paste it in the field yourself.'));return}
  const f=$('#connect-answer');if(f)f.value=text.slice(0,4000);googleSend(text)}});
document.addEventListener('submit',e=>{if(e.target.closest('[data-google-form]')){e.preventDefault();googleSend($('#connect-answer').value)}});
document.addEventListener('paste',e=>{if(e.target.closest?.('[data-google-form]'))setTimeout(()=>googleSend($('#connect-answer')?.value||''))});
// What came back holds a one-time code: only to the Machine, never shown
addEventListener('machinegoogle',e=>{const g=connectRun?.question?.google;if(!g)return;
 if(e.detail===null){if(gStep.open&&!(g.here&&gLocal)){gStep.gone=true;googleDraw()}return} // on the Machine's own computer the Machine itself has the port
 if(!e.detail){gStep.open=false;gStep.why='closed';googleDraw();return}
 const back=new URL(g.url).searchParams.get('redirect_uri');if(back)googleSend(back+'?'+e.detail)});
