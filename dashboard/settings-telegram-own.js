// Settings, Notifications: a Telegram bot of The Machine's own (machine/app/telegram_own.py), under this device. Three states: offered, waiting
// for Start in Telegram, connected. The token goes to the Machine once and is never shown again.
document.head.append(Object.assign(document.createElement('style'),{textContent:`
#telegram-own{margin-top:var(--sp-3)}#telegram-own>div{flex-wrap:wrap}#telegram-own .grow{flex:1 1 200px}
#telegram-own form{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}#telegram-own input{flex:1 1 200px;min-width:0}
#telegram-own .tg-end{display:flex;flex-wrap:wrap;align-items:center;gap:16px}
#telegram-own a.primary{padding:8px 14px;border-radius:var(--r-sm);background:var(--mint);color:var(--charcoal);text-decoration:none;white-space:nowrap}`}));
let tgTimer=null,tgBusy=false,tgOpen=false;
function telegramOwnDraw(){const c=state.notify?.telegram_own,after=$('#notify-more');let box=$('#telegram-own');
 if(!c||!after){if(box)box.hidden=true;return}
 if(!box){box=document.createElement('div');box.id='telegram-own';box.classList.add('list','settings-list');after.after(box)}box.hidden=false;
 const off=tgBusy?raw(' disabled'):'',why=c.problem?html`<small class="upkeep-error" role="alert">${c.problem}</small>`:'',open=tgOpen||c.problem;
 const h=c.name?html`<div><span class="grow"><strong>Telegram</strong><small>${t('To-dos come from @{}. You can also ask it anything.',c.name)}</small></span><button type="button" data-tg="disconnect"${off}>${t('Disconnect')}</button></div>`
  :c.waiting?html`<div><span class="grow"><strong>Telegram</strong><small role="status">${t('Press Start in @{}. Then your to-dos come there.',c.waiting)}</small></span><span class="tg-end"><button type="button" class="link" data-tg="cancel"${off}>${t('Cancel')}</button><a class="primary" href="https://t.me/${encodeURIComponent(c.waiting)}?start=machine" target="_blank" rel="noopener">${t('Open Telegram')} ↗</a></span></div>`
  :html`<div><span class="grow"><strong>Telegram</strong><small>${c.links?t('To-dos there only have a link now. With a bot of their own, their buttons work again.'):t('Your to-dos can come from a bot of their own.')}</small>${open?html`${why}<form data-tg-form><input name="token" type="password" required minlength="26" autocomplete="off" spellcheck="false" aria-label="${t('Bot token')}" placeholder="${t('Paste the bot’s token')}"${off}><button class="primary"${off}>${t('Connect')}</button></form><small>${t('In Telegram, send /newbot to @BotFather and copy the token it gives you.')} <a class="link" href="https://t.me/BotFather" target="_blank" rel="noopener">${t('Open @BotFather')} ↗</a></small>`:''}</span>${open?'':html`<button type="button" data-tg="open">${t('Set up')}</button>`}</div>`;
 // never while a token is being typed
 if(box.dataset.shown!==h.s&&!box.querySelector('input')?.value){box.dataset.shown=h.s;setHTML(box,h)}
 clearTimeout(tgTimer);if(c.waiting)tgTimer=setTimeout(()=>refresh().catch(()=>{}),2000)}
async function telegramOwnDo(args){if(tgBusy)return;let lost='';tgBusy=true;telegramOwnDraw();
 try{state.notify.telegram_own=(await setPost('telegram_own',args)).telegram_own;tgOpen=false}catch(err){errCaught(err);lost=args.token;toast(err.message,true)}
 finally{tgBusy=false;telegramOwnDraw();const f=$('#telegram-own [name="token"]');if(lost&&f)f.value=lost}}  // not saved: the token is still there to send again
$('#settings-notify').addEventListener('click',e=>{const what=e.target.closest('[data-tg]')?.dataset.tg;if(!what)return;
 if(what==='open'){tgOpen=true;telegramOwnDraw();$('#telegram-own input')?.focus();return}
 if(what==='disconnect'&&!confirm(t('Disconnect this bot? To-dos then come from the bot you had before.')))return;
 telegramOwnDo({do:what})});
$('#settings-notify').addEventListener('submit',e=>{const f=e.target.closest('[data-tg-form]');if(!f)return;e.preventDefault();const token=f.token.value.trim();f.token.value='';if(token)telegramOwnDo({do:'add',token})});
