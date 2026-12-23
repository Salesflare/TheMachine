// What was learned, asked for by itself: the status only counts it and names it by a mark (facts_mark, serving.py). Kept
// until the status has another mark; what is there stays in view until the new one is in. Also on the device, as the
// status is (localCache), so Learning shows it offline: read as this part comes in, after the first list, and asked for
// then only when the mark is another.
let factsKept=null,factsAsked,factsComing,factsRead=false,factsSaved=0;
const factsDraw=()=>{if(learnEdit==null)setHTML($('#facts'),learnedList())};
const factsFail=e=>{if(!e.offline)toast(e.message,true)};
const factsSave=()=>{factsSaved=Date.now();localCache.put('learned',factsKept)};
function factsLoad(){const mark=state.facts_mark;factsAsked=mark;
 return factsComing=request('api/learned').then(r=>{factsKept=r;factsSave()},e=>{if(factsAsked===mark)factsAsked=undefined;throw e})}
const factsOld=()=>!!state.facts_mark&&factsKept?.facts_mark!==state.facts_mark&&factsAsked!==state.facts_mark;
const factsStart=localCache.read('learned').then(hit=>{factsKept??=hit?.value||null;factsRead=true;factsKeep()});
function factsNow(){if(!factsRead)factsStart.then(factsDraw);else if(factsOld())factsLoad().then(factsDraw,factsFail);return factsKept?.facts||[]}
// With each status (shell-tabs.js): the device's copy is the one the status names, written again each day, as it goes after a week
function factsKeep(){if(!localCache.on||!factsRead||shownCached)return;
 if(factsOld())factsLoad().then(()=>{if(!$('#feedback').hidden)factsDraw()},()=>{});
 else if(factsKept&&Date.now()-factsSaved>864e5)factsSave()}
// Before one is opened: the newest, or what there is when it doesn't come
async function factsFresh(){await factsStart;if(!state.facts&&factsKept?.facts_mark!==state.facts_mark)try{await(factsAsked===state.facts_mark?factsComing:factsLoad())}catch(e){factsFail(e)}}
// Open one learning on What I've learned (from a card's chat): its block unfolded, the row in view and lit; with edit, its editor open.
// Found again in the next frame and lit through a refresh (learnLit): a list drawn anew in between left a row neither in view nor lit.
async function learnedShow(id,what,edit){await factsFresh();const f=learnFacts().find(x=>x.id===id);if(f?.about?.length)return recordFactShow(f.about[0].id,edit?id:null);  // it lives on that record's page
 if(chatId){history.pushState(null,'',location.pathname+location.search);openChatLink()}showTab('feedback','learned');  // Back returns to the chat
 if(edit&&f){learnEdit=id;learnEditText=null}const group=f?(f.kind==='draft'?'rules':'facts'):null;if(group)learnAll.add(group);
 setHTML($('#facts'),learnedList());
 requestAnimationFrame(()=>{const row=f?document.getElementById('learned-'+id):null;if(row)learnLit={id,at:Date.now()};(row||$('#facts')).scrollIntoView({block:row?'center':'start'});if(row){row.classList.remove('flash');void row.offsetWidth;row.classList.add('flash')}const t=row?.querySelector('textarea');if(t){t.focus();t.setSelectionRange(t.value.length,t.value.length)}})}
