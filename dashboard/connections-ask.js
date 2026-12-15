// A lazy part (dashboard_parts.LAZY 'asklink'): #ask=<id>, the link a connected AI gives the owner for something only
// they can do (machine/store/ai_asks.py). Opening it changes nothing. A source to connect opens its own form or sign-in, as
// + Add does, under one line that says who asked: its button is the one press. Anything else shows here, with one button.
const ASK_GONE=()=>t('This link no longer works. Ask your AI again.');
async function openAskLinkNow(){const m=/^#ask=([A-Za-z0-9_-]{1,64})$/.exec(location.hash);if(!m)return;
 history.replaceState(null,'',location.pathname+location.search);let a;
 try{a=await sharePost('ai_ask',{id:m[1]})}catch(e){toast(e.message,true);return}
 if(a.kind==='connect'){history.replaceState(null,'','#connect='+a.source);await openConnectLinkNow();
  const at=connectNow();if(at===a.source||$('#connect-add .connect-source.picked'))return askedLine(a,m[1]);a={}}
 askBox(a,m[1])}
const askWho=a=>html`${t('{} asked for this {}.',a.by,ago(a.at))}${a.messages?html` ${t('It also reads your messages. Only go on if you asked for this.')}`:''}`;
// Who asked, above the form; an AI that sees one area only has that one picked. The form's own start carries the link's id
// (connections-cards.js askArg), and the line goes once another source or the list shows (connectDraw).
function askedLine(a,id){const box=$('#connect-add');$('#conn-asked')?.remove();box.insertAdjacentHTML('beforebegin','<p id="conn-asked" class="note" role="status"></p>');
 setHTML($('#conn-asked'),askWho(a));askLink={id,source:a.source};if(a.area)box.querySelector(`.connect-scope input[value="${a.area}"]`)?.click()}
// Pressed too late: nothing started
function askOver(){connectRun=connectSignin=connectForm=null;$('#connect-add').dataset.sig='';connectAdd(true);askBox({})}
// A change it proposes: what exactly, and the one button. Without one, the link is gone, whatever the reason.
function askBox(a,id){let d=$('#ask-dialog');if(!d){d=document.createElement('dialog');d.id='ask-dialog';d.setAttribute('aria-labelledby','ask-title');document.body.append(d)}
 const on=!!a.title;
 setHTML(d,html`<form method="dialog"><h2 id="ask-title">${on?a.title:t('Nothing to do here')}</h2>${on?html`${(a.lines||[]).map(x=>html`<p>${x}</p>`)}<p class="fine muted">${askWho(a)}</p>`:html`<p>${ASK_GONE()}</p>`}<p class="error" role="status"></p><div class="actions">${on?html`<button type="button" class="primary" data-ask-yes>${a.button||t('Confirm')}</button><button type="button" class="ghost" data-ask-no>${t('Not now')}</button>`:html`<button class="primary">${t('Close')}</button>`}</div></form>`);
 d.onclick=async e=>{const yes=e.target.closest('[data-ask-yes]'),no=e.target.closest('[data-ask-no]');if(!yes&&!no)return;
  for(const b of d.querySelectorAll('button'))b.disabled=true;
  try{const r=await sharePost(yes?'ai_ask_press':'ai_ask_dismiss',{id});if(r.gone)return askBox({},id);d.close();if(yes){toast(t('Done. You can go back to your chat.'));refresh()}}
  catch(x){for(const b of d.querySelectorAll('button'))b.disabled=false;d.querySelector('.error').textContent=x.message}};
 if(!d.open)d.showModal()}
