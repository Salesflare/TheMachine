// The to-do app (ai_apps.py APPS['todos']): list_todos and get_todo's results as The Machine shows them. Text only,
// set with textContent: a title can quote anyone.
const appMain=document.getElementById('app');
const unwrap=s=>String(s??'').replace(/<\/?untrusted(?:\s[^>]*)?>/g,'');
kit.on('data',r=>{const d=r?.structuredContent||{};const list=Array.isArray(d.todos)?d.todos:d.id?[d]:[];
 appMain.replaceChildren(...list.map(x=>{const li=document.createElement('p');li.textContent=unwrap(x.title);return li}));
 appMain.removeAttribute('aria-busy')});
