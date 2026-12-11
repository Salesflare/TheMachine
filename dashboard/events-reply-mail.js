// A lazy part (dashboard_parts.LAZY 'replymail'): an email's reply window as a mail app's, past its box (replyMore runs
// it, events-reply-more.js), all of it undone as the window closes.
// - Its head as a chat's (replyChat): the person's photo (else their initials) with the mail mark on it, their name,
//   and "Email · their address" under it; with more than one person their first names, "Mila, Theo, Ann", as a group chat's
//   (message_reply's group), and "Email · 3 people", never one person's photo or name alone (message_reply sends no
//   photo for a group). The subject is the page's title under it (gmThread). A tap anywhere on the head opens
//   Conversation info (events-reply-info.js).
// - Its thread and compose as Gmail's: gmThread (events-reply-gmail.js), each body as the viewer
//   draws it (mailBodies, events-email-frame.js).
function replyMail(d,s,box,undo,on){const h=$('#send-title'),title=h.textContent,p=s.person,g=!p&&s.group,[q]=mailPeople(s.who),x=p?.name||(g?g.join(', '):q?mailName(q)||q.addr:String(s.who||'')),a=p?.line||q?.addr;
 replyHead(h,p||s,x,[t('Email'),g?t(['{} person','{} people'],g.length):a!==x&&a].filter(Boolean).join(' · '));undo.push(()=>h.textContent=title);
 gmThread(d,s,box,undo,on)}
