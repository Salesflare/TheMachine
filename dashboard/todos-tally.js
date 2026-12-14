// The counters on top of To-dos (machine/store/done_tally.py, state.done_tally): done today, this week, and this week
// in one click. A lazy part (dashboard_parts.LAZY 'tally', drawn with the first to-dos: LAZY_EARLY); render() calls
// tallySync() after each drawing. The row is its own element over the list, kept across redraws, so a number can count
// up in place.
// What this device last showed is kept here (localStorage, per day and week). A higher count waits until the row is
// on screen, the page has stopped scrolling and a moment has passed, then counts up from there, so the owner sees it
// move; a lower one (an Undo) just shows. With reduced motion the new number shows with a short color, no movement.
// On a day whose roll won (state.done_tally.cheer), the moment the count reaches its number on this page starts the
// day's celebration (todos-cheer.js), once a day on this device.
const TALLY_SEEN='done-tally-seen',TALLY_CHEERED='done-tally-cheered',TALLY_KEYS=['today','week','one_click'];
let tallyBox=null,tallyShown=null,tallyKey='',tallyPrev=null,tallyIn=false,tallyScroll=0,tallyReady=0,tallyTimer=0,tallyBusy=false;
let tallyLast=null;
// If the counters are offscreen, use the place where the just completed to-do was visible.
function tallyMark(card){tallyLast=[card?.getBoundingClientRect(),performance.now()]}
const tallyStill=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
const tallyNum=n=>{try{return new Intl.NumberFormat(DL).format(n)}catch{return String(n)}};
// What this device showed last for this day and week; a new day starts today's at 0, a new week the week's two
function tallySeen(d){let s={};try{s=JSON.parse(localStorage.getItem(TALLY_SEEN)||'{}')||{}}catch{}
 const wk=s.week_of===d.week_of;return {today:s.day===d.day?+s.today||0:0,week:wk?+s.week||0:0,one_click:wk?+s.one_click||0:0}}
function tallyKeep(){const d=state?.done_tally;if(!d||!tallyShown)return;try{localStorage.setItem(TALLY_SEEN,JSON.stringify({day:d.day,week_of:d.week_of,...tallyShown}))}catch{}}
// One click shows from this week's first: a 0 there reads like a miss next to the others
const tallyItem=(k,line,tip)=>html`<span class="dt-i" data-dt="${k}"${k==='one_click'&&!tallyShown[k]?' hidden':''}${tip?html` title="${tip}"`:''}>${htmlT(line,html`<b class="dt-n">${tallyNum(tallyShown[k])}</b>`)}</span>`;
function tallyDraw(){setHTML(tallyBox,html`<svg class="dt-tick" viewBox="0 0 16 16" aria-hidden="true"><path d="M1 8.5l3 3 6-7"/></svg>${tallyItem('today','{} done today')}${tallyItem('week','{} this week')}${tallyItem('one_click','{} in one click',t('Sent or approved as prepared, with no changes'))}`)}
function tallySync(){const d=state?.done_tally,inbox=$('#inbox');if(!inbox)return;
 if(!tallyBox){tallyBox=make('div',{id:'done-tally',class:'dt-row',role:'group','aria-label':t('Done')});inbox.prepend(tallyBox);
  new IntersectionObserver(([e])=>{tallyIn=e.isIntersecting&&e.intersectionRatio>.9;tallyTry()},{threshold:[0,.9,1]}).observe(tallyBox)}
 if(!d){tallyBox.hidden=true;return}
 const key=d.day+'|'+d.week_of+'|'+DL;
 if(!tallyShown||key!==tallyKey){const fresh=!tallyShown||!tallyKey.startsWith(d.day+'|'+d.week_of);if(fresh)tallyShown=tallySeen(d);tallyKey=key;tallyDraw()}
 // an Undo, or a count from another device that went down: shown as it is, no animation
 let down=false;for(const k of TALLY_KEYS)if(d[k]<tallyShown[k]){tallyShown[k]=d[k];down=true}
 if(down){for(const k of TALLY_KEYS)tallyPut(k);tallyKeep()}
 tallyBox.hidden=!d.week&&!tallyShown.week;tallyPlace();
 tallyCheer(d);tallyPrev=d;tallyTry()}
// Under the greeting, where it shows: a step (--sp-3) under it, or the head's --tally-gap (a phone's status line: the
// 8px between status lines); what comes under the row keeps its own gap
function tallyPlace(){if(!tallyBox||tallyBox.hidden)return;const h=$('#page-head'),tuck=h?.offsetHeight>0;
 tallyBox.classList.toggle('dt-tuck',tuck);if(!tuck){tallyBox.style.marginTop='';return}
 const cs=getComputedStyle(h),mb=parseFloat(cs.marginBottom)||0,gap=parseFloat(cs.getPropertyValue('--tally-gap')||cs.getPropertyValue('--sp-3'))||0;
 tallyBox.style.marginTop=gap-mb+'px'}
addEventListener('resize',()=>requestAnimationFrame(tallyPlace),{passive:true});
const tallyPut=k=>{const i=tallyBox?.querySelector(`[data-dt="${k}"]`),b=i?.querySelector('.dt-n');if(!b)return;b.textContent=tallyNum(tallyShown[k]);if(k==='one_click')i.hidden=!tallyShown[k]};
const tallyWaits=()=>{const d=state?.done_tally;return !!d&&!!tallyShown&&TALLY_KEYS.some(k=>d[k]>tallyShown[k])};
// The count goes up once it can be seen: the row fully on screen, the page shown, no scroll for a moment, then a beat
addEventListener('scroll',()=>{tallyScroll=Date.now();tallyReady=0;if(tallyWaits())tallyTry()},{capture:true,passive:true});
document.addEventListener('visibilitychange',()=>tallyTry());
// On screen now: the whole row in view (a page that scrolls itself into place as it opens has stopped), shown, no chat or dialog over it
function tallySeenNow(){if(!tallyIn||tallyBox.hidden||document.hidden||document.body.classList.contains('m-chat')||$('dialog[open]'))return false;
 const r=tallyBox.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}
function tallyTry(){clearTimeout(tallyTimer);if(tallyBusy||!tallyWaits())return;
 const now=Date.now(),seen=tallySeenNow();
 if(!seen){tallyReady=0;return}
 if(now-tallyScroll<160||performance.now()<1800){tallyReady=0;tallyTimer=setTimeout(tallyTry,170);return}
 tallyReady||=now;if(now-tallyReady<600){tallyTimer=setTimeout(tallyTry,620-(now-tallyReady));return}
 tallyRun()}
// Each number that went up rolls to its new value (a few steps one by one, more counted up), one after the other;
// scrolled away in between, the rest waits until it is seen again
async function tallyRun(){const d=state.done_tally;tallyBusy=true;
 try{for(const k of TALLY_KEYS){const to=d[k];if(!(to>tallyShown[k]))continue;if(!tallySeenNow())break;const item=tallyBox.querySelector(`[data-dt="${k}"]`),b=item?.querySelector('.dt-n');
  if(!b){tallyShown[k]=to;continue}
  item.classList.remove('dt-up');void item.offsetWidth;item.classList.add('dt-up');
  if(tallyStill()){tallyShown[k]=to;tallyPut(k);continue}
  // the first one click of the week: the part itself comes in, with its number
  if(item.hidden){tallyShown[k]=to;tallyPut(k);await item.animate([{opacity:0,transform:'translateX(-6px)'},{opacity:1,transform:'none'}],{duration:280,easing:'cubic-bezier(.3,.7,.4,1)'}).finished.catch(()=>{});continue}
  const from=tallyShown[k],steps=to-from;
  if(steps>4){await tallyCount(b,from,to);tallyShown[k]=to}
  else for(let n=from+1;n<=to&&tallySeenNow();n++){await tallyRoll(b,n,steps>1?110:170);tallyShown[k]=n}
  tallyPut(k);await new Promise(r=>setTimeout(r,90))}}
 finally{tallyBusy=false;tallyKeep();if(tallyWaits())tallyTry()}}
// The old number slides up and out, the new one in from below
async function tallyRoll(b,n,ms){const e='cubic-bezier(.3,.7,.4,1)';
 await b.animate([{transform:'none',opacity:1},{transform:'translateY(-55%)',opacity:0}],{duration:ms*.45,easing:'ease-in'}).finished.catch(()=>{});
 b.textContent=tallyNum(n);
 await b.animate([{transform:'translateY(55%)',opacity:0},{transform:'none',opacity:1}],{duration:ms*.9,easing:e}).finished.catch(()=>{})}
function tallyCount(b,from,to){return new Promise(ok=>{const ms=700;let start;const step=now=>{start??=now;const k=Math.min(1,(now-start)/ms),e=1-Math.pow(1-k,3);
 b.textContent=tallyNum(Math.round(from+(to-from)*e));if(k<1&&b.isConnected)requestAnimationFrame(step);else ok()};requestAnimationFrame(step)})}
// The day's celebration: as today's count reaches the day's number while this page is open, once a day here
function tallyCheer(d){const c=d.cheer,p=tallyPrev;if(!c||!p||p.day!==d.day||!(p.today<c.at&&d.today>=c.at))return;
 try{if(localStorage.getItem(TALLY_CHEERED)===d.day)return;localStorage.setItem(TALLY_CHEERED,d.day)}catch{return}
 const last=tallyLast;tallyLast=null;
 setTimeout(()=>lazyRun('cheer',()=>cheerPlay(c.variant,last,tallyStill())),450)}  // after the to-do's own leave
