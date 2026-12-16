// A lazy part (dashboard_parts.LAZY 'asklink'): #ask=<id>, the link a connected AI gives the owner for something only
// they can do (machine/store/ai_asks.py). Opening it changes nothing. A source to connect opens its own form or sign-in, as
// + Add does, under one line that says who asked: its button is the one press. Anything else shows here, with one button.
const ASK_GONE=()=>t('This link no longer works. Ask your AI again.');
async function openAskLinkNow(){const m=/^#ask=([A-Za-z0-9_-]{1,64})$/.exec(location.hash);if(!m)return;
 history.replaceState(null,'',location.pathname+location.search);let a;
 try{a=await sharePost('ai_ask',{id:m[1]})}catch(e){toast(e.message,true);return}
 if(a.kind==='connect'){history.replaceState(null,'','#connect='+a.source);await openConnectLinkNow();
  const at=connectNow();if(at===a.source||$('#connect-add .connect-source.picked'))return askedLine(a,m[1]);a={}}
 if(a.kind==='reconnect'){const c=(state.connectors||[]).find(v=>v.id===a.account);if(c)return askAgain(a,m[1],c);a={}}
 askBox(a,m[1])}
// Sign one in again: what its card's Reconnect does. One that opens a sign-in first shows that, with its own button; one
// that starts right away asks here first.
async function askAgain(a,id,c){const go=()=>{const d=document.createElement('div');d.hidden=true;document.body.append(d);setHTML(d,reconnectButton(c));d.querySelector('button')?.click();d.remove()};
 if(!(c.hosted_signin&&state.manage_url||c.signin))return askBox(c.connect_name?{...a,title:t('Reconnect {}?',connTitle(c)),button:t('Reconnect'),go:()=>{askedLine({...a,source:c.connect_name},id);go()}}:{},id);
 connectSignin=null;go();for(let n=0;n<100&&!connectSignin;n++)await new Promise(r=>setTimeout(r,50));
 if(connectSignin)askedLine({...a,source:connectNow()},id)}
// Back from the provider on a hosted Machine (connections-link.js): the page is new, so the line starts over. Trying again
// there is the owner's own press, whatever became of the link.
function askBack(){let a;try{a=JSON.parse(sessionStorage.askFor||'null')}catch{}
 if(a&&Date.now()-a.then<18e5&&connectSignin?.provider===a.via){askedLine({...a,source:connectNow()},'');askLink.drawn($('#conn-asked'))}}
const askWho=a=>html`${t('{} asked for this {}.',a.by,ago(a.at))}${a.messages?html` ${t('It also reads your messages. Only go on if you asked for this.')}`:''}`;
// Who asked, above the form; an AI that sees one area only has that one picked. The form's own start carries the link's id
// (connections-cards.js askArg). The line goes once another source or the list shows; connected, it says the way back to the
// chat, which no AI's app has a link for.
function askedLine(a,id){const box=$('#connect-add');$('#conn-asked')?.remove();box.insertAdjacentHTML('beforebegin','<p id="conn-asked" class="note" role="status"></p>');
 setHTML($('#conn-asked'),askWho(a));sessionStorage.askFor=JSON.stringify({by:a.by,at:a.at,messages:a.messages,via:connectSignin?.provider,then:Date.now()});
 askLink={id,source:a.source,drawn(line){if(connectNow()!==a.source){if(box.querySelector('.picked'))return;askLink=null;line.remove()}
  else if([connectRun?.state,connectSignin?.state].includes('done'))setHTML(line,html`${t('You can go back to your chat with {}.',a.by)}`);else return;
  delete sessionStorage.askFor}};
 if(a.area)box.querySelector(`.connect-scope input[value="${a.area}"]`)?.click()}
// Pressed too late: nothing started
function askOver(){connectRun=connectSignin=connectForm=null;$('#connect-add').dataset.sig='';connectAdd(true);askBox({})}
// A change it proposes: what exactly, and the one button. Without one, the link is gone, whatever the reason.
async function askBox(a,id,again){if(a.routine)await lazyPart('routines');let d=$('#ask-dialog');if(!d){d=make('dialog',{id:'ask-dialog','aria-labelledby':'ask-title'});document.body.append(d)}
 const on=!!a.title;
 setHTML(d,html`<form method="dialog"><h2 id="ask-title">${a.title||t('Nothing to do here')}</h2>${on?html`${again?html`<p role="status">${t('The preview changed. Review it again.')}</p>`:''}${a.routine?html`<div class="rt">${rtSuggestedPreview(a.routine,a.routine.preview,false)}</div>`:a.changes?a.changes.map(([label,now,to])=>html`<p><strong>${label}</strong><br>${now} · ${to}</p>`):(a.lines||[]).map(x=>html`<p>${x}</p>`)}<p class="fine muted">${askWho(a)}</p>`:html`<p>${ASK_GONE()}</p>`}<p class="error" role="status"></p><div class="actions">${on?html`<button type="button" class="primary" data-ask-yes>${a.button}</button><button type="button" class="ghost" data-ask-no>${t('Not now')}</button>`:html`<button class="primary">${t('Close')}</button>`}</div></form>`);
 d.onclick=async e=>{const yes=e.target.closest('[data-ask-yes]'),no=e.target.closest('[data-ask-no]');if(!yes&&!no)return;
  if(yes&&a.go){d.close();a.go();return}
  for(const b of d.querySelectorAll('button'))b.disabled=true;
  try{const r=await sharePost(yes?'ai_ask_press':'ai_ask_dismiss',{id,review:yes?a.review:undefined});if(r.gone||r.review){await askBox(r,id,!!r.review);return}d.close();if(yes){toast(t('Done. You can go back to your chat.'));refresh()}}
  catch(x){for(const b of d.querySelectorAll('button'))b.disabled=false;d.querySelector('.error').textContent=x.message}};
 if(!d.open)d.showModal()}
