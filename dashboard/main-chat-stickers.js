// A lazy part (dashboard_parts.LAZY 'stickers'): the robot's stickers behind the + in Chat (chat_sticker_pick, machine/stickers.py), opened from its menu
// (shell-attach.js). One tap sends one and closes it. Sent without a connection it stands in the thread and goes once there is one, as long as the page is open.
function stickerPick(btn,all){const d=atDialog('sticker-pick',t('Stickers'),html`${all.map(s=>html`<button type="button" data-sticker="${s.id}"><img src="brand/${s.file}" alt="${s.name}" width="72" height="72" decoding="sync"></button>`)}`);
 d.addEventListener('click',e=>{const s=all.find(x=>x.id===e.target.closest('[data-sticker]')?.dataset.sticker);if(!s)return;d.close();if(!attachMany)mcEl('#mc-input').focus();stickerSend(s)});atOver(d,btn)}
async function stickerSend({id,file,name}){const m={ident:crypto.randomUUID(),at:new Date().toISOString(),who:'owner',text:name,sticker:{file,name}};mc.mine.push(m);mcPaint(true);
 for(;;)try{await sharePost('main_chat_say',{id:m.ident,sticker:id});m.off=false;return mcPoll()}
 catch(e){if(!e.offline){errCaught(e);mc.mine=mc.mine.filter(x=>x!==m);mcPaint();return toast(e.message,true)}
  m.off=true;mcPaint();await new Promise(go=>{const on=()=>{clearTimeout(w);removeEventListener('online',on);go()},w=setTimeout(on,15e3);addEventListener('online',on)})}}
