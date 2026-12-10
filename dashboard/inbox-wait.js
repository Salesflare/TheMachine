// A lazy part (dashboard_parts.LAZY 'ibwait', loaded as the Inbox goes side by side, inbox-split.js): the right while
// nothing shows there (.ib-empty, its quiet word's place). Pick a conversation; one picked, at once its head (the row's photo
// and name, its first two) over Loading…; one that didn't open (the Machine away or restarting), its head over why
// and Try again. Drawn anew each time, never added to. Never the reply window's bare box: that shows only once all
// of it is here (openReply).
function ibWait(id,item,why){$('#ib-pane>.ib-empty').replaceChildren(...id?[make('div',{class:'ib-wait'},[...item?.querySelector(IB_IN.row).children||[]].slice(0,2).map(x=>x.cloneNode(1)))]:[],
 make('p',{role:'status'},id?why||t('Loading…'):t('Pick a conversation'),why&&Object.assign(make('button',{type:'button'},t('Try again')),{onclick:()=>ibOpen(id,0)})))}
// Opened on the right (ibOpen, while its address still names it; row: its row's button): one that can be answered in
// the reply window (events-reply-window.js), else the message viewer with why (ibOpenRow). One that didn't open (the
// latest asked only: openReply), why.
async function ibGo(id,row,reply){await lazyPart('ibdock').catch(errCaught);
 if(ibHash()!=id)return;ibId=id;
 if(!row)return lazyRun('replychat',()=>msgRoute({ev:id,docked:ibHash}));if(!reply)return ibOpenRow(row,id,0);
 const no=why=>{if(ibHash()==id){ibWant=null;ibWait(id,ibOf(row),why)}};lazyPart('replywin').then(()=>openReply(id,no),e=>no(e.message))}
