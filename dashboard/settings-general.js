// One setting by its id (a toast's Settings link): its tab, scrolled to its row, lit for a moment
function settingsAt(id){settingsOpen(SETTINGS_OF[id]);requestAnimationFrame(()=>{const el=document.getElementById(id);if(!el||$('#settings').hidden)return;
 const row=el.closest('.settings-list>div')||el.querySelector('.settings-list>div')||el;
 row.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
 row.classList.remove('flash');void row.offsetWidth;row.classList.add('flash');setTimeout(()=>row.classList.remove('flash'),2400);kbFocus(row.querySelector('button')||row,false)})}
const DAYS=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];let hoursDirty=false;
function zones(){try{return Intl.supportedValuesOf('timeZone')}catch(e){return[]}}
// Fleet's link rows: "Open" says where to by its row's label (kept out of the first load)
for(const id of ['settings-fleet-rules','settings-shared'])$('#'+id).ariaLabel=$('#'+id).previousElementSibling.querySelector('strong').textContent;
$('#settings-shared').onclick=()=>sharedOpen((graphSharing.find(x=>x.confirmed)||graphSharing[0])?.fleet);
$('#settings-fleet-rules').onclick=()=>{document.querySelector('nav [data-tab="fleet"]').click();fleetShown.then(()=>{showFleetPane('sharing');$('#fleet-view').scrollIntoView({block:'start',behavior:'smooth'})})};
const CLOUD='https://app.themachine.computer';
  // the hosted service (beta): a self-hosted Machine's Fleet account lives there
// Settings, Account: the owner's account in short from the control plane, and a button per page of it, each in a new tab.
// Hosted: the control plane answers on this very host, with the owner's sign-in here (/_machine/account), and a button is
// a POST to /_machine/account-hop: a one-time hop (a minute, this browser only) that opens that page signed in (Stripe's
// billing portal included, which can't be framed). Self-hosted and paired: this Machine asks (api/account) and the
// buttons link to the account, which asks to sign in. Read when the tab opens, at most once a minute.
var acct={at:0,data:null,busy:false};  // var: settingsSync may run before this line
const ACCT_GO={account:'Open account',plan:'Change plan',portal:'Billing',cancel:'Cancel plan',connections:'Manage',fleet:'Fleet',
 overview:'Details',username:'Change',friends:'Manage',security:'Manage',data:'Export',delete:'Delete account',withdraw:'Withdraw from contract',billing:'Billing',network:'Manage'};
const acctDay=d=>{const x=new Date(d+'T12:00:00');return isNaN(x)?d:humanDay(x)};  // the app's style: Fri 20 Nov, the year only when not this one
// In the mobile app and the Mac App Store's (.no-buy) the plan, billing and Fleet seat pages are hidden ([data-buy]);
// Open account stays, for deleting the account.
const ACCT_BUY=new Set(['plan','portal','cancel','fleet','billing','withdraw','network']);
// A hosted Machine has no account dashboard besides this tab (the control plane sends a bare /account back here): each
// button is a focused step there (one part of the account, Stripe's page, a passkey, a confirmation) in this same tab,
// with the way back to here. Billing and delete keep their own confirmation and sign-in there. Self-hosted and paired:
// links to the account, in a new tab.
function acctGo(d,key,cls='head-link'){if(!(d.actions||[]).includes(key))return'';const buy=ACCT_BUY.has(key)?' data-buy':'';
 if(d.hop)return`<form method="post" action="/_machine/account-hop"${buy}><input type="hidden" name="to" value="${key}"><button class="${cls}" data-acct-go="${key}">${esc(ACCT_GO[key])}</button></form>`;
 const url=d.links?.[key];return /^https:\/\//.test(url||'')?`<a class="${cls}" href="${esc(url)}" target="_blank" rel="noopener" data-acct-go="${key}"${buy}>${esc(ACCT_GO[key])} ↗</a>`:''}
async function loadAccount(force){if(!acct||acct.busy||!state.account_url||(!force&&acct.data&&Date.now()-acct.at<60000))return;acct.busy=true;if(!acct.data)renderAccount();
 try{const d=await request(state.manage_url?'/_machine/account':'api/account');acct.data=d.error?{error:d.error}:{...d,hop:!!(state.manage_url&&d.hop)}}catch(e){errCaught(e);acct.data={error:'Can’t reach your account right now.'}}finally{acct.busy=false;acct.at=Date.now()}renderAccount()}
const acctRow=(title,small,go='',buy=false)=>`<div${buy?' data-buy':''}><span class="grow">${title}${small?`<small>${small}</small>`:''}</span>${go}</div>`;
// The tab reads top to bottom: the account with Sign out at its head, then Your addresses and the company's domains,
// and last, after a line, the quiet ways out (Cancel plan, Delete account). Reporting a problem lives in Help.
// A self-hosted Machine paired with the account also has Unpair this Machine there (ai_unpair, machine/fleet/pairing.py): it works
// without the account, so it shows while the account loads or can't be reached too.
function renderAccount(){const d=acct.data,list=$('#acct-list'),foot=$('#acct-foot'),end=$('#acct-danger');
 const unpair=state.account_url&&!state.manage_url?`<button type="button" class="acct-quiet" data-acct-unpair>${esc(t('Unpair this Machine'))}</button>`:'';
 $('#acct-out').innerHTML=state.manage_url?'<form method="post" action="/_machine/logout"><button class="head-link">Sign out</button></form>':'';
 if(!d||d.error){$('#acct-email').textContent='';list.innerHTML=`<div><span class="grow">${d?esc(d.error):'Loading…'}</span></div>`;foot.innerHTML=d&&state.account_url&&!state.manage_url?`<a class="head-link" href="${esc(state.account_url)}" target="_blank" rel="noopener">Open account ↗</a>`:'';end.innerHTML=unpair;end.parentElement.hidden=!unpair;return}
 $('#acct-email').textContent=d.email||'';const rows=[],p=d.plan,n=d.next_invoice,srv=d.server;
 // the plan row: with two buttons, on a phone they drop under the text, which keeps the full width
 const pg=acctGo(d,'plan'),pb=n?'':acctGo(d,'portal')||acctGo(d,'billing'),two=pg&&pb;
 if(p)rows.push(`<div${two?' style="flex-wrap:wrap"':''}><span class="grow"${two?' style="flex:1 1 15em"':''}><strong>${esc(p.name)}</strong><span class="acct-status s-${esc(p.status)}">${esc(p.status_text)}</span>${p.price?`<small data-buy>${esc(p.price)}</small>`:''}</span>${pg}${pb}</div>`);
 if(n)rows.push(`<div data-buy><span class="grow">Next invoice<small>${esc(acctDay(n.date))}${n.amount?' · '+esc(n.amount):''}</small></span>${acctGo(d,'portal')}</div>`);
 // A hosted Machine's own lines (settings-account-billing.js): drawn once that part is in
 if(d.hop&&!lazyIn('acctbill'))return lazyRun('acctbill',renderAccount);const bill=d.hop&&lazyIn('acctbill')?acctBill(d):{top:[]};
 rows.push(...bill.top);if(p?.cancel_at)rows.push(acctRow('Ends',esc(acctDay(p.cancel_at)),bill.ends||''));
 // Network for Friends, a paid subscription from before the Network was free (self-hosted only), until it stops: stopping,
 // keeping it and the card are on the account's Billing part
 const net=d.network;if(net?.on)rows.push(acctRow(esc(t('Network for Friends')),[net.status==='past_due'?t('Payment is being retried'):'',net.until?t('Stops on {}',acctDay(net.until)):[net.price,t('The Network is free now, so you can stop this')].filter(Boolean).join(' · ')].filter(Boolean).map(esc).join(' · '),acctGo(d,'network'),true));
 if(srv)rows.push(`<div><span class="grow">Machine<small>${esc(srv.size)} · ${esc(srv.region)}</small></span>${d.hop?acctGo(d,'overview'):''}</div>`);
 rows.push(...bill.machine||[]);
 const fl=d.fleets||[],role={owner:'Owner',admin:'Admin',member:'Member'};
 rows.push(fl.length?fl.map((f,i)=>`<div><span class="grow">${esc(f.name)}<small>${[role[f.role]||esc(f.role),f.people===1?'1 person':f.people+' people',f.seats!=null?(f.seats===1?'1 seat':f.seats+' seats'):''].filter(Boolean).join(' · ')}</small></span>${i?'':acctGo(d,'fleet')}</div>`).join(''):`<div><span class="grow">Fleet<small>None yet</small></span>${acctGo(d,'fleet')}</div>`);
 if(lazyIn('acctsec'))rows.push(...acctParts(d),...bill.data||[]);else lazyRun('acctsec',renderAccount);
 list.innerHTML=rows.join('');
 // Hosted: no account dashboard to open (this is it), only the quiet ways out; self-hosted keeps Open account, the whole of it
 const quiet=(d.hop?['cancel','withdraw','delete']:['cancel','delete']).map(k=>acctGo(d,k,'acct-quiet')).filter(Boolean);
 if(unpair)quiet.unshift(unpair);
 foot.innerHTML=d.hop?'':acctGo(d,'account');end.innerHTML=quiet.join('');end.parentElement.hidden=!quiet.length;if(typeof upkeepRender==='function')upkeepRender()}
$('#acct-danger').addEventListener('click',async e=>{const b=e.target.closest('[data-acct-unpair]');if(!b||typeof aiPost!=='function')return;
 if(!confirm(t('Unpair this Machine? Your Fleet and sign-ins through your account stop until you pair it again.')))return;b.disabled=true;
 try{const r=await aiPost('ai_unpair');if(r?.connections&&typeof renderAi==='function'){aiView=r;renderAi()}acct.data=null;notice(t('Unpaired'));refresh()}
 catch(err){errCaught(err);notice(err.message,true);b.disabled=false}});
function renderHours(){if(typeof upkeepRender==='function')upkeepRender();const account=$('#settings-account-block'),linked=!!state.account_url;$('#settings-acct').hidden=!linked;if(!linked)$('#settings-acct-end').hidden=true;account.hidden=linked;$('#manage').hidden=$('#sign-out').hidden=true;$('#settings-fleet').hidden=!state.fleet?.on;lazyRun('faminvite',()=>familyInviteSwitch());$('#settings-shared-row').hidden=!state.fleet?.on;$('#settings-take-line').setAttribute('aria-checked',String(state.fleet?.take_line!==false));if(linked){if(!acct.data)renderAccount()}else{const cli=`More settings live on this Machine. <a href="${HELP}settings#on-this-machine" target="_blank" rel="noopener">Learn more</a>`,paired=!!state.fleet;$('#settings-more').innerHTML=paired?`<strong>Your Fleet account</strong><small>Seats, invites and billing.</small>${state.fleet.app_address?'<small>Shares its Tailscale address with your account, for the phone app.</small>':''}`:`<strong>The Machine Network</strong><span class="alpha">Beta</span><small data-buy>Connect with friends for free, or with teammates in a Fleet. One click pairs this Machine with your account.</small><small>${cli}</small>`;const b=$('#settings-cloud');b.href=CLOUD+(paired?'/account':'/start');b.textContent=paired?'Open account':'Join the Network';b.toggleAttribute('data-buy',!paired);b.toggleAttribute('data-network-pair',!paired);b.hidden=false}const h=state.hours,form=$('#hours');if(!h){form.hidden=true;return}form.hidden=false;if(hoursDirty)return;
 $('#hours-days').innerHTML=DAYS.map((d,i)=>`<button type="button" data-day="${i+1}" aria-pressed="${h.days.includes(i+1)}" aria-label="${['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'][i]}">${d}</button>`).join('');
 $('#hours-start').value=h.start;$('#hours-end').value=h.end;$('#hours-morning').value=h.morning;$('#hours-digest').value=h.digest_at;const ev=$('#hours-evening');ev.dataset.end=h.end;ev.value=h.evening_time||'';
 const list=[...new Set([h.timezone,...zones()])].sort();$('#hours-zone').innerHTML=list.map(z=>`<option${z===h.timezone?' selected':''}>${esc(z)}</option>`).join('');
 const here=Intl.DateTimeFormat().resolvedOptions().timeZone,detect=$('#hours-detect');detect.hidden=!here||here===h.timezone;detect.textContent=t('Use this device’s: {}',here);detect.dataset.zone=here||'';
 for(const el of form.querySelectorAll('input,select,button'))el.disabled=!h.saveable;$('#hours-error').textContent=h.saveable?'':CANT_SAVE;setHTML($('#hours-more'),h.saveable?'':cantSaveMore('work_hours'))}
// Evening digest (notify.evening_time)
const eveningAt=e=>{if(!e)return '';const[h,m]=e.split(':'),x=(h*60+ +m+1425)%1440,p=n=>String(n).padStart(2,'0');return p(x/60|0)+':'+p(x%60)};
$('#hours').addEventListener('input',e=>{hoursDirty=true;const ev=$('#hours-evening');if(e.target.id!=='hours-end')return;
 if(ev.value===eveningAt(ev.dataset.end))ev.value=eveningAt(e.target.value);ev.dataset.end=e.target.value});
$('#hours').addEventListener('click',e=>{const day=e.target.closest('[data-day]');if(day){day.setAttribute('aria-pressed',day.getAttribute('aria-pressed')!=='true');hoursDirty=true}
 if(e.target.id==='hours-detect'){const z=e.target.dataset.zone,sel=$('#hours-zone');if(![...sel.options].some(o=>o.value===z))sel.add(new Option(z,z));sel.value=z;e.target.hidden=true;hoursDirty=true}});
$('#hours').addEventListener('submit',async e=>{e.preventDefault();const days=[...document.querySelectorAll('#hours-days [aria-pressed="true"]')].map(b=>Number(b.dataset.day));
 const args={days,start:$('#hours-start').value,end:$('#hours-end').value,morning:$('#hours-morning').value,digest_at:$('#hours-digest').value,evening_at:(v=>v===eveningAt($('#hours-end').value)?null:v||null)($('#hours-evening').value),timezone:$('#hours-zone').value};
 try{if(!days.length)throw Error('Pick at least one work day.');for(const k of['start','end','morning','digest_at'])if(!args[k])throw Error('Fill in every time.');
  $('#hours-save').disabled=true;state.hours=await setPost('set_work_hours',args);
  hoursDirty=false;$('#hours-error').textContent='';renderHours();notice('Work hours saved.')}catch(err){errCaught(err);$('#hours-error').textContent=err.message}finally{$('#hours-save').disabled=!state.hours?.saveable}});
// The morning digest follows Snoozes land at (timeutil.digest_floor): never before 5 minutes after it, unless that falls
// past midnight or outside the hours. Snoozes moved later take the digest along, keeping its gap; set too early, the
// digest moves up to the first time it can go, and says so. A time typed digit by digit changes after each one (01:00 on
// the way to 10:00), so the gap is always the one from when the field got the focus.
const hmMin=v=>{const m=/^(\d{2}):(\d{2})$/.exec(v||'');return m?+m[1]*60+ +m[2]:null},minHM=x=>String(Math.floor(x/60)).padStart(2,'0')+':'+String(x%60).padStart(2,'0');
function digestFloor(digest,h){const d=hmMin(digest),m=hmMin(h.morning),s=hmMin(h.start),e=hmMin(h.end);if(d==null||m==null)return digest;const x=m+5;
 if(x>=1440||x<=d)return digest;if(s!=null&&e!=null&&s!==e&&!(s<e?s<=x&&x<e:x>=s||x<e))return digest;return minHM(x)}
function digestFollow(moved){const f=$('#hours-digest'),mo=$('#hours-morning'),was=hmMin(mo.dataset.was||state.hours?.morning),now=hmMin(mo.value),had=moved&&mo.dataset.digest||f.value;let d=had;
 // the same gap after the later snoozes
 if(moved&&was!=null&&now>was&&hmMin(d)>=was+5)d=minHM(Math.min(hmMin(d)+now-was,1439));
 d=digestFloor(d,{morning:mo.value,start:$('#hours-start').value,end:$('#hours-end').value});const x=hmMin(mo.value);f.min=x!=null&&x+5<1440?minHM(x+5):'';
 if(d!==f.value){f.value=d;hoursDirty=true;let at=d;try{at=fmtHM('2000-01-01T'+d)}catch{}$('#hours-digest-note').textContent=d===had?'':t('Morning digest moved to {}, after snoozes land.',at)}}
$('#hours').addEventListener('submit',()=>{$('#hours-digest-note').textContent=''},true);
$('#hours-morning').addEventListener('change',()=>digestFollow(true));
$('#hours-digest').addEventListener('change',()=>digestFollow(false));
$('#hours-morning').addEventListener('focus',e=>{Object.assign(e.target.dataset,{was:e.target.value,digest:$('#hours-digest').value})});
// Language and region (machine/locale_prefs.py): the region sets the date order and the usual clock; Time format overrides the
// clock, Language the words (i18n/). Saved at once.
const LOCALE_REGIONS='AD AE AF AG AI AL AM AO AR AS AT AU AW AX AZ BA BB BD BE BF BG BH BI BJ BM BN BO BR BS BT BW BY BZ CA CD CF CG CH CI CL CM CN CO CR CU CV CW CY CZ DE DJ DK DM DO DZ EC EE EG ER ES ET FI FJ FM FO FR GA GB GD GE GG GH GI GL GM GN GQ GR GT GU GW GY HK HN HR HT HU ID IE IL IM IN IQ IR IS IT JE JM JO JP KE KG KH KI KM KN KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MG MH MK ML MM MN MO MP MR MT MU MV MW MX MY MZ NA NC NE NG NI NL NO NP NR NZ OM PA PE PF PG PH PK PL PR PS PT PW PY QA RE RO RS RU RW SA SB SC SD SE SG SI SK SL SM SN SO SR SS ST SV SY SZ TC TD TG TH TJ TL TM TN TO TR TT TV TW TZ UA UG US UY UZ VA VC VE VG VI VN VU WS XK YE ZA ZM ZW'.split(' ');
const regionName=(()=>{let n=null,lang='';return c=>{if(lang!==I18N.lang){lang=I18N.lang;try{n=new Intl.DisplayNames([lang||'en'],{type:'region'})}catch{n=null}}try{return n?.of(c)||c}catch{return c}}})();
let localeGuessed=false;  // no region yet (self-hosted): the browser's, saved once on first load, as signup does
function guessLocale(){localeGuessed=true;let zone='',language='';try{zone=Intl.DateTimeFormat().resolvedOptions().timeZone||'';language=navigator.language||''}catch{}
 setPost('set_locale',{browser:{zone,language}})
  .then(l=>{if(l?.region){state.locale=l;render()}}).catch(()=>{})}
function renderLocale(){const l=state.locale,box=$('#settings-locale');box.hidden=!l;if(!l)return;
 if(!l.region&&l.saveable&&!localeGuessed)guessLocale();
 const reg=$('#locale-region'),clk=$('#locale-clock'),sample=new Date();sample.setHours(14,5,0,0);
 i18nLanguages(l);if(!reg.options.length||reg.dataset.for!==(l.region||'')+I18N.lang){const list=LOCALE_REGIONS.map(c=>[c,regionName(c)]).sort((a,b)=>a[1].localeCompare(b[1]));
  reg.innerHTML=(l.region?'':'<option value="" selected>Not set</option>')+list.map(([c,n])=>`<option value="${c}"${c===l.region?' selected':''}>${esc(n)}</option>`).join('');reg.dataset.for=(l.region||'')+I18N.lang}
 const auto=l.auto_hour12?'2:05 PM':'14:05';
 $('#locale-auto').textContent='Automatic: '+auto;
 clk.innerHTML=[['auto','Automatic'],['12h','12-hour'],['24h','24-hour']].map(([v,t])=>`<option value="${v}"${v===l.clock?' selected':''}>${t}</option>`).join('');
 $('#locale-sample').textContent=fmtDHM(sample,{weekday:'short',day:'numeric',month:'short'});
 for(const el of [reg,clk,$('#locale-language')])el.disabled=!l.saveable}
$('#settings-locale').addEventListener('change',async e=>{const el=e.target;if(!el.matches('select')||!el.value)return;const l=state.locale||{};
 const args=el.id==='locale-language'?{language:el.value}:el.id==='locale-region'?{locale:(l.language||'en').split('-')[0]+'-'+el.value}:{clock:el.value};el.disabled=true;
 try{state.locale=await setPost('set_locale',args);await i18nLoad(state.locale.language);DL=state.locale.date_locale||DL;H12=!!state.locale.hour12;i18nRerender();notice(t('Saved.'))}
 catch(err){errCaught(err);notice(err.message);renderLocale()}finally{el.disabled=!state.locale?.saveable}});
// Settings, General, Voice input (machine/voice/voice_input.py): where speech becomes text (this Machine, or OpenAI with the owner's
// key when OpenClaw has one), how accurate the Machine's own model is, and the language (Detect picks among the app's).
const MIC_LANGS=SOURCE_KINDS.mic||[];  // [code, name, BCP-47 tag]: locale_prefs.mic_languages(), as the page carries it
// Read once when General opens (settingsSync calls dictationShown on every change under Settings, this list's own
// render among them, so only the opening reads). Then every 2 s while it gets ready, for 30 s while OpenAI's answer is
// still out, and 30 s after a failed read, only while General stays open. The answer is kept here (view), not in the
// page's state: a status poll replaces that, and one landing while voice_status was out left Loading… for good.
var dictation={busy:false,timer:null,open:false,checks:0,view:null};  // var: settingsSync may run before this line
function dictationShown(on){if(!dictation)return;if(on&&!dictation.open){dictation.checks=0;loadDictation()}dictation.open=on;if(!on)clearTimeout(dictation.timer)}
async function loadDictation(){if(dictation.busy)return;dictation.busy=true;if(!dictation.view)renderDictation();let failed=true;
 try{dictation.view=await setPost('voice_status',{settings:true});failed=false}catch{}
 finally{dictation.busy=false}renderDictation(failed)}
// One short line: which engine is in use, and how this Machine's own is getting on
function dictationNote(d){const l=d.local||{};
 if(d.openai===false&&d.engine==='openai')return t('OpenAI needs an API key, or a ChatGPT sign-in that allows audio.');
 if(d.in_use==='openai')return t(d.own_model?'Recordings go to the speech-to-text model you set up.':'Recordings go to OpenAI.');
 if(d.in_use==='azure'&&d.azure.own)return t(d.azure.missed?'Azure didn’t answer last time, so this Machine wrote it down.':'Recordings go to Microsoft Azure, on your own key. We don’t keep the sound.');
 if(d.in_use==='azure')return t('Recordings go to Microsoft Azure. We don’t keep the sound. {} min left this month.',Math.floor(d.azure.left/60));
 const none=d.azure?.agreed&&!d.azure.own&&!d.azure.left?t('This month’s minutes on Azure are used up. New ones on the 1st.')+' ':'';
 if(l.state==='ready')return none+t('Recordings stay on this Machine.');
 if(l.state==='failed')return l.error||t('Getting voice ready failed. Try again later.');
 if(l.state==='preparing')return t('Getting ready (in the background).');
 return t('Gets ready when the Machine is quiet.')}
// Talk on their ChatGPT plan speaks with their ChatGPT voice (talk_codex_view): named once Codex has said which
const codexNote=k=>t(k.plan)+' '+(k.voice?t('It uses your ChatGPT voice, {}. Change it in ChatGPT, under Settings, Voice.',k.voice):t('It uses your ChatGPT voice. Change it in ChatGPT, under Settings, Voice.'));
function renderDictation(failed){const d=dictation.view,box=$('#settings-dictation'),list=$('#dictation-list'),l=d?.local||{};box.hidden=false;
 clearTimeout(dictation.timer);const wait=failed?30000:!d||d.demo?0:l.state==='preparing'||(d.openai==null||d.talk&&(d.talk.ready==null||d.talk.left===null||d.talk.voice===null))&&dictation.checks++<15?2000:0;
 if(wait&&dictation.open)dictation.timer=setTimeout(loadDictation,wait);
 if(!d||d.demo){list.innerHTML=`<div><span class="grow"><small>${esc(t(d?MIC_DEMO:'Loading…'))}</small></span></div>`;return}
 const opt=(v,label,on,off)=>`<option value="${v}"${on?' selected':''}${off?' disabled':''}>${esc(t(label))}</option>`;
 list.innerHTML=`<div><span class="grow"><strong>${esc(t('Turned into text'))}</strong><small id="dictation-note">${esc(dictationNote(d))}${l.state==='failed'&&d.in_use==='local'?` <button type="button" class="quiet" data-dictation-retry>${esc(t('Try again'))}</button>`:''}</small></span><select id="dictation-engine" aria-label="${esc(t('Turned into text'))}">${opt('auto','Automatic',d.engine==='auto')}${opt('local','On this Machine',d.engine==='local')}${opt('openai',d.openai===null?'With OpenAI (checking…)':'With OpenAI',d.engine==='openai',!d.openai&&d.engine!=='openai')}</select></div>`
  +(d.in_use==='local'&&d.models?.length!==0?`<div><span class="grow"><strong>${esc(t('Accuracy'))}</strong><small>${esc(t(d.model==='base'?'Quicker, but it gets more words wrong.':'Best for most languages. Slower on a small Machine.'))}</small></span><select id="dictation-model" aria-label="${esc(t('Accuracy'))}">${opt('small','More accurate',d.model==='small')}${opt('base','Faster',d.model==='base')}</select></div>`:'')
  +`<div><span class="grow"><strong>${esc(t('Language'))}</strong><small>${esc(t('Detect works for every app language. Picking yours is a little faster.'))}</small></span><select id="dictation-language" aria-label="${esc(t('Voice input language'))}"><option value=""${d.language?'':' selected'}>${esc(t('Detect'))}</option>${MIC_LANGS.map(([c,n])=>`<option value="${c}" translate="no"${d.language===c?' selected':''}>${n}</option>`).join('')}</select></div>`
  // Talk live: a row with its voice when it's ready, else a hint under the list (none while still checking)
  +(d.talk?.ready&&d.talk_voice?`<div><span class="grow"><strong>${esc(t('Talk live'))}</strong><small id="talk-note">${esc(d.talk.plan?codexNote(d.talk):d.talk.left==null?t('Ready. Tap Talk in the menu, or the wave in a to-do’s chat.'):d.talk.left<60?t('Used up. New minutes on the 1st.'):t('{} min left this month.',Math.floor(d.talk.left/60)))}</small></span>${d.talk.plan?'':`<button type="button" class="quiet talk-sample" data-talk-sample aria-label="${esc(t('Play a sample'))}" title="${esc(t('Play a sample'))}">${PLAY}</button><select id="talk-voice" aria-label="${esc(t('Voice'))}">${(d.talk.voices||TALK_VOICES).map(n=>`<option value="${n}" translate="no"${d.talk_voice===n?' selected':''}>${n[0].toUpperCase()+n.slice(1)}</option>`).join('')}</select>`}</div>`:'')
  // Your voice (machine/voice/voice_labels.py, an owner-only experiment): only with it on; learned from Voice input, Delete forgets it
  +(d.your_voice?`<div><span class="grow"><strong>${esc(t('Your voice'))}</strong><small>${esc(t(d.your_voice.labels?'Learned on this Machine.':'Use voice input for a minute first.'))}</small></span><button type="button" class="quiet" data-dictation-retry="voice_forget">${esc(t('Delete'))}</button></div>`:'');
 let hint=$('#talk-hint');if(!hint){hint=document.createElement('p');hint.className='footnote';hint.id='talk-hint';list.after(hint)}hint.textContent=d.talk?.ready!==false?'':d.talk.openai?t('Talk doesn’t work on this Machine right now.'):t('Talk live needs OpenAI: a ChatGPT sign-in, or an API key.');hint.hidden=!hint.textContent}
$('#settings-dictation').addEventListener('change',async e=>{const el=e.target;if(!el.matches('select'))return;const key={'dictation-engine':'engine','dictation-model':'model','dictation-language':'language','talk-voice':'talk_voice'}[el.id];if(!key)return;el.disabled=true;
 try{dictation.view={talk:dictation.view?.talk,...await setPost('voice_prefs',{[key]:el.value})};micPrepped=false;notice(t('Saved.'))}catch(err){errCaught(err);notice(err.message)}renderDictation()});
// Talk live's voices (voice_input.TALK_VOICES): a few seconds of each, from the Machine itself (brand/voices)
const TALK_VOICES=['cedar','marin','ash','ballad','coral','echo','sage','shimmer','verse','alloy'];
const PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>';
let talkSample=null;
$('#settings-dictation').addEventListener('click',e=>{const b=e.target.closest('[data-talk-sample]');if(!b)return;const name=$('#talk-voice').value;
 try{talkSample?.pause()}catch{}talkSample=new Audio('brand/voices/'+name+'.mp3');talkSample.play().catch(()=>toast(t('That sample couldn’t play.'),true))});
$('#settings-dictation').addEventListener('change',e=>{if(e.target.id==='talk-voice')$('[data-talk-sample]')?.click()});  // hear the one just picked
// Retry (voice_prepare), and Your voice's Delete (data-dictation-retry="voice_forget")
$('#settings-dictation').addEventListener('click',async e=>{const b=e.target.closest('[data-dictation-retry]');if(!b)return;try{dictation.view={talk:dictation.view?.talk,...await setPost(b.dataset.dictationRetry||'voice_prepare',{})}}catch(err){errCaught(err);notice(err.message)}renderDictation()});
// What only Settings shows (SETTINGS_ONLY: Model's agents, Writing's signatures, the people lookup, Account's addresses)
// comes from api/settings while Settings is open, at most every 15 seconds, not with every status. A status that still
// carries them (an older Machine) wins. A failed fetch leaves Settings as it is; the next one tries again.
var setViews={at:0,busy:false};  // var: settingsSync may run before this line
async function loadSettingsViews(){if(setViews.busy||Date.now()-setViews.at<15000)return;setViews.busy=true;
 try{const v=await request('api/settings');for(const k of SETTINGS_ONLY)if(v&&k in v&&!(k in(statusRaw||{})))state[k]=v[k]}catch{}finally{setViews.busy=false;setViews.at=Date.now()}
 renderAgents();renderSignatures();renderLookups();renderAddresses()}
// Codex and Claude Code (Settings, Model; machine/agents/remote.py): where Hand to Codex and Hand to Claude Code send a to-do.
// Only what this Machine needs is asked: Codex on the owner's computer is one line (chosen on the setup page); Codex
// cloud asks its environment ID, and its branch once that is in; Claude Code asks a session link, and once one is in,
// the connector that brings Claude's result back. Runs on (agents.claude.device) is kept as it was.
function renderAgents(){const f=$('#agents-settings'),a=state.agents_settings;f.hidden=!a;if(!a||agentsDirty)return;
 const onDevice=a.codex_where==='device',onMachine=a.codex_where==='machine',set=onDevice||onMachine,ch=$('#agents-codex-change');
 $('#agents-codex-row').hidden=!set;$('#agents-env-row').hidden=set;$('#agents-branch-row').hidden=set||!a.codex_env;
 $('#agents-codex-where').textContent=onDevice?t('Runs on {}, with the Codex signed in there.',a.codex_device):onMachine?t('Runs on your Machine, signed in with your ChatGPT plan.'):'';
 ch.hidden=!(set&&a.codex_setup);if(a.codex_setup)ch.href=a.codex_setup;
 // drawn by the page (the default), so a saved link or ID is never taken for text typed and not saved yet
 for(const [id,v] of [['agents-session',a.claude_session?'https://claude.ai/code/'+a.claude_session:''],['agents-env',a.codex_env||''],['agents-branch',a.codex_branch||'']]){const el=$('#'+id);el.value=el.defaultValue=v}
 $('#agents-connector').textContent=a.connector;$('#agents-connector-note').hidden=!a.claude_session;$('#agents-actions').hidden=true;
 for(const el of f.querySelectorAll('input,button'))el.disabled=!a.saveable;
 $('#agents-error').textContent=a.saveable?(a.claude_session&&!a.on_network?'Claude results need The Machine Network.':''):CANT_SAVE;setHTML($('#agents-more'),a.saveable?'':cantSaveMore('agents'))}
let agentsDirty=false;$('#agents-settings').addEventListener('input',()=>{agentsDirty=true;$('#agents-actions').hidden=false;$('#agents-error').textContent=''});
$('#agents-settings').addEventListener('submit',async e=>{e.preventDefault();const a=state.agents_settings||{},args={claude_session:$('#agents-session').value.trim(),device:a.device||'',codex_env:$('#agents-env').value.trim(),codex_branch:$('#agents-branch').value.trim()};
 try{$('#agents-save').disabled=true;state.agents_settings=await setPost('set_agents',args);
  agentsDirty=false;renderAgents();notice('Saved.')}catch(err){errCaught(err);$('#agents-error').textContent=err.message}finally{$('#agents-save').disabled=!state.agents_settings?.saveable}});
// How you write: a few short lines per channel (All: everywhere), learned from your own messages, notes and edits.
// Drafts on a channel follow its line. Edit, remove or add one here; an empty line removes it.
const VOICE_KNOWN=['All','Email','Slack','WhatsApp','Telegram','LinkedIn','X DM'];
const voiceFrom=v=>v.source==='owner'?'Yours':v.source==='profile'||v.source==='study'?'From your messages':'Learned';
// Someone is in a field of this box: a refresh (the first look's progress among them) leaves the box be.
const editingIn=box=>{const a=document.activeElement;return !!a&&box.contains(a)&&a.matches('input:not([type=color]),textarea,select,iframe')};
let voiceDirty=false;
const voiceForm=v=>`<form class="sig-form voice-form" data-channel="${esc(v.channel)}" novalidate><div class="sig-head"><strong>${esc(v.channel==='All'?'Everywhere':v.channel)}</strong><small class="muted">${voiceFrom(v)} · ${time(v.updated_at,true)}</small></div><textarea rows="${Math.min(6,Math.max(3,(v.text.match(/\n/g)||[]).length+2))}" maxlength="450" aria-label="How you write: ${esc(v.channel)}">${esc(v.text)}</textarea><p role="status"></p><div class="actions"><button class="primary" hidden>Save</button><button type="button" class="quiet" data-voice-remove>Remove</button></div></form>`;
function renderVoices(){if(voiceDirty||editingIn($('#voices')))return;const list=state.voices||[],free=VOICE_KNOWN.filter(c=>!list.some(v=>v.channel===c));
 $('#voices').innerHTML=(list.length?list.map(voiceForm).join(''):'<p class="muted">Nothing yet. I learn it from your notes, edits and messages.</p>')+
 `<form class="sig-form voice-form" data-new novalidate><div class="sig-head"><input list="voice-channels" maxlength="30" placeholder="Channel" aria-label="Channel"><datalist id="voice-channels">${free.map(c=>`<option value="${esc(c)}">`).join('')}</datalist></div><textarea rows="3" maxlength="450" placeholder="How you write there, a few short lines" aria-label="How you write there"></textarea><p role="status"></p><div class="actions"><button>Add</button></div></form>`}
async function voiceSave(f,text){const out=f.querySelector('[role=status]'),channel=f.dataset.new!==undefined?f.querySelector('input').value.trim():f.dataset.channel;
 try{if(!channel)throw Error('Name the channel.');if(f.dataset.new!==undefined&&!text)throw Error('Say how you write there.');
  for(const b of f.querySelectorAll('button'))b.disabled=true;
  const r=await setPost('set_voice',{channel,text});
  const pending=[...$('#voices').querySelectorAll('.voice-form')].filter(form=>form!==f&&form.dataset.dirty==='1')
   .map(form=>({channel:form.dataset.channel,new:form.dataset.new!==undefined,text:form.querySelector('textarea').value,name:form.querySelector('input')?.value}));
  state.voices=r.voices;voiceDirty=false;renderVoices();if(learnEdit==null&&lazyIn('learning'))setHTML($('#facts'),learnedList());  // What I've learned shows the new line too
  for(const edit of pending){const form=[...$('#voices').querySelectorAll('.voice-form')].find(form=>edit.new?form.dataset.new!==undefined:form.dataset.channel===edit.channel);
   if(!form)continue;form.querySelector('textarea').value=edit.text;if(edit.new)form.querySelector('input').value=edit.name;
   form.dataset.dirty='1';const button=form.querySelector('.primary');if(button)button.hidden=false;voiceDirty=true}
  notice(text?'Saved.':'Removed.')}
 catch(err){errCaught(err);out.textContent=err.message;for(const b of f.querySelectorAll('button'))b.disabled=false}}
$('#voices').addEventListener('input',e=>{const f=e.target.closest('.voice-form');if(!f)return;f.dataset.dirty='1';voiceDirty=true;f.querySelector('[role=status]').textContent='';const b=f.querySelector('.primary');if(b)b.hidden=false});
$('#voices').addEventListener('submit',e=>{e.preventDefault();voiceSave(e.target,e.target.querySelector('textarea').value.trim())});
$('#voices').addEventListener('click',e=>{const b=e.target.closest('[data-voice-remove]');if(b)voiceSave(b.closest('.voice-form'),'')});
// Signatures: one card per mailbox with a small rich editor. The signature is edited inside a sandboxed frame (no
// scripts run there; it loads images only), on white paper like an email; the server cleans what it stores and sends.
// With nothing kept yet, the mailbox's own is imported once: Gmail's signature, or the one Outlook's sent mail ends with.
const sigDoc=(h,dark)=>`<!doctype html><meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src https: data:; style-src 'unsafe-inline'"><style>html{background:${dark?'#ECE9E1':'#fff'}}body{font:14px/1.45 Arial,Helvetica,sans-serif;color:#222;margin:12px 14px;min-height:48px;outline:none;overflow-wrap:anywhere}body:empty::before{content:"No signature";color:#999}img{max-width:100%;height:auto}a{color:#1a5fb4}</style><body contenteditable="true" spellcheck="false">${h||''}</body>`;
const sigDirty=new Set(),sigImported=new Set();let sigKey=null;
// Someone is in an editor (its frame, or the HTML view): a refresh, the first look's progress among them, leaves it be.
const sigEditing=f=>editingIn(f||$('#signatures'));
const sigSized=new ResizeObserver(rows=>{for(const r of rows)r.target._fit?.()});  // drawn while Settings was hidden: sized once shown
const SIG_TOOLS=[['bold','<b>B</b>','Bold'],['italic','<i>I</i>','Italic'],['underline','<u>U</u>','Underline'],['link','Link','Link'],['image','Image','Image by address'],['color','','Text color'],['clear','Clear','Clear formatting'],['html','&lt;/&gt; HTML','Edit the HTML']];
const sigState=s=>s.source==='owner'?'Custom':s.source&&s.html?'Imported':'None';
const sigFrom=s=>s.service==='outlook'?'Found in your Outlook sent mail':s.service==='imap'?'Found in your sent mail':'Imported from Gmail';
function sigCard(s){const off=s.saveable?'':' disabled';
 return html`<form class="sig-form" data-account="${s.account_id}" data-service="${s.service}" novalidate><div class="sig-head"><strong class="ell">${s.email||s.account_id}</strong><small class="muted">${s.service==='outlook'?'Outlook':'Gmail'} · <span class="sig-state">${sigState(s)}</span></small></div>
 <div class="sig-tools" role="toolbar" aria-label="Formatting">${SIG_TOOLS.map(([k,t,l])=>k==='color'?html`<label class="sig-color" title="${l}"><span aria-hidden="true">A</span><input type="color" value="#222222" data-sig-tool="color" aria-label="${l}"${off}></label>`:html`<button type="button" data-sig-tool="${k}" title="${l}" aria-label="${l}"${k==='html'?html` aria-pressed="false"`:''}${off}>${k==='html'?html`<span class="sig-code">&lt;/&gt; </span>HTML`:raw(t)}</button>`)}</div>
 <iframe class="sig-paper" sandbox="allow-same-origin" title="Signature for ${s.email||s.account_id}"></iframe><textarea class="sig-source" rows="6" maxlength="60000" aria-label="Signature HTML" spellcheck="false" hidden></textarea>
 <p class="sig-note muted">${s.source&&s.source!=='owner'&&s.html?sigFrom(s)+' · ':''}<button type="button" class="link" data-sig-import${off}>${s.source&&s.source!=='owner'?'Re-import':['outlook','imap'].includes(s.service)?'Find in sent mail':'Import from Gmail'}</button>${s.source==='owner'?html` · <button type="button" class="link" data-sig-mailbox${off}>Use mailbox signature</button>`:''}</p>
 <p role="status"></p><div class="actions sig-save" hidden><button class="primary"${off}>Save</button><button type="button" class="ghost" data-sig-cancel>Cancel</button></div></form>`}
const sigNode=s=>{const tp=document.createElement('template');setHTML(tp,sigCard(s));return tp.content};  // a fresh form, to replace an edited one
const sigDark=()=>(document.documentElement.dataset.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'))==='dark';
function sigLoad(f,html){const fr=f.querySelector('.sig-paper');fr.onload=()=>{const d=fr.contentDocument;if(!d?.body)return;try{d.execCommand('styleWithCSS',false,true)}catch{}
  const fit=()=>{if(!fr.offsetWidth)return;fr.style.height=Math.max(72,Math.min(420,d.body.scrollHeight+26))+'px';if(f._reveal>Date.now())f.querySelector('.sig-save').scrollIntoView({block:'nearest'})};fr._fit=fit;fit();sigSized.observe(fr);
  new ResizeObserver(()=>fit()).observe(d.body);  // images load late, pasted ones too
  if(f.querySelector('[data-sig-tool]').disabled){d.body.contentEditable='false';return}
  // Every change shows Save: typing, paste, cut, drop, undo, autocomplete, the formatting tools. Watched on the page
  // itself: Safari runs no listener in this frame (sandboxed, no scripts), so there it is the only way to see a change.
  // What a paste or a drop brings is cleaned here as it lands, for Safari, as the paste and drop listeners do elsewhere.
  new MutationObserver(rows=>{sigChanged(f);for(const r of rows)for(const n of r.addedNodes)if(n.isConnected&&n!==d.body)sigTidy(n);fit()})
   .observe(d.body,{childList:true,subtree:true,characterData:true,attributes:true});
  d.addEventListener('input',()=>{sigChanged(f);fit()});
  // A paste or a drop from Outlook or Word keeps only the signature's own formatting (sigPasteClean). A drag inside the
  // editor moves what it drags, as the browser does it.
  let inside=false;d.addEventListener('dragstart',()=>{inside=true});d.addEventListener('dragend',()=>{inside=false});
  const put=(e,data)=>{const h=data?.getData('text/html');if(!h)return false;e.preventDefault();d.execCommand('insertHTML',false,sigPasteClean(h));sigChanged(f);fit();return true};
  d.addEventListener('paste',e=>put(e,e.clipboardData));
  d.addEventListener('drop',e=>{if(inside)return;const at=d.caretRangeFromPoint?.(e.clientX,e.clientY)||(p=>{if(!p)return null;const r=d.createRange();r.setStart(p.offsetNode,p.offset);return r})(d.caretPositionFromPoint?.(e.clientX,e.clientY));
   if(!e.dataTransfer?.getData('text/html'))return;if(at){const sel=d.getSelection();sel.removeAllRanges();sel.addRange(at)}d.body.focus();put(e,e.dataTransfer)})};
 fr.srcdoc=sigDoc(html,sigDark())}
const SIG_MAX=60000;  // what the service takes before it cleans; it keeps 20,000 characters once cleaned
const sigHtml=f=>{const src=f.querySelector('.sig-source');return src.hidden?f.querySelector('.sig-paper').contentDocument?.body?.innerHTML.trim()||'':src.value.trim()};
// A paste keeps what a signature is made of: text, links, images and simple formatting. Outlook and Word put class names,
// mso- styles, comments and a style block on the clipboard; those go (the service cleans again before it stores).
const SIG_TAGS=new Set('a,b,strong,i,em,u,br,p,div,span,font,small,big,sub,sup,hr,img,table,thead,tbody,tr,td,th,ul,ol,li,blockquote,center,h1,h2,h3,h4'.split(','));
const SIG_DROP=new Set('script,style,iframe,object,embed,form,input,button,textarea,select,svg,math,template,noscript,head,title,meta,link,base,xml'.split(','));
const SIG_ATTRS=new Set('href,src,alt,title,width,height,style,color,face,size,align,valign,border,cellpadding,cellspacing,colspan,rowspan,bgcolor,dir'.split(','));
function sigPasteClean(h){const doc=new DOMParser().parseFromString(h,'text/html'),out=doc.createElement('div');
 const walk=(from,to)=>{for(const n of [...from.childNodes]){
  if(n.nodeType===3){to.append(n.data);continue}if(n.nodeType!==1)continue;const tag=n.localName;if(SIG_DROP.has(tag)||tag.endsWith(':xml'))continue;
  if(!SIG_TAGS.has(tag)){walk(n,to);continue}  // o:p, w:..., section and the rest: their text stays
  const el=doc.createElement(tag);for(const [k,v] of sigKeep(n))el.setAttribute(k,v);
  walk(n,el);to.append(el)}};
 walk(doc.body,out);return out.innerHTML.replace(/^(\s|<br>)+|(\s|<br>)+$/g,'')}
// The attributes an element keeps. Safari's own paste also brings its page styles (font-family:-webkit-standard): those go.
function sigKeep(n){const out=[];
 for(const {name,value} of [...n.attributes]){const v=value.trim();if(!SIG_ATTRS.has(name))continue;
  if(name==='href'&&!/^(https?:|mailto:|tel:)/i.test(v))continue;if(name==='src'&&!/^(https:|cid:|data:image\/(png|gif|jpe?g|webp);base64,)/i.test(v))continue;
  if(name==='style'){const keep=v.split(';').map(x=>x.trim()).filter(x=>x&&!/^mso-|-webkit-|expression|url\s*\(|@import|behaviou?r|javascript:|-moz-binding/i.test(x)).join(';');if(keep)out.push(['style',keep]);continue}
  out.push([name,v])}
 // Word's paragraphs have no margin (its style block, which goes, says so): kept that way, or the lines spread out
 if(/^Mso/.test(n.getAttribute('class')||'')){const st=out.find(a=>a[0]==='style');if(!st)out.push(['style','margin:0']);else if(!/margin/i.test(st[1]))st[1]='margin:0;'+st[1]}
 return out}
// sigPasteClean in place, on what landed in the editor (Safari's paste and drop): same tags, attributes and styles kept.
function sigTidy(n){if(n.nodeType===8){n.remove();return}if(n.nodeType!==1)return;const tag=n.localName;
 if(SIG_DROP.has(tag)||tag.endsWith(':xml')){n.remove();return}
 for(const c of [...n.childNodes])sigTidy(c);
 if(!SIG_TAGS.has(tag)){n.replaceWith(...n.childNodes);return}
 const keep=sigKeep(n),same=(k,v)=>(k==='style'?(n.getAttribute(k)||'').split(';').map(x=>x.trim()).filter(Boolean).join(';'):n.getAttribute(k))===v;
 if(keep.length===n.attributes.length&&keep.every(([k,v])=>same(k,v)))return;
 for(const {name} of [...n.attributes])n.removeAttribute(name);for(const [k,v] of keep)n.setAttribute(k,v)}
// A long paste can push Save below the window: it comes into view, also as the editor grows with the images loading.
function sigChanged(f){sigDirty.add(f.dataset.account);f.querySelector('[role=status]').textContent='';const s=f.querySelector('.sig-save');if(!s.hidden)return;
 s.hidden=false;f._reveal=Date.now()+3000;s.scrollIntoView({block:'nearest'})}
// Settings, Account, Your addresses (machine/own_addresses.py): the owner's own addresses, where each came from, with Remove; and
// the ones that may be shared (a team address, sent from only), each with three choices and what each one changes:
// Mine, The team's (no to-dos from it) and Not mine. Nothing is picked for them. A chosen one keeps Change on its row.
const ADDR_PICKS=[['confirm','Mine: only I answer it','Its mail can become your to-dos.'],['team','The team’s: others answer it too','A shared inbox, like support@. No to-dos from it. Its mail still fills in the Graph.'],['remove','Not mine','It won’t count as yours.']];
const ADDR_LINE={confirm:'Mine',team:'The team’s · No to-dos from it',remove:'Not mine'};
const addrOpen=new Set();
function addrPick(a){return `<div class="addr-pick" role="radiogroup" aria-label="Whose is ${esc(a.address)}?">${ADDR_PICKS.map(([c,l,d])=>`<button type="button" role="radio" aria-checked="${a.choice===c}" data-addr="${esc(a.address)}" data-addr-choice="${c}"><strong>${l}</strong><small>${d}</small></button>`).join('')}</div>`}
function renderAddresses(){const v=state.own_addresses,box=$('#settings-addresses');$('#settings-domains').hidden=!v;box.hidden=!v||!(v.yours?.length||v.maybe?.length||v.team?.length||v.not_mine?.length);if(box.hidden)return;
 // a row: the address, the choice or why it may be yours, and where it was found as small tags
 const row=(a,acts,pick)=>{const line=[a.choice&&ADDR_LINE[a.choice],a.why].filter(Boolean).join(' · '),tags=(a.sources||[]).filter(s=>s!=='You confirmed it');
  return `<div${pick?' class="addr-choosing"':''}><span class="grow"><strong>${esc(a.address)}</strong>${line?`<small>${esc(line)}</small>`:''}${tags.length?`<span class="addr-tags">${tags.map(s=>`<span class="addr-tag">${esc(s)}</span>`).join('')}</span>`:''}</span>${acts?`<span class="addr-acts">${acts}</span>`:''}${pick?addrPick(a):''}</div>`};
 const change=a=>addrOpen.has(a.address)?`<button type="button" class="head-link" data-addr="${esc(a.address)}" data-addr-close>Cancel</button>`:`<button type="button" class="head-link" data-addr="${esc(a.address)}" data-addr-open>Change</button>`;
 const chosen=a=>row(a,change(a),addrOpen.has(a.address));
 const html=(v.yours||[]).map(a=>a.choice?chosen(a):row(a,a.removable?`<button type="button" class="head-link" data-addr="${esc(a.address)}" data-addr-choice="remove" data-addr-ask>Remove</button>`:'')).join('');
 const lists={'#addr-list':html,'#addr-maybe-list':(v.maybe||[]).map(a=>row(a,'',true)).join(''),'#addr-team-list':(v.team||[]).map(chosen).join(''),'#addr-not-list':(v.not_mine||[]).map(chosen).join('')};
 for(const [id,h] of Object.entries(lists)){if($(id).innerHTML!==h)$(id).innerHTML=h;if(id!=='#addr-list')$(id).parentElement.hidden=!h}
 // the company's domains: found ones (from the owner's own addresses) stay; added ones have Remove
 $('#settings-domains').hidden=false;
 const dom=(v.domains||[]).map(d=>`<div><span class="grow"><strong>${esc(d.domain)}</strong><small>${esc(d.added?t('Added by you'):t('From your addresses'))}</small></span>${d.added?`<span class="addr-acts"><button type="button" class="head-link" data-domain-remove="${esc(d.domain)}">Remove</button></span>`:''}</div>`).join('');
 const list=$('#addr-domain-list'),rows=[...list.children].filter(x=>x.tagName==='DIV');  // the add row stays, with what's typed in it
 if(rows.map(x=>x.outerHTML).join('')!==dom){rows.forEach(x=>x.remove());$('#addr-domain-form').insertAdjacentHTML('beforebegin',dom)}}
async function ownDomain(domain,on){const r=await setPost('own_domain',{domain,on});
 state.own_addresses=r.own_addresses;renderAddresses();return r}
$('#addr-domain-form').addEventListener('submit',async e=>{e.preventDefault();const f=e.currentTarget,b=f.querySelector('button');b.disabled=true;
 try{await ownDomain(f.elements.domain.value.trim(),true);f.reset();notice('Added. People there are your colleagues now.')}catch(err){errCaught(err);notice(err.message)}finally{b.disabled=false}});
$('#addr-domain-list').addEventListener('click',async e=>{const b=e.target.closest('[data-domain-remove]');if(!b)return;
 if(!confirm(t('Remove {}? People there count as a client again.',b.dataset.domainRemove)))return;b.disabled=true;
 try{await ownDomain(b.dataset.domainRemove,false);notice('Removed.')}catch(err){errCaught(err);b.disabled=false;notice(err.message)}});
$('#settings-addresses').addEventListener('click',async e=>{const o=e.target.closest('[data-addr-open],[data-addr-close]');
 if(o){o.hasAttribute('data-addr-open')?addrOpen.add(o.dataset.addr):addrOpen.delete(o.dataset.addr);renderAddresses();
  if(o.hasAttribute('data-addr-open'))$('#settings-addresses').querySelector(`.addr-pick [data-addr="${CSS.escape(o.dataset.addr)}"]`)?.focus();return}
 const b=e.target.closest('[data-addr-choice]');if(!b)return;const address=b.dataset.addr,choice=b.dataset.addrChoice;
 if(b.getAttribute('aria-checked')==='true'){addrOpen.delete(address);renderAddresses();return}
 if(b.hasAttribute('data-addr-ask')&&!confirm(t('Remove {}? Mail from it won’t count as yours.',address)))return;
 for(const x of $('#settings-addresses').querySelectorAll(`[data-addr="${CSS.escape(address)}"]`))x.disabled=true;
 try{const r=await setPost('own_address',{address,choice});
  addrOpen.delete(address);state.own_addresses=r.own_addresses;renderAddresses();notice({confirm:'Added to your addresses.',team:'Marked as the team’s. No to-dos from it.'}[choice]||'Removed. It won’t count as yours.')}catch(err){errCaught(err);notice(err.message);renderAddresses()}});
// Settings, Look up work contacts: there when this Machine can look people up (hosted, or a service with people_url).
function renderLookups(){const l=state.lookups||{},box=$('#settings-lookups'),b=$('#lookup-people');box.hidden=!l.people_available;b.setAttribute('aria-checked',String(l.people!==false));b.disabled=!!l.required_off;
 b.title=l.required_off?'Off in a Careful Work Fleet':''}
// Settings, Security (machine/security_levels.py): Standard is today's defaults; Careful sets the stricter ones. Changing one after shows Custom.
const SEC_ROWS=[['notify_text','Text in notifications','Show what a to-do says on your lock screen.'],['save_logins','Offer to save sign-ins','“Save for next time” when your Machine signs in to a site.']];
const SEC_NOTE={standard:'Standard: today’s defaults.',careful:'Careful: no text in notifications, no saved sign-ins, no lookups. Family free/busy asks first; Friends get no meeting context.',custom:'Custom: you changed a setting. Pick a level to reset them.'};
function renderSecurity(){const v=state.security,box=$('#settings-security');box.hidden=!v;if(!v)return;
 for(const r of box.querySelectorAll('[name="sec-level"]'))r.checked=r.value===v.level;$('#sec-note').textContent=SEC_NOTE[v.level]||'';
 const on=k=>v.settings[k]==='on';
 $('#sec-list').innerHTML=SEC_ROWS.map(([k,t,d])=>`<div><span class="grow"><strong>${t}</strong><small>${d}${k==='save_logins'?' <button type="button" class="quiet sec-forget" id="sec-forget">Forget all saved sign-ins</button>':''}</small></span><button type="button" class="lookup-switch" role="switch" data-sec="${k}" aria-checked="${on(k)}" aria-label="${t}"></button></div>`).join('');
 $('#sec-fleets').innerHTML=(v.fleets||[]).map(f=>`<p><strong>${esc(f.name)}</strong>: <span>${f.level==='careful'?'Careful, set by its admin. Answers wait for you, without names. No attachments in the team Graph, no text in work notifications, no lookups.':'Standard, set by its admin.'}</span></p>`).join('')}
function secLocal(k,val){const v=state.security;if(!v||!(k in v.settings))return;v.settings[k]=val;
 v.level=['standard','careful'].find(l=>Object.keys(v.settings).every(x=>v.settings[x]===v[l][x]))||'custom';renderSecurity()}
const secPost=async(action,args)=>{const r=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action,args})});
 if(r.security)state.security=r.security;if(r.lookups)state.lookups=r.lookups;if(r.team_learnings)state.team_learnings=r.team_learnings;renderSecurity();renderLookups();renderShareOffer();return r};
$('#settings-security').addEventListener('change',async e=>{const r=e.target.closest('[name="sec-level"]'),v=state.security;if(!r||!v)return;
 const target=v[r.value]||{},n=Object.keys(target).filter(k=>v.settings[k]!==target[k]).length;
 if(n&&!confirm(`Switch to ${r.value==='careful'?'Careful':'Standard'}? This changes ${n} setting${n===1?'':'s'}.`)){renderSecurity();return}
 try{await secPost('security_level',{level:r.value})}catch(err){errCaught(err);notice(err.message);renderSecurity()}});
$('#settings-security').addEventListener('click',async e=>{const b=e.target.closest('[data-sec]');
 if(e.target.closest('#sec-forget')){if(!confirm('Forget every saved sign-in? Your Machine asks again next time.'))return;
  try{const r=await setPost('browser_login_forget',{all:true});notice(r.forgotten?`Forgot ${r.forgotten} saved sign-in${r.forgotten===1?'':'s'}.`:'No saved sign-ins.')}catch(err){errCaught(err);notice(err.message)}return}
 if(!b)return;const k=b.dataset.sec,on=b.getAttribute('aria-checked')!=='true';b.disabled=true;
 try{await secPost('security_setting',{key:k,value:on?'on':'off'})}catch(err){errCaught(err);notice(err.message)}finally{b.disabled=false}});
$('#lookup-people').onclick=async e=>{const b=e.currentTarget,on=b.getAttribute('aria-checked')!=='true';b.disabled=true;
 try{state.lookups=await setPost('set_people_lookup',{on});renderLookups();secLocal('people_lookup',on?'on':'off');notice(on?'Work contacts are looked up.':'Work contacts are no longer looked up.')}catch(err){errCaught(err);notice(err.message)}finally{b.disabled=false}};
function renderSignatures(){const list=state.signatures||[],box=$('#settings-signatures');box.hidden=!list.length;if(!list.length||sigDirty.size||sigEditing())return;
 // drawn again only when a signature changed: every refresh would load the frames again, under a cursor about to paste
 const key=JSON.stringify(list)+sigDark();if(key===sigKey&&$('#signatures .sig-form'))return;sigKey=key;
 setHTML($('#signatures'),html`${list.map(sigCard)}`);
 for(const f of $('#signatures').querySelectorAll('.sig-form'))sigLoad(f,list.find(s=>s.account_id===f.dataset.account)?.html);
 // Nothing kept yet: import the mailbox's own once, so the editor starts from the real signature.
 for(const s of list)if(!s.source&&s.saveable&&!sigImported.has(s.account_id)){sigImported.add(s.account_id);sigImport(s.account_id,true)}}
// One of Settings' own actions, posted (api/action); a function, so the lines above can call it too
function setPost(action,args){return request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action,args})})}
async function sigImport(id,auto){const form=()=>$(`#signatures .sig-form[data-account="${CSS.escape(id)}"]`),say=t=>{const o=form()?.querySelector('[role=status]');if(o)o.textContent=t};
 const button=form()?.querySelector('[data-sig-import]');if(button)button.disabled=true;
 try{const r=await setPost('detect_signature',{account_id:id}),none=['outlook','imap'].includes(form()?.dataset.service)?'No signature repeats in your recent sent mail.':'Gmail has no signature for this address.';
  if((state.signatures||[]).find(s=>s.account_id===id)?.source==='owner'){  // the owner's own stays until they save the imported one
   const f=form();if(!f)return;if(!r.found){say(none);return}const src=f.querySelector('.sig-source');if(src.hidden)sigLoad(f,r.html);else src.value=r.html;sigChanged(f);say('Imported. Save to use it.');return}
  const s=(r.signatures||[]).find(x=>x.account_id===id),f=form();if(s)state.signatures=(state.signatures||[]).map(x=>x.account_id===id?s:x);  /* only this one: imports run side by side */
  if(f&&s&&!sigDirty.has(id)&&!sigEditing(f)){f.replaceWith(sigNode(s));sigLoad(form(),s.html)}
  if(!r.found&&!auto)say(none)}
 catch(err){errCaught(err);say(err.message)}finally{const b=form()?.querySelector('[data-sig-import]');if(b)b.disabled=!(state.signatures||[]).find(x=>x.account_id===id)?.saveable}}
function sigTool(f,tool,value){const fr=f.querySelector('.sig-paper'),d=fr.contentDocument,src=f.querySelector('.sig-source');
 if(tool==='html'){const on=src.hidden;if(on){src.value=d.body.innerHTML.trim();fr.hidden=true;src.hidden=false;src.focus()}else{fr.hidden=false;src.hidden=true;sigLoad(f,src.value)}
  f.querySelector('[data-sig-tool="html"]').setAttribute('aria-pressed',on);for(const b of f.querySelectorAll('[data-sig-tool]:not([data-sig-tool="html"])'))b.disabled=on;return}
 if(!src.hidden)return;fr.contentWindow.focus();
 if(tool==='link'){const u=prompt('Link address (https://, mailto: or tel:)','https://');if(!u||!/^(https?:\/\/|mailto:|tel:)\S+$/i.test(u.trim()))return;d.execCommand('createLink',false,u.trim())}
 else if(tool==='image'){const u=prompt('Image address (https://)','https://');if(!u||!/^https:\/\/\S+$/i.test(u.trim()))return;d.execCommand('insertImage',false,u.trim())}
 else if(tool==='color')d.execCommand('foreColor',false,value);
 else if(tool==='clear'){d.execCommand('removeFormat');d.execCommand('unlink')}
 else d.execCommand(tool);
 sigChanged(f)}
$('#signatures').addEventListener('mousedown',e=>{if(e.target.closest('button[data-sig-tool]'))e.preventDefault()});  // keeps the selection in the editor
$('#signatures').addEventListener('click',async e=>{const f=e.target.closest('.sig-form');if(!f)return;const t=e.target.closest('button[data-sig-tool]');if(t){sigTool(f,t.dataset.sigTool);return}
 if(e.target.closest('[data-sig-import]'))return sigImport(f.dataset.account);
 if(e.target.closest('[data-sig-cancel]')){sigDirty.delete(f.dataset.account);const s=(state.signatures||[]).find(x=>x.account_id===f.dataset.account);f.replaceWith(sigNode(s));sigLoad($(`#signatures .sig-form[data-account="${CSS.escape(s.account_id)}"]`),s.html);return}
 const m=e.target.closest('[data-sig-mailbox]');if(m){m.disabled=true;try{state.signatures=await setPost('set_signature',{account_id:f.dataset.account,use_mailbox:true});sigDirty.delete(f.dataset.account);sigKey=null;if(!sigDirty.size)renderSignatures();notice('Using the mailbox signature.')}catch(err){errCaught(err);f.querySelector('[role=status]').textContent=err.message;m.disabled=false}}});
$('#signatures').addEventListener('input',e=>{const f=e.target.closest('.sig-form');if(!f)return;if(e.target.matches('[data-sig-tool="color"]'))sigTool(f,'color',e.target.value);else if(e.target.matches('.sig-source'))sigChanged(f)});
$('#signatures').addEventListener('submit',async e=>{e.preventDefault();const f=e.target,out=f.querySelector('[role=status]'),b=f.querySelector('.primary'),h=sigHtml(f);
 if(h.length>SIG_MAX){out.textContent=t('That signature is too long');return}b.disabled=true;
 try{state.signatures=await setPost('set_signature',{account_id:f.dataset.account,html:h});
  sigDirty.delete(f.dataset.account);sigKey=null;if(!sigDirty.size)renderSignatures();notice('Signature saved.')}catch(err){errCaught(err);out.textContent=err.message}finally{b.disabled=false}});
// Join the Network on a self-hosted Machine not paired yet: one-click pairing (settings-ai.js aiPairGo, machine/fleet/pairing.py), the
// account's own page in a new tab and back here by itself, no code to copy and no restart. The link to /start stays for
// a browser without this script.
// The account in short on a Machine not linked to one (Join the Network, or the Fleet account it's paired with): first in
// Account when that tab is there (its addresses), else at the end of General. Never in both. settingsSync places it.
function settingsAccountPlace(s){const blk=$('#settings-account-block'),head=$('#settings-acct'),ver=$('#settings-version');if(!blk||!head||!ver)return;
 const acct=['settings-acct','settings-addresses','settings-domains','settings-acct-end'].some(id=>!$('#'+id).hidden);SETTINGS_OF['settings-account-block']=acct?'account':'general';
 const after=acct?head:ver;if(!blk.hidden&&blk.previousElementSibling!==after)s.insertBefore(blk,after.nextElementSibling)}
document.addEventListener('click',e=>{if(!e.target.closest('[data-network-pair]')||typeof aiPairGo!=='function')return;
 e.preventDefault();aiPairGo(()=>{notice(t('Paired with your account'));if(!$('#fleet').hidden)fleetView();refresh()})});
// Settings, General, Setup to-do: while the to-do is closed, or shows nothing but has closed rows, one row brings it all
// back. Shown or hidden as the to-do draws (setupSet, setup-card.js), from when this part loads.
function setupSettings(on){let sec=$('#settings-setup');
 if(!on){if(sec)sec.hidden=true;return}
 if(!sec){const at=$('#settings-browser');if(!at)return;sec=document.createElement('div');sec.id='settings-setup';
  setHTML(sec,html`<div class="section-head"><h2>Setup to-do</h2></div><div class="list settings-list"><div><span class="grow"><strong>Get more out of The Machine</strong><small>Bring back the steps you closed, at the top of To-dos.</small></span><button type="button" data-setup-restore="all">Show again</button></div></div>`);
  at.before(sec);sec.addEventListener('click',setupClick)}
 sec.hidden=false}
queueMicrotask(()=>setupSettings(setupOn));  // after the page's script, when a test page has this part in it
// Settings, General, Suggestions to try: Try next on or off (try-next.js, try_setting), on every device.
function trySettings(){let sec=$('#settings-try');const at=$('#settings-browser');if(!at||!state)return;
 if(!sec){sec=document.createElement('div');sec.id='settings-try';
  setHTML(sec,html`<div class="section-head"><h2>Suggestions to try</h2></div><div class="list settings-list"><div><span class="grow"><strong>Try next</strong><small>Now and then, one feature that fits how you work, at the top of To-dos.</small></span><button type="button" class="lookup-switch" role="switch" id="try-switch" aria-label="Try next"></button></div></div>`);
  at.before(sec);
  sec.addEventListener('click',async e=>{const b=e.target.closest('#try-switch');if(!b)return;const on=b.getAttribute('aria-checked')!=='true';b.disabled=true;
   try{const r=await setPost('try_setting',{on});state.try_next=r.try_next;state.try_next_on=r.try_next_on;if(lazyIn('trynext'))self.tryRender();notice(on?t('Suggestions to try are on.'):t('Suggestions to try are off.'))}
   catch(err){errCaught(err);notice(err.message)}finally{b.disabled=false;trySettings()}})}
 $('#try-switch').setAttribute('aria-checked',String(state.try_next_on!==false))}
queueMicrotask(trySettings);
