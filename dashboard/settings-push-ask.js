// A lazy part (dashboard_parts.LAZY 'pushask'): in the phone app, our own short question before the phone's about
// notifications, so the phone's one question comes only when the owner wants it. pushAskMaybe (settings-device.js)
// decides when. Turn on asks the phone (appPushOn); Not now or Esc closes it until the next time. Each showing counts
// in this phone's 'app-push-ask' ({n: showings, at: the last one}), which sets the wait before the next.
function pushAskOpen(a){if(document.querySelector('dialog[open]'))return;let d=$('#push-ask');
 devStore.set('app-push-ask',JSON.stringify({n:(+a?.n||0)+1,at:Date.now()}));
 if(!d){d=document.createElement('dialog');d.id='push-ask';d.tabIndex=-1;d.setAttribute('aria-labelledby','push-ask-title');document.body.append(d);
  setHTML(d,html`<img class="sticker" src="brand/wave.webp" alt=""><h2 id="push-ask-title">Never miss what needs you</h2><p>A ping when a to-do needs you or a reply is ready to send.</p><div class="pa-acts"><button type="button" class="primary" data-push-on>Turn on</button><button type="button" class="ghost" data-push-later>Not now</button></div>`);
  d.onclick=e=>{if(e.target.closest('[data-push-on]')){d.close();appPushOn()}else if(e.target.closest('[data-push-later]'))d.close()}}
 d.showModal();d.focus()}  // no button lit up: Tab reaches them, Esc closes
