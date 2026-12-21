// A lazy part (dashboard_parts.LAZY 'quote'), loaded with 'mailtext' (lazyPeer) wherever messages are drawn: a quoted reply's block on
// top of its bubble (machine/quotes.py, chatThreadHTML's self.quote), as WhatsApp shows it: who said it and its first
// line. Each message also gets its id as an HTML comment (no element, so no bubble's styles change), so a tap on a block
// goes to the message it quotes when the thread has it, and lights it up for a moment. Its styles: events-quote.css.
function quote({quote:q,event_id:id}){return html`${new SafeHTML(id?`<!--ev:${+id}-->`:'')}${q?html`<button type="button" class="convo-quote" data-quote-to="${q.event_id}"><b>${q.from==='You'?t('You'):sender(q.from)}</b><span>${q.said}</span></button>`:''}`}
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-quote-to]'),box=b?.closest('.convo');if(!box)return;
 const w=document.createTreeWalker(box,NodeFilter.SHOW_COMMENT);let n,to;while(!to&&(n=w.nextNode()))if(n.data==='ev:'+b.dataset.quoteTo)to=n.parentElement.closest('[data-rx-wrap]');
 if(!to)return;e.preventDefault();to.scrollIntoView({block:'center',behavior:'smooth'});to.classList.add('convo-lit');setTimeout(()=>to.classList.remove('convo-lit'),1400)});
