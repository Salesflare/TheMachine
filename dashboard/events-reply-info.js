// A lazy part (dashboard_parts.LAZY 'replyinfo', loaded with the reply window: replyReady): Conversation info, as a chat
// app's contact info. The line under the window's head (replyHead, events-reply-chat.js, a button by its role) opens
// it: a pane on the right on a computer, a screen pushed over the window on a phone (pushed). Its look:
// events-reply-info.css.
// - People (photo, name, role or organization), the organizations and open projects, and the to-dos on the
//   conversation or its people (open ones newest first, done ones under Show done), as the Graph links them
//   (message_info, machine/app/message_reply.py). A part with nothing shows no heading.
// - An email's people are the ones on it: each the Graph has opens their page; one it doesn't shows their address,
//   no link.
// - Each link opens its page, Back to the conversation (events-pushed.js).
const ciRow=(href,pic,name,sub,cls='')=>html`<a class="ci-row${cls}"${href?html` href="${href}"`:''}>${pic}<span><b>${name}</b>${sub?html`<small>${sub}</small>`:''}</span></a>`;
async function convInfo(s){let d=$('#conv-info');
 if(!d){d=make('dialog',{id:'conv-info','aria-labelledby':'conv-info-title'});document.body.append(d);pushed(d);
  d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-ci-close]'))d.close();const b=e.target.closest('[data-ci-done]');if(b){b.hidden=true;d.querySelector('.ci-done').hidden=false}})}
 setHTML(d,html`<div class="snooze-heading"><h2 id="conv-info-title">${t('Conversation info')}</h2><button type="button" data-ci-close aria-label="${t('Close')}">×</button></div><div class="ci-body" aria-busy="true"></div>`);
 d.showModal();let x={};try{x=await sharePost('message_info',{event:s.event})}catch(e){errCaught(e)}
 const by=Object.fromEntries((x.people||[]).map(p=>[p.id,p])),sub=p=>[p.role,p.org?.name].filter(Boolean).join(' · '),
  person=(p,addr)=>ciRow(p.id&&graphHash(p.id),personPic({name:p.name,profile:{photo:p.photo||p.pic}},true),p.name,sub(p)||addr),
  mail=s.kind==='email'&&[...s.people?.to||[],...s.people?.cc||[]].flatMap(mailPeople).filter((p,i,a)=>a.findIndex(q=>q.addr===p.addr)===i),
  people=mail?mail.map(p=>{const g=s.nodes?.[p.addr.toLowerCase()];return person({...g&&by[g.node],id:g?.node,pic:g?.pic,name:mailName(p)||p.addr},p.addr)})
   :(x.people||[]).map(p=>person(p)),
  org=o=>ciRow(graphHash(o.id),orgPic({name:o.name,profile:{logo:o.logo}},true),o.name),todo=c=>ciRow('#card='+c.id,'',c.title,'',' ci-todo'),
  todos=x.todos||[],done=todos.filter(c=>c.done),part=(h,rows,more='')=>rows.length||more?html`<section><h3>${t(h)}</h3>${rows}${more}</section>`:'';
 const body=d.querySelector('.ci-body');body.ariaBusy=false;
 setHTML(body,html`${part('People',people)}${part('Organizations',(x.orgs||[]).map(org))}${part('Projects',(x.projects||[]).map(org))}${part('To-dos',todos.filter(c=>!c.done).map(todo),
  done.length?html`<button type="button" class="link" data-ci-done>${t('Show done')}</button><div class="ci-done" hidden>${done.map(todo)}</div>`:'')}`)}
{const w=$('#send-dialog'),on=e=>!e.target.closest('a')&&e.target.closest('#send-title [role=button]');
 w.addEventListener('click',e=>{if(on(e))convInfo(sendDraft)});w.addEventListener('keydown',e=>{if(on(e)&&(e.key==='Enter'||e.key===' ')){e.preventDefault();convInfo(sendDraft)}})}
