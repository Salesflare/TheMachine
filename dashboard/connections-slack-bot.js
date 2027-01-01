// A lazy part (dashboard_parts.LAZY 'slackbot'): The Machine in Slack (docs/slack-bot.md), the team's bot, as a row in
// Connections, Chat, right after the Slack cards (or last there without one). Only while the cloud says it is on for
// this person (state.slack_bot, machine/bot connection): where it answers, Add to Slack, or Allow for what it can't
// do there yet: read files, see reactions. shell-render.js asks for this part once the status has it; from then on every drawing of the cards
// (drawConnectors, connections-cards.js) puts the row back in its place.
let botSaid='',botWant='',botTimer=0,botUntil=0;  // botSaid: 'add', or 'files' and 'reactions', done just now; botWant: the one Slack's page is open for
function botRow(b){const names=b.in.join(', '),no=['files','reactions'].filter(k=>b[k]),go=(fleet,label)=>html`<button type="button" data-bot-add="${fleet}" data-bot-allow="${no.join(' ')}">${label}</button>`,
  lacks=(k,one,some)=>!b[k]?'':b.in.length>1?t(some,b[k].in.join(', ')):t(one),now=(k,s)=>botSaid.includes(k)&&!b[k]?t(s):'',words=(...x)=>x.filter(Boolean).join(' '),did=words(now('files','It can read files now.'),now('reactions','It can see reactions now.')),use=t('Mention it or write to it, and your own Machine answers.');
 return html`<article data-group="chat" class="conn-bot"><div class="conn-row">${connLogo({service:'slack'})}<span class="conn-row-text"><span class="conn-name">${t('The Machine in Slack')}</span><small${botSaid?html` role="status"`:''}>${
  !b.in.length?t('Your team mentions it or writes to it, and each person’s own Machine answers.')+(b.add&&state.main_chat?' '+t('Your company’s Slack admins may be able to export direct messages.'):'')
  :botSaid==='add'?html`<b>${t('Added to {}.',names)}</b> ${use}`:did?html`<b>${did}</b>`:t('In {}: mention it or write to it, and your own Machine answers.',names)}</small>${
  no[0]?html`<small>${words(lacks('files','Can’t read files yet.','Can’t read files yet in {}.'),lacks('reactions','Can’t see reactions yet.','Can’t see reactions yet in {}.'),
   b.reactions&&t('Once allowed, a 👍 in your direct messages with it can be your answer. Everything else works without it.'))}</small>${go(b[no[0]].fleet,t(no[1]?'Allow files and reactions':b.files?'Allow files':'Allow reactions'))}`:b.add?go(b.add,t('Add to Slack')):''}</span></div></article>`}
function slackBot(){const box=$('#connectors'),b=state.slack_bot;box?.querySelector(':scope>.conn-bot')?.remove();if(!box||!b?.in)return;
 const tp=document.createElement('template');setHTML(tp,botRow(b));const row=tp.content.firstElementChild;row.hidden=connShown!=='chat';
 const slack=new Set((state.connectors||[]).filter(c=>c.service==='slack'&&healthGroup(c)==='chat').map(c=>c.id)),last=[...box.children].findLast(a=>slack.has(a.dataset.conn));
 const extra=box.querySelector(':scope>.conn-extra');if(last)last.after(row);else if(extra)extra.before(row);else box.append(row)}
const drawCards=drawConnectors;drawConnectors=()=>{drawCards();slackBot()};
// Its button: Slack's own page. A hosted Machine's comes back in this tab, a self-hosted one's in the tab it opens; the
// apps open it in the browser or the phone's sign-in sheet, which leads back here (#connect=slack_bot, botBack).
document.addEventListener('click',async e=>{const b=e.target.closest('[data-bot-add]');if(!b)return;b.disabled=true;
 const allow=b.dataset.botAllow,app=DEV.phoneApp||window.machinePhone||window.machineDesktop;
 try{const r=await connectPost('fleet_slack_add',{fleet:b.dataset.botAdd,files:!!allow,desktop:!!window.machineDesktop});
  localStorage['slack-bot']=botWant=allow||'add';botSaid='';
  const tab=app||state.manage_url?null:window.open('about:blank','_blank');if(tab){tab.opener=null;tab.location.href=r.url}else location.assign(r.url);
  botUntil=Date.now()+6e5;botWait()}catch(err){errCaught(err);toast(err.message,true)}finally{b.disabled=false}});
// While Slack's page is open elsewhere: this page says it too, once it is there
function botWait(){clearTimeout(botTimer);if(botWant&&Date.now()<botUntil)botTimer=setTimeout(async()=>{if(!document.hidden)await botLook();botWait()},4e3)}
async function botLook(){try{const b=state.slack_bot=(await connectPost('fleet_slack_state')).slack_bot;
  if(b&&(botWant==='add'?b.in.length:botWant&&botWant.split(' ').some(k=>!b[k]))){botSaid=botWant;botWant='';delete localStorage['slack-bot']}slackBot()}catch(e){errCaught(e)}}
// Back from Slack (openConnectLink): how: nothing when it is done, 'stopped', or f_…, why it was refused, which the account keeps
async function botBack(how){location.hash='#connections=chat';
 if(!how){botWant||=localStorage['slack-bot']||'';return botLook()}
 botWant='';delete localStorage['slack-bot'];let why='';
 if(how!=='stopped')try{why=(await request('/_machine/connect-state?s=slack_bot&c='+encodeURIComponent(how))).error}catch(e){errCaught(e)}
 toast(why||t('That sign-in didn’t finish.'),true)}
