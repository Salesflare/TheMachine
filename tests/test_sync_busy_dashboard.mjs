import assert from 'node:assert/strict';
import {dashboardPage} from './dashboard-page.mjs';
// A service's own 5xx or 429 on a connection reads as the service busy, by its full name (google_meet, not google).
const html=await dashboardPage();
const block=html.slice(html.indexOf('const syncError='),html.indexOf('const retryLabel='));
const t=(s,...a)=>a.reduce((x,v)=>x.replace('{}',v),Array.isArray(s)?s[0]:s);
// the names come from the page's services (machine/services.py `short`, shell-core.js SERVICE_NAMES)
const rows=JSON.parse(html.match(/<script id="source-kinds" type="application\/json">(.*?)<\/script>/s)[1]).services;
const SERVICE_NAMES=Object.fromEntries(Object.entries(rows).filter(([,r])=>r.short).map(([k,r])=>[k,r.short]));
const syncError=new Function('t','SERVICE_NAMES',block+';return syncError')(t,SERVICE_NAMES);
assert.equal(syncError('google_meet_http:HTTP_503'),'Google Meet had a problem on its side');
assert.equal(syncError('trello_http:HTTP_502'),'Trello had a problem on its side');
assert.equal(syncError('salesflare:HTTP_500'),'Salesflare CRM had a problem on its side');
assert.equal(syncError('shortcut_http:HTTP_429'),'Shortcut asked to slow down');
assert.equal(syncError('mystery_http:HTTP_503'),'The source had a problem on its side');
assert.ok(!/side|slow down/.test(syncError('google_meet_http:HTTP_403')),'a permission error is not the service being busy');
// Slack says its own trouble as a label, with the method after it
assert.equal(syncError('slack_internal_error:users.info'),'Slack had a problem on its side');
assert.equal(syncError('slack_request_timeout:conversations.history'),'Slack was slow to answer');
// Not signed in yet, or its program isn't here: in words, never a label or an exception's name
assert.equal(syncError('gmail:not_set_up'),'Not set up yet');
assert.equal(syncError('google_meet:not_set_up'),'Not set up yet');
for(const [k,name] of [['gmail','Gmail'],['calendar',SERVICE_NAMES.calendar],['github','GitHub'],['whatsapp','WhatsApp'],['docs',SERVICE_NAMES.docs],['android',SERVICE_NAMES.android],['x','X'],['linkedin','LinkedIn'],['gateway',SERVICE_NAMES.gateway]]){
 assert.ok(name,k);assert.equal(syncError(k+':not_installed'),name+' needs a program that isn’t on this computer')}
// Any other code reads as its service and the kind of trouble, never the code (ms_todo_http:HTTP_400 read "Ms todo http HTTP 400")
assert.equal(syncError('ms_todo_http:HTTP_400'),'Microsoft To Do turned down a request');
assert.equal(syncError('ms_todo_invalid_page'),'Couldn’t read Microsoft To Do');
assert.equal(syncError('ms_todo_signin_expired'),'Connect Microsoft To Do again');
assert.equal(syncError('microsoft_signin_blocked'),'Blocked by your organization');
assert.equal(syncError('google_tasks_unreachable'),'Couldn’t reach Google Tasks');
assert.equal(syncError('todoist_http:HTTP_400'),'Todoist turned down a request');
assert.equal(syncError('mystery_code'),'Sync error');
const health=html.slice(html.indexOf('function connectorHealth('),html.indexOf('function connectorTone('));
const connectorHealth=new Function('t','syncError','TELEGRAM_STOP','service',health+';return connectorHealth')(t,syncError,{},v=>v);
assert.deepEqual(connectorHealth({error:'gmail:not_set_up'}),{tone:'orange',text:'Not set up yet'});
assert.deepEqual(connectorHealth({error:'gmail:not_installed'}),{tone:'orange',text:'Needs your help'});
assert.equal(connectorHealth({error:'gmail:HTTP_500'}).text,'Reconnecting automatically');
console.log('sync busy ok');
