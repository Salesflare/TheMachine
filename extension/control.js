// Browsing for the person's own Machine (machine/browser_control.py on the Machine): one WebSocket to it, opened with
// browsing's own key from the pairing (link.control as the second subprotocol, never the history token), kept alive with a ping every PING_SECONDS (a Manifest V3
// worker stays up while its socket is busy; an alarm opens it again after Chrome stopped the worker). The Machine asks
// for tabs and DevTools commands; this runs them with chrome.debugger, only in tabs it opened itself, in its own window
// and tab group (GROUP). The person's other tabs are never touched or listed.
//  - Browse with (settings.prefer): 'computer' lets the Machine use this Chrome whenever it is connected, 'machine'
//    only when the Machine's own browser can't do the job. The Machine decides per task; this only says the choice.
//  - Stop (popup) ends it at once: every tab is detached and left to the person, the Machine is told, and nothing
//    attaches again until they let it. Closing the "started debugging" bar does the same. Every call that changes a
//    tab goes through act, which checks Stop and the tab right before it.
//  - a tab one of its pages opens (a popup, a link to a new tab) loads nothing and is closed
//  - while the Machine uses this Chrome: the badge, and the group's name GROUP
//  - one table (cdp-schema.js, the Machine's switch reads the same file) says what crosses: only the commands the
//    Machine's browser tool uses reach a tab, and only the events and fields it reads leave, addresses without their
//    keys. Everything else stays here: cookies, headers but a body's type and size, what a page posts, its WebSocket
//    and EventSource messages, the DOM's own events. Only http and https pages.
// Written against a small `env` (the browser's APIs, storage, WebSocket, timers) so extension/tests run it in Node.
(function (root) {
  'use strict';
  const Sanitize = typeof module === 'object' && module.exports ? require('./sanitize.js') : root.Sanitize;
  const Schema = typeof module === 'object' && module.exports ? require('./cdp-schema.js') : root.CdpSchema;

  const PROTOCOL = 'tm-browser-control.1';
  const PING_SECONDS = 20;
  const PONG_MISSES = 2;  // pings the Machine left without a pong: the connection is lost (no close may ever come)
  const AWAY_SECONDS = {replaced: 300, removed: 900};  // the Machine said bye: another computer took over, or the pairing ended
  const GROUP = 'Your Machine is using Chrome';
  const PREFER = ['computer', 'machine'];
  // The person's own computer and network (machine/browser_control.py private_host, the same rules): loopback, private,
  // link-local and carrier-grade (a tailnet's 100.64/10) addresses, one-label and .local names. Never, unless the
  // person allowed private sites in the extension's settings.
  const PRIVATE_NAMES = ['localhost', 'local', 'internal', 'lan', 'home.arpa', 'intranet', 'corp'];
  // The rules that keep those addresses out of the Machine's tabs (fence): Chrome matches its own spelling of an address
  // (lower case, IPv4 as four numbers, punycode), and takes small regexes only (2 KB compiled each), so one per kind
  const AT = '^(?:https?|wss?)://(?:[a-z0-9._~%!$&\'()*+,;=:-]*@)?';
  const END = '\\.?(?::[0-9]+)?(?:[/?#]|$)';
  const PRIVATE_FILTERS = [
    AT + '[a-z0-9_-]+' + END,  // one label: localhost, a printer's or router's name
    AT + '(?:0|10|127)\\.[0-9]+\\.[0-9]+\\.[0-9]+' + END,
    AT + '(?:169\\.254|192\\.168|172\\.(?:1[6-9]|2[0-9]|3[01]))\\.[0-9]+\\.[0-9]+' + END,
    AT + '100\\.(?:6[4-9]|[7-9][0-9]|1[01][0-9]|12[0-7])\\.[0-9]+\\.[0-9]+' + END,
    AT + '\\[(?:::1?|::ffff:[0-9a-f:.]*|f[cd][0-9a-f:]*|fe[89ab][0-9a-f:]*)\\]' + END,
  ];
  const PRIVATE_RULES = PRIVATE_FILTERS.map((_, i) => i + 1);  // and one more: the names under PRIVATE_NAMES
  const NAMES_RULE = PRIVATE_FILTERS.length + 1;
  const POPUP_RULE = NAMES_RULE + 1;
  // WebSockets and WebTransport from its tabs, with Private sites off: a public page's socket may lead into the
  // person's network, and no answer of it comes with an address to check (watch): none goes
  const SOCKETS_RULE = POPUP_RULE + 1;
  const socketsRule = tabIds => ({id: SOCKETS_RULE, priority: 1, action: {type: 'block'}, condition: {tabIds, resourceTypes: ['websocket', 'webtransport']}});
  // ...and no worker in them: a shared or service worker runs outside any tab (Chrome gives its requests none), so the
  // rules above can't reach its sockets or requests. Each page and frame of theirs gets one more policy, worker-src
  // 'none' (appended: the site's own policy stays), and creates none (a dedicated one neither: no type of its own)
  const WORKERS_RULE = SOCKETS_RULE + 1;
  const workersRule = tabIds => ({id: WORKERS_RULE, priority: 1, condition: {tabIds, resourceTypes: ['main_frame', 'sub_frame']},
    action: {type: 'modifyHeaders', responseHeaders: [{header: 'Content-Security-Policy', operation: 'append', value: "worker-src 'none'"}]}});
  // ...and never the person's clipboard, Private sites on or off: a site they allowed to read it could, from a script
  // the Machine runs there. Each page and frame of its tabs gets a policy that turns the clipboard API off, in place of
  // the site's own (set, not appended: a site's header in an older syntax would make both invalid, and Chrome would
  // hold to neither); Chrome holds to it whatever the site was allowed. What Chrome made of it is checked in the page
  // itself before each command (clipboardChecked)
  const CLIPBOARD_RULE = WORKERS_RULE + 1;
  const clipboardRule = tabIds => ({id: CLIPBOARD_RULE, priority: 1, condition: {tabIds, resourceTypes: ['main_frame', 'sub_frame']},
    action: {type: 'modifyHeaders', responseHeaders: [{header: 'Permissions-Policy', operation: 'set', value: 'clipboard-read=(), clipboard-write=()'}]}});
  // A frame's own policy as Chrome applies it, read in a world of the extension's (the page's script can't change what
  // it sees): false only when both clipboard features are off
  // Where Chrome can't hand the extension a frame's own session (auto-attach): with Private sites off, no frame of
  // another site in those tabs (one in a process of its own, whose requests the tab's session doesn't see)
  const FRAMES_RULE = CLIPBOARD_RULE + 1;
  const framesRule = tabIds => ({id: FRAMES_RULE, priority: 1, action: {type: 'block'},
    condition: {tabIds, resourceTypes: ['sub_frame'], domainType: 'thirdParty'}});
  const CHECK_MS = 5000;
  const POLICY_CHECK = "(() => { const p = document.permissionsPolicy || document.featurePolicy; " +
    "return p && typeof p.allowsFeature === 'function' ? p.allowsFeature('clipboard-read') || p.allowsFeature('clipboard-write') : 'unknown'; })()";

  // Whether an answer's headers carry the clipboard rule's policy (CDP's headers: one name, values joined by newlines)
  function clipboardOff(headers) {
    const value = Object.entries(headers || {}).filter(([k]) => k.toLowerCase() === 'permissions-policy').map(([, v]) => String(v)).join(',');
    const said = value.split(/[,\n]/).map(d => d.replace(/\s+/g, '').toLowerCase());
    return said.includes('clipboard-read=()') && said.includes('clipboard-write=()');
  }

  function privateHost(host) {
    const name = String(host || '').replace(/^\[|\]$/g, '').replace(/\.$/, '').toLowerCase();
    if (!name || !name.includes('.') && !name.includes(':')) return true;
    if (PRIVATE_NAMES.some(n => name === n || name.endsWith('.' + n))) return true;
    let v4 = /^(\d{1,3})\.(\d{1,3})\.\d{1,3}\.\d{1,3}$/.exec(name);
    const mapped = /^::ffff:(?:([0-9a-f]{1,4}):([0-9a-f]{1,4})|(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}))$/.exec(name);
    if (mapped) v4 = mapped[3] ? /^(\d+)\.(\d+)/.exec(mapped[3]) : [null, parseInt(mapped[1], 16) >> 8, parseInt(mapped[1], 16) & 255];
    if (v4) {
      const [a, b] = [Number(v4[1]), Number(v4[2])];
      return a === 0 || a === 10 || a === 127 || a >= 224 || a === 169 && b === 254 || a === 172 && b >= 16 && b <= 31 ||
        a === 192 && b === 168 || a === 100 && b >= 64 && b <= 127;
    }
    return name.includes(':') && (name === '::' || name === '::1' || /^(?:f[cd]|fe[89ab])/.test(name));
  }
  const WEB = ['http', 'https', 'ws', 'wss'];
  // A query value that may leave: under a name the table keeps (Schema.query_values), never an address, a path or a key
  const queryValue = (key, value) => {
    const plain = Sanitize.unescaped(value);  // case kept for the key check; lowercase only to match the name
    return Schema.query_values.includes(Sanitize.decoded(key)) && !Sanitize.keyLike(value) && !/[/\\:@]/.test(plain);
  };
  // case kept: lowercase hides a mixed-case key
  // The only site part taken: a name (letters, digits, dots, dashes) or a bracketed IPv6 address, and a port; anything
  // else (a user or password, an escape, a name outside ASCII) reads differently in different parsers: not shown
  const HOST = /^(?:[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.?|\[[0-9A-Fa-f:.]+\])(?::[0-9]{1,5})?$/;
  const LINK = '[link]';  // an address that doesn't read one way only
  // Chrome's own parser (WHATWG URL) reads it the same: the same site, no user or password, nothing outside the page
  function readsTheSame(text, netloc) {
    let parsed;
    try { parsed = new URL(text, 'https://page.invalid/'); } catch (e) { return false; }
    if (parsed.username || parsed.password) return false;
    const host = netloc === undefined ? 'page.invalid' : netloc.replace(/:[0-9]+$/, '').toLowerCase().replace(/\.$/, '');
    return parsed.hostname.replace(/\.$/, '') === host || /^\[/.test(host) && parsed.hostname.startsWith('[');
  }

  // An address as the Machine sees it (machine/browser_control.py shown_url, the same rules, extension/tests/cdp-cases.json):
  // where it is, never the keys that open it. Absolute, scheme-relative (//host/...) and relative (/path, path) alike.
  // No user or password; of the query only the names, but a value the table keeps (a search's words, a page number) that
  // holds no address, path or key (a return address, ?next=%2Fr%2F..., never leaves), and a bare key goes; never a fragment.
  // A path part that looks like a key ends the address there, and so does any part after a share route (Schema.share_routes); a sign-in, reset, invite or
  // payment route shows only its site. Of any other scheme only its
  // name (data:, mailto:, javascript:), but about:blank and about:srcdoc; a blob: address by the one inside it.
  // Only an address that reads one way only: a web one as scheme://site, //site, /path or a relative path, its site a
  // plain name or IPv6 address, and read the same by Chrome's own parser; anything else is [link] (https:/user:pass@site).
  function shownUrl(url) {
    // as the WHATWG URL parser reads it first: tabs and newlines anywhere gone, controls and spaces trimmed, and \ as /
    const text = String(url === undefined || url === null ? '' : url).replace(/[\t\n\r]/g, '').replace(/^[\x00-\x20]+|[\x00-\x20]+$/g, '').replace(/\\/g, '/');
    const scheme = /^([A-Za-z][A-Za-z0-9+.-]*):/.exec(text);
    const name = scheme ? scheme[1].toLowerCase() : '';
    if (name === 'about') return /^about:(?:blank|srcdoc)$/i.test(text) ? text.toLowerCase() : 'about:';
    if (name === 'blob') return 'blob:' + shownUrl(text.slice(5));
    if (name && !WEB.includes(name)) return name + ':';
    if (name && !text.startsWith('//', name.length + 1)) return LINK;  // https:/site, https:site: a site to some, a path to others
    const [, netloc, rawPath = '', query = ''] =
      /^(?:[A-Za-z][A-Za-z0-9+.-]*:)?(?:\/\/([^/?#]*))?([^?#]*)(?:\?([^#]*))?(?:#([\s\S]*))?$/.exec(text);
    if (netloc !== undefined && !HOST.test(netloc) || !readsTheSame(text, netloc)) return LINK;
    const path = rawPath.replace(/\/{2,}/g, '/');  // /d//key reads as /d/key to many sites
    const site = (name ? name + ':' : '') + (netloc === undefined ? '' : '//' + netloc);
    if (Sanitize.sensitiveRoute(path)) return site + '/';  // a sign-in, reset, invite or payment page: its site only
    const segments = path.split('/');
    // a key, or any part after a share route (/s/, /d/: Schema.share_routes), whatever it is, empty too
    const cut = segments.findIndex((part, i) => Sanitize.keyLike(part) || i > 0 && Schema.share_routes.includes(Sanitize.decoded(segments[i - 1])));
    if (cut >= 0) return site + segments.slice(0, cut).join('/') + '/';  // a key in the path: up to it, nothing after
    const kept = query.split('&').filter(Boolean).map(p => {
      const at = p.indexOf('=');
      const key = at < 0 ? p : p.slice(0, at), value = at < 0 ? null : p.slice(at + 1);
      // every name, a flag (?edit) or not: a plain name, never a path or a key (?KEY= is a bare key too)
      if (!/^[\w.-]{1,40}$/.test(key) || Sanitize.keyLike(key)) return null;
      return value === null ? key : key + '=' + (queryValue(key, value) ? value : '');
    }).filter(p => p !== null).join('&');
    return site + path + (kept ? '?' + kept : '');  // never a fragment: it can hold a route with a key (#/share/...)
  }

  // An attribute's value as it may leave: an address one (Schema.url_attributes) without its keys, a list of them too
  function shownAttribute(name, value) {
    if (typeof value !== 'string') return '';
    name = name.toLowerCase();
    if (!Schema.url_attributes.includes(name)) return value;
    if (name === 'ping') return value.trim().split(/\s+/).map(shownUrl).join(' ');
    return shownUrl(value);
  }

  const has = (object, key) => Object.prototype.hasOwnProperty.call(object, key);
  const plain = value => !!value && typeof value === 'object' && !Array.isArray(value);
  // A value as its kind in the table (extension/cdp-schema.js) lets it leave, or undefined: never a field the table
  // doesn't name
  function shaped(kind, value) {
    if (value === undefined) return undefined;
    if (kind === 'keep') return value;
    if (kind === false) return false;
    if (Array.isArray(kind)) return Array.isArray(value) ? value.map(v => shaped(kind[0], v)).filter(v => v !== undefined) : undefined;
    if (plain(kind)) {
      if (!plain(value)) return undefined;
      const out = {};
      for (const key of Object.keys(kind)) {
        const v = has(value, key) ? shaped(kind[key], value[key]) : undefined;
        if (v !== undefined) out[key] = v;
      }
      return out;
    }
    if (typeof kind !== 'string') return undefined;
    if (kind[0] === '$') return has(Schema.defs, kind.slice(1)) ? shaped(Schema.defs[kind.slice(1)], value) : undefined;
    if (kind === 'url') return typeof value === 'string' ? shownUrl(value) : undefined;
    if (kind === 'text') return typeof value === 'string' ? value : undefined;  // page content (a title, a message): as it is
    if (kind === 'fragment') return typeof value === 'string' ? '' : undefined;  // never: it can hold a route with a key
    if (kind === 'headers' && Array.isArray(value)) {
      return value.filter(h => plain(h) && Schema.headers.includes(String(h.name).toLowerCase()) && typeof h.value === 'string')
        .map(h => ({name: h.name, value: h.value}));
    }
    if (kind === 'headers') {
      return plain(value) ? Object.fromEntries(Object.entries(value).filter(([n, v]) => Schema.headers.includes(n.toLowerCase()) && typeof v === 'string')) : undefined;
    }
    if (kind === 'attributes') {
      if (!Array.isArray(value)) return undefined;
      const out = [];
      for (let i = 0; i + 1 < value.length; i += 2) {
        if (typeof value[i] === 'string' && !Schema.dropped_attributes.includes(value[i].toLowerCase())) out.push(value[i], shownAttribute(value[i], value[i + 1]));  // srcset: never
      }
      return out;
    }
    if (kind === 'axproperties') {
      if (!Array.isArray(value)) return undefined;
      return value.filter(p => plain(p) && typeof p.name === 'string' && plain(p.value) && typeof p.value.type === 'string').map(p => {
        const v = p.value.value;
        const kept = v === null || ['string', 'number', 'boolean'].includes(typeof v) ? v : undefined;
        const shown = p.name === 'url' && typeof kept === 'string' ? shownUrl(kept) : kept;
        return {name: p.name, value: shown === undefined ? {type: p.value.type} : {type: p.value.type, value: shown}};
      });
    }
    return undefined;
  }

  // Only the commands in the table reach a tab, with only the params it names for them
  const allowed = method => typeof method === 'string' && has(Schema.commands, method);
  // each in its param_shapes shape (a plain value or a list of them without one); null: the command doesn't go
  const REFUSED = Symbol('refused');
  const empty = v => v == null || v === '' || Array.isArray(v) && !v.length || plain(v) && !Object.keys(v).length;
  function paramShaped(shape, value) {
    if (shape === 'any') return value;
    if (Array.isArray(shape)) {
      if (!Array.isArray(value)) return REFUSED;
      const items = value.map(v => paramShaped(shape[0], v));
      return items.includes(REFUSED) ? REFUSED : items;
    }
    if (plain(shape)) {
      if (!plain(value)) return REFUSED;
      const out = {};
      for (const [name, inner] of Object.entries(shape)) {
        if (!has(value, name)) continue;
        if (inner === 'refuse') { if (empty(value[name])) continue; return REFUSED; }  // a drag's files
        out[name] = paramShaped(inner, value[name]);
        if (out[name] === REFUSED) return REFUSED;
      }
      return out;
    }
    return value === null || ['string', 'number', 'boolean'].includes(typeof value) ? value : REFUSED;
  }
  function sentParams(method, given) {
    const params = plain(given) ? given : {};
    const names = has(Schema.params, method) ? Schema.params[method] : [];  // none for a command the table doesn't name
    const shapes = has(Schema.param_shapes, method) ? Schema.param_shapes[method] : {};
    const sent = {};
    for (const name of names.filter(n => has(params, n))) {
      const value = params[name];
      sent[name] = paramShaped(has(shapes, name) ? shapes[name] : Array.isArray(value) ? ['keep'] : 'keep', value);
      if (sent[name] === REFUSED) return null;
    }
    return input(method, sent);
  }
  // A key or mouse event as it reaches the tab (Schema.keys; machine/browser_control.py _input the same), or null: never
  // one that reads or fills the person's clipboard. A key event: only the editor commands keys.commands names, never a
  // keys.clipboard shortcut (Ctrl/Cmd+V, Shift+Insert, the Paste key), and no text with Ctrl or Meta. A mouse event:
  // never a keys.buttons button (a middle click pastes the selection on Linux).
  function input(method, sent) {
    const keys = Schema.keys;
    const whole = v => Number.isInteger(v);
    const modifiers = has(sent, 'modifiers') ? sent.modifiers : 0;
    if (['Input.dispatchKeyEvent', 'Input.dispatchMouseEvent', 'Input.dispatchDragEvent'].includes(method) && !whole(modifiers)) return null;
    if (method === 'Input.dispatchMouseEvent') {
      const buttons = has(sent, 'buttons') ? sent.buttons : 0;
      if (keys.buttons.includes(sent.button) || !whole(buttons) || buttons & 4) return null;
    }
    if (method !== 'Input.dispatchKeyEvent') return sent;
    const commands = has(sent, 'commands') ? sent.commands : [];
    if (!Array.isArray(commands) || commands.some(c => typeof c !== 'string' || !keys.commands.includes(c.toLowerCase()))) return null;
    const key = String(sent.key || '').toLowerCase(), code = sent.code, virtual = sent.windowsVirtualKeyCode;
    if (keys.clipboard.some(rule => (!rule.modifiers || modifiers & rule.modifiers) &&
      (rule.keys.includes(key) || rule.codes.includes(code) || rule.virtual.includes(virtual)))) return null;
    if (modifiers & 6) {  // Ctrl or Meta: a shortcut, never text
      const {text, unmodifiedText, ...rest} = sent;
      return rest;
    }
    return sent;
  }
  // A command's result as it leaves; an event's params, or null for an event that never does
  const result = (method, value) => shaped(Schema.commands[method], plain(value) ? value : {}) || {};
  const eventParams = (method, value) => has(Schema.events, method) ? shaped(Schema.events[method], plain(value) ? value : {}) || {} : null;

  // Pages the Machine may open: http and https, and a blank tab; on the person's own computer or network only when
  // they allowed private sites (privateOk)
  function webAddress(url, privateOk = false) {
    if (url === 'about:blank') return true;
    try {
      const parsed = new URL(url);
      return ['http:', 'https:'].includes(parsed.protocol) && (privateOk || !privateHost(parsed.hostname));
    } catch (e) { return false; }
  }

  // The Machine's control address: its upload host's (sync.js uploadHost: a hosted Machine's gate host, or a Machine of
  // the person's own), as wss
  function controlUrl(link) {
    if (!link || !/^https:\/\//.test(link.upload || '')) return null;
    return 'wss://' + link.upload.slice(8) + 'api/browser/control';
  }

  function create(env) {
    const {ext} = env;
    let socket = null;
    let pinger = null;
    let away = 0;  // no connecting before this (env.now ms)
    let using = false;
    let label = '';
    // tabId -> targetId, the tabs this opened and attached to: kept only while this worker runs (after Chrome stopped
    // it, a task starts again in new tabs: connect lets the old ones go)
    const own = new Map();
    const pending = new Set();  // tabs it made and is attaching to: not the Machine's yet, but watched as if they were
    const released = new Set();  // tabs the person took (moved out of its window or group): never acted on again
    const quarantined = new Set();  // tabs an answer from a private address came to: nothing of them leaves from then
    const network = new Set();  // tabs whose Network domain the Machine turned on (this keeps it on for the address check)
    // Each tab's frames and workers in processes of their own (auto-attach): their sessions are the extension's alone,
    // never the Machine's. covering: those still being set up (paused until then); nothing of the tab goes meanwhile
    const covering = new Map();  // tab id → session ids
    const framed = new Map();  // tab id → how many frame set ups began: an answer asked before one never goes
    const unframed = new Set();  // tabs Chrome gave no frame sessions: other sites' frames blocked there (FRAMES_RULE)
    const popups = new Set();  // tabs it didn't make in its window, or opened by its pages: blocked and closed (listen)
    // Its own window and group, kept only while this worker runs: after Chrome stopped it, a task starts in a new one
    // (connect closes what was left). Every tab in that window is one it made itself (expected) or closed at once.
    const home = {window: null, group: null};
    const expected = new Set();  // the address a tab it is making starts at (a one-time about:blank#…): how it knows its own
    let allowPrivate = false;
    // Prefer my Machine: it acts here only while the Machine says a borrow is active (grant: the owner pressed Try it in
    // my Chrome for one run), and closes its tabs when that ends. The click itself happens on the Machine: the extension
    // can't see it, so a paired Machine that lies could still claim one (STORE.md says so).
    let granted = false;
    let preferNow = 'computer';  // Private sites, as last read (settings): looked at without a wait (quarantine)
    let epoch = 0;  // one more at each Stop: an open still on its way when it came ends there
    let lease = 0;  // one more each time a borrow ends: a call or open of that borrow ends there
    let halted = false;  // Stop pressed, before storage says so
    let session = 0;  // one more at each close: a connect still on its way when it came opens nothing
    let connecting = false;
    let pairing = null;  // the last connect's link and liveness: Resume opens a new connection with it

    // Each its own key, so one change never writes back a stale copy of another
    const settings = async () => {
      const got = await env.storage.get(['controlPrefer', 'controlStopped', 'controlPlace', 'controlPrivate']);
      const place = got.controlPlace || {};
      allowPrivate = got.controlPrivate === true;
      preferNow = PREFER.includes(got.controlPrefer) ? got.controlPrefer : 'computer';
      return {prefer: PREFER.includes(got.controlPrefer) ? got.controlPrefer : 'computer', stopped: got.controlStopped === true,
        window: place.window || null, group: place.group || null, private: got.controlPrivate === true};
    };
    const send = message => { if (socket && socket.readyState === 1) socket.send(JSON.stringify(message)); };

    function indicate() {
      const now = own.size > 0;
      if (now === using) return;
      using = now;
      ext.action.setBadgeText({text: now ? 'ON' : ''});
      if (now) ext.action.setBadgeBackgroundColor({color: '#5b4bdb'});
      ext.action.setTitle({title: now ? GROUP : 'The Machine'});
    }

    async function info(tabId) {
      const tab = await ext.tabs.get(tabId);
      return {targetId: own.get(tabId), url: shownUrl(tab.url || tab.pendingUrl || 'about:blank'), title: tab.title || ''};
    }

    // Its own window (never focused) and group: made again when the person closed them. Each tab starts at a one-time
    // about:blank#… address (expected), so the window's tab watch (listen) tells it from one a page opened there.
    async function place(url, began) {
      let windowId = home.window;
      if (windowId !== null) {
        try { await ext.windows.get(windowId); } catch (e) { windowId = home.window = home.group = null; }
      }
      const marker = 'about:blank#tm-' + [...globalThis.crypto.getRandomValues(new Uint8Array(16))].map(b => b.toString(16).padStart(2, '0')).join('');
      expected.add(marker);
      let tab;
      try {
        if (windowId === null) {
          const made = await act(began, null, () => ext.windows.create({url: marker, focused: false, type: 'normal'}));
          windowId = home.window = made.id;
          home.group = null;
          tab = made.tabs[0];
        } else {
          tab = await act(began, null, () => ext.tabs.create({windowId, url: marker, active: false}));
        }
      } finally {
        expected.delete(marker);
      }
      pending.add(tab.id);
      try {
        let groupId = home.group;
        try {
          groupId = await act(began, null, () => ext.tabs.group(groupId !== null ? {groupId, tabIds: [tab.id]} : {createProperties: {windowId}, tabIds: [tab.id]}));
        } catch (e) {
          if (stopped(began)) throw e;
          groupId = await act(began, null, () => ext.tabs.group({createProperties: {windowId}, tabIds: [tab.id]}));
        }
        home.group = groupId;
        await act(began, null, () => ext.tabGroups.update(groupId, {title: GROUP, color: 'purple'}));
        if (released.has(tab.id)) throw new Error('No such tab');  // the person took it meanwhile
      } catch (error) {
        pending.delete(tab.id);
        if (!released.has(tab.id)) await undo(() => ext.tabs.remove(tab.id));  // never handed over: closed
        throw error;
      }
      await env.storage.set({controlPlace: {window: windowId, group: home.group}});  // for connect after a restart
      return tab;
    }

    // A call's moment (began): its Stop generation, its borrow generation and its connection. A call or output holds
    // only while all three are still the same: Stop, a borrow ending or another connection ends it.
    const moment = () => ({epoch, lease, ws: socket});
    const stopped = began => began.epoch !== epoch || halted || began.lease !== lease || began.ws !== socket;
    // Every browser call that changes something goes through act (tests/control.test.js checks): right before it, this
    // call's Stop generation still holds and the tab, when one is named, is still the Machine's. A wait before it
    // (a lookup, the rules) never lets a call through that Stop or a tab given back came in front of.
    // A tab named: it must be its own or being made, never one the person took, and still in its window and group as
    // Chrome has it now (not as this worker last heard): moved out, it is the person's for good.
    async function act(began, tabId, call) {
      if (stopped(began)) throw new Error('Stopped');
      if (tabId !== null) await held(tabId);
      if (stopped(began)) throw new Error('Stopped');
      if (!borrowedNow()) throw new Error('Not borrowed');
      if (tabId !== null && (released.has(tabId) || quarantined.has(tabId) || !(own.has(tabId) || pending.has(tabId)))) throw new Error('No such tab');
      return call();
    }
    async function held(tabId) {
      if (released.has(tabId) || quarantined.has(tabId) || !(own.has(tabId) || pending.has(tabId))) throw new Error('No such tab');
      let tab = null;
      try { tab = await ext.tabs.get(tabId); } catch (e) { tab = null; }
      if (!tab || tab.windowId !== home.window || (home.group !== null && own.has(tabId) && tab.groupId !== home.group)) {
        if (tab) await letGo(tabId, true);
        throw new Error('No such tab');
      }
    }
    // Giving back, whatever happened: detaching, ungrouping, closing a tab the Machine never got
    const undo = call => Promise.resolve().then(call).catch(() => undefined);

    // Attached and fenced before the tab loads anything: it stays at about:blank until Chrome confirmed the rules that
    // keep private addresses out (fence) and the address check is on (Network.enable). Stop at any point before that
    // leaves it to the person: checked again after every step, and an attach that lands after Stop is undone.
    async function attach(tabId, began) {
      await act(began, null, () => ext.debugger.attach({tabId}, '1.3'));
      try {
        if (stopped(began)) throw new Error('Stopped');
        const target = (await ext.debugger.getTargets()).find(t => t.tabId === tabId);
        if (stopped(began)) throw new Error('Stopped');
        if (!target) throw new Error('No target');
        // Still pending (no call or event of the Machine's reaches it) until Chrome confirmed the private-network rules
        // for it and its Network domain is on (the address check): only then is it the Machine's
        if (released.has(tabId) || !pending.has(tabId)) throw new Error('No such tab');  // the person took it meanwhile
        await fence(true);
        await act(began, tabId, () => ext.debugger.sendCommand({tabId}, 'Network.enable', {}));
        // Every page comes from the network, Private sites on or off: there its address is checked (watch) and the
        // clipboard rule reaches it, never from a site's own service worker or Chrome's cache, which would hand over a
        // page with no address to check and none of the extension's headers. Before its first load; neither is a
        // command the Machine may send (cdp-schema.js).
        await act(began, tabId, () => ext.debugger.sendCommand({tabId}, 'Network.setBypassServiceWorker', {bypass: true}));
        await act(began, tabId, () => ext.debugger.sendCommand({tabId}, 'Network.setCacheDisabled', {cacheDisabled: true}));
        // Its frames in processes of their own (another site's) and its workers: each one's own session, paused at its
        // start until the same checks are on there too (cover). Where Chrome can't, other sites' frames are blocked
        // in it with Private sites off (FRAMES_RULE)
        covering.set(tabId, new Set());
        try {
          await act(began, tabId, () => ext.debugger.sendCommand({tabId}, 'Target.setAutoAttach', {autoAttach: true, waitForDebuggerOnStart: true, flatten: true}));
        } catch (error) {
          if (stopped(began) || released.has(tabId) || !pending.has(tabId)) throw error;
          unframed.add(tabId);
          await fence(true);
        }
        if (stopped(began)) throw new Error('Stopped');
        if (released.has(tabId) || quarantined.has(tabId) || !pending.has(tabId)) throw new Error('No such tab');
        own.set(tabId, target.id);
        pending.delete(tabId);
      } catch (error) {
        own.delete(tabId);
        pending.delete(tabId);
        network.delete(tabId);
        covering.delete(tabId);
        unframed.delete(tabId);
        const detaching = undo(() => ext.debugger.detach({tabId}));
        await fence().catch(() => undefined);
        await detaching;
        throw error;
      }
      indicate();
    }

    // The person's own computer and network stay out of the Machine's tabs: Chrome blocks those addresses there (also
    // a redirect or a page's own request), and a tab whose public name led to such an address anyway is closed at its
    // first answer (watch). Chrome lets an extension block by address, not by what a name resolves to, so that first
    // request can reach the device (STORE.md says so). `strict`: an open waits for Chrome to confirm the rules, and
    // fails without them.
    async function fence(strict = false) {
      const dnr = ext.declarativeNetRequest;
      const allow = (await settings()).private;
      if (!dnr) {
        if (strict) throw new Error('Not here');
        return;
      }
      const tabIds = [...own.keys(), ...pending];
      const types = ['main_frame', 'sub_frame', 'stylesheet', 'script', 'image', 'font', 'object', 'xmlhttprequest', 'ping',
        'csp_report', 'media', 'websocket', 'webtransport', 'webbundle', 'other'];
      const rule = (id, condition) => ({id, priority: 1, action: {type: 'block'}, condition: {...condition, tabIds, resourceTypes: types}});  // (and the two below)
      const ids = [...PRIVATE_RULES, NAMES_RULE, SOCKETS_RULE, WORKERS_RULE, CLIPBOARD_RULE, FRAMES_RULE];
      const bare = tabIds.filter(t => unframed.has(t));
      const rules = !tabIds.length ? [] : [clipboardRule(tabIds), ...allow ? [] : [
        ...PRIVATE_FILTERS.map((regexFilter, i) => rule(PRIVATE_RULES[i], {regexFilter, isUrlFilterCaseSensitive: true})),
        rule(NAMES_RULE, {requestDomains: PRIVATE_NAMES}),
        socketsRule(tabIds),
        workersRule(tabIds),
        ...bare.length ? [framesRule(bare)] : [],
      ]];
      try {
        await dnr.updateSessionRules({removeRuleIds: ids, addRules: rules});
        if (!strict) return;
        const set = await dnr.getSessionRules();
        const covers = id => set.some(r => r.id === id && (id === FRAMES_RULE ? bare : tabIds).every(t => ((r.condition || {}).tabIds || []).includes(t)));
        if (!rules.every(r => covers(r.id))) throw new Error('Not here');
      } catch (error) {
        if (strict) throw new Error('Not here');
      }
    }

    // An event of one of its tabs: what of it may leave (the table), or null. A response from an address on the
    // person's own network closes that tab before anything of it reaches the Machine.
    // Synchronous up to the quarantine: from the event that showed the private address on, nothing of the tab leaves
    // (events, answers), before any wait; then it is closed, unless Private sites turned out to be on after all.
    // A web page whose answer has no address to check (a service worker's, Chrome's cache's or prefetch's) counts as
    // the person's own network too: with Private sites off nothing should come that way (attach), so it never leaves.
    function watch(tabId, method, params) {
      const response = method === 'Network.responseReceived' ? params.response : method === 'Network.requestWillBeSent' ? params.redirectResponse : null;
      const page = method === 'Network.responseReceived' ? params.type === 'Document' : method === 'Network.requestWillBeSent' && params.type === 'Document';
      const web = response && page && /^https?:/i.test(String(response.url || ''));
      const unchecked = web && (!response.remoteIPAddress || response.fromServiceWorker || response.fromDiskCache || response.fromPrefetchCache);
      // Fails closed, Private sites on or off: a web page whose clipboard policy (CLIPBOARD_RULE) can't be confirmed in
      // the answer as Chrome got it (one not from the network, or without it) closes its tab before anything of it leaves
      if (web && method === 'Network.responseReceived' && (unchecked || !clipboardOff(response.headers))) {
        quarantined.add(tabId);
        letGo(tabId).then(() => undo(() => ext.tabs.remove(tabId)), () => undefined);
        return null;
      }
      if (response && (unchecked || response.remoteIPAddress && privateHost(response.remoteIPAddress)) && !allowPrivate) {
        quarantined.add(tabId);
        settings().then(async state => {
          if (state.private) { quarantined.delete(tabId); return; }
          await letGo(tabId);
          await undo(() => ext.tabs.remove(tabId));
        }, () => undefined);
        return null;
      }
      if (quarantined.has(tabId)) return null;
      if (method.startsWith('Network.') && !network.has(tabId)) return null;
      return eventParams(method, params);
    }

    const OPS = {
      // Opened at about:blank, fenced and watched (attach), and only then sent to its address
      open: async ({url}, began) => {
        if (!webAddress(url, (await settings()).private)) throw new Error('Not here');
        if (stopped(began)) throw new Error('Stopped');
        const tab = await place('about:blank', began);
        try {
          await attach(tab.id, began);
          if (url !== 'about:blank') await act(began, tab.id, () => ext.tabs.update(tab.id, {url}));
          if (stopped(began)) throw new Error('Stopped');
        } catch (error) {
          await letGo(tab.id);
          if (!released.has(tab.id)) await undo(() => ext.tabs.remove(tab.id));  // one the person took stays theirs
          throw error;
        }
        const shown = await info(tab.id);
        await held(tab.id);
        if (stopped(began)) {  // made after Stop, the borrow's end or the connection's: closed, never handed over
          await letGo(tab.id);
          await undo(() => ext.tabs.remove(tab.id));
          throw new Error('Stopped');
        }
        return {tab: tab.id, info: shown};
      },
      close: async ({tab}, began) => { await mine(tab); await act(began, tab, () => ext.tabs.remove(tab)); return {}; },
      activate: async ({tab}, began) => { await mine(tab); await act(began, tab, () => ext.tabs.update(tab, {active: true})); return {}; },
      // Only the table's commands, with only its params (a world never reaches other sites' pages: its access flag
      // isn't one of them), and of the result only what the table names
      cdp: async ({tab, method, params}, began) => {
        if (!allowed(method)) throw new Error('Not here');
        await mine(tab);
        const sent = sentParams(method, params);
        if (!sent) throw new Error('Not here');
        if (method === 'Page.navigate' && !webAddress(sent.url, (await settings()).private)) throw new Error('Not here');
        // The Network domain stays on here (attach); the Machine's on and off only say whether its events go out
        if (method === 'Network.disable') { network.delete(tab); return {}; }
        if (method === 'Network.enable') network.add(tab);
        // (a request paused or let go, or the address check's switch, runs nothing in the page: no check, nor a wait
        // on a page whose load that request holds)
        await framesCovered(tab);
        if (!/^(Fetch|Network)\./.test(method)) await clipboardChecked(tab, began);
        const framesBefore = framed.get(tab) || 0;
        const got = await act(began, tab, () => ext.debugger.sendCommand({tabId: tab}, method, sent));
        await held(tab);  // still its own, where it was, and not quarantined meanwhile: only then the answer goes
        if (stopped(began)) throw new Error('Stopped');
        // a frame whose set up began while it ran (even one done by now): dropped, the Machine asks again
        if ((framed.get(tab) || 0) !== framesBefore) throw new Error('Busy');
        return result(method, got);
      },
    };

    // Before a command reaches a tab: its pages' clipboard policy as Chrome applies it, in the top frame and each frame
    // of a web page it can reach (each document once: by its loader). The top frame's must say off, or the tab closes
    // before the command goes (fails closed); so must every other one read. A frame of another site in its own process
    // can't be read from here, and needs no reading: a feature off in the top frame is off in every frame under it.
    // Nothing goes to or comes from a tab while a frame or worker of it is still being set up (cover)
    async function framesCovered(tab) {
      for (const until = Date.now() + CHECK_MS; (covering.get(tab) || new Set()).size;) {
        if (Date.now() > until) throw new Error('Busy');
        await new Promise(resolve => setTimeout(resolve, 20));
      }
    }

    // A frame or worker of one of its tabs Chrome attached (paused at its start): for a frame the address check and
    // the bypasses of the tab's own session (attach), and its frames in turn, then it runs. Its session stays the
    // extension's: none of its events or answers goes to the Machine. A frame it can't set up closes the tab.
    async function cover(began, tabId, {sessionId, targetInfo}) {
      const set = covering.get(tabId);
      if (!set || !sessionId) return;
      set.add(sessionId);
      framed.set(tabId, (framed.get(tabId) || 0) + 1);
      const send = (method, params) => act(began, tabId, () => ext.debugger.sendCommand({tabId, sessionId}, method, params));
      try {
        if ((targetInfo || {}).type === 'iframe') {
          await send('Network.enable', {});
          await send('Network.setBypassServiceWorker', {bypass: true});
          await send('Network.setCacheDisabled', {cacheDisabled: true});
          await send('Target.setAutoAttach', {autoAttach: true, waitForDebuggerOnStart: true, flatten: true});
        }
        await send('Runtime.runIfWaitingForDebugger', {});
      } catch (error) {
        if ((targetInfo || {}).type === 'iframe' && own.has(tabId)) {
          quarantined.add(tabId);
          await letGo(tabId);
          await undo(() => ext.tabs.remove(tabId));
        } else {
          await undo(() => ext.debugger.sendCommand({tabId, sessionId}, 'Runtime.runIfWaitingForDebugger', {}));
        }
      } finally {
        set.delete(sessionId);
      }
    }

    const checked = new Map();  // tab id → the loader ids of the documents read
    async function clipboardChecked(tab, began) {
      // each step answers within CHECK_MS, or the command doesn't go (a page busy loading: the Machine tries again)
      const send = (method, params) => {
        let timer;
        return Promise.race([act(began, tab, () => ext.debugger.sendCommand({tabId: tab}, method, params)),
          new Promise((resolve, reject) => { timer = setTimeout(() => reject(new Error('Busy')), CHECK_MS); })]).finally(() => clearTimeout(timer));
      };
      const tree = await send('Page.getFrameTree', {});
      const frames = [];
      (function walk(node, top) {
        if (!node || !node.frame) return;
        frames.push({frame: node.frame, top});
        for (const child of node.childFrames || []) walk(child, false);
      })(tree && tree.frameTree, true);
      if (!frames.length) throw new Error('Not here');
      const done = checked.get(tab) || new Set();
      for (const {frame, top} of frames) {
        if (!/^https?:/i.test(String(frame.url || '')) || done.has(frame.loaderId)) continue;  // a blank or data page: no site's grant
        let allows = 'unknown';
        try {
          const world = await send('Page.createIsolatedWorld', {frameId: frame.id, worldName: 'machine-policy'});
          const got = await send('Runtime.evaluate', {contextId: world.executionContextId, expression: POLICY_CHECK, returnByValue: true});
          allows = got && got.result && !got.exceptionDetails ? got.result.value : 'unknown';
        } catch (error) {
          if (error.message === 'Busy') throw error;
          if (!top) continue;
        }
        if (allows !== false) {
          quarantined.add(tab);
          await letGo(tab);
          await undo(() => ext.tabs.remove(tab));
          throw new Error('No such tab');
        }
        done.add(frame.loaderId);
      }
      checked.set(tab, done);
    }

    // Still the Machine's: opened by it, still in its window and group, on a web page. A tab the person moved out is
    // theirs again (letGo).
    async function mine(tab) {
      if (!own.has(tab)) throw new Error('No such tab');
      await held(tab);
      const state = await settings();
      const found = await ext.tabs.get(tab).catch(() => null);
      if (!found || !webAddress(found.url || found.pendingUrl || 'about:blank', state.private)) throw new Error('Not here');
    }

    // `taken`: the person took it (moved it out): theirs for good, never the Machine's again. Its page is the one the
    // Machine ran (a script it started may still be going, an answer still on its way): it closes, and its address
    // opens again in a new tab of theirs, where it was (with its window the Machine's: a window of its own)
    async function letGo(tabId, taken = false) {
      if (taken) released.add(tabId);
      // From now on what this tab shows is the person's: none of its pages from here is the Machine's (Sync.releaseMachine)
      if ((own.has(tabId) || pending.has(tabId)) && env.released) env.released(tabId, env.now());
      pending.delete(tabId);
      if (!own.has(tabId)) return;
      own.delete(tabId);
      network.delete(tabId);
      checked.delete(tabId);
      covering.delete(tabId);
      framed.delete(tabId);
      unframed.delete(tabId);
      const detaching = undo(() => ext.debugger.detach({tabId}));  // first: never behind the rules
      indicate();
      send({type: 'gone', tab: tabId});
      await fence();
      await detaching;
      if (taken) await handBack(tabId);
    }

    async function handBack(tabId) {
      const tab = await ext.tabs.get(tabId).catch(() => null);
      if (!tab) return;
      const url = tab.url || tab.pendingUrl || '';
      const address = webAddress(url, (await settings()).private) ? {url} : {};
      if (tab.windowId !== home.window) await undo(() => ext.tabs.create({windowId: tab.windowId, index: tab.index + 1, active: tab.active === true, ...address}));
      else await undo(() => ext.windows.create({focused: true, ...address}));
      await undo(() => ext.tabs.remove(tabId));
    }

    async function call(message) {
      const began = moment();
      try {
        const state = await settings();
        if (state.stopped || stopped(began)) throw new Error('Stopped');
        if (!borrowedNow()) throw new Error('Not borrowed');  // Prefer my Machine and no borrow active
        const op = Object.prototype.hasOwnProperty.call(OPS, message.op) ? OPS[message.op] : null;
        if (!op) throw new Error('Unknown');
        const result = await op(message.args || {}, began);
        if (stopped(began)) throw new Error('Stopped');
        if (!borrowedNow()) throw new Error('Not borrowed');  // the borrow ended meanwhile: nothing of it goes
        // an answer about a tab passes the same gate as its events (a frame set up meanwhile: dropped, the Machine asks again)
        const tabId = result && result.tab !== undefined ? result.tab : (message.args || {}).tab;
        if (tabId !== undefined && result && Object.keys(result).length && !mayTell(began, tabId)) {
          throw new Error(quarantined.has(tabId) || released.has(tabId) || !own.has(tabId) ? 'No such tab' : 'Busy');
        }
        send({type: 'reply', id: message.id, result});
      } catch (error) {
        if (began.ws !== socket) return;  // asked on a connection that ended: nothing goes on another one
        const said = began.epoch !== epoch || halted ? 'Stopped' : began.lease !== lease ? 'Not borrowed'
          : String((error && error.message) || error).slice(0, 300);  // anything after Stop is Stop's
        send({type: 'reply', id: message.id, error: said});
      }
    }

    async function hello() {
      const state = await settings();
      const tabs = [];
      for (const tabId of borrowedNow() ? own.keys() : []) {  // Prefer my Machine and no borrow: none of its tabs
        try { tabs.push({tab: tabId, info: await info(tabId)}); } catch (e) { own.delete(tabId); }
      }
      const agent = String(env.userAgent || '');
      const version = (agent.match(/Chrome\/[\d.]+/) || ['Chrome'])[0];
      send({type: 'hello', prefer: state.prefer, stopped: state.stopped, private: state.private, version: env.version, product: version,
        ua: agent, label, tabs});
    }

    // Opened when paired and not waiting after a bye; the worker's alarm calls this every minute
    // `live`: still this pairing (background.js: Disconnect and Withdraw end it at their click), asked again after
    // every wait and by every handler of the socket
    async function connect(link, live = () => true) {
      const url = controlUrl(link);
      if (!url || !link.control || !ext.debugger) return close();
      label = String(link.label || '');
      pairing = {link, live};
      if (socket || connecting || env.now() < away) return;
      const began = session;
      connecting = true;
      try {
        // Tabs still attached from before Chrome stopped the worker: closed, no page of the Machine's left running (a
        // task starts again in new ones, in a new window)
        const state = await settings();
        for (const target of await ext.debugger.getTargets()) {
          if (!target.attached || !target.tabId || own.has(target.tabId) || pending.has(target.tabId)) continue;
          const tab = await ext.tabs.get(target.tabId).catch(() => null);
          if (!tab || tab.windowId !== state.window || tab.groupId !== state.group) continue;
          await undo(() => ext.debugger.detach({tabId: target.tabId}));
          await undo(() => ext.tabs.remove(target.tabId));
        }
        await fence();
      } finally {
        connecting = false;
      }
      if (began !== session || socket || !live()) return;  // Disconnect came meanwhile, or another connect won
      const ws = new env.WebSocket(url, [PROTOCOL, link.control]);
      socket = ws;
      const current = () => {
        if (socket === ws && live()) return true;
        if (socket === ws) close();
        else ws.close();
        return false;
      };
      let missed = 0;
      // closed as if the socket had: its grant, the ping, every tab of the Machine's and what it asked (dropped)
      const lost = () => {
        if (socket !== ws) return;
        socket = null;
        setGrant(false);
        env.clearInterval(pinger);
        dropped();
        try { ws.close(); } catch (e) { /* already closing */ }
      };
      ws.onopen = () => {
        if (!current()) return;
        hello();
        pinger = env.setInterval(() => {
          if (socket !== ws) return;
          if (missed >= PONG_MISSES) return lost();  // silent: opened again at the next minute's alarm
          missed += 1;
          send({type: 'ping'});
        }, PING_SECONDS * 1000);
      };
      ws.onmessage = ({data}) => {
        if (!current()) return;
        let message;
        try { message = JSON.parse(data); } catch (e) { return; }
        missed = 0;  // the Machine is there
        if (message.type === 'call') call(message);
        else if (message.type === 'prefer' && PREFER.includes(message.prefer)) setPrefer(message.prefer);
        else if (message.type === 'grant') setGrant(message.active === true);
        else if (message.type === 'bye') away = env.now() + (AWAY_SECONDS[message.reason] || 60) * 1000;
      };
      ws.onclose = () => {
        if (socket !== ws) return;  // opened again at the next minute's alarm (background.js)
        lost();  // a grant belongs to that connection
      };
    }

    function close() {
      session += 1;
      const ws = socket;
      socket = null;
      setGrant(false);  // here, not only in the close handler (which then sees another socket): never on to a new pairing
      env.clearInterval(pinger);
      if (ws) ws.close();
      if (ws) dropped();
    }

    // The connection gone, however (the browser removed on the Machine, a drop, Disconnect): in every mode, every tab
    // of the Machine's closes and nothing it asked for goes on (a call's moment names its socket: stopped). A task
    // after a drop starts again in new tabs.
    function dropped() {
      lease += 1;
      release().catch(() => undefined);
    }

    // Stop, the debugging bar closed, Disconnect, Withdraw: every tab of the Machine's closed, no page of it left running
    // (a script it started, an action queued in a signed-in page). Detaching starts first, never behind the rules.
    async function release() {
      const tabs = [...own.keys(), ...pending];
      own.clear();
      pending.clear();
      network.clear();
      const detaching = Promise.all(tabs.map(tabId => undo(() => ext.debugger.detach({tabId})).then(() => undo(() => ext.tabs.remove(tabId)))));
      indicate();
      await fence();
      await detaching;
    }

    // Stop, or the "started debugging" bar closed: at once, and nothing attaches again until the person lets it
    // Before any wait: the borrow ends here and the Machine hears Stop (it ends every borrow of this connection), so a
    // Resume pressed while tabs still close never finds one left
    async function stop() {
      epoch += 1;
      halted = true;
      setGrant(false);
      send({type: 'state', prefer: preferNow, stopped: true, private: allowPrivate});
      const releasing = release();
      await env.storage.set({controlStopped: true});
      await releasing;
      send({type: 'state', ...await state()});
    }

    // Disconnect or Withdraw: the connection ends with the pairing
    async function end() {
      epoch += 1;  // an open on its way ends there too
      pairing = null;
      close();
      await release();
    }

    // A new connection, with no borrow: under Prefer my Machine the owner presses Try it in my Chrome again
    async function resume() {
      close();
      await env.storage.set({controlStopped: false});
      halted = false;
      if (pairing) await connect(pairing.link, pairing.live);
    }

    async function setPrefer(prefer) {
      if (!PREFER.includes(prefer)) return;
      await env.storage.set({controlPrefer: prefer});
      preferNow = prefer;
      if (prefer === 'machine' && !granted) await release();  // nothing borrowed: its tabs close
      send({type: 'state', ...await state()});
    }

    function setGrant(active) {
      const was = granted;
      granted = active;
      if (was && !active) lease += 1;  // every call and output of that borrow ends
      if (was && !active && preferNow === 'machine') release();  // the run ended, Stop, a revoke: its tabs close
    }
    const borrowedNow = () => preferNow !== 'machine' || granted;

    // Private sites (the settings): the Machine may open the person's own computer and network here too
    // Turned off: every tab of the Machine's closes, since a page already loaded from the person's own network could
    // still be read without a new request (nothing to check an address against).
    async function setPrivate(allow) {
      const was = (await settings()).private;
      await env.storage.set({controlPrivate: allow === true});
      allowPrivate = allow === true;
      if (was && !allowPrivate) {
        await Promise.all([...own.keys(), ...pending].map(async tabId => {
          quarantined.add(tabId);  // nothing of it leaves from now on
          await letGo(tabId);
          await undo(() => ext.tabs.remove(tabId));
        }));
      }
      await fence();
      send({type: 'state', ...await state()});
    }

    async function state() {
      const got = await settings();
      return {prefer: got.prefer, stopped: got.stopped, private: got.private};
    }

    // A tab that isn't the Machine's to have: its requests blocked by one rule (the only place that writes it), and closed
    function blockPopups() {
      const types = ['main_frame', 'sub_frame', 'stylesheet', 'script', 'image', 'font', 'object', 'xmlhttprequest', 'ping',
        'csp_report', 'media', 'websocket', 'webtransport', 'webbundle', 'other'];
      const dnr = ext.declarativeNetRequest;
      if (!dnr) return;
      undo(() => dnr.updateSessionRules({removeRuleIds: [POPUP_RULE], addRules: popups.size
        ? [{id: POPUP_RULE, priority: 2, action: {type: 'block'}, condition: {tabIds: [...popups], resourceTypes: types}}] : []}));
    }
    function shut(tabId) {
      if (popups.has(tabId)) return;
      popups.add(tabId);
      blockPopups();
      undo(() => ext.tabs.remove(tabId));
    }

    // The one gate for anything of a tab that goes to the Machine (an answer, an event, a screencast frame, a tab's new
    // address or title), checked right before it goes: only while it is its own, not taken, not quarantined, nothing
    // stopped, and no frame or worker of it still being set up (cover). What it stops is dropped, never kept for later
    const mayTell = (began, tabId) => !stopped(began) && borrowedNow() && own.has(tabId) && !released.has(tabId) && !quarantined.has(tabId) &&
      !(covering.get(tabId) || new Set()).size;

    // The browser's own events for the tabs this opened
    // Called again once its permissions are given (optional_permissions): each API's listeners once, Chrome's API
    // objects as they are now
    const heard = {};
    function listen() {
      // Its window holds only tabs it made: any other tab there (a popup, a link to a new tab, the person's own new tab)
      // is closed at once, opener or not. One a page of its own opened elsewhere (another window, a popup window) too:
      // by its opener, or by Chrome's own record of where a new tab came from (webNavigation's sourceTabId).
      if (!heard.tabs) {
        heard.tabs = true;
        ext.tabs.onCreated.addListener(tab => {
          if (home.window !== null && tab.windowId === home.window) {
            if (!expected.has(tab.pendingUrl || tab.url || '')) shut(tab.id);
            return;
          }
          if (tab.openerTabId !== undefined && (own.has(tab.openerTabId) || pending.has(tab.openerTabId))) shut(tab.id);
        });
        ext.tabs.onRemoved.addListener(tabId => {
          if (popups.delete(tabId)) blockPopups();
          pending.delete(tabId);
          quarantined.delete(tabId);
          if (!own.has(tabId)) return;
          own.delete(tabId);
          network.delete(tabId);
          fence();
          indicate();
          send({type: 'gone', tab: tabId});
        });
        ext.tabs.onUpdated.addListener(async (tabId, change) => {
          const began = moment();
          if (stopped(began) || !own.has(tabId)) return;
          if ('groupId' in change && home.group !== null && change.groupId !== home.group) { await letGo(tabId, true); return; }  // the person's
          // the same check as act(): its own, where it was, not quarantined, at the moment it goes
          if (change.url || change.title) info(tabId).then(async found => { await held(tabId); if (mayTell(began, tabId)) send({type: 'tab', tab: tabId, info: found}); }).catch(() => undefined);
        });
        ext.tabs.onAttached.addListener((tabId, moved) => {
          // moved to another window, also while it was being made: the person's, for good
          if ((own.has(tabId) || pending.has(tabId)) && moved.newWindowId !== home.window) letGo(tabId, true);
        });
      }
      if (ext.webNavigation && ext.webNavigation.onCreatedNavigationTarget && heard.navigation !== ext.webNavigation) {
        heard.navigation = ext.webNavigation;
        ext.webNavigation.onCreatedNavigationTarget.addListener(({sourceTabId, tabId}) => {
          if ((own.has(sourceTabId) || pending.has(sourceTabId)) && !own.has(tabId) && !pending.has(tabId)) shut(tabId);
        });
      }
      // Every address its tabs go to (their top frame), as a navigation starts (a redirect's first) and lands, and a
      // page's own address changes: told to the history side with the tab (env.visited, Sync.noteMachine), so the
      // Machine's browsing never goes as this person's history. Only while the tab is its own: one the person took is
      // theirs from then (letGo, env.released).
      if (ext.webNavigation && env.visited && heard.visits !== ext.webNavigation) {
        heard.visits = ext.webNavigation;
        const note = ({tabId, frameId, url, timeStamp}) => {
          if (frameId === 0 && (own.has(tabId) || pending.has(tabId))) env.visited(url, Number.isFinite(timeStamp) ? timeStamp : env.now(), tabId);
        };
        for (const name of ['onBeforeNavigate', 'onCommitted', 'onHistoryStateUpdated', 'onReferenceFragmentUpdated']) {
          if (ext.webNavigation[name]) ext.webNavigation[name].addListener(note);
        }
      }
      if (ext.debugger && heard.debugger !== ext.debugger) {
        heard.debugger = ext.debugger;
        ext.debugger.onEvent.addListener((source, method, params) => {
          const began = moment();
          if (!own.has(source.tabId) && !pending.has(source.tabId)) return;
          // A frame or worker in a process of its own: set up before it runs; its session's events stay here, watched
          // for the address check alone (watch closes the tab at a private address, as for the tab's own)
          if (method === 'Target.attachedToTarget') { cover(began, source.tabId, params || {}); return; }
          if (method === 'Target.detachedFromTarget') { (covering.get(source.tabId) || new Set()).delete((params || {}).sessionId); return; }
          if (source.sessionId) { watch(source.tabId, method, params || {}); return; }
          if (stopped(began) || !own.has(source.tabId)) return;
          const shown = watch(source.tabId, method, params || {});
          if (shown && mayTell(began, source.tabId)) send({type: 'event', tab: source.tabId, method, params: shown});
        });
        ext.debugger.onDetach.addListener((source, reason) => {
          if (!own.has(source.tabId) && !pending.has(source.tabId)) return;
          // The debugging bar closed, also while the tab was still being made: Stop, until the person resumes
          if (reason === 'canceled_by_user') { stop(); return; }
          if (!own.has(source.tabId)) return;
          if (env.released) env.released(source.tabId, env.now());  // left open, no longer its own
          own.delete(source.tabId);
          network.delete(source.tabId);
          fence();
          indicate();
          send({type: 'gone', tab: source.tabId});
        });
      }
    }

    const status = async () => ({...await state(), connected: !!(socket && socket.readyState === 1), using: own.size > 0});

    return {connect, close, end, stop, resume, setPrefer, setPrivate, state, status, listen, allowed, webAddress};
  }

  // What browsing needs from Chrome (manifest.json's permissions: the update from the history-only version asks the
  // person once to accept them)
  const PERMISSIONS = ['debugger', 'tabs', 'tabGroups', 'declarativeNetRequest', 'webNavigation'];
  // Browsing exists in this build (Firefox's manifest has none of it: history only)
  const browsable = manifest => [...(manifest.permissions || []), ...(manifest.optional_permissions || [])].includes('debugger');

  const api = {PERMISSIONS, browsable, create, controlUrl, allowed, webAddress, privateHost, shownUrl, shaped, result, eventParams, sentParams, PRIVATE_FILTERS, PRIVATE_NAMES, socketsRule, workersRule, clipboardRule, framesRule, PROTOCOL, PING_SECONDS, GROUP, PREFER};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.Control = api;
})(typeof self !== 'undefined' ? self : this);
