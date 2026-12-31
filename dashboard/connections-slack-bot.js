// A lazy part (dashboard_parts.LAZY 'slackbot'): The Machine in Slack (docs/slack-bot.md), the team's bot, as a row in
// Connections, Chat, right after the Slack cards (or last there without one). Only while the cloud says it is on for
// this person (state.slack_bot, machine/bot connection): where it answers, or Add to Slack, the cloud's page in the
// browser. shell-render.js asks for this part once the status has it; from then on every drawing of the cards
// (drawConnectors, connections-cards.js) puts the row back in its place.
const botRow=b=>html`<article data-group="chat" class="conn-bot"><div class="conn-row">${connLogo({service:'slack'})}<span class="conn-row-text"><span class="conn-name">${t('The Machine in Slack')}</span><small>${b.in.length?t('In {}: mention it or write to it, and your own Machine answers.',b.in.join(', ')):t('Your team mentions it or writes to it, and each person’s own Machine answers.')+(b.add&&state.main_chat?' '+t('Your company’s Slack admins may be able to export direct messages.'):'')}</small>${b.add&&!b.in.length?html`<a class="browser-link" href="${safeHref(b.add)}" target="_blank" rel="noopener">${t('Add to Slack')} ↗</a>`:''}</span></div></article>`;
function slackBot(){const box=$('#connectors'),b=state.slack_bot;box?.querySelector(':scope>.conn-bot')?.remove();if(!box||!b?.in)return;
 const tp=document.createElement('template');setHTML(tp,botRow(b));const row=tp.content.firstElementChild;row.hidden=connShown!=='chat';
 const slack=new Set((state.connectors||[]).filter(c=>c.service==='slack'&&healthGroup(c)==='chat').map(c=>c.id)),last=[...box.children].findLast(a=>slack.has(a.dataset.conn));
 const extra=box.querySelector(':scope>.conn-extra');if(last)last.after(row);else if(extra)extra.before(row);else box.append(row)}
const drawCards=drawConnectors;drawConnectors=()=>{drawCards();slackBot()};
