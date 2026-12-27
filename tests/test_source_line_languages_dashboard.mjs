import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {catalogText,i18nFolder,readCatalog} from './i18n-catalog.mjs';
import {readdir} from 'node:fs/promises';
import vm from 'node:vm';
import {dashboardPage} from './dashboard-page.mjs';

// A to-do's source line reads in the owner's language, whichever form the server writes (machine/store/cards.py
// source_line): "WhatsApp to Anna" once stayed English, and Linear's and Notion's names for their messages too.
const en=await readCatalog('en'),notUi=new Set(await readCatalog('not-ui'));
const langs=(await readdir(i18nFolder)).filter(f=>/^[a-z]{2}(-[A-Z]{2})?\.json$/.test(f)&&f!=='en.json').map(f=>f.slice(0,-5));
assert.ok(langs.length>=10,langs.join());

const html=await dashboardPage();
const part=(from,to)=>{const i=html.indexOf(from),j=html.indexOf(to,i);assert.ok(i>=0&&j>i,from);return html.slice(i,j)};
const page=vm.createContext({});
vm.runInContext([part('const i18nPlural=',"// a count shown with separators"),part('function i18nPick','// t('),part('function t(key','\n'),
 part('const SRC_MON=','// A routine\'s to-do (its draft')].join('\n')
 +"\nvar I18N={lang:'en',cat:null,en:{}},DL='en';const localeDate=(d,l)=>l+' '+(d.getMonth()+1)+'/'+d.getDate();"
 +'\nfunction say(lang,cat,en,line){I18N={lang,cat,en};DL=lang;return sourceText(line)}',page);
const say=(lang,cat,line)=>page.say(lang,cat,en,line);

// English, the same words as the server's
for(const [line,shown] of [
 ['Source: WhatsApp to Anna Example · Thu, Nov 12','WhatsApp to Anna Example · en 11/12'],
 ['Source: email to Anna Example · Thu, Nov 12 (+2 more)','Email to Anna Example · en 11/12 (+2 more)'],
 ['Source: email from Sam Lee · Thu, Nov 12','Email from Sam Lee · en 11/12'],
 ['Source: notes from Intro to Sales · Q4 · Thu, Nov 12','Notes from Intro to Sales · Q4 · en 11/12'],
 ['Source: Teams to Anna Example from Acme · Thu, Nov 12','Teams to Anna Example from Acme · en 11/12'],
 ['Source: Slack DM with Sam Lee · Thu, Nov 12','Slack DM with Sam Lee · en 11/12'],
 ['Source: your routine From A to B · Thu, Nov 12','From your routine From A to B · en 11/12'],
 ['Source: your Fleet · Thu, Nov 12','From your Fleet · en 11/12'],
 ['Source: Slack · Thu, Nov 12 (+1 more)','Slack · en 11/12 (+1 more)'],
 ['Source: Android notification from WhatsApp · Thu, Nov 12','Android notification from WhatsApp · en 11/12'],
 ['Source: Android notification · Thu, Nov 12 (+1 more)','Android notification · en 11/12 (+1 more)'],
 ['Source: calendar','Calendar']])assert.equal(say('en',null,line),shown);

// The four kinds of recipient keep their names. A source kind and sender or recipient fill their own slots.
const TO='{} to {} (a message)',FROM='{} from {} (a source)';
const up=s=>/^i[A-Z]/.test(s)?s:s[0].toUpperCase()+s.slice(1);  // as sourceText: iMessage stays iMessage
for(const lang of langs){const cat=await readCatalog(lang);
 for(const who of ['Anna','Acme','#general','Weekend crew']){
  assert.equal(say(lang,cat,`Source: WhatsApp to ${who} · Thu, Nov 12`),up(catalogText(cat,TO,'WhatsApp',who))+` · ${lang} 11/12`);
  assert.equal(say(lang,cat,`Source: WhatsApp from ${who} · Thu, Nov 12`),up(catalogText(cat,FROM,'WhatsApp',who))+` · ${lang} 11/12`)}
 assert.equal(say(lang,cat,'Source: Android notification from WhatsApp'),up(catalogText(cat,FROM,cat['Android notification'],'WhatsApp')))}
const nl=await readCatalog('nl');
assert.equal(say('nl',nl,'Source: WhatsApp to Anna Example · Thu, Nov 12 (+2 more)'),up(catalogText(nl,TO,'WhatsApp','Anna Example'))+' · nl 11/12 '+catalogText(nl,'(+{} more) (a source)',2));
assert.equal(say('nl',nl,'Source: email to Anna Example from Acme · Thu, Nov 12'),up(catalogText(nl,TO,nl.Email,'Anna Example from Acme'))+' · nl 11/12');

// Every language, every kind a line can name (machine/kinds.py), every form: its own words, none left in English
// from the module itself: the page carries only the messengers' names
const named=JSON.parse(execFileSync('python3',['-c','import json; from machine import kinds; print(json.dumps([r["name"] for r in kinds.KINDS.values()]))'],{cwd:new URL('..',import.meta.url),encoding:'utf8'}));
const kinds=[...new Set(named.filter(Boolean)
 .map(n=>n==='phone'?'Android notification':n))];  // as the line is shown (machine/cards.py source_kind_shown)
assert.ok(kinds.length>30);
for(const name of kinds)assert.ok(up(name) in en||notUi.has(up(name))||name.length<2,`"${up(name)}" is in no catalog: a source line keeps it English (python3 scripts/i18n_extract.py --add)`);
for(const lang of langs){
 const own=await readCatalog(lang),cat={...own};
 if(own[TO])assert.notEqual(own[TO],own[FROM],`${lang}: "to" reads as "from"`);
 for(const key of [TO,...kinds.map(up)])if(key in en)cat[key]??=key===TO?'⟦{1}⟧ ⟦{0}⟧':`⟦${key}⟧`;  // not translated yet
 const fill=(key,...a)=>catalogText(cat,key,...a);
 for(const name of kinds){const kind=cat[up(name)]??up(name);
  assert.equal(say(lang,cat,`Source: ${name} to Anna Example · Thu, Nov 12`),up(fill(TO,kind,'Anna Example'))+` · ${lang} 11/12`,lang);
  assert.equal(say(lang,cat,`Source: ${name} from Anna Example`),up(fill('{} from {} (a source)',kind,'Anna Example')),lang);
  assert.equal(say(lang,cat,`Source: ${name}`),up(kind),lang)}
 assert.equal(say(lang,cat,'Source: Slack DM with Sam Lee'),up(fill('Slack DM with {} (a source)','Sam Lee')),lang);
 assert.equal(say(lang,cat,'Source: your routine Spam cleanup'),up(fill('From your routine {}','Spam cleanup')),lang);
 assert.equal(say(lang,cat,'Source: your Fleet'),up(cat['From your Fleet']),lang);
}
console.log(`Source lines: every form in ${langs.length} languages, ${kinds.length} kinds.`);
