// What of a visited address may leave the browser, in one place for the service worker, the popup and the tests
// (extension/tests). The Machine checks the same rules again on its side (machine/sources/browser_history.py), and
// extension/tests/sanitize-cases.json holds the cases both must agree on.
//  - only http and https pages, never local ones (localhost, a LAN address, .local) or The Machine's own pages
//  - never an address with a user name or password in it; no #fragment, and no query string: only a search's own
//    words (q) and a few ids that name what was opened (a YouTube video), by an allow-list, each value checked
//  - the path up to its first part that looks like a token or a long random id (a reset, invite or share link's key)
//  - nothing from sign-in, password, bank and payment pages, nor an address that carries a token or a code; paths are
//    read decoded (%69nvite is invite)
//  - pages for paying, billing, invoices and checkout (ORIGIN_ROUTES) only as their site, with no title
//  - nothing from a site the person excluded (that domain and every subdomain)
(function (root) {
  'use strict';

  // Sites left out by default: password managers, sign-in pages, banks and payments. A domain covers its subdomains.
  const SENSITIVE_DOMAINS = [
    '1password.com', 'bitwarden.com', 'lastpass.com', 'dashlane.com', 'keepersecurity.com', 'nordpass.com',
    'pass.proton.me', 'account.proton.me', 'accounts.google.com', 'myaccount.google.com', 'passwords.google.com',
    'login.microsoftonline.com', 'login.live.com', 'account.live.com', 'account.microsoft.com', 'appleid.apple.com',
    'okta.com', 'auth0.com', 'onelogin.com', 'duosecurity.com', 'id.atlassian.com',
    'paypal.com', 'wise.com', 'revolut.com', 'n26.com', 'monzo.com', 'chase.com', 'wellsfargo.com', 'citi.com',
    'hsbc.com', 'barclays.co.uk', 'ing.com', 'ing.be', 'ing.nl', 'kbc.be', 'belfius.be', 'bnpparibasfortis.be',
    'rabobank.nl', 'abnamro.nl', 'americanexpress.com', 'capitalone.com', 'schwab.com', 'fidelity.com', 'coinbase.com',
  ];
  // A host whose first label is one of these is a sign-in page (login.example.com)
  const SIGNIN_LABELS = ['login', 'signin', 'auth', 'sso', 'oauth', 'idp', 'accounts', 'account', 'secure', 'passport', 'myaccount'];
  // A path with one of these parts is a sign-in, password or one-time link page
  const SENSITIVE_PATHS = ['login', 'logout', 'signin', 'sign-in', 'signout', 'sign-out', 'oauth', 'oauth2', 'authorize',
    'callback', 'reset', 'reset-password', 'password', 'passwords', 'verify', 'magic', 'magic-link', 'unsubscribe', '2fa', 'mfa', 'otp',
    'invite', 'invites', 'invitation', 'invitations', 'confirm', 'confirmation', 'activate', 'activation', 'auth', 'sso', 'saml',
    'token', 'tokens', 'recover', 'recovery', 'forgot', 'forgot-password'];
  // Query parameters that carry a credential: an address with one is left out whole
  const TOKEN_PARAMS = ['token', 'access_token', 'id_token', 'refresh_token', 'code', 'auth', 'key', 'apikey', 'api_key', 'password',
    'pass', 'pwd', 'session', 'sessionid', 'sid', 'jwt', 'oauth_token', 'oauth_verifier', 'magic', 'signature', 'sig', 'otp', 'ticket'];
  // Hosts that are never a person's browsing: The Machine's own pages
  const MACHINE_DOMAINS = ['themachine.computer'];
  const PRIVATE_SUFFIXES = ['localhost', 'local', 'internal', 'lan', 'home.arpa'];
  // Search pages: the engine's name, its hosts, its result paths and the parameters kept (the words first). Google
  // only, as the privacy policy says: another engine's results page is a visit, its words left out with the rest of its ?
  const ENGINES = [
    {name: 'Google', host: /^(?:www\.)?google\.(?:[a-z]{2,3}|co\.[a-z]{2}|com\.[a-z]{2})$/, paths: ['/search'],
      keep: {q: null, tbm: /^[a-z]{2,8}$/, udm: /^\d{1,3}$/}},
  ];
  // A path with one of these words is a page for paying or billing: its site only, no title
  const ORIGIN_ROUTES = ['pay', 'payment', 'payments', 'billing', 'invoice', 'invoices', 'checkout'];
  // Ids kept on pages where the address names what was opened, by host and path, each with the shape its value must have
  const KEEP_PARAMS = [
    {host: /^(?:www\.|m\.)?youtube\.com$/, path: '/watch', keep: {v: /^[A-Za-z0-9_-]{11}$/}},
    {host: /^news\.ycombinator\.com$/, path: '/item', keep: {id: /^\d{1,12}$/}},
  ];
  // A title that carries a one-time code never leaves (machine/sources/android.py ONE_TIME_CODE, the same words)
  const ONE_TIME_CODE = /verification code|security code|one.time (?:code|password)|\bOTP\b|verificatiecode/i;
  const TITLE_MAX = 300;
  const QUERY_MAX = 300;

  function underDomain(host, domain) {
    return host === domain || host.endsWith('.' + domain);
  }

  function isAddress(host) {
    return /^\d{1,3}(?:\.\d{1,3}){3}$/.test(host) || host.includes(':') || host.startsWith('[');
  }

  // A domain the person typed to leave out ("example.com", "https://www.example.com/x"): its host, or null
  function domainOf(text) {
    let value = String(text || '').trim().toLowerCase();
    if (!value) return null;
    if (!/^[a-z][a-z0-9+.-]*:\/\//.test(value)) value = 'https://' + value;
    let url;
    try { url = new URL(value); } catch (e) { return null; }
    const host = url.hostname.replace(/\.$/, '');
    if (!/^[a-z0-9.-]+$/.test(host) || !host.includes('.') || host.startsWith('.') || host.includes('..')) return null;
    return host.startsWith('www.') ? host.slice(4) : host;
  }

  // The first n characters (code points: a character outside the BMP is never cut in two)
  function cut(text, n) {
    return Array.from(String(text || '')).slice(0, n).join('');
  }

  // A path or parameter name as it reads, in lower case: for matching names. A key check takes unescaped's (lowercase
  // hides a mixed-case key)
  function decoded(part) {
    return unescaped(part).toLowerCase();
  }

  // A part as it reads, its case kept: percent-decoded (up to three times, only while every % is well formed and the
  // bytes are UTF-8) and NFKC-normalized
  function unescaped(part) {
    let text = String(part || '');
    for (let i = 0; i < 3 && text.includes('%'); i++) {
      if (!/^(?:[^%]|%[0-9A-Fa-f]{2})*$/.test(text)) break;
      try { text = decodeURIComponent(text); } catch (e) { break; }
    }
    return text.normalize('NFKC');
  }

  function encodeParams(pairs) {
    return pairs.map(([k, v]) => encodeURIComponent(k) + '=' + encodeURIComponent(v).replace(/%20/g, '+')).join('&');
  }

  // One visited address: {url, host, search: {engine, q} | null, titled}, or {drop: reason} when it never leaves the
  // browser. titled: whether its title may go (title).
  // options.exclusions: domains the person left out; options.machineHosts: the paired Machine's host; options.rules: an
  // earlier version of the key rules (machine/url_keys.py RULES; 1 gives a visit's deletion key, sync.js).
  function clean(raw, options) {
    const opts = options || {};
    const rules = opts.rules || RULES;
    let url;
    try { url = new URL(String(raw || '')); } catch (e) { return {drop: 'unreadable'}; }
    if (url.protocol !== 'http:' && url.protocol !== 'https:') return {drop: 'scheme'};
    if (url.username || url.password) return {drop: 'credentials'};
    const host = url.hostname.toLowerCase().replace(/\.$/, '');
    if (!host || !host.includes('.') || isAddress(host) || PRIVATE_SUFFIXES.some(s => underDomain(host, s))) return {drop: 'private'};
    if (MACHINE_DOMAINS.some(d => underDomain(host, d)) || (opts.machineHosts || []).some(h => h && host === h)) return {drop: 'machine'};
    if (SENSITIVE_DOMAINS.some(d => underDomain(host, d)) || SIGNIN_LABELS.includes(host.split('.')[0]) ||
        host.split('.').slice(0, -1).some(label => label.includes('bank'))) return {drop: 'sensitive'};
    if ((opts.exclusions || []).some(d => d && underDomain(host, d))) return {drop: 'excluded'};
    const parts = url.pathname.split('/').filter(Boolean).map(decoded);
    if (parts.some(p => SENSITIVE_PATHS.includes(p))) return {drop: 'sensitive'};
    const params = [...url.searchParams.entries()];
    if (params.some(([k]) => {
      const name = decoded(k);
      return TOKEN_PARAMS.includes(name) || name.endsWith('token') || name.endsWith('_key') || name.endsWith('password');
    })) return {drop: 'token'};
    const segments = url.pathname.split('/');
    const stop = segments.findIndex(p => keyLike(p, rules));
    const path = stop < 0 ? url.pathname : segments.slice(0, stop).join('/') || '/';
    const origin = url.protocol + '//' + host + (url.port ? ':' + url.port : '');
    const base = origin + path;
    const engine = stop < 0 && ENGINES.find(e => e.host.test(host) && e.paths.includes(url.pathname));
    if (engine) {
      // trimmed after the cut too: cleaned again, an address gives itself (a removal's key is the visit's)
      const q = cut(String(url.searchParams.get('q') || '').split(/\s+/).filter(Boolean).join(' '), QUERY_MAX).replace(/ +$/, '');
      if (!q) return {drop: 'empty_search'};
      if (q.split(' ').some(w => keyLike(w, rules))) return {drop: 'token'};  // a key or code pasted into the search box
      return {url: base + '?' + encodeParams(allowed(url, engine.keep, q)), host, search: {engine: engine.name, q}, titled: false};
    }
    if (parts.some(p => p.split(/[^\p{L}\p{N}]+/u).some(w => ORIGIN_ROUTES.includes(w)))) return {url: origin + '/', host, search: null, titled: false};
    const rule = stop < 0 && KEEP_PARAMS.find(r => r.host.test(host) && r.path === url.pathname);
    const kept = rule ? allowed(url, rule.keep) : [];
    return {url: base + (kept.length ? '?' + encodeParams(kept) : ''), host, search: null, titled: true};
  }

  // The allow-listed parameters an address keeps, in the list's order, each only with a value of its own shape (q: the
  // search's words, given)
  function allowed(url, keep, q) {
    return Object.keys(keep).map(k => [k, k === 'q' ? q : url.searchParams.get(k)])
      .filter(([k, v]) => v && (k === 'q' || keep[k].test(v)));
  }

  // A path part or a word that looks like a key, not a name: a long random or base64-like run, a long number, a UUID or
  // a JWT. A reset, invite or share link carries one; a slug of words never does.
  // A path part, a parameter's name or value, or a search word that is a key, as written or as it reads (decoded again
  // and again up to unescaped's limit, its case kept: %2D or %252D for a key's -). Every key check goes through it
  // (machine/url_keys.py key_like, the same test)
  function keyLike(part, rules) {
    const r = rules || RULES;
    return tokenLike(part, r) || r >= 2 && tokenLike(unescaped(part), r);
  }

  // The key rules' version (machine/url_keys.py RULES): 2 added the base64url run check and the unescaped reading
  const RULES = 2;

  function tokenLike(part, rules) {
    const text = String(part || '');
    if (!text) return false;
    if (/^eyJ/.test(text) || /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(text)) return true;
    if (text.length >= 16 && /[=+]|%2B|%3D|%2F/i.test(text)) return true;
    if ((rules || RULES) >= 2 && text.split(/[^A-Za-z0-9_-]+/).some(opaque)) return true;  // each base64url run, as in a key.pdf
    return text.split(/[-_.~]/).some(p => p.length >= 32 || (p.length >= 16 && /\d/.test(p) && /[A-Za-z]/.test(p)) ||
      (p.length >= 12 && /^\d+$/.test(p)) || (p.length >= 12 && /^[0-9a-f]+$/i.test(p) && /\d/.test(p) && /[a-f]/i.test(p)) ||
      (p.length >= 20 && /[a-z]/.test(p) && /[A-Z]/.test(p.slice(1))));
  }

  // A base64url key whole (each run of base64url characters in a part), before it is split into words: its - and _ are of its alphabet. 16 or more of A-Z a-z 0-9
  // - _, with a - or _, and at least 4 changes of kind inside a word (lower to upper, letter to digit and back; upper
  // to lower only after two capitals, not a word's capital): a slug (how-to-pick-a-lamp, iphone-15-pro-max,
  // How-To-Pick-A-Lamp) has few or none
  function opaque(text) {
    if (text.length < 16 || !/^[A-Za-z0-9_-]+$/.test(text) || !/[-_]/.test(text)) return false;
    const kind = c => /[A-Z]/.test(c) ? 'u' : /[a-z]/.test(c) ? 'l' : /[0-9]/.test(c) ? 'd' : '';
    let changes = 0;
    for (let i = 1; i < text.length; i++) {
      const a = kind(text[i - 1]), b = kind(text[i]);
      if (a && b && a !== b && !(a === 'u' && b === 'l' && (i < 2 || kind(text[i - 2]) !== 'u'))) changes++;
    }
    return changes >= 4;
  }

  // A page's title as it may leave: its words, at most TITLE_MAX characters; none when it carries a one-time code, or
  // when its address said so (cleaned: clean's answer, titled false: a search, a payment page)
  function title(text, cleaned) {
    if (cleaned && cleaned.titled === false) return '';
    const words = String(text || '').split(/\s+/).filter(Boolean).join(' ');
    return ONE_TIME_CODE.test(words) ? '' : cut(words, TITLE_MAX);
  }

  // A sign-in, reset, invite or payment route (machine/url_keys.py sensitive_route): browsing shows only its site
  function sensitiveRoute(pathname) {
    const parts = String(pathname || '').split('/').filter(Boolean).map(decoded);
    return parts.some(p => SENSITIVE_PATHS.includes(p) || p.split(/[^\p{L}\p{N}]+/u).some(w => ORIGIN_ROUTES.includes(w)));
  }

  const api = {clean, RULES, title, cut, decoded, unescaped, keyLike, tokenLike, sensitiveRoute, domainOf, underDomain, SENSITIVE_DOMAINS, TITLE_MAX};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.Sanitize = api;
})(typeof self !== 'undefined' ? self : this);
