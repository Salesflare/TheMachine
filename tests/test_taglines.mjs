import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
// The header tagline only jokes about sources this install has connected.
const html=await dashboardPage();
const block=html.slice(html.indexOf('// taglines:start'),html.indexOf('// taglines:end'));
const {TAGLINES,taglinePool}=new Function(block+';return {TAGLINES,taglinePool}')();
const generic=TAGLINES.filter(([,s,w])=>!s&&!w).map(([t])=>t);
const FRI=new Date(2026,9,23,10),MON=new Date(2026,9,26,10);
assert.ok(generic.length>=15);
for(const [text,src,when] of TAGLINES){assert.ok(!/[—–]/.test(text),text);if(src)assert.ok(Array.isArray(src)&&src.length,text);if(when)assert.ok(when.days.length&&when.days.every(d=>d>=1&&d<=7),text)}
// Not loaded yet, or nothing connected: generic only, so no wrong joke flashes.
assert.deepEqual(taglinePool(TAGLINES,undefined,FRI),generic);
assert.deepEqual(taglinePool(TAGLINES,[],FRI),generic);
// A Monday-only line never shows on Friday, and can on Monday.
const monday='Making Monday slightly less Monday.';
assert.ok(!taglinePool(TAGLINES,[],FRI).includes(monday));
assert.ok(taglinePool(TAGLINES,[],MON).includes(monday));
assert.ok(!taglinePool(TAGLINES,[],new Date(2026,9,25,10)).includes(monday));
const slack=taglinePool(TAGLINES,[{service:'slack'}],FRI);
assert.ok(slack.includes('I’ve seen your Slack. We should talk.'));
assert.ok(!slack.includes('I found the email you were avoiding.'));
assert.equal(slack.length,generic.length+TAGLINES.filter(([,s])=>s?.includes('slack')).length);
const mail=taglinePool(TAGLINES,[{service:'gmail'},{service:'calendar'}],FRI);
assert.ok(mail.includes('I found the email you were avoiding.')&&mail.includes('Your calendar called. I took notes.'));
assert.ok(!mail.some(t=>/Slack/.test(t)));
// Outlook gets the email and calendar lines too.
const ms=taglinePool(TAGLINES,[{service:'outlook'},{service:'outlook_calendar'}],FRI);
assert.ok(ms.includes('I read your email so you don’t have to.')&&ms.includes('Your inbox, but with opinions.')&&ms.includes('Your calendar called. I took notes.'));
// Every tagged source is one the dashboard knows.
const known=new Set(['gmail','outlook','calendar','outlook_calendar','slack','salesflare','whatsapp','linkedin','android','github','stripe','rss','x','trello']);
for(const [,src] of TAGLINES)for(const s of src||[])assert.ok(known.has(s),s);
console.log('taglines ok');

// One line on a computer, in every language: the quote has 612px at the narrowest window that shows it (1024 wide), a
// letter at its size is at most 8.8px (a wide one, as in Japanese, Chinese or Korean, 17px). So at most 60 letters, a wide one
// counting as two. Too long: say it shorter, in the same voice. The two with a day or a date in them are counted
// with the longest one.
const LINE=60,wide=/[\u1100-\u11ff\u2e80-\u9fff\uac00-\ud7af\uf900-\ufaff\uff00-\uff60]/,letters=s=>[...s].reduce((n,c)=>n+(wide.test(c)?2:1),0);
const root=new URL('../i18n/',import.meta.url),long=[],{readdir}=await import('node:fs/promises');
const [,first]=html.match(/id="tagline">([^<]+)</),filled=['Professionally nosy since {}.','Day {} of reading everything. Still not bored.'];
assert.ok(html.includes('`Professionally nosy since ${')&&html.includes('`Day ${day} of reading everything. Still not bored.`'),'a quote with something filled in: count it here with its longest');
for(const f of await readdir(root)){const lang=/^([a-z]{2}(?:-[A-Z]{2})?)\.json$/.exec(f)?.[1];if(!lang)continue;const words=JSON.parse(await readFile(new URL(f,root),'utf8'));
 const dates=Array.from({length:12},(_,m)=>new Date(2026,m,28).toLocaleDateString(lang,{month:'long',day:'numeric',year:'numeric'})),date=dates.sort((a,b)=>letters(b)-letters(a))[0];
 for(const q of[...TAGLINES.map(([t])=>t),first,...filled]){const said=(words[q]??q).replace('{}',q===filled[0]?date:'3650');if(letters(said)>LINE)long.push(`${lang}, ${letters(said)}: ${said}`)}}
assert.deepEqual(long,[],'quotes over To-dos that don\'t fit one line');
