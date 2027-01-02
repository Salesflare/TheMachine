// Settings, Notifications: Telegram, under this device. Through The Machine's bot, the same one for everybody (machine/app/telegram_shared.py), where
// that is open: Connect opens Telegram in the same press, and the row says who pressed Start there, with Undo. Or through a bot of one's own
// (machine/app/telegram_own.py): offered, waiting for Start, connected. Its token goes to the Machine once and is never shown again.
document.head.append(Object.assign(document.createElement('style'),{textContent:`
#telegram-own{margin-top:var(--sp-3)}#telegram-own>div{flex-wrap:wrap}#telegram-own .grow{flex:1 1 200px}
#telegram-own form{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}#telegram-own input{flex:1 1 200px;min-width:0}
#telegram-own small a.tg-other{color:inherit;text-decoration:underline;text-underline-offset:3px}
#telegram-own .tg-end{display:flex;flex-wrap:wrap;align-items:center;gap:16px}
#telegram-own a.primary{padding:8px 14px;border-radius:var(--r-sm);background:var(--mint);color:var(--charcoal);text-decoration:none;white-space:nowrap}`}));
let tgTimer=null,tgBusy=false,tgOpen=false;
const tgRow=(small,end)=>html`<div><span class="grow"><strong>Telegram</strong>${small}</span>${end}</div>`;
function telegramOwnDraw(){const c=state.notify?.telegram_own,after=$('#notify-more');let box=$('#telegram-own');
 if(!c||!after){if(box)box.hidden=true;return}
 if(!box){box=document.createElement('div');box.id='telegram-own';box.classList.add('list','settings-list');after.after(box)}box.hidden=false;
 const off=tgBusy?raw(' disabled'):'',why=c.problem?html`<small class="upkeep-error" role="alert">${c.problem}</small>`:'',open=tgOpen||c.problem,s=c.shared;
 const press=(what,label)=>html`<button type="button" data-tg="${what}"${off}>${label}</button>`,other=(what,label)=>/* t()'s already: read again, "{} Machine" swaps the words */html` <a href="#" class="tg-other" role="button" translate="no" data-tg="${what}">${label}</a>`;
 const ours=!s||c.waiting||open&&!s.linked?null:s.linked?tgRow(html`<small role="status">${s.just?t('Connected to {} just now.',tgWho(s)):t('Connected to {}.',tgWho(s))}</small>`,press(s.just?'undo':'leave',s.just?t('Undo'):t('Disconnect')))
  :s.waiting?tgRow(html`<small role="status">${t('Press Start in Telegram. This works for 10 minutes.')}</small>`,html`<span class="tg-end">${press('stop',t('Cancel'))}<a class="primary" href="${s.waiting}" target="_blank" rel="noopener">${t('Open Telegram')} ↗</a></span>`)
  :c.name?tgRow(html`<small>${t('To-dos come from your own bot, @{}.',c.name)}${other('connect',t('Use The Machine’s bot'))}</small>`,press('disconnect',t('Disconnect')))
  :tgRow(html`<small>${c.there?t('To-dos come from the bot you have now. The Machine’s bot can bring them instead.'):t('Get your to-dos in Telegram and ask anything there.')}${c.own?other('open',t('Use a bot of your own')):''}</small>${s.problem?html`<small class="upkeep-error" role="alert">${s.problem}</small>`:''}`,press('connect',t('Connect')));
 const h=ours||(c.name?html`<div><span class="grow"><strong>Telegram</strong><small>${t('To-dos come from @{}. You can also ask it anything.',c.name)}</small></span><button type="button" data-tg="disconnect"${off}>${t('Disconnect')}</button></div>`
  :c.waiting?html`<div><span class="grow"><strong>Telegram</strong><small role="status">${t('Press Start in @{}. Then your to-dos come there.',c.waiting)}</small></span><span class="tg-end"><button type="button" class="link" data-tg="cancel"${off}>${t('Cancel')}</button><a class="primary" href="https://t.me/${encodeURIComponent(c.waiting)}?start=machine" target="_blank" rel="noopener">${t('Open Telegram')} ↗</a></span></div>`
  :html`<div><span class="grow"><strong>Telegram</strong><small>${c.links?t('To-dos there only have a link now. With a bot of their own, their buttons work again.'):t('Your to-dos can come from a bot of their own.')}</small>${open?html`${why}<form data-tg-form><input name="token" type="password" required minlength="26" autocomplete="off" spellcheck="false" aria-label="${t('Bot token')}" placeholder="${t('Paste the bot’s token')}"${off}><button class="primary"${off}>${t('Connect')}</button></form><small>${t('In Telegram, send /newbot to @BotFather and copy the token it gives you.')} <a class="link" href="https://t.me/BotFather" target="_blank" rel="noopener">${t('Open @BotFather')} ↗</a>${s?other('connect',t('Use The Machine’s bot')):''}</small>`:''}</span>${open?'':html`<button type="button" data-tg="open">${t('Set up')}</button>`}</div>`);
 // never while a token is being typed
 if(box.dataset.shown!==h.s&&!box.querySelector('input')?.value){box.dataset.shown=h.s;setHTML(box,h)}
 clearTimeout(tgTimer);if(c.waiting||s?.waiting)tgTimer=setTimeout(()=>refresh().catch(()=>{}),2000)}
const tgWho=s=>s.name&&s.username?`${s.name} (@${s.username})`:s.username?'@'+s.username:s.name||'Telegram';
// Telegram opens in the press itself: a page opened after the Machine's answer would be a pop-up. Where nothing opened, the row has Open Telegram
async function telegramSharedDo(what){if(tgBusy)return;const app=DEV.phoneApp||window.machineDesktop,tab=what==='connect'&&!app?window.open('about:blank','_blank'):null;
 if(tab)tab.opener=null;tgBusy=true;telegramOwnDraw();
 try{const r=await setPost('telegram_shared',{do:what});state.notify.telegram_own=r.telegram_own;tgOpen=false;if(r.url){if(tab)tab.location.href=r.url;else if(app)location.assign(r.url)}}
 catch(err){tab?.close();errCaught(err);toast(err.message,true)}finally{tgBusy=false;telegramOwnDraw()}}
async function telegramOwnDo(args){if(tgBusy)return;let lost='';tgBusy=true;telegramOwnDraw();
 try{state.notify.telegram_own=(await setPost('telegram_own',args)).telegram_own;tgOpen=false}catch(err){errCaught(err);lost=args.token;toast(err.message,true)}
 finally{tgBusy=false;telegramOwnDraw();const f=$('#telegram-own [name="token"]');if(lost&&f)f.value=lost}}  // not saved: the token is still there to send again
$('#settings-notify').addEventListener('click',e=>{const what=e.target.closest('[data-tg]')?.dataset.tg;if(!what)return;e.preventDefault();
 if(what==='connect')return telegramSharedDo('connect');
 if(what==='stop')return telegramSharedDo('cancel');
 if(what==='undo'||what==='leave'&&confirm(t('Disconnect Telegram? Your to-dos then no longer come there.')))return telegramSharedDo('disconnect');
 if(what==='leave')return;
 if(what==='open'){tgOpen=true;telegramOwnDraw();$('#telegram-own input')?.focus();return}
 if(what==='disconnect'&&!confirm(t('Disconnect this bot? To-dos then come from the bot you had before.')))return;
 telegramOwnDo({do:what})});
$('#settings-notify').addEventListener('submit',e=>{const f=e.target.closest('[data-tg-form]');if(!f)return;e.preventDefault();const token=f.token.value.trim();f.token.value='';if(token)telegramOwnDo({do:'add',token})});
