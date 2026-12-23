// What was learned, asked for by Learning itself: the status only counts it and names it by a mark (facts_mark, serving.py).
// Kept until the status has another mark; what is there stays in view until the new one is in.
let factsKept=null,factsAsked,factsComing;
const factsDraw=()=>{if(learnEdit==null)setHTML($('#facts'),learnedList())};
function factsLoad(){const mark=state.facts_mark;factsAsked=mark;
 return factsComing=request('api/learned').then(r=>{factsKept=r},e=>{if(factsAsked===mark)factsAsked=undefined;throw e})}
function factsNow(){if(state.facts_mark&&factsKept?.facts_mark!==state.facts_mark&&factsAsked!==state.facts_mark)factsLoad().then(factsDraw,e=>toast(e.message,true));return factsKept?.facts||[]}
// Before one is opened: the newest, or what there is when it doesn't come
async function factsFresh(){if(!state.facts&&factsKept?.facts_mark!==state.facts_mark)try{await(factsAsked===state.facts_mark?factsComing:factsLoad())}catch(e){toast(e.message,true)}}
// Open one learning on What I've learned (from a card's chat): its block unfolded, the row in view and lit; with edit, its editor open.
// Found again in the next frame and lit through a refresh (learnLit): a list drawn anew in between left a row neither in view nor lit.
async function learnedShow(id,what,edit){await factsFresh();const f=learnFacts().find(x=>x.id===id);if(f?.about?.length)return recordFactShow(f.about[0].id,edit?id:null);  // it lives on that record's page
 if(chatId){history.pushState(null,'',location.pathname+location.search);openChatLink()}showTab('feedback','learned');  // Back returns to the chat
 if(edit&&f){learnEdit=id;learnEditText=null}const group=f?(f.kind==='draft'?'rules':'facts'):null;if(group)learnAll.add(group);
 setHTML($('#facts'),learnedList());
 requestAnimationFrame(()=>{const row=f?document.getElementById('learned-'+id):null;if(row)learnLit={id,at:Date.now()};(row||$('#facts')).scrollIntoView({block:row?'center':'start'});if(row){row.classList.remove('flash');void row.offsetWidth;row.classList.add('flash')}const t=row?.querySelector('textarea');if(t){t.focus();t.setSelectionRange(t.value.length,t.value.length)}})}
