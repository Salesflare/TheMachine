// The setup card's first step (setupRender, setup-card.js says what it is): a lazy part, as only a Machine without mail or a calendar needs it
// 'step' (a hosted Machine's missing AI, setupStepOn), 'both', 'mail', 'calendar' or '' (nothing missing, or put away)
const setupFirst=()=>{const need=setupStepOn()&&setupStep();if(need)return need.action==='Connect mail'?'mail':'step';const s=state.setup_card,closed=new Set(s.dismissed||[]),mail=(state.connectors||[]).some(c=>SETUP_MAIL.includes(c.service));
 if(!mail)return closed.has('mail')?'':s.calendar||closed.has('calendar')?'mail':'both';
 return s.calendar||closed.has('calendar')||setupStep()?'':'calendar'};
const SETUP_FIRST_STEPS={both:'mail,calendar',mail:'mail',calendar:'calendar'};
// Hosted: the AI comes first (setupStep), with one main button to its place on the account's setup page. Then mail, the same
// three buttons as everywhere, with no ×: nothing works without it. Where the account offers Included AI (aiOffer, shell-ai-offer.js) that is the main button while no
// AI was picked, their own a link beside it; with an AI that failed it is the other way around.
const setupStepHTML=()=>{const s=setupStep(),a=s.url.endsWith('#model')&&self.aiOffered?.v,offer=a?.offered&&a.source!=='included'&&!a.used_up,late=offer&&a.lapsed,first=offer&&s.action==='Pick your AI'&&state.review_live.first_look.why==='model';
 if(offer&&a.want==='included')return html`<div class="setup-head"><strong>${t('Setting up Included AI…')}</strong></div>`;
 const own=html`<a class="${first?'setup-more':'btn-link primary'}" href="${safeHref(s.url)}"${late||s.sheet?html` data-ai-sheet="${late?a.lapsed.toLowerCase():s.sheet}"`:''}>${late?t('Sign in again'):t(s.action)}</a>`,
  included=offer?html`<button type="button" class="${first?'primary':'setup-more'}" data-ai-offer>${t('Use Included AI')}</button>`:'';
 return html`<div class="setup-head"><strong>${late?t('Your {} sign-in didn’t finish.',a.lapsed):t(s.text)}</strong></div><div class="setup-mail actions">${first?[included,own]:[own,included]}</div>`};
const setupFirstHTML=k=>{if(k==='step')return setupStepHTML();const x=setupStepOn()?'':html`<button type="button" class="setup-x setup-main" data-setup-dismiss="${SETUP_FIRST_STEPS[k]}" aria-label="${t('Dismiss')}" title="${t('Dismiss')}">${raw(SETUP_X)}</button>`;
 // the calendar: one line, like the setup to-do's rows (its Connect is the calendar row's, setupClick)
 if(k==='calendar')return html`<ul class="setup-rows"><li class="setup-row" data-step="calendar">${setupSvg('calendar')}<span class="setup-label">${t('Connect your calendar')}</span><button type="button" class="setup-go" data-setup-go="calendar">${t('Connect')}</button>${x}</li></ul>`;
 return html`<div class="setup-head"><strong>${k==='both'?t('Connect your mail and calendar to get your first to-dos.'):t('Connect your mail to get your first to-dos.')}</strong>${x}</div><div class="setup-mail actions"><button type="button" class="primary" data-connect-open="gmail">${t('Gmail')}</button><button type="button" data-connect-open="outlook">${t('Outlook')}</button><button type="button" data-connect-open="imap">${t('Other email')}</button></div>`};
// Draws it into the card when it applies (may: setupFirstMay), and says which it drew
function setupFirstDraw(el,may){const k=may?setupFirst():'';el.classList.toggle('sf-mail',!!k&&k!=='calendar');el.classList.toggle('sf-step',k==='step');el.classList.toggle('sf-one',k==='calendar');
 if(k){el.setAttribute('aria-label',k==='calendar'?t('Connect your calendar'):k==='step'?t(setupStep().action):t('Connect mail'));const h=String(setupFirstHTML(k));if(el.dataset.html!==h){setHTML(el,raw(h));el.dataset.html=h}}
 return k}
