// The setup card's first step (setupRender, setup-card.js says what it is): a lazy part, as only a Machine without mail or a calendar needs it
// 'both', 'mail', 'calendar' or '' (nothing missing, put away, or a hosted Machine's Needs you line says it)
const setupFirst=()=>{const s=state.setup_card,closed=new Set(s.dismissed||[]),mail=(state.connectors||[]).some(c=>SETUP_MAIL.includes(c.service));
 if(!mail)return closed.has('mail')||setupStep()?.action==='Connect mail'?'':s.calendar||closed.has('calendar')?'mail':'both';
 return s.calendar||closed.has('calendar')||setupStep()?'':'calendar'};
const SETUP_FIRST_STEPS={both:'mail,calendar',mail:'mail',calendar:'calendar'};
const setupFirstHTML=k=>{const x=html`<button type="button" class="setup-x setup-main" data-setup-dismiss="${SETUP_FIRST_STEPS[k]}" aria-label="${t('Dismiss')}" title="${t('Dismiss')}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></button>`;
 // the calendar: one line, like the setup to-do's rows (its Connect is the calendar row's, setupClick)
 if(k==='calendar')return html`<ul class="setup-rows"><li class="setup-row" data-step="calendar">${setupSvg('calendar')}<span class="setup-label">${t('Connect your calendar')}</span><button type="button" class="setup-go" data-setup-go="calendar">${t('Connect')}</button>${x}</li></ul>`;
 return html`<div class="setup-head"><strong>${k==='both'?t('Connect your mail and calendar to get your first to-dos.'):t('Connect your mail to get your first to-dos.')}</strong>${x}</div><div class="setup-mail actions"><button type="button" class="primary" data-connect-open="gmail">${t('Gmail')}</button><button type="button" data-connect-open="outlook">${t('Outlook')}</button><button type="button" data-connect-open="imap">${t('Other email')}</button></div>`};
// Draws it into the card when it applies (may: setupFirstMay), and says which it drew
function setupFirstDraw(el,may){const k=may?setupFirst():'';el.classList.toggle('sf-mail',!!k&&k!=='calendar');el.classList.toggle('sf-one',k==='calendar');
 if(k){el.setAttribute('aria-label',k==='calendar'?t('Connect your calendar'):t('Connect mail'));const h=String(setupFirstHTML(k));if(el.dataset.html!==h){setHTML(el,raw(h));el.dataset.html=h}}
 return k}
