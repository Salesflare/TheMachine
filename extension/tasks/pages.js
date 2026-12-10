// Which tasks a task app's page shows, in one place for the content script, the background and the tests
// (extension/tasks/tests). Only provider ids leave the page.
//  - Todoist (app.todoist.com/app): rows carry data-item-id; an open task is /app/task/<words>-<id>
//  - Google Tasks (tasks.google.com): rows carry data-task-id, right inside a role=listitem (a task's date chip carries
//    it too, and with a task open the whole app does); an open task is /task/<id>
//  - Microsoft To Do (to-do.office.com, to-do.live.com): both list and grid rows, or /tasks/.../id/<id>/details
(function (root) {
  'use strict';

  const APPS = {'app.todoist.com': 'todoist', 'to-do.office.com': 'ms_todo', 'to-do.live.com': 'ms_todo', 'tasks.google.com': 'google_tasks'};
  const ID = /^[A-Za-z0-9_+=/.-]{1,512}$/;  // as the Machine takes them (machine/web/handler.py TASK_ID)
  const OPEN = {
    todoist: /\/task\/(?:[^/]*-)?([A-Za-z0-9]+)\/?$/,
    ms_todo: /\/id\/([^/]+)\/details\/?$/,
    google_tasks: /\/task\/([A-Za-z0-9_-]+)\/?$/,
  };
  const ROWS = {todoist: 'data-item-id', google_tasks: 'data-task-id', ms_todo: 'data-task-id'};
  // The elements that are task rows, when not every element with the id attribute is one
  const ROW_SELECTORS = {
    google_tasks: '[role="listitem"] > [data-task-id]',
    ms_todo: '[role="listitem"][data-task-id], [role="row"][data-task-id], .taskItem[data-task-id], .taskItem[data-id], [role="listitem"]:has(a[href*="/details"]), [role="row"]:has(a[href*="/details"])',
  };
  // Where in a row the button goes, when not at the row's end: Todoist's line under the title (with the due date and
  // labels), so the button sits in the row instead of on a line of its own below it
  const SLOTS = {
    todoist: '[data-testid="task-info-tags"], .task_list_item__content',
    google_tasks: '[data-testid="task-title-line"], [role="heading"]',
    ms_todo: '[data-testid="task-title-cell"], [role="gridcell"], .taskItem-title',
  };

  // The app a page belongs to ('todoist', 'ms_todo', 'google_tasks'), or null
  function serviceOf(url) {
    try {
      const parsed = new URL(url);
      return parsed.protocol === 'https:' && Object.prototype.hasOwnProperty.call(APPS, parsed.hostname) ? APPS[parsed.hostname] : null;
    } catch (e) {
      return null;
    }
  }

  function taskId(value) {
    const text = String(value || '');
    return ID.test(text) ? text : null;
  }

  // The task open in the page's address, or null
  function openTask(service, url) {
    let path;
    try { path = new URL(url).pathname; } catch (e) { return null; }
    const found = OPEN[service] && OPEN[service].exec(path);
    if (!found) return null;
    try { return taskId(decodeURIComponent(found[1])); } catch (e) { return null; }
  }

  // The task rows on the page, [{row, id}], each id once (the outermost row when a row holds another with its id)
  function rows(service, doc) {
    const name = ROWS[service];
    if (!name) return [];
    const seen = new Set();
    const out = [];
    for (const row of doc.querySelectorAll(ROW_SELECTORS[service] || '[' + name + ']')) {
      if (row.getClientRects && !row.getClientRects().length) continue;
      const id = rowId(service, row);
      if (id && !seen.has(id)) {
        seen.add(id);
        out.push({row, id});
      }
    }
    return out;
  }

  // The task a row shows now (the app may reuse a row for another task), or null
  function rowId(service, row) {
    const name = ROWS[service];
    const id = name && taskId(row.getAttribute(name));
    return id || (service === 'ms_todo' && (taskId(row.getAttribute('data-id')) ||
      openTask(service, row.querySelector('a[href*="/details"]')?.href))) || null;
  }

  // The element in a row the button is added to: the row's slot when the app has one and it is there, else the row
  function slot(service, row) {
    for (const selector of SLOTS[service]?.split(', ') || []) {
      const slot = row.querySelector(selector);
      if (slot) return slot;
    }
    return service === 'todoist' ? null : row;
  }

  function notes(service, doc) {
    const selectors = {
      todoist: '[data-testid="task-description"], .task-description, .task_list_item__description',
      google_tasks: '[data-testid="task-notes"], [data-task-notes], [aria-label="Details"]:not(textarea)',
      ms_todo: '[data-testid="task-notes"], .taskItem-note, .detailNote, .linkedResources, .linkedResource',
    };
    return doc.querySelectorAll(selectors[service]);
  }

  function noteIsTied(service, note, known, url) {
    const row = note.closest(ROW_SELECTORS[service] || '[' + ROWS[service] + ']');
    return !!known.get(row ? rowId(service, row) : openTask(service, url))?.card;
  }

  const api = {serviceOf, openTask, rows, rowId, slot, taskId, notes, noteIsTied, APPS, ROWS};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.TaskPages = api;
})(typeof self !== 'undefined' ? self : this);
