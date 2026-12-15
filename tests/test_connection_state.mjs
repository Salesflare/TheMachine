import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {dashboardPage} from './dashboard-page.mjs';
// Connections' words for how a connection is doing (connectorHealth), against the table machine/app/connection_state.py
// is held to as well (test_connection_state.py): what a connected AI or an answer in Search says is what the page says.
const {now,rows}=JSON.parse(await readFile(new URL('./fixtures/connection_states.json',import.meta.url),'utf8'));
const html=await dashboardPage();
const t=(s,...a)=>a.reduce((x,v)=>x.replace('{}',v),s);
const services=JSON.parse(html.match(/<script id="source-kinds" type="application\/json">(.*?)<\/script>/s)[1]).services;
const service=s=>services[s]?.short||services[s]?.name||s;
const stops=new Function(html.match(/const TELEGRAM_STOP=\{.*?\};/s)[0]+'return TELEGRAM_STOP')();
const syncError=code=>/:not_set_up$/.test(code)?'Not set up yet':code;
const fmtHM=v=>new Date(v).toISOString().slice(11,16);
const at={parse:Date.parse,now:()=>Date.parse(now)};
const start=html.indexOf('const syncFlaky='),flaky=html.slice(start,html.indexOf('\n',start));
const health=html.slice(html.indexOf('function connectorHealth('),html.indexOf('function connectorTone('));
const connectorHealth=new Function('t','syncError','TELEGRAM_STOP','service','fmtHM','Date',flaky+'\n'+health+';return connectorHealth')(t,syncError,stops,service,fmtHM,at);
for(const row of rows){const {text,tone}=connectorHealth(row.view);assert.deepEqual([text,tone],[row.words,row.tone],row.name)}
// every way out of connectorHealth has a row here, so a new one can't be left out of the shared state
const said=new Set(rows.map(r=>r.words));
for(const [,a,b] of health.matchAll(/text:(?:'([^']+)'|t\('([^']+)'[,)])/g)){const like=new RegExp('^'+(a||b).replace(/[.*+?^${}()|[\]\\]/g,'\\$&').replaceAll('\\{\\}','.+'));
 assert.ok([...said].some(w=>like.test(w)),`no row for “${a||b}”`)}
console.log('connection states ok');
