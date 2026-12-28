// Admin (machine/admin/page.py, flag `admin`): search, then a tab each for what is on its way, returns and warranty, subscriptions,
// vouchers and every purchase (#admin/<tab>). A line shows its title, one quiet line and one value; a press on it opens what is known and the messages that say
// so. ✕ (a computer: on hover and focus) or Not right in the opened line takes it off: off that section only, or, under All
// purchases, the purchase itself. Undo brings it back. "Not sure" stands only where the person can settle it there.
const puView=$('#admin');let puData=null,puFound=null,puAsk=0,puFindAsk=0,puOpen='',puFiles={},puFindTimer=0;
const puPost=a=>sharePost('admin_page',a);
const puOops=e=>{errCaught(e);toast(e.message,true)};
const puDate=v=>{const[y,m,d]=String(v).slice(0,10).split('-');return new Date(+y,m-1,+d)};
const puThisYear=v=>String(v).slice(0,4)===puData.today.slice(0,4);
const puDay=(v,week)=>localeDate(puDate(v),DL,{...(week?{weekday:'short'}:{}),day:'numeric',month:'short',...(puThisYear(v)||Math.abs(puDays(v))<200?{}:{year:'numeric'})}).replace(/ /g,'\u00a0');  // early January says no year in December
const puDays=v=>Math.round((puDate(v)-puDate(puData.today))/864e5);
// An amount in its currency; one the message gives only a shared sign for ("$") keeps that sign
const puMoney=(v,c)=>{if(!v)return '';if(/^[A-Z]{3}$/.test(c||''))try{return new Intl.NumberFormat(DL,{style:'currency',currency:c}).format(+v)}catch{}
 const n=(+v).toLocaleString(DL,{minimumFractionDigits:2,maximumFractionDigits:2});return /^\p{L}/u.test(c||'')?n+' '+c:(c||'')+n};
const puShort=(s,n=26)=>s.length>n?s.slice(0,n-1).trimEnd()+'…':s;
// [before, the thing, after]: "Phone" and " and 1 more", so only the thing's own name is ever cut
const puNamed=r=>{const i=r.items||[],name=r.name||i[0]?.name||(r.only_parcel||r.parcels&&!r.total?t('Parcel'):r.number?t('Order {}',r.number):t('Purchase')),[a,b='']=i.length>1?t('{0} and {1} more','\0',i.length-1).split('\0'):['',''];return [a,name,b]};
const puName=(r,most=999)=>{const[a,name,b]=puNamed(r);return a+puShort(name,most-a.length-b.length)+b};
const puCarrier=i=>i.carrier||t('Parcel');
const puMail=(event,text)=>event<0?html`<span>${t('Added by hand')}</span>`:html`<button type="button" class="pu-a" data-pu-mail="${event}">${text}</button>`;
const puTrack=i=>/^https:\/\//.test(i.link||'')?html`<a class="pu-a" href="${i.link}" target="_blank" rel="noopener noreferrer">${t('Track at {}',i.carrier)}</a>`:'';
// Parts of the quiet line, the shop first. A short part never breaks, and the dot stays with the part after it
const puMeta=([shop,...list])=>html`<span class="pu-m"><span class="pu-s" data-full="${shop}">${shop}</span>${list.filter(Boolean).map((x,i)=>{const cut=typeof x==='string'&&x.length>25?x.indexOf(' '):-1;return html` <span>${i||shop?raw('<i>·&nbsp;</i>'):''}${cut<0?x:x.slice(0,cut)}</span>${cut<0?'':x.slice(cut)}`})}</span>`;
// The dot that would start the second line goes out and holds the break there; a shop's name is cut only when the quiet line would need a third line
function puFit(){const lines=[...puView.querySelectorAll('.pu-m')],set=(m,n)=>{const s=m.querySelector('.pu-s'),left=m.getBoundingClientRect().left;s.textContent=puShort(s.dataset.full,n);
  const dots=[...m.querySelectorAll('i')];for(const d of dots)d.hidden=false;const first=dots.find(d=>d.getBoundingClientRect().left-left<1);if(first)first.hidden=true;
  return m.scrollHeight<=m.clientHeight+1};
 for(const m of lines.filter(m=>m.offsetHeight>28||m.querySelector('[hidden]')||m.querySelector('.pu-s').textContent!==m.querySelector('.pu-s').dataset.full)){let most=m.querySelector('.pu-s').dataset.full.length;if(set(m,most))continue;
  let low=8;while(most-low>1){const n=low+most>>1;if(set(m,n))low=n;else most=n}set(m,low)}
 for(const s of puView.querySelectorAll('.pu-t[aria-expanded=false]>span')){const full=s.dataset.full;s.textContent=full;let low=1,most=full.length;if(s.scrollWidth<=s.clientWidth)continue;
  while(most-low>1){const n=low+most>>1;s.textContent=puShort(full,n);if(s.scrollWidth<=s.clientWidth)low=n;else most=n}s.textContent=puShort(full,low)}}  /* cut here, not by CSS: that leaves a gap before "and 1 more" */
const puSure=html`<span class="pu-q">${t('Not sure')}</span>`;
const puFrom=(k,what)=>k.how==='worked out'?k.return_days?t(k.from==='delivery'?['{} day from delivery','{} days from delivery']:['{} day from the order','{} days from the order'],k.return_days):
 k.warranty_months?k.warranty_months%12?t(k.from==='delivery'?['{} month from delivery','{} months from delivery']:['{} month from the order','{} months from the order'],k.warranty_months):t(k.from==='delivery'?['{} year from delivery','{} years from delivery']:['{} year from the order','{} years from the order'],k.warranty_months/12):'':'';
const puRole=p=>({order:t('Order'),invoice:t('Invoice'),receipt:t('Receipt'),refund:t('Refund'),parcel:t('Parcel'),warranty:t('Warranty'),return:t('Return'),canceled:t('Canceled'),contract:t('Contract')}[p.role]||t('Email'));

// ---- the four kinds of line: [quiet line, value, small line under it, its color, links]
const puComing=r=>(r.parcels||[]).filter(i=>i.state!=='delivered'&&i.state!=='returned');
const puUrgent=i=>({pickup:0,out:1}[i.state]??2)+(i.expected||'9999');
const puFirst=r=>puComing(r).sort((a,b)=>puUrgent(a)<puUrgent(b)?-1:1)[0]||{};
// Long past its day and not a word of trouble (machine/admin/lines.py, ARRIVED_DAYS)
const puGone=(i,r)=>!r.waiting&&puDays(i.expected)<-7&&!['pickup','delayed','problem'].includes(i.state);
// Its day passed, and nothing says where it is or that something is wrong
const puLate=r=>{const i=puFirst(r);return !!i.expected&&i.expected<puData.today&&!['pickup','out','problem'].includes(i.state)};
function puWay(r){const i=puFirst(r),shop=r.supplier||puCarrier(i),day=i.expected,at=i.at&&puDay(i.at),late=day&&day<puData.today,track=puTrack(i),place=puShort(i.place||'',innerWidth<560?20:30);
 if(i.state==='pickup')return [[shop,i.place?i.code?t('At {0}, code {1}',place,i.code):t('At {}',place):i.code?t('Code {}',i.code):t('Waits at a pickup point')],t('Pick up'),i.until?t('by {} (a day)',puDay(i.until,true)):'','soon'];
 if(i.state==='out')return [[shop,t('Out for delivery'),track],i.at.slice(0,10)===puData.today||day===puData.today?t('Today'):day&&!late?puDay(day,true):at,'','go'];
 const said=i.state==='delayed'?t('Delayed on {}',at):i.back?t('Went back to the shop on {}',at):i.state==='problem'?t('Something went wrong on {}',at):i.state==='shipped'?t('Shipped {}',at):t('Ordered {}',puDay(r.bought_on));
 if(late||!day&&i.state==='delayed'||i.state==='problem')return [[shop,said,track],late?t('Late'):i.state==='problem'?t('Problem'):t('Delayed'),late?t('was due {}',puDay(day)):'','bad'];
 return [[shop,said,track],day?puDays(day)===0?t('Today'):puDays(day)===1?t('Tomorrow'):puDay(day,true):'','','']}
function puMaybe(r){const i=puFirst(r),at=i.at&&puDay(i.at);
 return [[r.supplier||puCarrier(i),i.state==='out'?t('Out for delivery'):i.state==='shipped'?t('Shipped {}',at):at||t('Ordered {}',puDay(r.bought_on)),puTrack(i)],'',i.expected?t('was due {}',puDay(i.expected)):'','',[html`<button type="button" class="pu-a" data-pu-do="waiting">${t('Still on its way')}</button>`]]}
function puBack(r){const k=r.return,left=k.day&&puDays(k.day);
 if(!k.day)return [[r.supplier||'',puMoney(r.total,r.currency),t('No email says it arrived')],puSure];
 return [[r.supplier||'',puMoney(r.total,r.currency),puFrom(k)],t('until {}',puDay(k.day,true)),left?t(['{} day left','{} days left'],left):t('Last day'),left<4?'soon':'']}
const puInvoice=r=>r.papers.find(p=>p.event>0&&p.role==='invoice')||r.papers.find(p=>p.event>0&&p.role==='receipt');
function puKept(r){const inv=puInvoice(r),w=r.warranty;return [[r.supplier||'',puMoney(r.total,r.currency)],t('until {}',localeDate(puDate(w.day),DL,{month:'short',year:'numeric'}).replace(/ /g,'\u00a0')),'',puDays(w.day)<31?'soon':'',
 [w.event>0?puMail(w.event,t('Warranty')):r.files&&html`<a class="pu-a" href="api/chat-file?id=${r.files[0].id}" target="_blank" rel="noopener">${t('Warranty')}</a>`,inv&&inv.event!==w.event&&puMail(inv.event,inv.role==='invoice'?t('Invoice'):t('Receipt'))].filter(Boolean)]}
function puAll(r){const back=r.refunds?.at(-1);
 return [[r.supplier||t('Unknown shop'),puDay(r.bought_on),r.canceled?t('Canceled'):r.unconfirmed?t('Only an invoice, from a new sender'):back?t('{} refunded',puMoney(back.total,back.currency)):r.paid?t('Paid'):''],puMoney(r.total,r.currency)||(r.unconfirmed?puSure:''),r.total&&r.unconfirmed?puSure:'']}
// A subscription or contract (machine/admin/subs.py): what matters next, and what it costs per period on the right
const puPer=(p,x)=>({week:t('{} a week',x),month:t('{} a month',x),quarter:t('{} every 3 months',x),halfyear:t('{} every 6 months',x),year:t('{} a year',x)}[p]||x);
const puUtility=u=>({electricity:t('Electricity'),gas:t('Gas'),energy:t('Energy'),water:t('Water'),internet:t('Internet'),phone:t('Phone'),tv:t('TV'),heating:t('Heating'),waste:t('Waste')}[u]||'');
const puUp=r=>{const c=r.change;if(!c)return '';const up=+c.price>+r.price,to=puMoney(c.price,c.currency);return c.from?t(up?'Goes up to {} on {}':'Goes down to {} on {}',to,puDay(c.from)):t(up?'Goes up to {}':'Goes down to {}',to)};
function puSubs(r){const ahead=d=>d&&d>=puData.today,soon=d=>ahead(d)&&puDays(d)<8,price=puMoney(r.price,r.currency),next=r.next?.day,rose=r.before?.rose&&r.before.on&&puDays(r.before.on)>-45;
 const what=r.choice==='cancel'&&!r.canceled?t('Canceling'):r.trial&&ahead(r.ends)?t('Trial ends {}',puDay(r.ends)):r.canceled?t('Ends {}',puDay(r.ends)):ahead(r.notice_by)&&puDays(r.notice_by)<61?t('Cancel by {}',puDay(r.notice_by)):ahead(next)?t('Next charge {}',puDay(next)):r.charges.length?t('Last paid {}',puDay(r.charges.at(-1).on)):ahead(r.ends)&&!r.renews?t('Ends {}',puDay(r.ends)):'';
 const urgent=!r.canceled&&r.choice!=='cancel'&&(r.trial&&soon(r.ends)||soon(r.notice_by));
 return [[puUtility(r.utility),what,puUp(r)||(rose?t('Was {}',puMoney(r.before.price,r.currency)):'')],price,r.varies?t('varies'):price&&r.period?puPer(r.period,'').trim():'',urgent||r.change||rose?'soon':'']}
// A voucher, inspection or certificate (machine/admin/documents.py): until when it counts, and what a voucher is worth
const puKind=r=>({voucher:t('Voucher'),inspection:t('Inspection'),certificate:t('Certificate')}[r.document]);
const puCounts=r=>r.ends?t(r.document==='inspection'?'Check again by {}':'Valid until {}',puDay(r.ends)):'';
function puDocs(r){return [[puKind(r),r.supplier!==r.name&&r.supplier,puCounts(r)],puMoney(r.price,r.currency),'',r.ends&&puDays(r.ends)<31?'soon':'']}
const PU={way:puWay,maybe:puMaybe,back:puBack,kept:puKept,subs:puSubs,docs:puDocs,all:puAll};

function puRow(r,kind){const[meta,value,small,cls='',links=[]]=PU[kind](r),twin=r.same&&!['subs','docs'].includes(kind),key=kind+':'+r.id,open=puOpen===key,came=kind==='way'||kind==='maybe',name=puName(r),[a,thing,b]=puNamed(r);
 return html`<li data-pu="${key}"><div class="pu-line${came?html` pu-tick`:''}">${came?html`<button type="button" class="pu-ok" data-pu-do="arrived" title="${t('It arrived')}" aria-label="${t('It arrived: {}',name)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 12.5l3.4 3.4L17 9"/></svg></button>`:''}<div><button type="button" class="pu-t" aria-expanded="${open}" aria-label="${name}" translate="no">${a}<span data-full="${thing}">${thing}</span>${b}</button>${puMeta(meta)}${links.length||twin?html`<span class="pu-links">${links}${twin&&!open?html`<button type="button" class="pu-a" data-pu-open>${t('Same order?')}</button>`:''}</span>`:''}</div>
 <div class="pu-r ${cls}">${value}${small?html`<small>${small}</small>`:''}</div><button type="button" class="pu-x" data-pu-off title="${t('Not right')}" aria-label="${t('Not right: {}',name)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></button></div>${open?puInside(r,kind):''}</li>`}
// The opened line: each thing known, with the message it is from
const puFact=(facts,name,...value)=>facts.push(html`<dt>${name}</dt><dd>${value}</dd>`),puBy=event=>event>0?html` · ${puMail(event,t('Email'))}`:'';
const puEmails=(r,files,apart)=>r.papers.slice(-12).map(p=>html`<span>${puMail(p.event,puRole(p))} <small>${puDay(p.at)}</small>${apart?html` · <button type="button" class="pu-a" data-pu-apart="${p.event}">${t('Separate')}</button>`:''}${(files?.[p.event]||[]).map(f=>html` · <a class="pu-a" href="api/attachment?id=&event=${p.event}&part=${encodeURIComponent(f.part)}" target="_blank" rel="noopener" translate="no">${puShort(f.name,34)}</a>`)}</span>`);
const puWays=new Map();  // the way out Cancel gave, while the page is open
function puInsideSubs(r){const facts=[],add=(...a)=>puFact(facts,...a),worked=x=>x.how==='worked out'?html` <small>${t('worked out')}</small>`:'',way=puWays.get(r.id),n=Object.values(r.numbers||{});
 if(r.supplier)add(t('Company'),html`<bdi translate="no">${r.supplier}</bdi>`);
 if(r.supplier&&puData.subs.groups.length>1)add(t('Paid by'),html`<select data-pu-payer aria-label="${t('Paid by')}">${puData.subs.groups.map(g=>html`<option value="${g.id}" ${raw(g.id===r.payer?'selected':'')}>${puPayer(g)}</option>`)}</select>`);
 if(r.price)add(t('Price'),r.period?puPer(r.period,puMoney(r.price,r.currency)):puMoney(r.price,r.currency),r.before?html` <small>${r.before.on?t('was {} until {}',puMoney(r.before.price,r.currency),puDay(r.before.on)):t('was {}',puMoney(r.before.price,r.currency))}</small>`:'');
 if(r.change)add(t('New price'),puUp(r),puBy(r.change.event));
 if(r.yearly&&!r.varies&&(r.period!=='year'||r.yearly.how==='settlement'))add(t('A year'),puMoney(r.yearly.total,r.yearly.currency),r.yearly.how==='settlement'?html` <small>${t('last yearly bill')}</small>${puBy(r.yearly.event)}`:worked(r.yearly));
 if(r.next?.day>=puData.today&&!r.canceled)add(t('Next charge'),puDay(r.next.day,true),worked(r.next));
 const out=f=>r.worked?.includes(f)?worked({how:'worked out'}):'';
 if(r.ends)add(r.trial?t('Trial ends'):r.renews?t('Renews after'):t('Contract ends'),puDay(r.ends,true),out('ends'));
 if(r.notice_by)add(t('Cancel by'),puDay(r.notice_by,true),out('notice_by'));
 if(n.length)add(t('Number (a reference)'),html`<bdi translate="no">${n.join(' · ')}</bdi>`);
 if(r.power)add(t('Contracted power'),html`<bdi translate="no">${r.power}</bdi>`);
 if(r.usage)add(t('Used'),(+r.usage.usage).toLocaleString(DL)+' '+(r.usage.unit||''),r.usage.usage_to?html` <small>${t('{} to {}',puDay(r.usage.usage_from||r.usage.usage_to),puDay(r.usage.usage_to))}</small>`:'');
 if(r.charges.length>1)add(t('Payments'),r.charges.slice(-4).reverse().map(c=>html`<span>${puMail(c.event,puDay(c.on))} <small>${puMoney(c.total,c.currency)}</small></span>`));
 const paid=new Set(r.charges.length>1?r.charges.slice(-4).map(c=>c.event):[]),files=puFiles[r.id],mails=r.papers.filter(p=>!paid.has(p.event)||files?.[p.event]?.length);if(mails.length)add(t('Emails'),puEmails({papers:mails},files).reverse());
 const pick=(to,label)=>html`<button type="button" class="${to?'ghost':'quiet'}" data-pu-choose="${to}">${label}</button>`;
 return html`<div class="pu-in"><dl>${facts}</dl>${r.choice==='cancel'&&way?html`<div class="pu-ask">${way.to?html`<label>${t('A draft to {} asks them to cancel it. It goes only when you send it.',way.to)}</label><button type="button" class="primary" data-pu-write>${t('Review and send')}</button>`:''}${way.link?html`<a class="pu-a" href="${safeURL(way.link)}" target="_blank" rel="noreferrer">${t('Open their cancel page')} ↗</a>`:way.to?'':html`<label>${t('Cancel it in their app or on their site.')}</label>`}</div>`:''}
 <div class="pu-ask">${r.kind!=='subscription'||r.canceled?'':r.choice?html`<span>${r.choice==='keep'?t('Kept'):t('Canceling')}</span>${pick('',t('Undo'))}${r.choice==='cancel'&&!way?pick('cancel',t('Show how to cancel')):''}`:html`${pick('keep',t('Keep'))}${pick('cancel',t('Cancel it'))}`}${r.id.startsWith('r:')?'':puButton('fix',t('Correct'))}<button type="button" class="quiet" data-pu-off>${t('Not right')}</button></div>${puFix(r,'subs')}</div>`}
function puInsideDocs(r){const facts=[],add=(...a)=>puFact(facts,...a);
 add(puKind(r),html`<bdi translate="no">${r.name}</bdi>`);
 if(r.supplier&&r.supplier!==r.name)add(t('Company'),html`<bdi translate="no">${r.supplier}</bdi>`);
 if(r.price)add(t('Worth'),puMoney(r.price,r.currency));
 if(r.number)add(t('Number (a reference)'),html`<bdi translate="no">${r.number}</bdi>`);
 if(r.ends)add(r.document==='inspection'?t('Next check'):t('Valid until'),puDay(r.ends,true));
 add(t('Emails'),puEmails(r,puFiles[r.id]));
 return html`<div class="pu-in"><dl>${facts}</dl><div class="pu-ask">${r.document==='voucher'?html`<button type="button" class="ghost" data-pu-off>${t('I used it')}</button>`:''}${puButton('fix',t('Correct'))}<button type="button" class="quiet" data-pu-off>${t('Not right')}</button></div>${puFix(r,'docs')}</div>`}
// What the owner adds or settles themselves (machine/admin/own.py): all of it optional, one form at a time
let puForm='';const puNear={};
const puButton=(d,label,cls='quiet')=>html`<button type="button" class="${cls}" data-pu-do="${d}">${label}</button>`;
function puOwn(r,kind){const form=puForm.startsWith(r.id+' ')?puForm.slice(r.id.length+1):'',items=r.items||[],apart=new Set(r.papers.map(p=>p.event)).size>1;
 if(form==='add')return html`<form class="pu-form" data-pu-details><label>${t('Under warranty until')}<input type="date" name="warranty" min="${r.bought_on}" value="${r.warranty?.day||''}"></label>
  ${items.length>1?html`<label>${t('Item')}<select name="n">${items.map((i,n)=>html`<option value="${n}">${puShort(i.name,60)}</option>`)}</select></label>`:''}
  <label>${t('Serial number')}<input name="serial" maxlength="40" autocomplete="off" value="${items.length>1?'':items[0]?.serial||r.serial||''}"></label>
  <label>${t('Warranty or receipt, a PDF or photo')}<input type="file" name="file" accept="application/pdf,image/*"></label>
  <div class="pu-ask"><button class="primary">${t('Save')}</button>${puButton('',t('Cancel'))}</div></form>`;
 if(form==='near'){const list=puNear[r.id];return html`<div class="pu-near" role="group" aria-label="${t('Which purchase is it from?')}"><p>${!list?t('Loading…'):list.length?t('Which purchase is it from?'):t('No purchase from around that time')}</p>${(list||[]).map(x=>html`<button type="button" class="pu-pick" data-pu-join="${x.id}"><span translate="no">${puName(x,60)}</span><small>${[x.supplier,puDay(x.bought_on),puMoney(x.total,x.currency)].filter(Boolean).join(' · ')}</small></button>`)}<div class="pu-ask">${puButton('',t('Cancel'))}</div></div>`}
 return html`<div class="pu-ask">${r.unconfirmed?html`<button type="button" class="ghost" data-pu-mine>${t('This is mine')}</button>`:''}${puComing(r).length&&kind!=='way'&&kind!=='maybe'?puButton('arrived',t('It arrived'),'ghost'):''}${r.loose?puButton('near',t('Add to a purchase'),'ghost'):puButton('add',t('Add warranty or serial number'))}${apart?puButton(form==='apart'?'':'apart',form==='apart'?t('Done'):t('Separate an email')):''}${puButton('fix',t('Correct'))}<button type="button" class="quiet" data-pu-off>${t('Not right')}</button></div>`}
// A fact put right, for any kind of line, and the same form for a purchase no email tells of (machine/admin/by_hand.py)
const puLastMoney=()=>puData.all.rows.find(r=>/^[A-Z]{3}$/.test(r.currency||''))?.currency||'EUR';
const puIn=(name,label,value='',more='')=>html`<label>${label}<input name="${name}" value="${value||''}" maxlength="${name==='name'?160:80}" autocomplete="off" ${raw(more)}></label>`;
function puFacts({name,supplier,plan,total,price,currency,side,day},{kind,label,what='name'}){return html`${what&&puIn(what,what==='plan'?t('Plan or name'):t('What it is'),what==='plan'?plan:name)}${puIn('supplier',kind==='all'?t('Shop'):t('Company'),supplier)}
  <div class="pu-money">${puIn('total',t('Amount'),(total||price||'').replace('.',(1.1).toLocaleString(DL)[1]),'inputmode="decimal"')}${puIn('currency',t('Currency'),currency||puLastMoney(),'maxlength="3"')}</div>
  <label>${label}<input type="date" name="day" value="${day||''}"></label>
  ${kind==='subs'?'':html`<label>${t('Belongs to')}<select name="side"><option value="personal">${t('Personal')}</option>${side==='work'?html`<option value="work" selected>${t('Work')}</option>`:html`<option value="work">${t('Work')}</option>`}</select></label>`}`}
function puFix(r,kind){if(puForm!==r.id+' fix')return '';const buy=!['subs','docs'].includes(kind);
 return html`<form class="pu-form" data-pu-fix>${puFacts({...r,name:r.items?.[0]?.name,day:buy?r.bought_on:r.ends},{kind:buy?'all':kind,what:buy?(r.items||[]).length<2&&'name':'plan',label:buy?t('Bought'):kind==='subs'?t('Contract ends'):r.document==='inspection'?t('Next check'):t('Valid until')})}
  <div class="pu-ask"><button class="primary">${t('Save')}</button>${puButton('',t('Cancel'))}</div></form>`}
let puNew=null;  // the open Add a purchase: {draft, file, says, form}
const puRandom=()=>[...crypto.getRandomValues(new Uint8Array(8))].map(x=>x.toString(16).padStart(2,'0')).join('');
async function puUpload(f){const draft=puRandom(),up=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf,'X-Upload':'chat-file'},body:JSON.stringify({action:'chat_upload',args:{draft,name:f.name,data:(await chatDataUrl(f)).split(',')[1]}})});return {draft,file:up.id}}
const puAdd=()=>!puNew?'':html`<div class="pu-box"><form class="pu-form" data-pu-new><label>${t('Receipt, a PDF or photo')}<input type="file" name="receipt" accept="application/pdf,image/*"></label>${puNew.says?html`<p role="status">${puNew.says}</p>`:''}
  ${puFacts({day:puData.today,...puNew.form},{kind:'all',label:t('Bought')})}<div class="pu-ask"><button class="primary">${t('Save')}</button><button type="button" class="quiet" data-pu-add>${t('Cancel')}</button></div></form></div>`;
const puKeepForm=()=>{const f=puView.querySelector('[data-pu-new]');if(f&&puNew){const v=Object.fromEntries(new FormData(f));puNew.form={...puNew.form,name:v.name,supplier:v.supplier,total:v.total,currency:v.currency,day:v.day,side:v.side}}};
// The receipt fills the form in; what was typed already stays
async function puReceipt(f){const mine=puNew;puKeepForm();mine.says=t('Reading…');puDraw();
 try{Object.assign(mine,await puUpload(f));const ask=wait=>puPost({op:'receipt',draft:mine.draft,file:mine.file,...(wait?{wait}:{})});let got=await ask();
  for(let i=0;got.looking&&i<80&&puNew===mine;i++){await new Promise(done=>setTimeout(done,2000));got=await ask(true)}
  if(puNew!==mine)return;puKeepForm();const {date,more,...read}=got.form||{},held=mine.form||{};
  if(got.form){mine.form={...read,...Object.fromEntries(Object.entries(held).filter(([k,v])=>v&&!(k==='currency'&&read.total&&!held.total)&&!(k==='day'&&date&&v===puData.today))),...(date&&(!held.day||held.day===puData.today)?{day:date}:{})};mine.says=t('Check what it says, then save.')}
  else mine.says=got.missing==='today'?t('Enough read for today. Fill it in yourself; the file stays with it.'):t('Couldn’t read it. Fill it in yourself; the file stays with it.')}
 catch(e){mine.says='';puOops(e)}if(puNew===mine)puDraw()}
async function puSave(form,at){const b=form.querySelector('.primary'),v=Object.fromEntries(new FormData(form)),{receipt,...said}=v;b.disabled=true;
 try{const got=await puPost(at?{op:'correct',id:at.id,...said}:{op:'new',...said,...(puNew.file?{draft:puNew.draft,file:puNew.file}:{})});puForm='';puNew=null;await puLoad(true);got.undo?puUndo(at?t('Saved'):t('Added'),got):puDraw()}catch(e){b.disabled=false;puOops(e)}}
// Two senders that may write about one order, and nothing says it for sure (machine/admin/same.py): the owner does
function puSame({same:x}){return html`<div class="pu-same"><p><b>${t('Same order?')}</b> <span translate="no">${puName(x,60)}</span> <small>${[x.supplier,puDay(x.bought_on),puMoney(x.total,x.currency)].filter(Boolean).join(' · ')}</small></p><div class="pu-ask"><button type="button" class="ghost" data-pu-same="1">${t('Yes, one order')}</button><button type="button" class="quiet" data-pu-same="">${t('No, two orders')}</button></div></div>`}
async function puTwin({id,r},yes){try{const got=await puPost({op:'same',id,with:r.same.id,yes});await puLoad(true);puUndo(yes?t('One order now'):t('They stay two orders'),got)}catch(e){puOops(e)}}
const puUndo=(said,got)=>{toast(said);if(!got?.undo)return;const u=make('button',{type:'button'},t('Undo'));u.onclick=()=>{toastEl.classList.remove('show');puPost({op:'undo',undo:got.undo}).then(()=>puLoad(true),puOops)};toastEl.append(' ',u);toastFor(15000)};
// Gone from the list at once; a refusal, or Undo, brings it back
async function puCame(rows,said){const ids=rows.map(r=>r.id);puStay=puNow();for(const s of [puData.way,puData.maybe]){const n=s.rows.length;s.rows=s.rows.filter(r=>!ids.includes(r.id));s.n-=n-s.rows.length}puOpen='';puDraw();
 try{const got=await puPost({op:'arrived',ids});await puLoad(true);puUndo(said,got)}catch(e){puOops(e);puLoad(true)}}
async function puDo({id,r},what){if(what==='arrived')return puCame([r],t('{} arrived',puName(r,40)));
 if(what==='waiting'){try{const got=await puPost({op:'waiting',id});puOpen='';await puLoad(true);puUndo(t('{} is on its way again',puName(r,40)),got)}catch(e){puOops(e)}return}
 puForm=what?id+' '+what:'';puDraw();if(what==='near'&&!puNear[id])try{puNear[id]=(await puPost({op:'near',id})).rows;puDraw()}catch(e){puForm='';puDraw();puOops(e)}
 puView.querySelector('.pu-form input,.pu-near button')?.focus({preventScroll:true})}
async function puJoin({id,r},into){try{const got=await puPost({op:'join',id,with:into});puForm=puOpen='';await puLoad(true);puUndo(t('Added to the purchase'),got)}catch(e){puOops(e)}}
async function puApart({id},event){try{const got=await puPost({op:'apart',id,event});puForm='';await puLoad(true);puUndo(t('Separated from the purchase'),got)}catch(e){puOops(e)}}
async function puDetails(form,{id}){const b=form.querySelector('.primary'),v=n=>form.elements[n]?.value||'',f=form.elements.file.files[0],args={op:'details',id,warranty:v('warranty'),serial:v('serial').trim(),n:+v('n')||0};b.disabled=true;
 try{if(f)Object.assign(args,await puUpload(f));
  const got=await puPost(args);puForm='';await puLoad(true);got.undo?puUndo(t('Saved'),got):puDraw()}catch(e){b.disabled=false;puOops(e)}}
// The manual, on the maker's own site: looked up only when asked (machine/admin/manuals.py), then kept
const puLooks=new Map();
const puWeb=i=>html`<a class="pu-a" href="https://www.google.com/search?q=${encodeURIComponent(i.name+' manual')}" target="_blank" rel="noopener noreferrer">${t('Search the web')} ↗</a>`;
function puManual(r,i,n){const m=i.manual,look=puLooks.get(r.id+n);
 if(m?.url)return html`<a class="pu-a" href="${safeURL(m.url)}" target="_blank" rel="noopener noreferrer">${m.page?t('The maker’s page'):t('Open the manual')} ↗</a> <small translate="no">${new URL(m.url).hostname.replace(/^www\./,'')}</small>`;
 if(look===1)return html`<span role="status">${t('Looking…')}</span>`;
 if(look==='today')return html`${t('No more lookups today')} · ${puWeb(i)}`;
 if(look)return html`${t('Couldn’t look it up right now')} · ${puWeb(i)}`;
 if(puFiles[r.id+':manuals']?.includes(n))return html`<button type="button" class="pu-a" data-pu-manual="${n}">${t('Find the manual')}</button>`;
 return m?.none?html`${t('Not found on the maker’s site')} · ${puWeb(i)}`:''}
async function puFindManual({id,r},n){const key=id+n,item=r.items[n],ask=wait=>puPost({op:'manual',id,n,...(wait?{wait}:{})});puLooks.set(key,1);puDraw();
 try{let got=await ask();for(let i=0;got.looking&&i<60;i++){await new Promise(done=>setTimeout(done,2500));got=await ask(true)}
  if(got.done){item.manual=got.manual;puLooks.delete(key);const can=puFiles[id+':manuals'];if(got.manual&&can)puFiles[id+':manuals']=can.filter(x=>x!==n)}else puLooks.set(key,got.missing||'late')}
 catch(e){puLooks.delete(key);puOops(e)}puDraw()}
function puInside(r,kind){if(kind==='subs')return puInsideSubs(r);if(kind==='docs')return puInsideDocs(r);const facts=[],add=(...a)=>puFact(facts,...a),from=puBy,many=(r.items||[]).length>1,files=puFiles[r.id];
 if(r.supplier)add(t('Shop (a seller)'),html`<bdi translate="no">${r.supplier}</bdi>`);
 if(many)add(t('Items (an order)'),r.items.map(i=>html`<span><bdi translate="no">${i.name}</bdi>${i.qty>1?' × '+i.qty:''}${i.price?html` <small>${puMoney(i.price,r.currency)}</small>`:''}</span>`));
 if(!r.loose)add(t('Bought'),puDay(r.bought_on),r.bought_by==='mail'?html` <small>${t('the day of the email')}</small>`:'');
 if(r.number)add(t('Order number'),html`<bdi translate="no">${[r.number,...r.numbers||[]].join(' · ')}</bdi>`);
 if(r.total)add(t('Total'),puMoney(r.total,r.currency),r.paid?html` · ${t('paid {}',puDay(r.paid.on))}${from(r.paid.event)}`:'');
 for(const x of r.refunds||[])add(t('Refunded'),puMoney(x.total,x.currency),' · ',puDay(x.on),from(x.event));
 for(const i of r.parcels||[])add(puCarrier(i),[i.number&&html`<bdi translate="no">${i.number}</bdi>`,i.state==='delivered'?i.by==='return'?t('Delivered'):t('Delivered {}',puDay(i.delivered_on||i.at)):i.state==='returned'?t('Sent back'):i.expected?puGone(i,r)?t('Probably arrived, expected {}',puDay(i.expected)):t('Expected {}',puDay(i.expected,true)):'',i.state==='pickup'&&i.place&&html`<bdi translate="no">${i.place}</bdi>`,i.state==='pickup'&&i.code&&t('Code {}',i.code),i.state==='pickup'&&i.until&&t('by {} (a day)',puDay(i.until,true)),i.says?html`“${i.says}”`:'',puTrack(i),i.event&&puMail(i.event,t('Email'))].filter(Boolean).map((x,n)=>html`${n?' · ':''}${x}`));
 for(const[k,name]of[['return',t('Can be returned')],['warranty',t('Warranty')]])if(r[k])add(name,r[k].day?t('until {}',puDay(r[k].day)):'',puFrom(r[k])?html`${r[k].day?' · ':''}${puFrom(r[k])}`:r[k].how==='owner'?html` <small>${t('corrected')}</small>`:'',from(r[k].event));
 if(r.serial)add(t('Serial number'),html`<bdi translate="no">${r.serial}</bdi>`);const serial=(r.items||[]).filter(i=>i.serial);if(serial.length)add(t('Serial number'),serial.map(i=>html`<span><bdi translate="no">${i.serial}</bdi>${many?html` <small>${i.name}</small>`:''}</span>`));
 const manuals=(r.items||[]).map((i,n)=>[i,puManual(r,i,n)]).filter(x=>x[1]);if(manuals.length)add(t('Manual'),manuals.map(([i,said])=>html`<span>${said}${many?html` <small>· ${i.name}</small>`:''}</span>`));
 if(r.files?.length)add(t('Files'),r.files.map(f=>html`<span><a class="pu-a" href="api/chat-file?id=${f.id}" target="_blank" rel="noopener" translate="no">${puShort(f.name,34)}</a> · <button type="button" class="pu-a" data-pu-unfile="${f.id}">${t('Remove')}</button></span>`));
 add(t('Emails'),puEmails(r,files,puForm===r.id+' apart'));
 return html`<div class="pu-in"><dl>${facts}</dl>${r.return&&!r.return.day?html`<form class="pu-ask" data-pu-until="return_by"><label for="pu-until">${t('Last day to return it')}</label><input type="date" id="pu-until" name="until" required min="${r.bought_on}"><button class="ghost">${t('Save')}</button></form>`:''}
 ${r.same?puSame(r):''}${puForm===r.id+' fix'?puFix(r,'all'):puOwn(r,kind)}</div>`}

const puMoreRow=(text,attr,arg)=>html`<li><button type="button" class="pu-more" ${attr==='section'?html`data-pu-section="${arg}"`:html`data-pu-next`}>${text}</button></li>`;
const puWhole=new Set();
const puRows=(kind,rows,more)=>html`<ul class="pu-list">${rows.map(r=>puRow(r,kind))}${more?puMoreRow(t('Show all {}',puData[kind].more?'':puData[kind].n).trim(),'section',kind):''}</ul>`;
function puSection(kind,name){const s=puData[kind];return !s.rows.length?'':html`<section>${name?html`<h3>${name} <span>${s.n}${s.more?'+':''}</span></h3>`:''}${puRows(kind,s.rows,s.n>s.rows.length)}</section>`}
// Subscriptions by who pays (machine/admin/payers.py), each with its own total a year: what needs a look, then the next few
const PU_SHORT=5,puPayer=g=>g.name||(g.id==='personal'?t('Personal'):t('Work')),puPayers=()=>puData.subs.groups.filter(g=>g.n),puSubsWhole=new Set();
const puYear=g=>[g.yearly.length?t('About {} a year',andList(g.yearly.map(([c,v])=>puMoney(Math.round(v),c).replace(/[.,]00(?=\D*$)/,'')))):'',...(g.yearly.length?[g.vary?t(['{} varies','{} vary'],g.vary):'',g.out?t(['{} unclear','{} unclear'],g.out):'']:[])].filter(Boolean).join(' · ');
function puPays(){const all=puPayers();return all.map(g=>{const rows=puData.subs.rows.filter(r=>r.payer===g.id),short=Math.max(PU_SHORT,rows.filter(r=>r.look).length),cut=rows.length>short+2&&!puSubsWhole.has(g.id)&&!rows.slice(short).some(r=>puOpen==='subs:'+r.id),year=puYear(g);
 return html`<section>${all.length>1?html`<h3><bdi translate="${g.name?'no':'yes'}">${puPayer(g)}</bdi> <span>${g.n}</span></h3>`:''}${year?html`<p class="pu-sum">${year}</p>`:''}<ul class="pu-list">${(cut?rows.slice(0,short):rows).map(r=>puRow(r,'subs'))}${cut?html`<li><button type="button" class="pu-more" data-pu-group="${g.id}">${t('Show all {}',g.n)}</button></li>`:''}</ul></section>`})}
async function puMove({id},to){puOpen='';try{const got=await puPost({op:'payer',id,payer:to});await puLoad(true);puUndo(t('Moved to {}',puPayer(puData.subs.groups.find(g=>g.id===to)||{id:to})),got)}catch(e){puDraw();puOops(e)}}
// What should have come is a list of its own, with one press for all of it
function puComes(){const s=puData.way,maybe=puData.maybe,late=s.rows.filter(puLate),rest=s.rows.filter(r=>!puLate(r)),more=s.n>s.rows.length;
 return html`${rest.length?html`<section>${late.length||maybe.rows.length?html`<h3>${t('On its way')} <span>${rest.length}</span></h3>`:''}${puRows('way',rest,more&&!late.length)}</section>`:''}${late.length?html`<section><h3>${t('Should be here by now')} <span>${late.length}</span>${late.length>1?html`<button type="button" class="ghost" data-pu-came>${t('Mark all arrived')}</button>`:''}</h3>${puRows('way',late,more)}</section>`:''}${puSection('maybe',t('Probably arrived'))}`}
// The tabs: one that has nothing isn't there, but the one looked at stays until the owner leaves it
const PU_TABS={way:['way','maybe'],back:['back','kept'],subs:['subs'],docs:['docs'],all:['all']};
let puTab=localStorage.getItem('admin-tab')||'',puStay='';
const puTabName=id=>({way:t('On its way'),back:t('Returns and warranty'),subs:t('Subscriptions'),docs:t('Vouchers'),all:t('All')}[id]);
const puOn=()=>Object.keys(PU_TABS).filter(id=>id==='all'||id===puStay||PU_TABS[id].some(k=>puData[k].rows.length));
const puNow=()=>{const on=puOn();return on.includes(puTab)?puTab:on[0]};
const puHash=()=>{const h='#admin/'+puNow();if(!$('#admin').hidden&&/^(#admin(\/.*)?)?$/.test(location.hash)&&location.hash!==h)history.replaceState(history.state,'',location.pathname+location.search+h)};
function puGo(id,push){if(!PU_TABS[id])return;puTab=puStay=id;localStorage.setItem('admin-tab',id);if(push&&location.hash!=='#admin/'+id)history.pushState(null,'',location.pathname+location.search+'#admin/'+id);
 puOpen=puForm='';const f=$('#pu-find');if(f)f.value='';puFound=null;puFindAsk++;if(puData)puDraw()}
addEventListener('hashchange',()=>{const id=/^#admin\/([a-z]+)$/.exec(location.hash)?.[1];if(id&&puData&&id!==puNow())puGo(id)});
function puPane(){const id=puNow(),none=html`<div class="pu-box"><p>${t('Nothing here now')}</p></div>`;if(puFound)return html`<section>${puFound.rows.length?html`<h3 class="pu-hits" role="status">${t('{} found',puFound.rows.length+(puFound.more?'+':''))}</h3>`:''}${puLists()}</section>`;if(id==='all')return html`<section><h3>${t('All purchases')}</h3>${puLists()}</section>`;
 if(id==='way')return puData.way.rows.length||puData.maybe.rows.length?puComes():none;
 if(id==='back')return puData.back.rows.length||puData.kept.rows.length?html`${puSection('back',t('Can be returned'))}${puSection('kept',t('Under warranty'))}`:none;
 if(id==='subs'&&puData.subs.rows.length)return html`${puPays()}`;
 return puData[id].rows.length?puSection(id):none}
const puCount=id=>{const n=PU_TABS[id].reduce((n,k)=>k==='maybe'?n:n+(puData[k].n||0),0);return id==='all'||!n?'':n+(PU_TABS[id].some(k=>k!=='maybe'&&puData[k].more)?'+':'')};
// When the rest is in, by the pace so far (machine/admin/pace.py)
function puRest({by,waits}){if(waits)return t('It goes on when your AI plan has room again.');const at=new Date(by||NaN),day=d=>new Date(d.getFullYear(),d.getMonth(),d.getDate()),n=Math.round((day(at)-day(new Date()))/864e5);
 return at-Date.now()<36e5?t('The rest of the past year follows within the hour.'):n<1?t('The rest of the past year follows today.'):n===1?t('The rest of the past year follows tomorrow.'):n<15?t(['The rest of the past year follows in about {} day.','The rest of the past year follows in about {} days.'],n):t('The rest of the past year follows over the next weeks.')}
// While it reads, what it found shows up by itself; not under someone who fills something in. Lists opened further stay open
setInterval(()=>{if(puData?.reading&&!document.hidden&&!$('#admin').hidden&&!puForm&&!puNew&&!document.activeElement?.closest('.pu-in input,.pu-in select'))puLoad(true)},15e3);
const puReading=()=>puData.reading?html`<div class="pu-box" role="status"><strong>${t('Reading your mail')}</strong><p>${puData.reading.to?t('Back to {} so far.',puDay(puData.reading.to))+' ':''}${puRest(puData.reading)}</p></div>`:'';
function puLists(){const rows=(puFound||puData.all).rows;if(puFound&&!rows.length)return html`<div class="pu-box"><p>${t('Nothing found')}</p></div>`;
 if(puFound)return html`<ul class="pu-list">${rows.map(r=>puRow(r,'all'))}</ul>`;
 const months=[];for(const r of rows){const m=r.bought_on.slice(0,7);if(months.at(-1)?.[0]!==m)months.push([m,[]]);months.at(-1)[1].push(r)}
 return months.map(([m,list],i)=>html`<h4 class="pu-month">${localeDate(puDate(m+'-01'),DL,{month:'long',...(puThisYear(m)?{}:{year:'numeric'})})}</h4><ul class="pu-list">${list.map(r=>puRow(r,'all'))}${i===months.length-1&&puData.all.next?puMoreRow(t('Show more'),'next'):''}</ul>`)}
// What is above the search is drawn apart from it, so typing in it goes on through a refresh
function puDraw(){const d=puData,any=puNew||d.all.rows.length||d.way.rows.length||d.back.rows.length||d.kept.rows.length||d.subs.rows.length||d.docs.rows.length;
 if(!any){setHTML(puView,html`<div class="pu">${d.reading?puReading():html`<div class="pu-box pu-none"><img src="brand/wave.webp" alt=""><p><strong>${t('Nothing here yet')}</strong>${t('Orders, parcels, returns, warranties and subscriptions from your email show up here by themselves.')}</p></div>`}<p><button type="button" class="pu-a" data-pu-add>${t('Add a purchase')}</button></p></div>`);return}
 if(!$('#pu-list'))setHTML(puView,html`<div class="pu"><div id="pu-top"></div><div class="pu-bar"><input class="pu-find" id="pu-find" type="search" autocomplete="off" placeholder="${t('Search a thing, a shop or a number')}" aria-label="${t('Search purchases')}"><button type="button" class="ghost" data-pu-add>${t('Add a purchase')}</button></div><div id="pu-new"></div><div id="pu-tabs"></div><div class="pu" id="pu-list" role="tabpanel"></div></div>`);
 const top=$('#pu-top');setHTML(top,html`${puReading()}`);top.hidden=!top.childElementCount;setHTML($('#pu-new'),html`${puAdd()}`);$('#pu-new').hidden=!puNew;puListDraw();puHash()}
addEventListener('resize',puFit);document.fonts?.addEventListener('loadingdone',puFit);
// What is typed in an opened line stays through a redraw, as when its files come in
const puFormOf=f=>f.closest('[data-pu]').dataset.pu+Object.keys(f.dataset);
function puListDraw(){const form=$('#pu-list form'),was=form&&puFormOf(form),typed=form&&[...new FormData(form)],now=puFound?'':puNow();setHTML($('#pu-tabs'),html`<div class="sub-tabs" role="tablist" aria-label="${t('Admin')}">${puOn().map(id=>html`<button type="button" role="tab" data-pu-tab="${id}" aria-selected="${id===now}">${puTabName(id)}${puCount(id)?html` <span class="badge">${puCount(id)}</span>`:''}</button>`)}</div>`);setHTML($('#pu-list'),html`${puPane()}`);
 const same=$('#pu-list form');if(typed&&same&&puFormOf(same)===was)for(const[k,v]of typed)if(typeof v==='string'&&same.elements[k])same.elements[k].value=v;puFit()}
// A refresh keeps what "Show all" and "Show more" brought: the new rows go on top of the purchases already there
async function puKeepOpen(got){const old=puData.all.rows,last=got.all.rows.at(-1),fresh=new Set(got.all.rows.map(r=>r.id)),at=r=>r.bought_on+' '+r.id;
 if(last&&got.all.next&&old.length&&at(old.at(-1))<at(last))got.all={rows:[...got.all.rows,...old.filter(r=>!fresh.has(r.id)&&at(r)<at(last))],next:puData.all.next};
 for(const kind of puWhole)if(got[kind]?.n>got[kind]?.rows.length)got[kind]=await puPost({op:'section',kind})}
async function puLoad(quiet){const ask=++puAsk;HELP_FOR.admin='admin';KB_LISTS.admin='#admin .pu-t';helpLink();const early=puData?()=>{}:lateShow(()=>{if(!puData&&ask===puAsk)setHTML(puView,html`<p class="pager-loading" role="status">${t('Loading…')}</p>`)});
 try{const got=await puPost({op:'page'});early();if(quiet===true&&puData)await puKeepOpen(got);if(ask!==puAsk)return;puData=got;if(quiet!==true){puWhole.clear();puSubsWhole.clear();const id=/^#admin\/([a-z]+)$/.exec(location.hash)?.[1];if(PU_TABS[id])puTab=id}if(self.puWant){const{id,section}=self.puWant;self.puWant=null;puTab=Object.keys(PU_TABS).find(k=>PU_TABS[k].includes(section))||puTab;puOpen=section+':'+id;puWhole.add(section)}if(puFound)puFind();puDraw();if(puOpen&&quiet!==true)[...puView.querySelectorAll('[data-pu]')].find(x=>x.dataset.pu===puOpen)?.scrollIntoView({block:'center'})}
 catch(e){early();if(ask!==puAsk)return;if(puData)return quiet===true?errCaught(e):puOops(e);errCaught(e);setHTML(puView,html`<div class="pu-box" role="alert"><p>${e.message}</p><p><button type="button" class="pu-a" data-pu-again>${t('Try again')}</button></p></div>`)}}
async function puFind(){const text=$('#pu-find').value.trim(),ask=++puFindAsk;if(!text){puFound=null;return puListDraw()}
 try{const got=await puPost({op:'search',text});if(ask===puFindAsk){puFound=got;puListDraw()}}catch(e){if(ask===puFindAsk)puOops(e)}}
const puOf=el=>{const key=el.closest('[data-pu]')?.dataset.pu;if(!key)return null;const at=key.indexOf(':'),kind=key.slice(0,at),id=key.slice(at+1);return {key,kind,id,r:[...(puFound?.rows||[]),...(kind==='all'?puData.all:puData[kind]).rows].find(x=>x.id===id)}};
// Taken off at once; a refusal, or Undo, brings it back
async function puOff({kind,id,r}){const drop=s=>{const n=s.rows.length;s.rows=s.rows.filter(x=>x.id!==id);if(s.n!=null)s.n-=n-s.rows.length};
 for(const s of kind==='all'?[puData.way,puData.back,puData.kept,puData.all,...(puFound?[puFound]:[])]:[puData[kind]])drop(s);puOpen='';puDraw();
 const said=puPost({op:'off',kind,id});said.catch(()=>{});toast(t('{} taken off',puName(r,40)));const u=make('button',{type:'button'},t('Undo'));
 u.onclick=async()=>{toastEl.classList.remove('show');try{const{undo}=await said;if(undo)await puPost({op:'undo',undo})}catch(e){puOops(e)}puLoad()};toastEl.append(' ',u);toastFor(15000);
 try{await said}catch(e){puOops(e);puLoad()}}
// Keep or Cancel, one decision with the Subscriptions to-do. Cancel only shows the way out: nothing goes without the owner's Send
async function puChoose({id,r},choice){try{const got=await puPost({op:'choose',id,choice});if(got.draft)puWays.set(id,got.draft);else puWays.delete(id);r.choice=choice||undefined;puDraw();if(choice==='keep')toast(t('Kept. It isn’t asked about again unless the price changes.'))}catch(e){puOops(e);puDraw()}}
const puWrite=d=>lazyOpen('compose',()=>openCompose(d.to,d.subject,'mailto:'+d.to+'?subject='+encodeURIComponent(d.subject)+'&body='+encodeURIComponent(d.body),d.body));
const puChange=(at,args)=>puPost({...args,id:at.id}).then(puLoad,puOops);
puView.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b||b.closest('form')&&!('puDo' in b.dataset||'puAdd' in b.dataset))return;const d=b.dataset,at=puOf(b);
 if(d.puTab)return puGo(d.puTab,true);if('puCame' in d){const late=puData.way.rows.filter(puLate);return puCame(late,t(['{} marked as arrived','{} marked as arrived'],late.length))}if('puAgain' in d)return puLoad();if('puAdd' in d){puNew=puNew?null:{};puDraw();puView.querySelector('[data-pu-new] input[name=name]')?.focus({preventScroll:true});return}if('puOpen' in d)return b.closest('[data-pu]').querySelector('.pu-t').click();if('puSame' in d){b.disabled=true;return puTwin(at,!!d.puSame)}if(d.puMail)return openEvent(+d.puMail,at?.r&&puName(at.r));if('puOff' in d)return puOff(at);if('puManual' in d)return puFindManual(at,+d.puManual);if('puDo' in d)return puDo(at,d.puDo);if(d.puJoin)return puJoin(at,d.puJoin);if(d.puApart)return puApart(at,+d.puApart);if(d.puUnfile)return puPost({op:'unfile',id:at.id,file:d.puUnfile}).then(async got=>{await puLoad(true);puUndo(t('Removed'),got)},puOops);if('puMine' in d)return puChange(at,{op:'mine'});if('puChoose' in d){b.disabled=true;return puChoose(at,d.puChoose)}if('puWrite' in d)return puWrite(puWays.get(at.id));
 if(d.puGroup){puSubsWhole.add(d.puGroup);return puDraw()}
 if(d.puSection){const kind=d.puSection;puWhole.add(kind);if(puData[kind].n>puData[kind].rows.length)try{puData[kind]=await puPost({op:'section',kind})}catch(x){puWhole.delete(kind);return puOops(x)}return puDraw()}
 if('puNext' in d){b.disabled=true;try{const got=await puPost({op:'list',after:puData.all.next});puData.all={rows:[...puData.all.rows,...got.rows],next:got.next};puListDraw()}catch(x){b.disabled=false;puOops(x)}return}
 if(b.classList.contains('pu-t')){puOpen=puOpen===at.key?'':at.key;puForm='';puDraw();[...puView.querySelectorAll('[data-pu]')].find(x=>x.dataset.pu===at.key)?.querySelector('.pu-t').focus({preventScroll:true});
  if(puOpen&&!puFiles[at.id])try{const got=await puPost({op:'files',id:at.id});puFiles[at.id]=got.files;puFiles[at.id+':manuals']=got.manuals||[];if(puOpen===at.key&&(Object.keys(got.files).length||got.manuals?.length))puDraw()}catch(x){errCaught(x)}}});
puView.addEventListener('submit',e=>{e.preventDefault();const f=e.target;if('puDetails' in f.dataset)return puDetails(f,puOf(f));if('puFix' in f.dataset)return puSave(f,puOf(f));if('puNew' in f.dataset)return puSave(f);puChange(puOf(f),{op:'until',field:f.dataset.puUntil,day:f.querySelector('input').value})});
puView.addEventListener('change',e=>{if('puPayer' in e.target.dataset)return puMove({id:e.target.closest('[data-pu]').dataset.pu.slice(5)},e.target.value);if(e.target.name==='receipt'&&e.target.files[0])puReceipt(e.target.files[0])});
puView.addEventListener('input',e=>{if(e.target.id!=='pu-find')return;clearTimeout(puFindTimer);puFindTimer=setTimeout(puFind,200)});
