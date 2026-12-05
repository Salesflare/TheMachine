// Which Machine addresses The Machine's browser extensions take, in one place for both: Browser history (sync.js)
// and Tasks (tasks/). A hosted Machine's dashboard (HOSTED) or a Machine of the person's own on https (under
// themachine.computer only one label deep: ZONE).
(function (root) {
  'use strict';

  const HOSTED = /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.app\.themachine\.computer$/;
  // Under themachine.computer a deeper name is a tenant's or the cloud's: <name>.mcp.themachine.computer ends TLS on
  // that tenant's own Machine (docs/ai-connections.md, "Where it runs"), so only a hosted dashboard (HOSTED) is taken
  // there. A name right under it (my.themachine.computer) is a DNS record the cloud's operators make by hand (no
  // wildcard, no tenant makes one): a self-hosted Machine's, unless it is one the cloud serves itself (CLOUD_NAMES).
  const ZONE = 'themachine.computer';
  const CLOUD_NAMES = ['www', 'app', 'mcp', 'api', 'network', 'network2', 'relay', 'mail'];

  // The Machine's address the person typed (as mobile/www/machine-url.js reads one): a hosted Machine
  // (https://<name>.app.themachine.computer/) or their own https address on 443 or 8443, with its path (under
  // themachine.computer only one label deep and not the cloud's: ZONE). {url, origin, hosted} or null.
  function machineAddress(input) {
    let text = String(input || '').trim();
    if (!text) return null;
    if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(text)) text = 'https://' + text;
    let url;
    try { url = new URL(text); } catch (e) { return null; }
    if (url.protocol !== 'https:' || url.username || url.password || (url.port && url.port !== '8443')) return null;
    const host = url.hostname.toLowerCase();
    const labels = host.split('.');
    if (HOSTED.test(host)) return url.port ? null : {url: 'https://' + host + '/', origin: 'https://' + host, host, hosted: true};
    const zoned = host === ZONE || host.endsWith('.' + ZONE);
    if (zoned && (labels.length !== 3 || CLOUD_NAMES.includes(labels[0]))) return null;
    if (labels.length < 2 ||
        !labels.every(l => /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$/.test(l)) || !/^[a-z]{2,63}$/.test(labels[labels.length - 1])) return null;
    let path = url.pathname || '/';
    if (!path.endsWith('/')) path += '/';
    if (!/^\/(?:[A-Za-z0-9._~-]+\/)*$/.test(path)) return null;
    const origin = 'https://' + host + (url.port ? ':' + url.port : '');
    return {url: origin + path, origin, host, hosted: false};
  }

  const api = {machineAddress, HOSTED, ZONE};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.Address = api;
})(typeof self !== 'undefined' ? self : this);
