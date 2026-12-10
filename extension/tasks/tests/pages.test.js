// Which app a page is and which task ids it shows (extension/tasks/pages.js). Made-up ids only.
// Run: node --test extension/tasks/tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const Pages = require('../pages.js');

test('the four task app hosts, on https only', () => {
  assert.equal(Pages.serviceOf('https://app.todoist.com/app/today'), 'todoist');
  assert.equal(Pages.serviceOf('https://to-do.office.com/tasks/inbox'), 'ms_todo');
  assert.equal(Pages.serviceOf('https://to-do.live.com/tasks/'), 'ms_todo');
  assert.equal(Pages.serviceOf('https://tasks.google.com/tasks/'), 'google_tasks');
  for (const url of ['http://app.todoist.com/app/today', 'https://todoist.com.example.com/app', 'https://example.com/',
    'https://evil.tasks.google.com/', 'https://app.todoist.com.evil.example/', 'not a url', '', 'https://constructor/']) {
    assert.equal(Pages.serviceOf(url), null, url);
  }
});

test('Todoist: the open task from /app/task/<words>-<id>, with or without the words', () => {
  assert.equal(Pages.openTask('todoist', 'https://app.todoist.com/app/task/send-the-budget-6Xr7Lp2QmVw9KdTa'), '6Xr7Lp2QmVw9KdTa');
  assert.equal(Pages.openTask('todoist', 'https://app.todoist.com/app/task/6Xr7Lp2QmVw9KdTa'), '6Xr7Lp2QmVw9KdTa');
  assert.equal(Pages.openTask('todoist', 'https://app.todoist.com/app/project/home-6Xr7Lp2QmVw9KdTz/task/water-6Xr7Lp2QmVw9KdTd?x=1#y'), '6Xr7Lp2QmVw9KdTd');
  assert.equal(Pages.openTask('todoist', 'https://app.todoist.com/app/today'), null);
  assert.equal(Pages.openTask('todoist', 'https://app.todoist.com/app/project/home-6Xr7Lp2QmVw9KdTz'), null);
});

test('Microsoft To Do: the open task from .../id/<id>/details, decoded', () => {
  const id = 'AQMkADAwATM0MDAAMS0yMDkALTFhZmEtMDACLTAwCgBGAAADxyz/AB+cd==';
  assert.equal(Pages.openTask('ms_todo', 'https://to-do.office.com/tasks/id/' + encodeURIComponent(id) + '/details'), id);
  assert.equal(Pages.openTask('ms_todo', 'https://to-do.live.com/tasks/inbox/id/' + encodeURIComponent(id) + '/details/'), id);
  assert.equal(Pages.openTask('ms_todo', 'https://to-do.office.com/tasks/inbox'), null);
  assert.equal(Pages.openTask('ms_todo', 'https://to-do.office.com/tasks/id/%E0%A4%A/details'), null);  // not decodable
  assert.equal(Pages.openTask('ms_todo', 'https://to-do.office.com/tasks/id/a%20b/details'), null);  // not an id
});

test('Google Tasks: the open task from /task/<id>', () => {
  assert.equal(Pages.openTask('google_tasks', 'https://tasks.google.com/task/1aBcD2eFgH3iJkLm?sa=6'), '1aBcD2eFgH3iJkLm');
  assert.equal(Pages.openTask('google_tasks', 'https://tasks.google.com/tasks/'), null);
  assert.equal(Pages.openTask('unknown', 'https://tasks.google.com/task/1aBcD2eFgH3iJkLm'), null);
});

test('rows: one attribute per app, each id once, nothing that is no id', () => {
  const row = (attr, value) => ({getAttribute: name => (name === attr ? value : null)});
  const doc = rows => ({querySelectorAll: selector => rows.filter(r => selector.includes('[' + r.attr + ']')).map(r => r.el)});
  const items = [{attr: 'data-item-id', el: row('data-item-id', 'abc123')}, {attr: 'data-item-id', el: row('data-item-id', 'abc123')},
    {attr: 'data-item-id', el: row('data-item-id', '<b>no</b>')}, {attr: 'data-task-id', el: row('data-task-id', 'g1')}];
  assert.deepEqual(Pages.rows('todoist', doc(items)).map(r => r.id), ['abc123']);
  assert.deepEqual(Pages.rows('google_tasks', doc(items)).map(r => r.id), ['g1']);
});

test('rows: Google Tasks rows are the ones right inside a list item; slot: Todoist\'s line under the title', () => {
  let asked = null;
  Pages.rows('google_tasks', {querySelectorAll: selector => { asked = selector; return []; }});
  assert.equal(asked, '[role="listitem"] > [data-task-id]');
  const tags = {};
  const row = {querySelector: selector => (selector === '[data-testid="task-info-tags"]' ? tags : null)};
  assert.equal(Pages.slot('todoist', row), tags);
  const bare = {querySelector: () => null};
  assert.equal(Pages.slot('todoist', bare), null);  // no known inline slot
  assert.equal(Pages.slot('google_tasks', row), row);
  const chip = {}, chips = {querySelector: selector => (selector === '[jsname="LM4p8e"]' ? chip : null)};
  assert.equal(Pages.slot('google_tasks', chips), chip);  // next to the date chip
});

test('detail: Todoist\'s sidebar takes the id of its details view; To Do\'s pane the id from the address', () => {
  const sidebar = {closest: () => ({getAttribute: () => '6Xr7Lp2QmVw9KdTa'})};
  const doc = found => ({querySelector: () => found});
  assert.deepEqual(Pages.detail('todoist', doc(sidebar), 'https://app.todoist.com/app/today'), {id: '6Xr7Lp2QmVw9KdTa', slot: sidebar});
  assert.equal(Pages.detail('todoist', doc(null), 'https://app.todoist.com/app/task/6Xr7Lp2QmVw9KdTa'), null);
  const pane = {};
  assert.deepEqual(Pages.detail('ms_todo', doc(pane), 'https://to-do.office.com/tasks/id/AQMkExample%2Bcd%3D%3D/details'), {id: 'AQMkExample+cd==', slot: pane});
  assert.equal(Pages.detail('ms_todo', doc(pane), 'https://to-do.office.com/tasks/inbox'), null);  // no task open
  assert.equal(Pages.detail('google_tasks', doc(pane), 'https://tasks.google.com/tasks/'), null);  // opens in its row
});
