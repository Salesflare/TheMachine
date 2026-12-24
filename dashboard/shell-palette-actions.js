// The palette's actions without a key of their own, a lazy part (dashboard_parts.LAZY 'palacts') that comes with the palette
// (lazyPeer): the first load keeps only what a key, What's new or Try next runs (shell-keys.js). actBefore keeps each at
// its place in the list: before the action named, or last.
function actBefore(id,...list){const i=ACTIONS.findIndex(a=>a.id===id);ACTIONS.splice(i<0?ACTIONS.length:i,0,...list)}
const SEND_WORD={email:'the email',email_demo:'the email',linkedin:'the LinkedIn message',slack:'the Slack message',x:'the post',whatsapp:'the WhatsApp message',telegram:'the Telegram message',signal:'the Signal message',intercom:'the Intercom reply',merge:'the fix',finish:'the last step',calendar:'the calendar change'};
actBefore('new-card',
 // Projects as a board or a list, once there is a board; a new board from its editor (the page shows it only to the owner)
 {id:'go-projects-view',group:'Go to',each:()=>graphBoards.length?[['board','Board'],['list','List']].map(([v,t])=>({id:'go-projects-'+v,label:window.t(v==='board'?'Projects: board view':'Projects: list view'),keywords:'projects board list kanban stages',run:()=>{const go=()=>lazyRun('graph',()=>projectsViewSet(v));if(!$('#people').hidden&&graphShown==='projects'&&!graphNode)go();else{sideStore.set('projects-view',v);kbNav('.side-sub a[data-graph-sub="projects"]')()}}})):[]},
 {id:'board-new',group:'Actions',label:'New board',keywords:'projects board stages kanban',when:()=>!$('#people').hidden&&graphShown==='projects'&&!!document.querySelector('#people-view [data-board-new]'),run:()=>lazyOpen('graph',()=>edOpen())},
 {id:'event-new',group:'Actions',label:'New event',keywords:'event meeting calendar appointment add create invite',run:()=>lazyOpen('calendar',()=>calNew())},
 {id:'project-new',group:'Actions',label:'New project',keywords:'project deal opportunity add create crm',run:()=>lazyOpen('graph',()=>pjOpen())},
 {id:'person-new',group:'Actions',label:'New person',keywords:'person contact add create crm people',run:()=>lazyOpen('graph',()=>recOpen('person'))},
 {id:'org-new',group:'Actions',label:'New organization',keywords:'organisation organization company account add create crm',run:()=>lazyOpen('graph',()=>recOpen('org'))},
 {id:'project-edit',group:'Actions',label:'Edit this project',keywords:'project rename value notes people stage',when:()=>!$('#people').hidden&&/^project:/.test(graphNode||''),run:()=>lazyOpen('graph',()=>pjOpen({node:graphNode}))},
 {id:'project-won',group:'Actions',label:'Mark this project done or won',keywords:'project won done finish close deal',when:()=>!$('#people').hidden&&/^project:/.test(graphNode||''),run:()=>lazyOpen('graph',()=>pjOpen({node:graphNode,mode:'won'}))},
 {id:'project-lost',group:'Actions',label:'Mark this project lost',keywords:'project lost close deal',when:()=>!$('#people').hidden&&/^project:/.test(graphNode||''),run:()=>lazyOpen('graph',()=>pjOpen({node:graphNode,mode:'lost'}))},
 {id:'board-edit',group:'Actions',label:'Edit this board',keywords:'board stages rename',when:()=>!$('#people').hidden&&graphShown==='projects'&&!!document.querySelector('#people-view [data-board-edit]'),run:()=>document.querySelector('#people-view [data-board-edit]').click()},
 {id:'go-boards',group:'Go to',each:()=>(graphMineBoards||(graphBoards.length?graphBoards:graphBoardList)).filter(b=>!b.team).map(b=>({id:'go-board-'+b.id,label:t('Board: {}',b.name),keywords:'projects board kanban '+b.name,run:()=>{boardShown=b.name;sideStore.set('board-shown',b.name);sideStore.set('projects-view','board');if(!$('#people').hidden&&graphShown==='projects'&&!graphNode)lazyRun('graph',()=>{projectsViewSet('board');boardRedraw()});else kbNav('.side-sub a[data-graph-sub="projects"]')()}}))});
actBefore('sidebar',
 {id:'open-browser',group:'Actions',label:'Open the browser',keywords:'browser /browser chrome',when:()=>kbHas($('#open-browser'))&&!!$('#open-browser').getAttribute('href'),run:()=>$('#open-browser').click()},
 {id:'theme',group:'Actions',label:()=>document.documentElement.dataset.theme==='light'?'Switch to dark mode':'Switch to light mode',keywords:'theme light dark mode appearance',run:()=>$('#theme-toggle').click()});
actBefore('shortcuts',
 {id:'refresh',group:'Actions',label:'Refresh',keywords:'reload update',run:()=>refresh()});
actBefore('card-chat',
 {id:'card-open',group:'This to-do',label:'Open the chat',keywords:'to-do card chat open',when:c=>c.card&&!c.chat,run:c=>chatGo(c.id)});
actBefore('card-snooze',
 {id:'card-project',group:'This to-do',label:'Put on a project',keywords:'project board link change',when:c=>!!c.card,run:c=>cardProjectPick(c.id,document.getElementById('task-'+c.id)||document.body)});
actBefore('',
 {id:'card-change',group:'This to-do',label:'Ask for changes',keywords:'edit feedback change how',when:c=>!!kbBtn(c,'[data-choice="change"]'),run:c=>kbBtn(c,'[data-choice="change"]').click()},
 {id:'card-reject',group:'This to-do',label:'Not needed',keywords:'dismiss reject',when:c=>!!kbBtn(c,'[data-choice="reject"]'),run:c=>kbBtn(c,'[data-choice="reject"]').click()},
 {id:'card-handoff',group:'This to-do',label:'Hand off…',keywords:'teammate fleet delegate',review:true,when:c=>!!c.id&&!!document.querySelector(`#suggestions [data-fleet-handoff="${CSS.escape(c.id)}"]`),run:c=>document.querySelector(`#suggestions [data-fleet-handoff="${CSS.escape(c.id)}"]`).click()},
 // Hand to Codex / Claude Code: opens the brief sheet to read and edit; only its own Send there hands it over.
 {id:'card-agent',group:'This to-do',review:true,each:c=>c.card&&canAgent(c.card)?agentTools().map(t=>({id:'card-agent-'+t.id,label:window.t('Hand to {}',t.name)+'…',keywords:'agent codex claude code',review:true,run:()=>agentHand(c.id,t.id)})):[]},
 {id:'card-agent-open',group:'This to-do',each:c=>{const j=c.card?.agent_job;return j?.url&&/^(https:\/\/|codex:\/\/threads\/)/.test(j.url)?[{id:'card-agent-open',label:agentApp(j),keywords:'codex claude open thread',run:()=>j.opens_later?toast(t(AGENT_LATER)):window.open(agentHref(j),'_blank','noopener,noreferrer')}]:[]}},
 // Sends: only the Send dialog with the draft to read, its recipients and its own Send now.
 {id:'card-review-send',group:'This to-do',review:true,each:c=>c.card?.status==='prepared'?taskActions(c.card).filter(a=>SEND_KINDS.includes(a.kind)&&!a.state?.status).map(a=>({id:'card-review-'+a.kind,label:t('Review {}',t(SEND_WORD[a.kind]||'the draft'))+'…',keywords:'send draft review',review:true,run:()=>openSend(c.id,a.revision)})):[]});
