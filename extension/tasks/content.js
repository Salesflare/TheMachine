// The content script reads provider ids, not task text for requests. All private UI stays in closed shadow roots.
/* global TaskPages, TaskPopover */
(() => {
  'use strict';
  const service = TaskPages.serviceOf(location.href);
  if (!service || window.top !== window) return;

  const ICON = 'data:image/png;base64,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';
  const FRESH = 120000, QUIET = 300000;
  const known = new Map(), placed = new Map(), hidden = new Map(), links = new Set();
  const fallback = {hand: 'Hand to The Machine', handing: 'Handing over…', retry: 'Try again', error: 'Your Machine couldn’t be reached. Try again in a moment.'};
  let words = fallback, timer, asking, quietUntil = 0, connected = false;
  const send = message => new Promise(resolve => {
    try { chrome.runtime.sendMessage({...message, v: 2}, answer => resolve(chrome.runtime.lastError ? null : answer)); }
    catch { resolve(null); }
  });
  const popover = TaskPopover.create(send, key => words[key], (id, card, label) => {
    const item = known.get(id);
    if (item?.card === card && label) { item.label = label; soon(); }
  });

  async function look(ids) {
    asking = true;
    const result = await send({op: 'look', ids});
    asking = false;
    connected = !!result?.tasks;
    if (connected) {
      words = {...fallback, ...result.strings};
      for (const id of ids) known.set(id, {at: Date.now(), ...(Object.hasOwn(result.tasks, id) && result.tasks[id])});
    } else {
      known.clear();
      quietUntil = Date.now() + QUIET;
      if (result?.state === 'unpaired' || result?.state === 'signed_out') popover.close();
    }
    soon();
  }

  // A generated link/marker is recognized in description containers only. Owner text is neither sent nor stored;
  // remember the original display until the next provider re-render, disconnect or sign-out.
  const linked = /^Open in The Machine: https:\/\/[^\s]+#card=([a-f0-9]{16})$/;
  const marker = /^tm:[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i;
  function hideText(node, clean) {
    if (clean === node.data) return;
    hidden.set(node, {original: node.data, clean});
    node.data = clean;
  }

  function hideLink(line) {
    // display:none too: the app's own CSS may give the element a display that wins over the hidden attribute
    if (!line.hidden) { line.hidden = true; line.style.setProperty('display', 'none', 'important'); links.add(line); }
  }

  // Whether an element has a letter or digit outside one of its children (an icon glyph doesn't count)
  function hasWords(element, except) {
    const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      if (!except.contains(node) && /[\p{L}\p{N}]/u.test(node.data)) return true;
    }
    return false;
  }

  function tidy() {
    for (const [node, {original, clean}] of hidden) {
      if (node.data !== clean || !node.isConnected) hidden.delete(node);
      else if (!connected || node.parentElement?.isContentEditable) { node.data = original; hidden.delete(node); }
    }
    for (const a of links) {
      if (!a.isConnected || !connected || a.isContentEditable) { a.hidden = false; a.style.removeProperty('display'); links.delete(a); }
    }
    if (!connected) return;
    const cardIds = new Set([...known.values()].map(item => item.card).filter(Boolean));
    for (const note of TaskPages.notes(service, document)) {
      if (note.isContentEditable || note.closest('[contenteditable="true"]')) continue;
      const tied = TaskPages.noteIsTied(service, note, known, location.href);
      const withoutMachineLines = text => text.split(/(?<=\n)/).filter(line => {
        const value = line.trim();
        return !(tied && marker.test(value)) && !cardIds.has(linked.exec(value)?.[1]);
      }).join('');
      const walker = document.createTreeWalker(note, NodeFilter.SHOW_TEXT);
      for (let node = walker.nextNode(); node; node = walker.nextNode()) {
        if (hidden.has(node)) continue;
        const original = node.data;
        const a = node.parentElement.closest('a');
        let clean = original;
        if (a && cardIds.has(a.hash.match(/^#card=(.+)$/)?.[1])) {
          if (original.trim() === 'Open in The Machine') {
            // The link's whole line goes when it holds nothing else: a paragraph, To Do's linked-app row with its icon
            let line = a;
            while (line.parentElement !== note && !hasWords(line.parentElement, a)) line = line.parentElement;
            hideLink(line);
          } else if (original.trim() === a.href && a.previousSibling?.nodeType === Node.TEXT_NODE
                     && (!a.nextSibling || a.nextSibling.nodeName === 'BR' || (a.nextSibling.nodeType === Node.TEXT_NODE && /^\r?\n/.test(a.nextSibling.data)))) {
            // Google Tasks turns the URL in its plain-text line into a link of its own. The line goes with its line
            // break, so the owner's lines around it stay as they were.
            const before = a.previousSibling, prefix = /(^|\n)Open in The Machine: $/;
            if (prefix.test(before.data)) {
              const head = before.data.replace(prefix, '');
              hideText(before, head);
              hideLink(a);
              if (a.nextSibling?.nodeName === 'BR') hideLink(a.nextSibling);
              else if (a.nextSibling) {
                const tail = withoutMachineLines(a.nextSibling.data.replace(/^\r?\n/, ''));
                hideText(a.nextSibling, head && tail ? '\n' + tail : tail);
              }
            }
          }
        } else if (!a) {
          clean = withoutMachineLines(original);
        }
        hideText(node, clean);
      }
    }
  }

  // The status as each app draws its own row details: Todoist's 20px controls on a 16px line, Google Tasks' chips (its
  // own colors, which reach into the shadow root as custom properties), To Do's row end. In a details view it is a group
  // of its own, as the app's own (Todoist's sidebar groups, To Do's linked-app section). Anywhere else (a details view
  // the extension doesn't know) it floats at the bottom right.
  const PILL = {
    todoist: ':host{margin-inline-start:4px}.pill{height:20px;margin:-2px 0;padding:0 7px 0 5px}',
    google_tasks: ':host{align-self:flex-start;margin:0 4px 0 0}:host(:only-child){margin-bottom:4px}.pill{height:24px;padding:0 10px 0 8px;border-color:var(--tasks-outline-variant,color-mix(in srgb,currentColor 25%,transparent));' +
      'background:var(--tasks-background,transparent);color:var(--tasks-on-surface-variant,inherit)}' +
      '.pill:hover{background:var(--hub-chip-hover-background,color-mix(in srgb,currentColor 10%,transparent))}',
    ms_todo: ':host{margin-inline:8px 4px}.pill{height:24px;padding:0 9px 0 6px}',
  };
  const PLACE = {
    todoist: ':host([data-place=detail]){display:block;align-self:stretch;border-top:1px solid color-mix(in srgb,currentColor 10%,transparent);padding-top:8px;margin:0}' +
      '.head{font-size:12px;line-height:28px;font-weight:600;opacity:.62}.cell{display:flex;align-items:center;min-height:28px}',
    ms_todo: ':host([data-place=detail]){display:flex;align-items:center;gap:14px;min-height:52px;padding:0 16px;margin:0;font-size:14px}' +
      '.head{flex:1}',
  };

  function make(id, row, item, place) {
    const host = document.createElement('span'), button = document.createElement('button');
    host.dataset.theMachine = item.card ? 'card' : 'hand';
    host.dataset.task = id;
    host.dataset.place = place;
    if (place === 'float') {
      // Light text on the page: a dark page, so a dark button (as the popover)
      const rgb = getComputedStyle(document.body).color.match(/[\d.]+/g);
      if (rgb && (0.21 * rgb[0] + 0.72 * rgb[1] + 0.07 * rgb[2]) > 155) host.dataset.dark = '';
    }
    const shadow = host.attachShadow({mode: 'closed'});
    const style = document.createElement('style');
    style.textContent = ':host{display:inline-flex;flex:none;align-self:center;vertical-align:middle;max-width:100%;text-align:start}' +
      ':host([data-place=float]){position:fixed;right:16px;bottom:16px;z-index:2147483646;margin:0}' +
      ':host([data-place=float]) .pill{height:28px;padding:0 12px 0 9px;background:Canvas;color:CanvasText;box-shadow:0 2px 8px rgba(0,0,0,.18)}:host([data-dark]) .pill{color-scheme:dark}' +
      '.pill{box-sizing:border-box;display:inline-flex;align-items:center;gap:4px;max-width:100%;height:22px;padding:0 8px 0 6px;border-radius:999px;' +
      'border:1px solid color-mix(in srgb,currentColor 22%,transparent);background:color-mix(in srgb,currentColor 5%,transparent);' +
      'color:inherit;font-family:inherit;font-size:12px;font-weight:500;line-height:16px;cursor:pointer;white-space:nowrap}' +
      '.pill:hover{background:color-mix(in srgb,currentColor 12%,transparent)}.pill:focus-visible{outline:2px solid Highlight;outline-offset:1px}' +
      '.pill:disabled{opacity:.65}.pill img{width:14px;height:14px;flex:none}.pill span{overflow:hidden;text-overflow:ellipsis}' +
      (place === 'row' ? PILL[service] || '' : '') + (place === 'detail' ? PLACE[service] || '' : '');
    const icon = document.createElement('img'), label = document.createElement('span');
    icon.src = ICON;
    icon.alt = '';
    button.type = 'button';
    button.className = 'pill';
    if (item.card && item.label) {
      button.setAttribute('aria-haspopup', 'dialog');
      button.setAttribute('aria-expanded', 'false');
    }
    button.append(icon, label);
    if (place === 'detail') {
      // The app's own heading for a group, then the status as its value
      const head = document.createElement('div'), value = document.createElement('div');
      head.className = 'head';
      head.textContent = 'The Machine';
      value.className = 'cell';
      value.append(button);
      shadow.append(style, head, value);
    } else shadow.append(style, button);
    button.addEventListener('click', async event => {
      event.preventDefault();
      event.stopPropagation();
      if (!event.isTrusted) return;
      const now = row ? TaskPages.rowId(service, row)
        : place === 'detail' ? TaskPages.detail(service, document, location.href)?.id : TaskPages.openTask(service, location.href);
      const current = known.get(id);
      if (now !== id || current?.card !== item.card || !host.isConnected) { soon(); return; }
      if (item.card) {
        if (!current.label) await send({op: 'open', card: item.card});
        else popover.open(id, item.card, host, button, shadow);
      } else {
        button.disabled = true;
        label.textContent = words.handing;
        const answer = await send({op: 'hand', ids: [id]});
        const got = answer?.tasks?.[id];
        if (got?.card) {
          known.set(id, {at: Date.now(), ...got});
          soon();
        } else {
          button.disabled = false;
          label.textContent = words.retry;
          button.title = answer?.error || words.error;
        }
      }
    });
    for (const name of ['mousedown', 'pointerdown', 'keydown']) button.addEventListener(name, event => event.stopPropagation());
    return {host, row, label, key: item.card || 'hand'};
  }

  // Where each status goes, keyed by task and place: every row's, and the open task's details view. An open task whose
  // details view has no known place (a narrow window, a task without the linked-app section) gets one floating at the
  // bottom right, as rows behind a details view that covers the page don't show.
  function scan() {
    timer = null;
    const targets = new Map();
    for (const {row, id} of TaskPages.rows(service, document)) {
      const slot = TaskPages.slot(service, row);
      if (slot) targets.set(id + ' row', {id, slot, row, place: 'row'});
    }
    const detail = TaskPages.detail(service, document, location.href);
    if (detail) targets.set(detail.id + ' detail', {id: detail.id, slot: detail.slot, row: null, place: 'detail'});
    const open = TaskPages.openTask(service, location.href);
    if (open && !detail) {
      targets.set(open + ' float', {id: open, slot: document.body, row: null, place: 'float'});
    }
    for (const [key, node] of placed) {
      const target = targets.get(key), item = known.get(target?.id);
      if (!item || node.key !== (item.card || (item.hand && 'hand')) || node.row !== target.row || node.host.parentNode !== target.slot) {
        popover.remove(node.host);
        node.host.remove();
        placed.delete(key);
      }
    }
    for (const [key, {id, row, slot, place}] of targets) {
      const item = known.get(id);
      if (!item?.card && !item?.hand) continue;
      if (!placed.has(key)) {
        const node = make(id, row, item, place);
        placed.set(key, node);
        slot.insertBefore(node.host, place === 'row' ? TaskPages.before(service, slot) : null);
      }
      const node = placed.get(key), label = item.card ? item.label || 'The Machine' : words.hand;
      if (node.last !== label) { node.label.textContent = label; node.last = label; }
    }
    tidy();
    const shown = new Set([...targets.values()].map(target => target.id));
    for (const id of known.keys()) if (!shown.has(id)) known.delete(id);
    const ids = [...shown].filter(id => Date.now() - (known.get(id)?.at || 0) >= FRESH).slice(0, 100);
    if (ids.length && !asking && Date.now() >= quietUntil) void look(ids);
  }

  function soon() {
    if (!timer) timer = setTimeout(scan, 80);
  }

  new MutationObserver(soon).observe(document.documentElement, {
    childList: true, subtree: true, characterData: true, attributes: true,
    attributeFilter: [...new Set([...Object.values(TaskPages.ROWS), 'data-id', 'href', 'hidden', 'role', 'contenteditable'])],
  });
  chrome.storage?.onChanged?.addListener(() => {
    connected = false;
    quietUntil = 0;
    known.clear();
    popover.close();
    soon();
  });
  window.addEventListener('popstate', soon);
  window.addEventListener('focus', soon);
  setInterval(() => { if (!document.hidden) soon(); }, FRESH);
  soon();
})();
