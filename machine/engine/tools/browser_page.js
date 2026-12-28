// What the engine's browser tool runs in a page (browser_chrome.py), in a world of its own: the page's scripts can't see or
// change it. It reads the page as short lines, headings, text and what can be clicked or typed in, each with a reference
// (e12) that stays the same as long as the element lives. Addresses of links, hidden parts and layout are left out.
(() => {
  if (globalThis.machine) return;
  const ids = new WeakMap(), refs = new Map(), said = new Map();
  let next = 1, listed = [], changes = 0, changed = performance.now(), restless = -Infinity;
  const CONTROL = new Set(['button', 'link', 'checkbox', 'radio', 'switch', 'tab', 'menuitem', 'menuitemcheckbox', 'menuitemradio',
    'option', 'treeitem', 'combobox', 'textbox', 'searchbox', 'spinbutton', 'slider', 'summary', 'file']);
  const TYPED = new Set(['textbox', 'searchbox', 'spinbutton', 'combobox', 'slider']);
  const SKIP = new Set(['SCRIPT', 'STYLE', 'NOSCRIPT', 'TEMPLATE', 'HEAD', 'LINK', 'META', 'OBJECT', 'EMBED', 'AUDIO', 'CANVAS']);
  const SECRET = /\bpass(word|code|phrase)\b|\bpin\b|\botp\b|\b(verification|confirmation|security|one[- ]time|login|sign[- ]in|2fa|sms) code\b|wachtwoord|verificatiecode|mot de passe|passwort|contraseña|\bcvc\b|\bcvv\b|card number|kaartnummer|kartennummer/i;
  // A field for a code by other words, or one for one letter of it; not every code is a secret
  const CODE = /\bc(o|ó)d(e|igo)s?\b|\bdigits?\b|cijfers|chiffres|ziffern|dígitos/i;
  const OPEN_CODE = /post|zip|promo|coupon|kortings|discount|voucher|gift|country|land|area|product|article|artikel|colou?r|project|vat|btw|tax|iban|swift|bic/i;
  const BUSY = /^.{1,60}(…|\.\.\.)$/;
  const clean = text => String(text ?? '').replace(/\s+/g, ' ').trim();
  const cut = (text, most) => text.length > most ? text.slice(0, most - 1) + '…' : text;
  // Begins a real control in a line. A page's own text can't hold it, and one that looks like a control ("[e5 button …") loses its bracket
  const OPEN = '\u0001', own = text => String(text ?? '').replaceAll(OPEN, '');
  const plain = line => line.replace(/\[(?=\s*e\d+\s)/g, '(').replaceAll(OPEN, '[');
  const shown = (text, most = 120) => cut(clean(own(text)), most).replace(/"/g, "'");
  const quoted = (text, most = 120) => '"' + shown(text, most) + '"';
  const INPUTS = {checkbox: 'checkbox', radio: 'radio', button: 'button', submit: 'button', reset: 'button', image: 'button', search: 'searchbox',
    number: 'spinbutton', range: 'slider', file: 'file'};

  function role(el) {
    const given = clean(el.getAttribute('role')).split(' ')[0];
    if (given && given !== 'none' && given !== 'presentation') return given;
    switch (el.tagName) {
      case 'A': case 'AREA': return el.hasAttribute('href') ? 'link' : '';
      case 'BUTTON': return 'button';
      case 'SUMMARY': return 'summary';
      case 'SELECT': return 'combobox';
      case 'TEXTAREA': return 'textbox';
      case 'INPUT': return el.type === 'hidden' ? '' : INPUTS[el.type] || (el.hasAttribute('list') ? 'combobox' : 'textbox');
      case 'IMG': return 'img';
      case 'IFRAME': case 'FRAME': return 'iframe';
      case 'DIALOG': return 'dialog';
      case 'PROGRESS': return 'progressbar';
      case 'TR': return 'row';
      case 'LI': return 'listitem';
      case 'H1': case 'H2': case 'H3': case 'H4': case 'H5': case 'H6': return 'heading';
    }
    return el.isContentEditable && !el.parentElement?.isContentEditable ? 'textbox' : '';
  }

  const textOf = el => clean(el.innerText ?? el.textContent);
  function name(el, kind) {
    const by = el.getAttribute('aria-labelledby');
    if (by) {
      const found = clean(by.split(/\s+/).map(id => el.getRootNode().getElementById?.(id)?.textContent || '').join(' '));
      if (found) return found;
    }
    const label = clean(el.getAttribute('aria-label'));
    if (label) return label;
    if (el.labels?.length) {
      const found = clean([...el.labels].map(l => [...l.childNodes].filter(n => !(n === el || n.contains?.(el) && n.children?.length === 1) && !/^(SELECT|TEXTAREA)$/.test(n.nodeName)).map(n => n.textContent).join(' ')).join(' '))
        || clean([...el.labels].map(l => l.textContent).join(' '));
      if (found) return found;
    }
    if (el.tagName === 'INPUT' && ['button', 'submit', 'reset'].includes(el.type)) return clean(el.value) || el.type;
    if (el.tagName === 'INPUT' && el.type === 'image') return clean(el.alt) || 'submit';
    if (!TYPED.has(kind) || el.tagName !== 'INPUT' && el.tagName !== 'TEXTAREA' && el.tagName !== 'SELECT' && !el.isContentEditable) {
      const text = textOf(el);
      if (text) return text;
      const inner = el.querySelector('img[alt], [aria-label], svg title');
      const alt = inner && clean(inner.getAttribute('alt') || inner.getAttribute('aria-label') || inner.textContent);
      if (alt) return alt;
    }
    return clean(el.getAttribute('placeholder') || el.getAttribute('title') || el.getAttribute('alt') || el.getAttribute('name'));
  }

  // The one check, for what is shown and for what is kept: a field that says nothing of itself counts as one too
  const secret = (el, label) => !clean(label) || el.type === 'password' || /one-time-code|cc-(number|csc)|-password$/.test(el.autocomplete || '') || SECRET.test(label)
    || TYPED.has(role(el)) && el.tagName !== 'SELECT' && (el.maxLength === 1 || CODE.test(label) && !OPEN_CODE.test(label));
  function describe(el, kind, urls) {
    let id = ids.get(el);
    if (!id) { id = next++; ids.set(el, id); refs.set(id, new WeakRef(el)); }
    const label = name(el, kind), state = [], native = el.tagName === 'SELECT';
    let line = `e${id} ${kind === 'textbox' && el.type === 'password' ? 'password' : kind} ${quoted(label)}`;
    said.set(id, [kind, label]);
    const one = {id, kind: kind === 'textbox' && el.type === 'password' ? 'password' : kind, name: shown(label), off: off(el), secret: secret(el, label), holds: ''};
    listed.push(one);
    if (TYPED.has(kind) || kind === 'file') {
      const value = native ? [...el.selectedOptions].map(o => clean(o.label)).join(', ') : kind === 'file' ? [...(el.files || [])].map(f => f.name).join(', ')
        : el.isContentEditable ? textOf(el) : 'value' in el ? el.value : el.getAttribute('aria-valuenow') || '';
      if (secret(el, label)) state.push(value ? 'filled' : 'empty'); else if (value) line += ' = ' + quoted(value, 200);
      one.holds = secret(el, label) ? value && 'filled' : cut(value, 1000);
    }
    if (el.type === 'checkbox' || el.type === 'radio') state.push(one.holds = el.checked ? 'checked' : 'unchecked');
    else if (el.hasAttribute('aria-checked')) state.push(el.getAttribute('aria-checked') === 'true' ? 'checked' : 'unchecked');
    if (el.getAttribute('aria-selected') === 'true' || el.getAttribute('aria-pressed') === 'true' || el.getAttribute('aria-current') && el.getAttribute('aria-current') !== 'false') state.push('on');
    if (el.hasAttribute('aria-expanded')) state.push(el.getAttribute('aria-expanded') === 'true' ? 'open' : 'closed');
    if (el.disabled || el.matches(':disabled') || el.getAttribute('aria-disabled') === 'true') state.push('disabled');
    if (el.required || el.getAttribute('aria-required') === 'true') state.push('required');
    if (el.getAttribute('aria-invalid') === 'true') state.push('invalid');
    if (state.length) line += ` [${state.join(', ')}]`;
    if (native) {
      const options = [...el.options].filter(o => !o.disabled).map(o => clean(o.label));
      line += ' options: ' + options.slice(0, 20).map(o => quoted(o, 60)).join(', ') + (options.length > 20 ? ` (+${options.length - 20} more)` : '');
    }
    if (urls && el.href) line += ' -> ' + cut(el.href, 300);
    return line;
  }

  const off = el => el.matches?.(':disabled') || el.getAttribute('aria-disabled') === 'true';
  const visible = el => el.checkVisibility ? el.checkVisibility({visibilityProperty: true}) || getComputedStyle(el).display === 'contents' : !!el.getClientRects().length;
  // Text a person doesn't see: see-through, no size, or moved off the page (also what only a screen reader says)
  function unseen(el, style) {
    if (style.opacity === '0' || style.fontSize === '0px') return true;
    if (style.position !== 'absolute' && style.position !== 'fixed') return false;
    const box = el.getBoundingClientRect();
    return box.width <= 1 || box.height <= 1 || box.right + scrollX < 0 || box.bottom + scrollY < 0 || /^rect\((0|1)px,? (0|1)px/.test(style.clip);
  }

  // The page as lines. A block starts a new line, a table's row stays on one; frames: where the iframes stand in them.
  // start: the first number free for a new reference, so no two in a run are the same, also not on another page
  function read(start = 1, urls = false) {
    next = Math.max(next, start); listed = [];
    const lines = [], frames = [];
    let line = '', mark = '', row = 0, hidden = 0;
    const flush = () => { const text = clean(line); if (text && !/^[|\s·•-]*$/.test(text)) lines.push(mark + text); line = ''; mark = ''; };
    const walk = (node, pointer) => {
      if (node.nodeType === 3) { const text = own(node.nodeValue); if (!hidden) line += text; else if (clean(text)) line += ` (not visible: ${clean(text)}) `; return; }
      if (node.nodeType !== 1 || SKIP.has(node.tagName)) return;
      const el = node;
      if (el.getAttribute('aria-hidden') === 'true' && !el.contains(document.activeElement) || el.inert) return;
      const style = getComputedStyle(el), kind = role(el);
      if (style.display === 'none') return;
      // a tick box styled away (its label is what shows) is still the control
      if (style.visibility !== 'visible' && el.childElementCount === 0) return;
      if (!hidden && unseen(el, style) && !el.querySelector('input,button,a[href],select,textarea') && !CONTROL.has(kind)) {
        hidden++; try { for (const child of (el.shadowRoot || el).childNodes) walk(child, pointer); } finally { hidden--; }
        return;
      }
      const inline = /^(inline|contents|ruby)/.test(style.display);
      if (el.tagName === 'LABEL' && el.control) {
        const tick = el.control, gone = !visible(tick);  // a tick box drawn by the page: its label stands for it
        if (!inline && !row) flush();
        if (gone && ['checkbox', 'radio', 'file'].includes(tick.type)) line += OPEN + describe(tick, role(tick), urls) + '] ';
        else for (const inner of el.querySelectorAll('input,select,textarea,a[href],button')) walk(inner, true);
        if (!inline && !row) flush();
        return;
      }
      if (el.tagName === 'BR') { if (row) line += ' '; else flush(); return; }
      if (kind === 'iframe') {
        const box = el.getBoundingClientRect();
        if (box.width < 20 || box.height < 20 || !visible(el)) return;
        flush();
        frames.push({line: lines.length, index: frames.length});
        refs.set('frame' + (frames.length - 1), new WeakRef(el));
        lines.push(`(frame ${quoted(name(el, kind) || el.src.split(/[?#]/)[0], 80)})`);
        return;
      }
      const clicks = style.cursor === 'pointer' && !pointer && !CONTROL.has(kind) && el.tagName !== 'LABEL' && !el.closest('a[href],button,label')
        && !el.querySelector('a[href],button,input,select,textarea,[role=button],[role=link]');
      if (CONTROL.has(kind) && !(kind === 'option' && el.tagName === 'OPTION') || clicks || el.hasAttribute('onclick') && !el.querySelector('a[href],button,input,select,textarea')) {
        const holds = !CONTROL.has(kind) ? false : (kind === 'treeitem' || kind === 'combobox' && el.tagName !== 'SELECT' && el.tagName !== 'INPUT') && el.querySelector('a[href],button,input,[role=treeitem]');
        const words = describe(el, CONTROL.has(kind) ? kind : 'click', urls);
        if (holds) { flush(); lines.push(OPEN + words + ']'); for (const child of (el.shadowRoot || el).childNodes) if (child.nodeType === 1) walk(child, true); flush(); return; }
        if (!inline && !row) flush();
        line += (line && !/[\s|]$/.test(line) ? ' ' : '') + OPEN + words + '] ';
        if (!inline && !row) flush();
        return;
      }
      if (kind === 'img' || el.tagName === 'svg' || el.tagName === 'VIDEO') {
        const alt = clean(el.getAttribute('alt') || el.getAttribute('aria-label'));
        if (alt) line += ` (image ${quoted(alt, 80)}) `;
        return;
      }
      if (el.tagName === 'DT' || el.tagName === 'DD' && row === 0) {  // a term and what it says: one line
        if (el.tagName === 'DT') flush(); else if (!/: $/.test(line)) flush();
        row++; for (const child of el.childNodes) walk(child, pointer); row--;
        if (el.tagName === 'DT') line = line.trimEnd() + ': '; else flush();
        return;
      }
      if (kind === 'row') {
        flush(); row++;
        for (const cell of el.children) { const before = line; walk(cell, pointer); if (line !== before) line += ' | '; }
        row--; line = line.replace(/[\s|]+$/, ''); if (!row) flush();
        return;
      }
      if (!inline && !row) flush();
      if (kind === 'heading') mark = '#'.repeat(Math.min(6, Number(el.getAttribute('aria-level')) || Number(el.tagName[1]) || 2)) + ' ';
      else if (kind === 'listitem' && !line) mark = '- ';
      else if (kind === 'dialog' || kind === 'alertdialog') { lines.push(`(dialog ${quoted(name(el, 'dialog').slice(0, 60), 60)})`); }
      else if (kind === 'alert') mark = '! ';
      if (row && !inline) line += ' ';
      const from = el.shadowRoot || (el.tagName === 'SLOT' && el.assignedNodes().length ? null : el);
      for (const child of from ? from.childNodes : el.assignedNodes()) walk(child, pointer || clicks);
      if (row && !inline) line += ' ';
      if (!inline && !row) flush();
    };
    const modal = [...document.querySelectorAll('dialog:modal')].at(-1);
    const root = modal || document.body || document.documentElement;
    if (root) walk(root, false);
    flush();
    const out = [];
    for (const [i, text] of lines.entries()) out.push(text === lines[i - 1] && !frames.some(f => f.line === i) ? null : text);
    // lines said twice in a row go once; the frames' places move with them
    const at = frames.map(f => out.slice(0, f.line).filter(l => l !== null).length);
    const kept = out.filter(l => l !== null).map(plain);
    return {url: location.href, title: clean(document.title).slice(0, 120), lines: kept, controls: listed, frames: at, next};
  }

  function get(id) { const el = refs.get(id)?.deref(); return el?.isConnected ? el : null; }
  // An element that was drawn again since: the one of the same kind and name, when there is only one
  function again(id) {
    const [kind, label] = said.get(id) || [];
    if (!kind) return null;
    const found = [];
    const look = root => { for (const el of root.querySelectorAll('*')) { if (el.shadowRoot) look(el.shadowRoot); if ((role(el) || 'click') === kind && found.length < 2 && visible(el) && name(el, kind) === label) found.push(el); } };
    if (kind !== 'click') look(document);
    return found.length === 1 ? found[0] : null;
  }

  function under(x, y) {
    let hit = document.elementFromPoint(x, y);
    while (hit?.shadowRoot) { const inner = hit.shadowRoot.elementFromPoint(x, y); if (!inner || inner === hit) break; hit = inner; }
    return hit;
  }

  // Whether a click in the middle of the element lands on it: '' or what is in its way
  function covered(el) {
    const box = [...el.getClientRects()].find(b => b.width > 1 && b.height > 1);
    if (!box) return 'nothing there';
    const x = box.left + box.width / 2, y = box.top + box.height / 2;
    const hit = under(x, y);
    if (!hit) return 'nothing there';
    const up = (a, b) => { for (let n = a; n; n = n.parentNode || n.host) if (n === b) return true; return false; };
    if (up(hit, el) || el.labels && [...el.labels].some(l => up(hit, l))) return '';
    return `<${hit.tagName.toLowerCase()}> ${quoted(textOf(hit), 60)}`;
  }

  // The language around a form's only button, for one whose words say nothing (browser_final.py); null: no such button. A form to
  // search with doesn't count, nor do its buttons that only show or clear something beside the one that submits it
  function alone(el) {
    const form = el.form || el.closest('form,[role=form]');
    if (!form || form.closest('search,[role=search]') || form.querySelector('input[type=search],[role=searchbox]')) return null;
    const all = [...new Set([...form.querySelectorAll('button,input,[role=button]'), ...(form.elements || [])])]
      .filter(e => (e.tagName === 'BUTTON' || e.getAttribute('role') === 'button' || /^(submit|image|button)$/.test(e.type)) && e.type !== 'reset' && !e.hasAttribute('aria-expanded') && visible(e));
    const sends = all.filter(e => e.type === 'submit' || e.type === 'image'), left = sends.length ? sends : all;
    return left.length === 1 && left[0] === el ? (el.closest('[lang]')?.lang || '').toLowerCase().split('-')[0] : null;
  }

  // Still loading, by what the page shows: a busy part, a bar without a value, a status like 'Loading…'
  function busy() {
    const short = clean(document.body?.innerText);
    return short.length < 60 && BUSY.test(short) || [...document.querySelectorAll('[aria-busy=true],progress:not([value]),[role=progressbar]:not([aria-valuenow]),[role=status],[role=alert]')]
      .some(e => visible(e) && (!/^(status|alert)$/.test(e.getAttribute('role')) || BUSY.test(textOf(e))));
  }

  // What a step waits for, asked again and again after it (Chrome.mark, settle): a gray block or a spinner that wasn't there before the
  // step, and a button the page switched off while it works on the press. Only a hint, as these are only names: settle has its end
  const DRAWN = '[class*=skeleton i],[class*=shimmer i],[class*=spinner i],[class*=loading i]';
  let stood = new WeakSet(), pressed = null, cleared = new Set();
  const blocks = () => [...document.querySelectorAll(DRAWN)].slice(0, 40).filter(e => e !== document.body && e !== document.documentElement && visible(e));
  function mark(id) {
    stood = new WeakSet(blocks());
    cleared = new Set();
    const el = id ? get(id) : null;
    pressed = el && !shut(el) ? new WeakRef(el) : null;
    return changes;
  }
  const shut = el => el.disabled === true || el.getAttribute('aria-disabled') === 'true' || el.getAttribute('aria-busy') === 'true';
  function working() {
    const el = pressed?.deref();
    return !!el?.isConnected && visible(el) && shut(el) || blocks().some(e => !stood.has(e));
  }

  // A part the press emptied, with the pressed control still there (a tab, not the button that closes a panel): what goes in it may still come
  function emptied() {
    return !!pressed?.deref()?.isConnected && [...cleared].some(e => e.isConnected && !e.firstElementChild && !clean(e.textContent));
  }

  // What to click for this element: itself, or the label that stands for a tick box too small to see
  function stand(el) {
    const box = el.getBoundingClientRect();
    if (box.width > 2 && box.height > 2 && visible(el)) return el;
    return [...(el.labels || [])].find(l => visible(l) && l.getBoundingClientRect().width > 2) || el;
  }
  // What scrolls here: the part with the cursor in it, else the page, else its biggest part that scrolls
  function pane() {
    const scrolls = e => e.scrollHeight > e.clientHeight + 4 && /auto|scroll/.test(getComputedStyle(e).overflowY);
    for (let e = document.activeElement; e && e !== document.body; e = e.parentElement) if (scrolls(e)) return e;
    const top = document.scrollingElement;
    if (!top || top.scrollHeight > innerHeight + 4) return top;
    let best = top, size = 0;
    for (const e of document.querySelectorAll('div,main,section,ul,ol,article,aside')) { const now = e.clientWidth * e.clientHeight; if (now > size && scrolls(e) && visible(e)) { best = e; size = now; } }
    return best;
  }
  function scroll(key) {
    const e = pane(), a = document.activeElement;
    if (!e || a && (a.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName))) return;
    const page = e === document.scrollingElement ? innerHeight : e.clientHeight;
    e.scrollTo({top: key === 'End' ? e.scrollHeight : key === 'Home' ? 0 : e.scrollTop + (key === 'PageUp' ? -0.9 : 0.9) * page, behavior: 'instant'});
  }

  // Whether the next click reached this element: true, false, or null while none came
  let landed = null, near = false, heard = null, arming = null;  // heard: that click, which says later whether the page kept the browser from following a link
  function arm(el) {
    landed = null; near = false; heard = null;
    arming?.abort();
    const mine = arming = new AbortController(), signal = mine.signal;
    const moved = e => { if (e.composedPath().includes(el) || el.labels?.length) near = true; };
    addEventListener('mousemove', moved, {capture: true, signal});
    const came = e => { heard = e; const path = e.composedPath(); landed = path.includes(el) || !!el.labels && [...el.labels].some(l => path.includes(l)); };
    addEventListener('click', came, {capture: true, once: true, signal});
    setTimeout(() => mine.abort(), 15000);  // longer than click() in browser_chrome.py waits for a frame
  }

  // What was typed or chosen here, by whoever did it, and is still in its field: a page that sent or saved it takes the field away or
  // empties it. Without a word of what is in it. A sign-in counts while its field waits.
  const typed = new Map();  // a number: the field, held no longer than the page holds it
  const wrote = e => { const el = e.composedPath()[0]; if (e.isTrusted && el?.nodeType === 1) keep(el); };
  function keep(el) {
    if (el.isContentEditable) while (el.parentElement?.isContentEditable) el = el.parentElement;
    if (![...typed.values()].some(t => t.deref() === el)) typed.set(typed.size ? Math.max(...typed.keys()) + 1 : 1, new WeakRef(el));
  }
  for (const kind of ['input', 'change']) addEventListener(kind, wrote, {capture: true, passive: true});
  function unsent() {
    const left = [];
    for (const [at, held] of typed) {
      const el = held.deref();
      if (!el?.isConnected) { typed.delete(at); continue; }
      const kind = role(el);
      if (kind === 'searchbox' || el.closest('search,[role=search]')) continue;
      const box = el.type === 'checkbox' || el.type === 'radio';
      if (box ? el.checked !== el.defaultChecked : el.isContentEditable ? textOf(el) : el.files ? el.files.length : el.value) left.push([kind, name(el, kind)]);
    }
    for (const el of document.querySelectorAll('input[type=password],input[autocomplete~=one-time-code]')) if (visible(el)) left.push(['sign-in', '']);
    return {url: location.href, left};
  }

  function choose(el, values) {
    const options = [...el.options];
    const picked = values.map(v => options.find(o => clean(o.label) === clean(v)) || options.find(o => o.value === v) || options.find(o => clean(o.label).toLowerCase() === clean(v).toLowerCase()));
    if (picked.some(o => !o || o.disabled)) return 'no such option: ' + values.filter((_, i) => !picked[i] || picked[i].disabled).join(', ');
    if (el.multiple) for (const o of options) o.selected = picked.includes(o); else picked[0].selected = true;
    el.dispatchEvent(new Event('input', {bubbles: true, composed: true}));
    el.dispatchEvent(new Event('change', {bubbles: true}));
    keep(el);
    return '';
  }

  // Ready to be typed in, with what is there selected; or its value set at once, for a date, a color or a slider
  function ready(el, text) {
    if (el.disabled || el.readOnly) return 'this field can’t be changed now';
    if (el.tagName === 'INPUT' && ['date', 'time', 'datetime-local', 'month', 'week', 'color', 'range'].includes(el.type)) {
      Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(el, text);
      if (el.value !== text) return `this ${el.type} field doesn’t take that value (a date is 2026-01-31, a time 14:30)`;
      el.dispatchEvent(new Event('input', {bubbles: true, composed: true}));
      el.dispatchEvent(new Event('change', {bubbles: true}));
      keep(el);
      return 'set';
    }
    const field = 'value' in el || el.isContentEditable ? el : el.querySelector('input,textarea,[contenteditable]');
    if (!field) return 'nothing to type in here';
    field.focus();
    if (field.select) field.select();
    else { const range = document.createRange(); range.selectNodeContents(field); const s = getSelection(); s.removeAllRanges(); s.addRange(range); }
    return '';
  }

  // What changes all the time (a clock with fractions, a carousel, a counter) never lets a page come to rest. A part that has gone on
  // for RESTLESS ms, never PAUSE ms without a change, doesn't count; the rest of the page does, and so does a part that grows.
  // Once it has paused it counts again.
  const RESTLESS = 4000, PAUSE = 500, going = new WeakMap();
  function onward(list) {
    const now = performance.now(), grown = new Map();
    for (const {type, target, addedNodes, removedNodes} of list) {
      if (pressed && [...removedNodes].some(n => n.nodeType === 1) && cleared.size < 20) cleared.add(target);
      const el = target.nodeType === 3 ? target.parentElement : target;
      grown.set(el, (grown.get(el) || 0) + (type === 'childList' ? addedNodes.length - removedNodes.length : 0));
    }
    for (const [el, more] of grown) {
      const been = el && going.get(el), since = been && now - been.last < PAUSE ? been.since : now;
      if (el) going.set(el, {since, last: now});
      if (!el || more > 0 || now - since < RESTLESS || el === document.body || el === document.documentElement) changed = now;
      else restless = now;
    }
  }
  const watch = new MutationObserver(list => { changes += list.length; onward(list); });
  watch.observe(document, {subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ['class', 'style', 'hidden', 'disabled', 'aria-expanded', 'aria-busy', 'open', 'value']});
  globalThis.machine = {
    read, unsent, mark, get, again, covered, alone, choose, ready, stand, arm, scroll, at: () => pane()?.scrollTop, landed: () => landed, near: () => near,
    find: id => get(id) || again(id),
    requests: () => [...performance.getEntriesByType('navigation'), ...performance.getEntriesByType('resource')]
      .map(e => `${e.responseStatus || 'no status'} ${e.initiatorType} ${Math.round(e.duration)} ms ${e.name}`),
    off, followed: () => heard ? !heard.defaultPrevented : null,
    called: el => shown(name(el, said.get(ids.get(el))?.[0] || role(el))),
    is: el => ({kind: role(el), native: el.tagName === 'SELECT', checked: el.type === 'checkbox' || el.type === 'radio' ? el.checked : el.getAttribute('aria-checked') === 'true'}),
    state: () => ({changes, still: performance.now() - changed, ready: document.readyState, busy: busy(), restless: performance.now() - restless < PAUSE, working: working(), emptied: emptied()}),
    under, within: (el, x, y) => { const box = el.getBoundingClientRect(); return [x - box.left - el.clientLeft, y - box.top - el.clientTop]; },
    framed: (x, y) => { const hit = under(x, y);
      return /^I?FRAME$/.test(hit?.tagName || '') ? '' : hit ? `<${hit.tagName.toLowerCase()}> ${quoted(textOf(hit), 60)}` : 'nothing there'; },
    frame: i => refs.get('frame' + i)?.deref() || null,
    has: text => (document.body?.innerText || '').toLowerCase().includes(String(text).toLowerCase()),
  };
})()
