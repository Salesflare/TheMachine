// A message sent while The Machine works goes into that work (flag steering: card_chat's steering and each item's steer).
// A lazy part (dashboard_parts.LAZY 'during'), loaded by paintChat on such a Machine.
// chatUnread: takes the messages the run hasn't read yet out of the thread's items and gives them as they wait at its end,
// under what it is doing, in the order they were said. Only the Machine says one was read: it then stands where it was
// read (read_at). One still being saved here (chatSaves) hasn't been read either. A message that isn't one of these began a run
// itself, or is about to, and that run is told all said before it: those wait no longer, and keep their order.
function chatUnread(items){if(!chat?.steering)return '';const wait=[];let began=0;
 for(const i of items)if(i.kind==='you'){if(chat.status==='running'&&chatSaves.has(i))i.steer='waiting';if(!i.steer)began=Math.max(began,i.at||0)}
 for(let n=items.length-1;n>=0;n--){const i=items[n];if(i.steer==='waiting'&&i.at>began)wait.unshift(...items.splice(n,1))}
 return wait.length?html`${wait.sort((a,b)=>(a.at||0)-(b.at||0)).map(i=>html`<div class="chat-msg you chat-unread">${chatAttHTML(i.files)}${i.text?html`<div class="bubble" translate="no">${chatMarkdown(i.text)}</div>`:''}<small class="chat-noted">${t('Not read yet')}</small></div>`)}`:''}
// While it works, Send keeps its place and Stop stands beside it, quieter: the one main button is Send
function chatDuring(send,stop,wave){const on=!!(chat?.steering&&chat.active);stop.closest('.chat-tools').classList.toggle('chat-steers',on);
 $('#chat-input').placeholder=on?t('Add something'):t('Ask or change something');  // short: two buttons leave a phone little room
 if(on){send.hidden=stop.hidden=false;if(wave)wave.hidden=true}}
