// Any collected message opens in the same window as a to-do's messages: the full email, the WhatsApp text, the Slack thread.
function openEventFrom(e){const a=e.target.closest('article[data-event]');if(!a||e.target.closest('a,button,input'))return false;const title=a.querySelector('h3,h4')?.textContent;
 if(a.dataset.events)openConversation(a);else('meeting' in a.dataset?openMeeting:openEvent)(a.dataset.meeting||a.dataset.pair||a.dataset.event,title);return true}
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.matches?.('article[data-event]'))openEventFrom(e)});
// ev: a message, or several opened together ("20,21": the new ones of one row), the newest last
// local: nothing from outside loads (events-email-frame.js); read: read only, in the viewer, never the reply window
const openEvent=(ev,title,{local,read}={})=>openOriginal(ev,title,false,local,null,read);
// One collected signal as it came in, in the same viewer as a to-do's messages, with what was said around it (emailOpen
// in events-email-frame.js). A meeting opens as it does in the Calendar instead (openMeeting), unless its raw
// invite is asked for (raw: Original invite in the meeting's details).
// A chat that can be answered opens as its chat instead (msgRoute in events-reply-chat.js).
async function openOriginal(ev,title,raw,local,run,read){try{await lazyPart('replychat')}catch(e){errCaught(e);toast(e.message,true);return}return msgRoute({ev,title,raw,local,run,read})}
// A meeting, wherever it is opened (a timeline, Events, a to-do's source, a search): the Calendar's own details, with its
// Notes (The Machine's own too), Transcript, and its invite one tap away. When the meeting can't be read that way, its invite.
async function openMeeting(ev,title){let m=null;try{m=(await request('api/meeting?event='+encodeURIComponent(ev))).meeting}catch(e){errCaught(e)}
 if(!m){openOriginal(ev,title,true);return}if($('#email-dialog').open)$('#email-dialog').close();lazyRun('calendar',()=>calView(m))}
$('#email-content').addEventListener('click',e=>{const b=e.target.closest('[data-open-meeting]');if(b)openMeeting(b.dataset.openMeeting,'')});
// A conversation from the Graph: its messages in order, each who said it, when and the whole text, and what was said around them.
const openConversation=row=>openOriginal(row.dataset.events,row.dataset.title,false,false,{quiet:true,names:'group' in row.dataset,head:false,src:row.dataset.src});
function msgOpen(m,r=m.record||{}){r.meeting||m.kind==='calendar.event'?openMeeting(r.meeting||m.id,m.title):openEvent(r.open||m.id,m.title)}
// Messages is opened by the palette, G then E, or a #messages (#events) link. Keep its search controls wired so a
// failed first load can be retried from the page. An empty search shows the newest.
function searchMessages(){if(lazyIn('messages'))return search();lazyRun('messages',searchMessages)}
$('#search').onclick=searchMessages;$('#account').onchange=searchMessages;
$('#query').onkeydown=e=>{if(e.key==='Enter')searchMessages()};
function msgSearch(q){$('#query').value=q||'';$('#results').innerHTML='<p class="muted">Loading…</p>';showTab('events');searchMessages();scrollTo(0,0)}
// Who it's from by name only (a bare address stays), then when.
const msgSub=m=>[String(m.metadata?.from||m.metadata?.sender_display||m.metadata?.channel_name||m.metadata?.chat_name||'').replace(/^\s*"?([^"<]*?)"?\s*<[^>]*>\s*$/,(all,n)=>n.trim()||all),when(m)].filter(Boolean).join(' · ');
