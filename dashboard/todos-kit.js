// The kit the dashboard shares with the apps connected AIs draw (ai_apps.py): a to-do's status words and tones, Do it
// and Review and send. Which buttons a to-do has is controls() in machine/cards.py, for the apps as for Telegram.
// A to-do's status as its chip says it, and the chip's tone
const label=v=>({pending:'Needs you',accepted:'Accepted',prepared:'Prepared',rejected:'Not needed',snoozed:'Later',instructions:'Changes requested',completed:'Done'}[v]||v);
const tone=v=>({pending:'amber',accepted:'lavender',instructions:'lavender',prepared:'mint',snoozed:'lavender',completed:'mint',rejected:'muted'}[v]||'muted');
// Do it, named for what its steps write, else Do it: never a verb that sounds done by itself (it only prepares: DO_TIP)
const DO_TIP='Prepares it. You check it before anything is sent.',NUDGE='Write a nudge',chasing=s=>s.labels?.accept===NUDGE&&s.preparation_status!=='blocked',DO_LABELS=['Do it',NUDGE,'Write reply','Write email','Write message','Write it'];
// "Send reply" reads "Review and send reply": a known label whole, "to Sam" by its pattern, else the start translated
function reviewSend(label){const whole=label.replace(/^Send\b/,'Review and send'),rest=label.replace(/^Send\b\s*/,''),to=/^to (.+)$/.exec(rest);
 return !rest?t('Review and send'):I18N.cat?.[whole]!=null||I18N.en[whole]!=null?t(whole):to?t('Review and send to {}',to[1]):t('Review and send')+' '+rest}
const todoUndoMs=15000;
const todoDecisionStatus={complete:'completed',reject:'rejected',snooze:'snoozed',accept:'accepted'};
const todoLeaves=a=>['complete','reject','snooze','send'].includes(a);
const todoSaid=(a,status)=>a==='complete'||a==='reject'?t(a==='complete'||status==='completed'?'Marked done':'Marked not needed'):
 t(({accept:'I’ll prepare it.',other:'Changes saved.',undo:'Reopened.',reopen:'Reopened.'})[a]||'Saved.');
const todoSnoozed=(when,tomorrow)=>when?t(tomorrow?'Snoozed until tomorrow {}.':'Snoozed until {}.',when):t('Snoozed.');
const snoozeConfirming=s=>s?.snooze_status==='confirming',snoozeUnconfirmed=s=>s?.snooze_status==='send_unconfirmed';
const todoSendPhase=s=>snoozeUnconfirmed(s)?'unconfirmed':snoozeConfirming(s)?'checking':s?.retry_ok?'failed':
 ({queued:'sending',uncertain:'checking',done:'sent',blocked:'failed',undone:'cancelled'})[s?.status]||s?.status;
