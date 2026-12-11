// A lazy part (dashboard_parts.LAZY 'ciview', loaded as Conversation info opens: convInfo, events-reply-info.js): what
// Conversation info shows, as WhatsApp's contact info has it. Its look: the style sheet below.
// - At the top who it's with, large, with the channel's mark, as the window's head has them, and one line under the
//   name: their number (grouped as the person page shows it) or address and the channel (message_info's head.line), a
//   chat group's "WhatsApp group · 5 members" (a Slack one's "channel", members from the source's list when there is
//   one), an email to several people's count and the channel, else only the channel. Never the name again. A tap there opens their page; a group has none.
// - Under it the buttons that work here: their page (Profile) and New to-do about them. No search, mute or "open in":
//   none would do anything here.
// - Then its parts, each left out when it has nothing: the to-dos on it or its people (open ones as the list has them,
//   Show done (N) for the rest), the photos, files and links its messages carry (Media, links and files: the first 6
//   photos and 3 rows, See all for the rest), the people in a group or an email to several (one person is the top), and
//   every organization the Graph has for them, each with its domain, then open projects.
// - From the message viewer (v: no reply window, so no head to show) it is the parts alone, its people included.
// Its look, a style sheet of its own as it loads: who it is with large at the top, its buttons, then its parts on one
// grid, pictures, circles and icons in a 45px column at the left and text after it.
document.head.append(Object.assign(document.createElement('style'),{id:'ci-view',textContent:`
.ci-top{display:flex;flex-direction:column;align-items:center;gap:4px;padding:16px 18px 14px;color:inherit;text-align:center;text-decoration:none}
.ci-top .person-pic.big{width:88px;height:88px;font-size:24px}.ci-top>:first-child{margin-bottom:10px}
.ci-top>:first-child>:last-child{right:0;bottom:0;width:28px;height:28px}.ci-top .via-ico{width:17px;height:17px}
.ci-top>b{max-width:100%;overflow:hidden;font:600 1.3rem/1.3 var(--sans);text-overflow:ellipsis;white-space:nowrap}.ci-top>small{color:var(--muted)}
.ci-acts{display:flex;justify-content:center;gap:8px;padding:0 18px 24px}
.ci-acts .head-link{display:inline-flex;align-items:center;gap:6px;color:var(--text);text-decoration:none}
.ci-acts svg,.ci-ico svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.ci-part{padding-block:18px;border-top:1px solid var(--c-line)}.ci-part>h3{margin:0 18px 6px;font:600 .8rem var(--sans);color:var(--muted)}
.ci-row{display:flex;align-items:center;gap:12px;min-height:56px;padding:6px 18px;color:inherit;text-decoration:none}.ci-row[href]:hover{background:var(--c-hover)}
.ci-row>.org-pic{width:45px;height:45px;font-size:15px}.ci-row small{color:var(--muted)}.ci-row>span{min-width:0}.ci-row :is(b,small){display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ci-todo{min-height:44px}.ci-todo b{font-weight:400}
.ci-check{flex:none;display:grid;place-items:center;width:45px}
.ci-check::before{content:'';box-sizing:border-box;width:20px;height:20px;border:1.5px solid var(--faint);border-radius:50%;color:var(--surface);font:700 12px/17px var(--sans);text-align:center}
.ci-rest .ci-check::before{content:'✓';background:var(--faint)}.ci-rest .ci-todo b{color:var(--muted)}
.ci-more:not(#_):not([hidden]){display:block;width:100%;min-height:40px;margin:0;padding:0 18px 0 75px;border:0;border-radius:0;background:none;box-shadow:none;color:var(--muted);font:inherit;text-align:left}.ci-more:hover{color:var(--text)}
.ci-media{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:2px 18px 0}.ci-media .ci-rest:not([hidden]){display:contents}
.ci-media .wa-photo{width:auto;height:auto;aspect-ratio:1;border-radius:8px}
.ci-ico{flex:none;display:grid;place-items:center;width:45px;height:45px;border-radius:10px;background:var(--sunken);color:var(--muted)}.ci-ico svg,.ci-ico .via-ico{width:20px;height:20px}`}));
const CI_ICO=d=>html`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
function ciFill(b,s,x,v){const h=!v&&$('#send-title').firstElementChild,who=h&&h.querySelector('[translate]').textContent,line=phoneShown(x.head?.line),g=s.group,one=Object.values(s.nodes||{}),n=!g&&(s.node||one.length===1&&one[0].node),
  row=(href,pic,name,sub,cls='')=>html`<a class="ci-row${cls}"${href?html` href="${href}"`:''}${/^https:/.test(href)?html` target="_blank" rel="noreferrer"`:''}>${pic}<span><b>${name}</b>${sub?html`<small>${sub}</small>`:''}</span></a>`,
  more=label=>html`<button type="button" class="ci-more" data-ci-more>${label}</button>`,rest=r=>r.length?html`<div class="ci-rest" hidden>${r}</div>`:'',
  part=(k,rows,has=rows.length)=>has?html`<section class="ci-part"><h3>${t(k)}</h3>${rows}</section>`:'',
  todo=c=>row('#card='+c.id,html`<i class="ci-check"></i>`,c.title,'',' ci-todo'),todos=x.todos||[],done=todos.filter(c=>c.done).map(todo),
  thumbs=(x.media||[]).map(photoThumb).filter(String),
  files=[...(x.files||[]).map(f=>row('',html`<i class="ci-ico">${CI_ICO('M6 2.8h8l4.2 4.2V21.2H6zM14 2.8V7h4.2')}</i>`,f.name,(/\.(\w{1,5})$/.exec(f.name)?.[1]||'').toUpperCase())),
   ...(x.links||[]).map(u=>row(u,html`<i class="ci-ico"><i class="via-ico via-link"></i></i>`,linkName(u)||linkWhere(u),linkSite(u)))],
  people=(x.people||[]).map(p=>row(p.id&&graphHash(p.id),personPic({name:p.name,profile:{photo:p.photo||p.pic}},true),p.name,[p.role,p.org?.name].filter(w=>w&&w!==p.name).join(' · ')||p.addr!==p.name&&p.addr)),
  org=o=>row(graphHash(o.id),orgPic({name:o.name,profile:{logo:o.logo}},true),o.name,o.domain);
 setHTML(b,html`${h?html`<a class="ci-top"${n?html` href="${graphHash(n)}"`:''}><b translate="no">${who}</b><small>${
  (g===true?[ciKind(s),x.people?.length&&t(['{} member','{} members'],x.people.length)]
   :[g?.length?t(['{} person','{} people'],g.length):line.toLowerCase()!==who.toLowerCase()&&line,SOURCE_KINDS.sends[s.kind]?.name||t('Email')]).filter(Boolean).join(' · ')}</small></a><div class="ci-acts">${
  n?html`<a class="head-link" href="${graphHash(n)}">${CI_ICO('M8 8a4 4 0 1 0 8 0a4 4 0 1 0-8 0M4.5 20.5a7.5 7.5 0 0 1 15 0')}${t('Profile')}</a>`:''}<button type="button" class="head-link" data-ci-new>${CI_ICO('M12 5v14M5 12h14')}${t('New to-do')}</button></div>`:''}${
  part('To-dos',[todos.filter(c=>!c.done).map(todo),done.length?[more(t('Show done ({})',done.length)),rest(done)]:''],todos.length)}${
  part('Media, links and files',[thumbs.length?html`<div class="ci-media">${thumbs.slice(0,6)}${rest(thumbs.slice(6))}</div>`:'',files.slice(0,3),rest(files.slice(3)),
   thumbs.length>6||files.length>3?more(t('See all')):''],thumbs.length+files.length)}${
  part('People',v||g?people:[])}${part('Organizations',(x.orgs||[]).map(org))}${part('Projects',(x.projects||[]).map(org))}`);
 if(h){b.firstChild.prepend(h.firstChild.cloneNode(true));b.querySelector('[data-ci-new]').onclick=()=>newTodo(n?{about:[{id:n,name:b.querySelector('.ci-top>b').textContent}]}:undefined)}}
