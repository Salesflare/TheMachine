// A lazy part (dashboard_parts.LAZY 'replyinfo', loaded with the reply window: replyReady): Conversation info, as a chat
// app's contact info. A tap anywhere on the window's head (replyHead, events-reply-chat.js, a button by its role) opens
// it, and so does Conversation info in its ⋮ (replyMore) and in the message viewer's (viewMore, v: that viewer, over
// which it opens as a window of its own): a pane on the right on a computer, a screen pushed over the window on a
// phone (pushed). Its look: events-reply-info.css.
// - The one person the head shows comes first among its people (message_view.with_head_person), their page a tap away.
//   A group's people are everyone seen writing in it, the newest first (message_view.with_members); one the Graph
//   doesn't know shows by name, no link.
// - In the Inbox side by side (ci-side) the pane sits beside the conversation, which narrows to make room, as a chat
//   app's contact info: not a modal, so the chat stays usable; Esc or × closes it, and so does the conversation
//   closing. Where list, conversation and pane don't all fit, the pane takes the list's place.
// - The to-dos on the conversation or its people first (open ones newest first, done ones under Show done), then
//   people (photo, name, role or organization), the organizations and open projects, as the Graph links them
//   (message_info, machine/app/message_reply.py). A part with nothing shows no heading.
// - An email's people are the ones on it (message_info sends them): each the Graph has opens their page; one it doesn't
//   shows their address, no link.
// - Each link opens its page, Back to the conversation (events-pushed.js).
// Back from a page a link in the window opened (events-pushed.js): the window again, over the page it was on
addEventListener('popstate',e=>{const s=e.state;if(s?.reopen){history.replaceState(null,'');showTab(s.tab);lazyRun('replywin',()=>openReply(s.reopen))}});
const ciRow=(href,pic,name,sub,cls='')=>html`<a class="ci-row${cls}"${href?html` href="${href}"`:''}>${pic}<span><b>${name}</b><small>${sub}</small></span></a>`;
async function convInfo(s,v){let d=$('#conv-info');
 if(!d){d=make('dialog',{id:'conv-info','aria-label':t('Conversation info')});document.body.append(d);pushed(d);
  d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-ci-close]'))d.close();const b=e.target.closest('[data-ci-done]');if(b){b.hidden=true;b.nextSibling.hidden=false}});
  d.addEventListener('close',()=>d.open||$('#conversations')?.classList.remove('ci-side'));$('#send-dialog').addEventListener('close',()=>d.close());
  // Escape closes the side pane (ci-pane: shown, not modal) before the window under it; not asked with the modal
  // pseudo-class, an older browser rejects that (tests/test_dashboard_compat.py)
  addEventListener('keydown',e=>{if(e.key==='Escape'&&d.open&&d.matches('.ci-pane')){e.stopImmediatePropagation();d.close()}},true)}
 const c=(v||$('#send-dialog')).closest('#conversations'),side=c&&!PHONE.matches;
 setHTML(d,html`<div class="snooze-heading"><h2>${t('Conversation info')}</h2><button type="button" data-ci-close aria-label="${t('Close')}">×</button></div><div class="ci-body" aria-busy="true"></div>`);
 if(d.open)d.close();d.classList.toggle('ci-pane',side);c?.classList.toggle('ci-side',side);side?d.show():d.showModal();const x=await sharePost('message_info',{event:s.event}).catch(e=>(errCaught(e),{}));
 const people=(x.people||[]).map(p=>ciRow(p.id&&graphHash(p.id),personPic({name:p.name,profile:{photo:p.photo||p.pic}},true),p.name,[p.role,p.org?.name].filter(Boolean).join(' · ')||p.addr)),
  org=o=>ciRow(graphHash(o.id),orgPic({name:o.name,profile:{logo:o.logo}},true),o.name),todo=c=>ciRow('#card='+c.id,'',c.title,'',' ci-todo'),
  todos=x.todos||[],done=todos.filter(c=>c.done),part=(h,rows,more='')=>rows.length||more?html`<section><h3>${t(h)}</h3>${rows}${more}</section>`:'';
 const body=d.querySelector('.ci-body');body.ariaBusy=false;
 setHTML(body,html`${part('To-dos',todos.filter(c=>!c.done).map(todo),
  done.length?html`<button type="button" class="link" data-ci-done>${t('Show done')}</button><div class="ci-done" hidden>${done.map(todo)}</div>`:'')}${part('People',people)}${part('Organizations',(x.orgs||[]).map(org))}${part('Projects',(x.projects||[]).map(org))}`)}
