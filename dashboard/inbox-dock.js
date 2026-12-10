// The floating info pane lives outside the Inbox, so it follows a page mark while the dock is visible.
PAGE_MARKS.push(['m-ci-docked','#conversations.ib-split:not([hidden])>#ib-pane>.ib-in[open]+.ci-dock:not([hidden])']);pageMarks();
// With 400px each for the list and info, 1620px leaves room for the 760px email column and its gutters.
// Measure the Inbox, since its room changes with the dashboard's navigation as well as the window.
function ibDocked(d){return ibOn&&d.classList.contains('ib-in')&&d.closest('#conversations').clientWidth>=1620}
function ibDock(d,s,v){d.ciOff?.();if(!d.classList.contains('ib-in'))return;
 const a=make('aside',{class:'ci-dock','aria-label':t('Conversation info')}),h=!v&&$('#send-title').firstElementChild;
 const sync=()=>{const hide=!ibDocked(d);if(a.hidden===hide)return;a.hidden=hide;
  if(h){h.role=hide?'button':null;h.tabIndex=hide?0:-1}
  d.kebabShow(false);
  if(!hide&&!a.firstChild){lazyPart('pushed').catch(errCaught);lazyRun('replyinfo',()=>ciLoad(a,s,v))}};
 const ro=new ResizeObserver(sync),stop=d.ciOff=()=>{ro.disconnect();a.remove();d.removeEventListener('close',closed)};
 const closed=()=>{if(!d.open)stop()};
 a.hidden=true;d.after(a);ro.observe(d.closest('#conversations'));d.addEventListener('close',closed);sync()}
