// The Tasks extension on a task app's page (Todoist, Microsoft To Do, Google Tasks on the web). It reads only task ids
// (pages.js) and asks the background which of them the person's Machine knows: a task tied to a to-do gets a small
// "The Machine" button that opens that to-do there; an open task of their own with none yet gets "Hand to The
// Machine". The button lives in a closed shadow root added to the task's row, so the page's styles and scripts don't
// reach it. Whatever the page does, this never throws into it: a row that can't be found gets no button.
/* global TaskPages */
(function () {
  'use strict';
  const service = TaskPages.serviceOf(location.href);
  if (!service || window.top !== window) return;

  const FRESH = 2 * 60 * 1000;  // ask again about an id after this
  const QUIET = 5 * 60 * 1000;  // not paired or signed out: ask nothing for this long
  const ICON = 'data:image/png;base64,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';
  const known = new Map();  // id -> {at, card} | {at, hand} | {at}
  let quietUntil = 0;
  let asking = false;
  let timer = null;

  const send = message => new Promise(resolve => {
    try {
      chrome.runtime.sendMessage(message, answer => resolve(chrome.runtime.lastError ? null : answer));
    } catch (e) {
      resolve(null);  // the extension was updated or removed: the page goes on without it
    }
  });

  function fresh(id) {
    const item = known.get(id);
    return !!item && Date.now() - item.at < FRESH;
  }

  async function look(ids) {
    asking = true;
    try {
      const answer = await send({op: 'look', ids});
      if (!answer || !answer.tasks) {
        quietUntil = Date.now() + QUIET;
        return;
      }
      const now = Date.now();
      for (const id of ids) known.set(id, {at: now, ...(answer.tasks[id] || {})});
    } finally {
      asking = false;
    }
    soon();
  }

  // row: the task row it sits in, or null for the open task at the bottom right
  function button(id, row) {
    const item = known.get(id);
    const kind = item && item.card ? 'card' : item && item.hand ? 'hand' : null;
    if (!kind) return null;
    const host = document.createElement('span');
    host.setAttribute('data-the-machine', kind + (row ? '' : ' open'));
    host.dataset.task = id;
    const shadow = host.attachShadow({mode: 'closed'});
    const style = document.createElement('style');
    style.textContent = ':host{all:initial;display:inline-flex;margin:0 6px;vertical-align:middle}' +
      ':host([data-the-machine$=open]){position:fixed;right:20px;bottom:20px;z-index:2147483646;margin:0}' +
      'button{all:initial;box-sizing:border-box;display:inline-flex;align-items:center;gap:6px;height:24px;padding:0 9px 0 5px;border-radius:12px;' +
      'border:1px solid rgba(0,0,0,.14);background:#fff;color:#1d1d1f;font:500 12px/1 system-ui,-apple-system,"Segoe UI",sans-serif;cursor:pointer;white-space:nowrap}' +
      ':host([data-the-machine$=open]) button{height:34px;padding:0 14px 0 8px;border-radius:17px;font-size:13px;box-shadow:0 2px 10px rgba(0,0,0,.18)}' +
      'button:hover{background:#f2f2f4}button:focus-visible{outline:2px solid #2f6fed;outline-offset:1px}button[disabled]{opacity:.6;cursor:default}' +
      'img{width:16px;height:16px}:host([data-the-machine$=open]) img{width:20px;height:20px}' +
      '@media (prefers-color-scheme:dark){button{background:#2c2c2e;color:#f5f5f7;border-color:rgba(255,255,255,.18)}button:hover{background:#3a3a3c}}';
    const press = document.createElement('button');
    press.type = 'button';
    const icon = document.createElement('img');
    icon.src = ICON;
    icon.alt = '';
    const label = document.createElement('span');
    label.textContent = kind === 'card' ? 'The Machine' : 'Hand to The Machine';
    press.title = kind === 'card' ? 'Open its to-do in The Machine' : 'The Machine takes it in as a to-do and prepares it';
    press.append(icon, label);
    press.addEventListener('click', event => {
      event.preventDefault();
      event.stopPropagation();
      // The row or the address shows another task now: this button is stale, and the next scan puts the right one
      const now = row ? TaskPages.rowId(service, row) : TaskPages.openTask(service, location.href);
      if (now !== id) {
        host.remove();
        soon();
        return;
      }
      act(id, press, label);
    });
    for (const name of ['mousedown', 'pointerdown', 'keydown']) press.addEventListener(name, event => event.stopPropagation());
    shadow.append(style, press);
    return host;
  }

  async function act(id, press, label) {
    const item = known.get(id) || {};
    if (item.card) {
      send({op: 'open', card: item.card});
      return;
    }
    press.disabled = true;
    label.textContent = 'Handing over…';
    const answer = await send({op: 'hand', ids: [id]});
    const got = answer && answer.tasks && answer.tasks[id];
    if (got && got.card) {
      known.set(id, {at: Date.now(), card: got.card});
      soon();
      return;
    }
    press.disabled = false;
    label.textContent = 'Try again';
    press.title = (answer && answer.error) || 'Your Machine couldn’t be reached. Try again in a moment.';
  }

  // The row's own button, or the one at the bottom right for the task open in the address
  function place(target, id, row) {
    const mine = [...target.children].find(c => c.hasAttribute('data-the-machine'));
    const item = known.get(id);
    const kind = item && item.card ? 'card' : item && item.hand ? 'hand' : null;
    if (mine && mine.dataset.task === id && mine.getAttribute('data-the-machine').startsWith(kind || '-')) return;
    if (mine) mine.remove();
    const made = button(id, row);
    if (made) target.append(made);
  }

  function scan() {
    timer = null;
    try {
      const items = TaskPages.rows(service, document);
      const open = TaskPages.openTask(service, location.href);
      const asked = [...new Set([...items.map(i => i.id), ...(open ? [open] : [])])].filter(id => !fresh(id)).slice(0, 100);
      if (asked.length && !asking && Date.now() >= quietUntil) look(asked);
      for (const {row, id} of items) place(TaskPages.slot(service, row), id, row);
      // The open task gets its own button even when its row is on the page: Todoist shows it over the list, which
      // hides the row's
      if (open) place(document.body, open, null);
      // A button whose row no longer shows its task (the id changed or went), or an open task that closed: gone
      for (const old of document.querySelectorAll('[data-the-machine]')) {
        const at = old.parentElement;
        const kept = at === document.body ? old.dataset.task === open
          : items.some(i => TaskPages.slot(service, i.row) === at && i.id === old.dataset.task);
        if (!kept) old.remove();
      }
    } catch (e) {
      // The page changed in a way this doesn't know: no buttons, and the page stays as it is
    }
  }

  function soon() {
    if (!timer) timer = setTimeout(scan, 400);
  }

  try {
    new MutationObserver(soon).observe(document.documentElement,
      {childList: true, subtree: true, attributes: true, attributeFilter: Object.values(TaskPages.ROWS)});
    window.addEventListener('popstate', soon);
    soon();
  } catch (e) {
    // no observer: no buttons
  }
})();
