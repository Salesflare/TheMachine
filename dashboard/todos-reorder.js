// A lazy part (dashboard_parts.LAZY 'reorder'): a Reorders to-do (machine/routines/reorder.py, machine/app/reorder.py), through lazyIn('reorder')
// in todos-cards.js: the item, its store, the last price, when it was last bought and how often. Its lead button
// (roGo, todos-shop.js) asks for a verified checkout, else the store's page, and opens it for the owner to review and pay.
const roEvery=n=>n>=14?t('Every {} weeks',Math.round(n/7)):t('Every {} days',n);
function reorderBox(s){if(!lazyIn('buy')){lazyRun('buy',render);return ''}const r=s.reorder,fact=(k,v)=>html`<div><dt>${k}</dt><dd>${v}</dd></div>`;
 return html`<p class="ro-item"><b translate="no">${r.title}</b>${r.variant?html`<span class="ro-sub" translate="no">${r.variant}</span>`:''}</p>
 <dl class="ro-facts">${fact(t('Store (a shop)'),html`<span translate="no">${r.store_name||r.store}</span>`)}${fact(t('Last price'),r.price_text)}${fact(t('Last bought'),r.last_text)}${fact(t('Usually'),roEvery(r.usual))}</dl>`}
