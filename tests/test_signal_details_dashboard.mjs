import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
// The Details toggle in a card's originals only shows when it has something: headers, or a signal's technical part.
const html=await dashboardPage();
const block=html.slice(html.indexOf('const KIND_LABEL='),html.indexOf('async function fillMessage('));
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`),sender=s=>s,safeURL=()=>true,fileSize=n=>n+' B',t=(s,v)=>s.replace('{}',()=>v);
const fmt=html.slice(html.indexOf("let DL='en-US'"),html.indexOf('\n',html.indexOf('const fmtDHM=')));  // dates and times (machine/locale_prefs.py)
const tag=html.slice(html.indexOf('class SafeHTML'),html.indexOf('\n',html.indexOf('const setHTML=')));  // html``, escaping with the esc above
const htmlT=html.split('\n').find(s=>s.startsWith('const htmlT='));
const people=await readFile(new URL('../dashboard/events-conv-people.js',import.meta.url),'utf8');
const reactions=await readFile(new URL('../dashboard/events-reactions.js',import.meta.url),'utf8');
const media=await readFile(new URL('../dashboard/events-message-media.js',import.meta.url),'utf8');
const noop=()=>{},doc={addEventListener:noop,head:{append:noop}};
const built=new Function('esc','sender','safeURL','fileSize','t','groupSender','document','addEventListener','make','self',
 [fmt,tag,htmlT,media,block,people,'const ownEmo=(o,h)=>h;',reactions,'return messageHTML'].join('\n'))(esc,sender,safeURL,fileSize,t,s=>s,doc,noop,noop,{});
const messageHTML=(...a)=>String(built(...a));
const at='2026-10-20T20:04:00Z';
const bare=messageHTML({kind:'signal',from:'',occurred_at:at,title:'A signal',body:'Something happened'},'s1',1);
assert.ok(!bare.includes('<summary>Details</summary>'),'no empty toggle');
// A source nobody sent or named reads "Original", never "Signal" (that is the chat app)
assert.ok(bare.includes('<strong translate="no">Original</strong>'),'a source nobody sent or named reads Original');
const fault=messageHTML({kind:'signal',from:'The Machine',occurred_at:at,title:'The Machine: ValueError in call',body:'Talking with your Fleet failed.',
  details:'Where (innermost last):\n  fleet.py:255 in call\n\nCode version: <abc>'},'s1',1);
// Details holds only what isn't shown already: the sender is in the header, so only the technical part
assert.match(fault,/<details class="email-headers"><summary>Details<\/summary><pre class="email-tech">Where \(innermost last\):\n  fleet\.py:255 in call/);
assert.ok(fault.includes('Code version: &#60;abc&#62;'),'escaped');
// A To by name has its address under Details; a bare address is shown whole on the to-line, so no Details
const mail=messageHTML({kind:'email',from:'Sam <sam@example.com>',to:'Dana Reyes <dana@example.com>',occurred_at:at,title:'Hi',body:'x'},'s1',1);
assert.match(mail,/<summary>Details<\/summary><div><span>To<\/span><div><button[^>]*>Dana Reyes &#60;dana@example\.com&#62;<\/button><\/div><\/div>/);
const plain=messageHTML({kind:'email',from:'Sam <sam@example.com>',to:'owner@example.com',occurred_at:at,title:'Hi',body:'x'},'s1',1);
assert.ok(!plain.includes('<summary>Details</summary>'),'nothing to add, no toggle');
// a display name that is the address again is no name: the line shows the address, Details has nothing to add
const quoted=messageHTML({kind:'email',from:'Sam <sam@example.com>',to:'"owner@example.com" <owner@example.com>',occurred_at:at,title:'Hi',body:'x'},'s1',1);
assert.ok(!quoted.includes('<summary>Details</summary>'),'a quoted address repeats the to-line');
console.log('signal details ok');
