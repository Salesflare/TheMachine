// Which tasks a task app's page shows, in one place for the content script, the background and the tests
// (extension/tasks/tests). Only provider ids leave the page.
//  - Todoist (app.todoist.com/app): rows carry data-item-id, and so does an open task's details view; an open task is
//    /app/task/<words>-<id>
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
  // The elements that are task rows, when not every element with the id attribute is one (Todoist puts the id on its
  // open task's details view too: that view gets its own place, DETAILS)
  const ROW_SELECTORS = {
    todoist: '[data-item-id]:not([data-item-detail-root], [data-item-actions-root])',
    google_tasks: '[role="listitem"] > [data-task-id]',
    ms_todo: '[role="listitem"][data-task-id], [role="row"][data-task-id], .taskItem[data-task-id], .taskItem[data-id], [role="listitem"]:has(a[href*="/details"]), [role="row"]:has(a[href*="/details"])',
  };
  // Where in a row the status goes, where the app puts a row's own details, first one there:
  //  - Todoist: the line under the title with the date and labels (task-info-tags), before the project name that some
  //    views push to the right (before())
  //  - Google Tasks: next to the date chip ([jsname=LM4p8e], in an open task too), else the row's chip line, which the
  //    page hides while it is empty ([jsname=o1L2mb]), else the title line (.I85i7)
  //  - To Do: the row's end, before the importance star (list), or the title cell (grid)
  const SLOTS = {
    todoist: ['[data-testid="task-info-tags"]', '.task_list_item__content'],
    google_tasks: ['[jsname="LM4p8e"]', '[jsname="o1L2mb"]', '.I85i7'],
    ms_todo: ['.taskItem-body', '[role="gridcell"]', '.taskItem-title'],
  };
  // Where an open task's details view takes the status: Todoist's details sidebar (as a group below its own), To Do's
  // details pane (the linked-app section the sync writes). Google Tasks opens a task in its row (SLOTS).
  const DETAILS = {
    todoist: ['[data-testid="task-details-sidebar"] > div'],
    ms_todo: ['.details .linkedResources'],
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

  // The first of these in root that shows, or that the page hides only while it is empty (Google Tasks' chip line).
  // One that holds nothing but the extension's own status and still doesn't show is passed over.
  function first(root, selectors) {
    for (const selector of selectors) {
      const found = root.querySelector(selector);
      if (!found) continue;
      if (!found.getClientRects || found.getClientRects().length) return found;
      const own = [...found.children].filter(n => n.hasAttribute('data-the-machine')).length;
      if (!own && !found.children.length) return found;
    }
    return null;
  }

  // The element in a row the status is added to: the row's slot when the app has one and it is there, else the row
  function slot(service, row) {
    return first(row, SLOTS[service] || []) || (service === 'todoist' ? null : row);
  }

  // What in a slot the status goes before (null: at its end): Todoist's project name, which views that show it push to
  // the right with an automatic margin; To Do's importance star at a row's end
  function before(service, slot) {
    const own = n => n.hasAttribute('data-the-machine');
    if (service === 'ms_todo') return [...slot.children].find(n => !own(n) && n.matches('.importanceButton')) || null;
    if (service === 'todoist' && typeof getComputedStyle === 'function') {
      return [...slot.children].find(n => !own(n) && parseFloat(getComputedStyle(n).marginLeft) > 16) || null;
    }
    return null;
  }

  // The open task's details view: {id, slot} where its status goes, or null
  function detail(service, doc, url) {
    const slot = first(doc, DETAILS[service] || []);
    if (!slot) return null;
    const root = service === 'todoist' && slot.closest('[data-item-detail-root]');
    const id = (root && taskId(root.getAttribute('data-item-id'))) || openTask(service, url);
    return id ? {id, slot} : null;
  }

  function notes(service, doc) {
    const selectors = {
      todoist: '.task_description, .task-overview-description, [data-testid="task-description"]',
      google_tasks: '[jsname="NorrI"], [data-task-notes]',
      ms_todo: '.detailNote, .linkedResources',
    };
    return doc.querySelectorAll(selectors[service]);
  }

  function noteIsTied(service, note, known, url) {
    const row = note.closest(ROW_SELECTORS[service] || '[' + ROWS[service] + ']');
    return !!known.get(row ? rowId(service, row) : openTask(service, url))?.card;
  }

  const api = {serviceOf, openTask, rows, rowId, slot, before, detail, taskId, notes, noteIsTied, APPS, ROWS};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.TaskPages = api;
})(typeof self !== 'undefined' ? self : this);
