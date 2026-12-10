// Closed-shadow popover. Review uses the same top/end and reading-time rule as the dashboard's draft receipt.
(() => {
  'use strict';
  const CSS = 'section{color-scheme:light;position:fixed;inset:auto;z-index:2147483647;box-sizing:border-box;width:min(354px,calc(100vw - 16px));' +
    'margin:0;padding:13px;border:1px solid color-mix(in srgb,CanvasText 20%,Canvas);border-radius:12px;' +
    'background:Canvas;color:CanvasText;font:13px/1.45 system-ui,sans-serif;box-shadow:0 8px 30px #0004;user-select:none}' +
    'section.dark{color-scheme:dark}header,footer{display:flex;align-items:center;gap:6px}header{margin-bottom:8px}' +
    'h2{font-weight:650;font-size:14px;line-height:1.3;margin:0;flex:1;overflow-wrap:anywhere}' +
    '.state{font-size:11px;font-weight:600;opacity:.72;margin:0 0 4px}.body{max-height:min(260px,36vh);overflow:auto;overscroll-behavior:contain;' +
    'white-space:pre-wrap;overflow-wrap:anywhere;margin:0;padding:0 3px 0 0}.body p{margin:0 0 5px}.body p:last-child{margin:0}' +
    'footer{flex-wrap:wrap;margin-top:10px}section button,section input{color:inherit;font:inherit}' +
    'section button{background:color-mix(in srgb,CanvasText 6%,Canvas);border:1px solid color-mix(in srgb,CanvasText 18%,Canvas);' +
    'border-radius:7px;min-height:29px;padding:3px 9px;cursor:pointer}section button:hover{background:color-mix(in srgb,CanvasText 13%,Canvas)}' +
    'section button:disabled{opacity:.48;cursor:default}section button.primary{background:#315fe0;color:white;border-color:transparent;font-weight:600}' +
    'section button.primary:not(:disabled):hover{background:#244bb8}section button.close{padding:0 7px;border:0;font-size:18px;background:none;flex:none;min-height:24px}' +
    'section :focus-visible{outline:2px solid #6487ff;outline-offset:2px}.notice{margin:7px 0 0;font-size:12px;font-weight:550}' +
    'input{max-width:100%;box-sizing:border-box;min-height:29px}';

  function element(tag, text, cls) {
    const n = document.createElement(tag);
    if (text) n.textContent = text;
    if (cls) n.className = cls;
    return n;
  }

  function create(send, t, label) {
    let active = null;

    function close(focus = false) {
      const p = active;
      if (!p) return;
      active = null;
      clearTimeout(p.poll);
      clearTimeout(p.seen);
      p.panel.remove();
      p.anchor.setAttribute('aria-expanded', 'false');
      if (focus && p.host.isConnected) p.anchor.focus();
    }

    function position(p) {
      const r = p.anchor.getBoundingClientRect(), h = p.panel.offsetHeight, w = p.panel.offsetWidth;
      const viewport = window.visualViewport;
      const x = viewport?.offsetLeft || 0, y = viewport?.offsetTop || 0, right = x + (viewport?.width || innerWidth), bottom = y + (viewport?.height || innerHeight);
      const top = r.bottom + h + 14 <= bottom ? r.bottom + 6 : r.top - h - 6;
      p.panel.style.left = Math.max(x + 8, Math.min(r.right - w, right - w - 8)) + 'px';
      p.panel.style.top = Math.max(y + 8, Math.min(top, bottom - h - 8)) + 'px';
    }

    const call = (p, op, args) => send({op, ids: [p.id], card: p.card, ...args});
    function button(key, action, cls) {
      const b = element('button', t(key), cls);
      b.type = 'button';
      b.onclick = e => { if (e.isTrusted) action(); };
      return b;
    }

    function show(p, data) {
      const {panel, head, body, foot, notice} = p;
      p.data = data;
      clearTimeout(p.seen);
      head.textContent = data.title || t('loading');
      p.state.textContent = data.label || '';
      notice.textContent = data.retry && data.primary === 'send' ? '' : data.notice || '';
      body.replaceChildren();
      if (data.draft) {
        for (const k of ['from', 'to', 'cc', 'bcc', 'subject']) {
          if (!data.draft[k]) continue;
          const line = element('p');
          line.append(element('strong', t(k) + ': '), document.createTextNode(data.draft[k]));
          body.append(line);
        }
        body.append(element('p', data.draft.body));
        if (data.draft.signature) body.append(element('p', t('signature')));
      } else if (data.body) body.append(element('p', data.body));
      body.hidden = !body.childNodes.length;
      body.scrollTop = 0;
      foot.replaceChildren();
      let primary = null;
      if (data.revision && data.primary) {
        primary = button(data.retry && data.primary === 'send' ? 'failed' : data.primary,
          () => change(p, 'confirm', {revision: data.revision, shown: data.shown}, data.primary === 'send' ? 'sending' : 'busy'), 'primary');
        primary.disabled = true;
        foot.append(primary);
      } else if (data.run) {
        foot.append(button('do', () => change(p, 'decide', {choice: 'accept', rev: data.rev}, 'busy'), 'primary'));
      }
      foot.append(button('edit', () => send({op: 'open', card: p.card})));
      if (data.snooze) foot.append(button('snooze', () => snooze(p, data)));
      if (data.dismiss) foot.append(button('dismiss', () => change(p, 'decide', {choice: 'reject'})));
      if (data.undo) foot.append(button('undo', () => change(p, 'decide', {choice: 'undo'})));
      if (data.label) label(p.id, p.card, data.notice && data.processing ? data.notice : data.label);
      if (!panel.matches(':popover-open')) panel.showPopover();
      position(p);
      if (primary) receipt(p, data, primary);
    }

    function receipt(p, data, primary) {
      let top = false, end = false, ms = 0, last = performance.now();
      async function tick() {
        if (active !== p || p.data !== data || !primary.isConnected) return;
        const now = performance.now(), view = p.body.getBoundingClientRect();
        if (!document.hidden && p.panel.matches(':popover-open') && view.height && view.top >= 0 && view.bottom <= innerHeight) {
          top ||= p.body.scrollTop < 4;
          end ||= p.body.scrollTop + p.body.clientHeight >= p.body.scrollHeight - 4;
          if (now - last < 600) ms += now - last;
          if (top && end && ms >= 1500) {
            const got = await call(p, 'shown', {revision: data.revision, shown: data.shown});
            if (active !== p || p.data !== data || !primary.isConnected) return;
            if (got?.ok && got.revision === data.revision) primary.disabled = false;
            else if (got?.error) await refresh(p);
            else p.notice.textContent = t('error');
            return;
          }
        }
        last = now;
        p.seen = setTimeout(tick, 250);
      }
      void tick();
    }

    function snooze(p, data) {
      const options = data.snooze.map(([option, name]) => {
        const b = button('snooze', () => change(p, 'decide', {choice: 'snooze', option}));
        b.textContent = name;
        return b;
      });
      const date = element('input');
      date.type = 'datetime-local';
      date.setAttribute('aria-label', t('date'));
      date.required = true;
      const day = new Date(Date.now() + 86400000);
      const localDay = new Date(day.getTime() - day.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
      date.value = localDay + 'T' + data.morning;
      p.foot.replaceChildren(...options, date, button('save', () => {
        if (date.reportValidity()) change(p, 'decide', {choice: 'snooze', option: new Date(date.value).toISOString()});
      }));
      options[0]?.focus();
      position(p);
    }

    async function refresh(p, remaining = 60) {
      const request = p.request = (p.request || 0) + 1;
      const result = await call(p, 'detail');
      if (active !== p || p.acting || request !== p.request) return;
      if (result?.card !== p.card) {
        p.snapshot = null;
        p.notice.textContent = result?.error || t('error');
        p.foot.replaceChildren(button('retry', () => refresh(p)), button('edit', () => send({op: 'open', card: p.card})));
        return;
      }
      const snapshot = JSON.stringify(result);
      if (p.snapshot !== snapshot) {
        p.snapshot = snapshot;
        show(p, result);
      }
      if (result.processing && remaining > 0) p.poll = setTimeout(() => refresh(p, remaining - 1), 2000);
    }

    async function change(p, op, args, busy) {
      if (p.acting) return;
      p.acting = true;
      p.snapshot = null;
      p.request = (p.request || 0) + 1;
      clearTimeout(p.poll);
      clearTimeout(p.seen);
      for (const b of p.foot.querySelectorAll('button')) b.disabled = true;
      if (busy) p.notice.textContent = t(busy);
      const result = await call(p, op, {...args, nonce: crypto.randomUUID()});
      if (active !== p) return;
      p.acting = false;
      await refresh(p);
      if (active === p && (result?.error || !result || result?.state)) p.notice.textContent = result?.error || t('error');
    }

    function open(id, card, host, anchor, shadow) {
      if (active?.host === host) { close(true); return; }
      close();
      const style = element('style');
      style.textContent = CSS;
      const panel = element('section');
      panel.setAttribute('popover', 'manual');
      panel.setAttribute('role', 'dialog');
      panel.setAttribute('aria-labelledby', 'title');
      const rgb = getComputedStyle(anchor).color.match(/[\d.]+/g);
      if (rgb && (0.21 * rgb[0] + 0.72 * rgb[1] + 0.07 * rgb[2]) > 155) panel.classList.add('dark');
      const title = element('h2', t('loading'));
      title.id = 'title';
      const exit = button('close', () => close(true), 'close');
      exit.setAttribute('aria-label', t('close'));
      exit.textContent = '×';
      const header = element('header');
      header.append(title, exit);
      const state = element('p', '', 'state'), body = element('div', '', 'body'), foot = element('footer'), notice = element('p', '', 'notice');
      body.tabIndex = 0;
      notice.setAttribute('role', 'status');
      panel.append(style, state, header, body, notice, foot);
      for (const type of ['click', 'pointerdown', 'mousedown', 'keydown']) panel.addEventListener(type, event => {
        if (event.key === 'Escape') { event.preventDefault(); close(true); }
        event.stopPropagation();
      });
      shadow.append(panel);
      active = {id, card, host, anchor, panel, head: title, state, body, foot, notice};
      anchor.setAttribute('aria-expanded', 'true');
      panel.showPopover();
      position(active);
      exit.focus();
      void refresh(active);
    }

    document.addEventListener('pointerdown', event => {
      if (active && !event.composedPath().includes(active.host)) close();
    }, true);
    window.addEventListener('resize', () => { if (active) position(active); });
    window.addEventListener('scroll', event => {
      if (active && !event.composedPath().includes(active.host)) position(active);
    }, true);
    return {open, close, remove: host => { if (active?.host === host) close(); }};
  }

  globalThis.TaskPopover = {create};
})();
