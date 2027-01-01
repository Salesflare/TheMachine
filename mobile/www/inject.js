// Run by the app's native side in the owner's Machine page after it loads, as `(<this file>)(payload)`. One copy for
// iOS and Android. It only uses what the dashboard already offers a signed-in owner:
//  - push: hands the phone's push token to the Machine (action app_push_register), which registers it with the
//    account's push relay. The Machine then asks the relay for content-free wakeups ("New to-do"); the text a
//    notification opens is fetched from the Machine, never carried by the push. With device.fetch (Android) the app
//    shows the notification itself, with the to-do's line it asks the Machine for (MachinePushService).
//    Once a week per token is enough (kept in this page's own storage on the Machine's address).
//  - share: what was shared to the app (text, links, files) opens the dashboard's New to-do, filled in, for the
//    owner to check and add (window.machineShare). A dashboard from before that only gets the text, as a new to-do.
//  - tag: a tapped notification's to-do opens in the list, in view and highlighted (#card=<id>&or=chat: its chat only
//    when it isn't there), never its chat; with card (Open draft) without that fallback, where the draft shows in
//    full. A tag that is no to-do (the morning, a Fleet question) goes as #chat=<tag>, which the dashboard sends to
//    its own view (pushRoute). listen: the same for taps while this page is open (iOS).
//  - files: a download (a link with `download`, an export) goes to the app (MachineFiles on Android, machineFiles on
//    iOS, both only there on the Machine's own address), which saves it on the phone. A WebView has no downloads.
//    A file linked in a new tab (a to-do's files) goes the same way, for the phone to open in an app. A file the page
//    made goes to the phone's share sheet (window.__machineShareFile; a WebView has no Web Share).
//  The phone's id from app_push_register is kept with the token, so Settings can tell this phone's notifications.
//  - phone: window.machinePhone, the phone's own questions (the microphone, notifications) and its settings page; on
//    Android also notification access, with the phone's token from the Machine (mobile/README.md, Notifications).
// payload: {base, device: {platform, sandbox, label, fetch?}, push?: {platform, token, sandbox, label, fetch?},
//           share?: {text, files: [{name, type, data(base64)}]}, tag?, card?, listen?}
// Returns a promise of {push: 'registered'|'failed'|undefined, share: 'opened'|'added'|'failed'|undefined}.
(async function machineInject(payload) {
  'use strict';
  const out = {};
  const base = String(payload && payload.base || '');
  if (!base || !location.href.startsWith(base)) return out;  // only the Machine the app was set up with
  const api = path => new URL(path, base).href;
  let csrf = null;
  const session = async () => {
    if (csrf) return csrf;
    const r = await fetch(api('api/session'), {credentials: 'same-origin', cache: 'no-store'});
    if (!r.ok) throw new Error('session ' + r.status);
    csrf = (await r.json()).csrf;
    return csrf;
  };
  const action = async (name, args) => {
    const r = await fetch(api('api/action'), {method: 'POST', credentials: 'same-origin',
      headers: {'Content-Type': 'application/json', 'X-CSRF-Token': await session()},
      body: JSON.stringify({action: name, args})});
    if (!r.ok) throw new Error(name + ' ' + r.status);
    return r.json();
  };

  const tapped = (tag, draft) => typeof tag !== 'string' || !/^[A-Za-z0-9_-]{1,64}$/.test(tag) ? ''
    : /^[a-f0-9]{16}$/.test(tag) ? 'card=' + tag + (draft ? '' : '&or=chat') : 'chat=' + tag;

  if (payload.listen && !window.__machineListen) {
    window.__machineListen = true;
    const push = window.Capacitor && window.Capacitor.Plugins && window.Capacitor.Plugins.PushNotifications;
    if (push && push.addListener) {
      push.addListener('pushNotificationActionPerformed', event => {
        const tag = event && event.notification && event.notification.data && event.notification.data.tag;
        location.hash = tapped(tag, event.actionId === 'draft');
      });
    }
  }

  // close: the Machine's browser opened on its own (a dashboard from before its in-app Browser pane, a link straight
  // to it) fills the whole app with the stream. A floating X over it, top right, goes back to the dashboard.
  const here = new URL(location.href).pathname.slice(new URL(base).pathname.length - 1);
  if (/^\/browser(?:\/|$)/.test(here) && typeof document !== 'undefined' && !document.getElementById('machine-close')) {
    const x = document.createElement('button');
    x.id = 'machine-close';
    x.type = 'button';
    x.setAttribute('aria-label', 'Close the browser');
    x.textContent = '×';
    x.style.cssText = 'position:fixed;z-index:2147483647;top:calc(env(safe-area-inset-top) + 8px);right:calc(env(safe-area-inset-right) + 8px);' +
      'width:44px;height:44px;margin:0;padding:0;border:0;border-radius:50%;background:rgba(20,20,20,.72);color:#fff;' +
      'font:300 30px/44px system-ui,sans-serif;text-align:center;cursor:pointer;box-shadow:0 1px 6px rgba(0,0,0,.35);-webkit-tap-highlight-color:transparent';
    x.addEventListener('click', () => {
      if (history.length > 1 && document.referrer.startsWith(base)) history.back();
      else location.replace(base);
    });
    (document.body || document.documentElement).appendChild(x);
  }

  if (tapped(payload.tag)) location.hash = tapped(payload.tag, payload.card === true);

  const KEY = 'machine-app-push', WEEK = 7 * 24 * 3600 * 1000;
  let last = null;
  try { last = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { last = null; }
  // An app that now shows the notification itself (fetch) registers again at once, for the push to leave it to the app
  const fresh = last && last.token === (payload.push && payload.push.token) && Date.now() - last.at < WEEK && 'id' in last &&
    !!last.fetch === !!(payload.push && payload.push.fetch);
  const register = async (device, token) => {
    const fetch = !!device.fetch;
    const done = await action('app_push_register', {platform: device.platform, token,
      sandbox: !!device.sandbox, label: String(device.label || '').slice(0, 60), fetch});
    const id = done && done.registered && typeof done.id === 'string' ? done.id : null;
    try { localStorage.setItem(KEY, JSON.stringify({token, at: Date.now(), id, fetch})); } catch (e) { /* next time */ }
  };
  // phone: the phone's own questions (the microphone, notifications). The phone asks them itself; once it won't ask
  // again, the dashboard shows Open settings, the app's own page in the phone's settings (window.machinePhone). The
  // app's MachinePhone (Android) or machinePhone (iOS) is only there on the Machine's own address.
  const android = window.MachinePhone, ios = window.webkit && window.webkit.messageHandlers && window.webkit.messageHandlers.machinePhone;
  if ((android || ios) && !window.machinePhone) {
    const waiting = new Map();
    let next = 0;
    if (android) android.onmessage = e => {
      let r = null;
      try { r = JSON.parse(e.data); } catch (err) { return; }
      const done = r && waiting.get(r.id);
      if (done) { waiting.delete(r.id); done(r); }
    };
    // {state: 'granted'|'prompt'|'blocked'|'on'|'off'|'ok', token?}
    const ask = (what, more) => ios ? ios.postMessage({ask: what}) : new Promise(resolve => {
      const id = String(++next);
      waiting.set(id, resolve);
      android.postMessage(JSON.stringify({...more, id, ask: what}));
    });
    window.machinePhone = {
      signIn: true,  // the app hears OpenAI's page come back (SignInAnswer) and says so: `machinesignin`
      googleSignIn: true,  // and Google's, in a setup with the owner's own Google app: `machinegoogle`
      state: async kind => (await ask(kind === 'mic' ? 'mic' : 'push')).state,  // 'granted', 'prompt' or 'blocked'
      settings: () => ask('settings'),
      // Notifications on for this phone: the phone's question, then its token to the Machine. 'on', 'blocked' or 'off'
      pushOn: async () => {
        const r = await ask('pushOn');
        if (r.state !== 'on' || !r.token || !payload.device) return r.state === 'blocked' ? 'blocked' : 'off';
        await register(payload.device, r.token);
        return 'on';
      },
    };
    // Android: the Tailscale app itself, for the dashboard's offline bar (Open Tailscale). {state: 'ok'|'off'}; iOS
    // can't open another app by name, so the dashboard links to its App Store page there.
    if (android) window.machinePhone.tailscale = () => ask('tailscale');
    // Android: whether The Machine is the phone's digital assistant app, or Android's page to pick it (show).
    // {state: 'on'|'off'|'none'}, none: this phone has no such setting
    if (android) window.machinePhone.assistant = show => ask('assistant', {show: !!show});
    // Android: a text said by the phone's own voice, as this WebView has none (the morning story's Listen). canSay: whether the phone has
    // a voice for that language that works on the phone itself; say answers once it is said or stopped.
    if (android) {
      window.machinePhone.canSay = async lang => (await ask('canSay', {lang})).state === 'on';
      window.machinePhone.say = (text, lang) => ask('say', {text, lang});
      window.machinePhone.sayStop = () => ask('sayStop');
    }
    // Android: the page may show the camera inside the app (dashboard/shell-attach.js)
    if (android) window.machinePhone.camera = true;
    // Android: the WebView's microphone or camera request names no frame, so this main frame says first (MachinePhone reaches
    // the app from the main frame only) and the app lets just the next request through (MicGate).
    const media = window.navigator && window.navigator.mediaDevices;
    if (android && media && typeof media.getUserMedia === 'function') {
      const open = media.getUserMedia.bind(media);
      media.getUserMedia = async constraints => {
        if (constraints && constraints.audio && !constraints.video) await ask('micIntent');
        if (constraints && constraints.video && !constraints.audio) await ask('cameraIntent');
        return open(constraints);
      };
    }
    // Android: the phone's notifications for the Machine (the app's NotificationReader; machine/sources/phone_app.py).
    // The app shows its own screen, then Android's notification access. Once allowed, this page asks the Machine for
    // the phone's token with its own sign-in and hands it to the app. {state: 'on'|'off'}. Each load does the same
    // quietly when access is allowed but the phone has no token yet; a phone removed on the Machine waits for a tap.
    // The phone's calls are their own connection, from their own page (the app's CallLogReader): the app's own screen,
    // then Android's call log question, then the same token as notifications. {state: 'on'|'off'|'blocked'}: blocked
    // once Android won't ask again (only its settings change it). callState and noteState: 'on' or 'off', each from the
    // phone itself and asking nothing. A phone set up for its calls alone registers with notes false, so the Machine
    // shows its notifications as off from the start.
    if (android) {
      window.machinePhone.recordMeeting = () => ask('recordMeeting'); // opens the consent screen only
      // One register at a time: the load's own ask and the page's (noteState, a tap) arriving together share it, so no
      // second phone row is left behind
      let registering = null, device = null;  // this phone's id on the Machine, for Sign out
      const state = r => ({state: r && (r.state === 'on' || r.state === 'blocked') ? r.state : 'off'});
      const token = (r, notes = true) => {
        if (r && typeof r.replaces === 'string') device = r.replaces;
        if (!r || r.state !== 'token') return Promise.resolve(state(r));
        return registering || (registering = register(r, notes).finally(() => { registering = null; }));
      };
      // A hosted Machine's slug host, from the cloud with this page's sign-in (GET /_machine/upload-host): the phone's
      // uploads go only there, never to the name, which can pass to someone else. null for a Machine of the owner's own.
      const uploadHost = async () => {
        try {
          const r = await fetch(api('_machine/upload-host'), {credentials: 'same-origin', cache: 'no-store', redirect: 'error'});
          const host = r.ok ? (await r.json()).host : null;
          return typeof host === 'string' ? host : null;
        } catch (e) { return null; }
      };
      // The slug is asked before and after the register, and goes to the app only when both agree: the token was made
      // by that Machine, so the phone is bound to it with nothing sent anywhere to prove it. The app keeps a hosted
      // Machine's token only with its slug; one it didn't keep is taken back on the Machine. The phone's earlier token
      // stays good until the app kept the new one, then ends as replaced (what it sent that wasn't read yet stays).
      const register = async (r, notes) => {
        try {
          const earlier = typeof r.replaces === 'string' ? r.replaces : null;
          const before = await uploadHost();
          const got = await action('phone_notifications_register', {label: String(payload.device && payload.device.label || '').slice(0, 60),
            replaces: null, notes});
          if (!got || typeof got.token !== 'string' || typeof got.id !== 'string') return {state: 'off'};
          const after = await uploadHost();
          const kept = state(await ask('notesToken', {token: got.token, device: got.id, host: before && before === after ? before : null}));
          if (kept.state !== 'on') {
            await action('phone_notifications_remove', {id: got.id}).catch(() => {});
            return kept;
          }
          device = got.id;
          if (earlier && earlier !== got.id) await action('phone_notifications_remove', {id: earlier, replaced: true}).catch(() => {});
          return kept;
        } catch (e) { return {state: 'off'}; }
      };
      window.machinePhone.notificationAccess = async () => token(await ask('notes', {show: true}));
      window.machinePhone.callAccess = async () => token(await ask('calls', {show: true}), false);
      window.machinePhone.callState = async () => (await ask('calls')).state === 'on' ? 'on' : 'off';
      window.machinePhone.noteState = async () => (await token(await ask('notes'))).state === 'on' ? 'on' : 'off';
      ask('notes').then(token).catch(() => {});
      // Sign out in the app: the phone's pairing goes with it (its token, slug and the owner's yes), so whoever signs in
      // next at this address sets the phone up afresh. One path: this hook comes first (the window, before the
      // dashboard's own on the document), holds the sign-out until the app said its pairing is gone, then submits the
      // form again for the dashboard's own hook, which wipes this device's cache and signs out. An app that doesn't
      // answer in 5 s: the phone is removed on the Machine instead, so its token is no good anywhere. Only in the app:
      // Sign out in a computer's browser leaves the phones alone. Set before this script waits on the network.
      const wait = ms => new Promise(resolve => setTimeout(resolve, ms, false));
      const signOut = async () => {
        const unlinked = await Promise.race([ask('signedOut').then(r => !!r && r.state === 'ok', () => false), wait(5000)]);
        if (!unlinked && device) await Promise.race([action('phone_notifications_remove', {id: device}).catch(() => {}), wait(5000)]);
      };
      if (typeof window.addEventListener === 'function') window.addEventListener('submit', e => {
        const f = e.target;
        if (!f || !f.matches || !f.matches('form[action$="/_machine/logout"]') || f.__machineOut === 'done') return;
        e.preventDefault();
        e.stopImmediatePropagation();  // never the dashboard's own sign-out alongside, nor a second one meanwhile
        if (f.__machineOut) return;
        f.__machineOut = 'going';
        signOut().finally(() => {
          f.__machineOut = 'done';
          if (typeof f.requestSubmit === 'function') f.requestSubmit();
          else (window.HTMLFormElement ? window.HTMLFormElement.prototype.submit : f.submit).call(f);
        });
      }, true);
    }
    try { window.dispatchEvent(new Event('machinephone')); } catch (e) { /* a page that doesn't listen */ }  // Settings shows it
  }

  if (payload.push && payload.push.token && !fresh) {
    try { await register(payload.push, payload.push.token); out.push = 'registered'; } catch (e) { out.push = 'failed'; }
  }

  const native = window.MachineFiles || (window.webkit && window.webkit.messageHandlers && window.webkit.messageHandlers.machineFiles);
  if (native && !window.__machineFiles) {
    const origin = new URL(base).origin, LIMIT = 25 * 1024 * 1024;
    const ours = href => { try { const u = new URL(href, location.href); return u.origin === origin && /^(?:https|blob):$/.test(u.protocol); } catch (e) { return false; } };
    const said = () => { try { if (typeof window.toast === 'function') window.toast(typeof window.t === 'function' ? window.t('That file couldn’t be read.') : 'That file couldn’t be read.', true); } catch (e) { /* no toast */ } };
    // A file to the app. open: the phone shows it in an app; share: the phone's share sheet; else saved on the phone
    const post = async (blob, name, how) => {
      if (blob.size > LIMIT) return false;
      const data = await new Promise((resolve, reject) => {
        const f = new FileReader();
        f.onload = () => resolve(String(f.result).replace(/^data:[^,]*,/, ''));
        f.onerror = reject;
        f.readAsDataURL(blob);
      });
      native.postMessage(JSON.stringify({name: String(name || 'file').slice(0, 200), type: blob.type || '', data, open: how === 'open', share: how === 'share'}));
      return true;
    };
    const give = async (href, name, open) => {
      try {
        const r = await fetch(href, {credentials: 'same-origin'});
        if (!r.ok) { said(); return; }
        const sent = /filename\*?=(?:UTF-8'')?"?([^";]+)"?/i.exec(r.headers.get('Content-Disposition') || '');
        if (sent && (open || !name)) { try { name = decodeURIComponent(sent[1]); } catch (e) { name = sent[1]; } }
        if (!await post(await r.blob(), name, open ? 'open' : 'save')) said();
      } catch (e) { said(); }
    };
    window.__machineFiles = (href, name) => { if (ours(href)) give(href, name); };
    // A file the page made (a milestone's image) to the phone's share sheet, where a WebView has no Web Share.
    // Resolves true once the app has it; the page says so itself when it doesn't.
    window.__machineShareFile = async (blob, name) => { try { return await post(blob, name, 'share'); } catch (e) { return false; } };
    const take = a => {
      if (!a || !a.hasAttribute('download') || !ours(a.href)) return false;
      give(a.href, a.getAttribute('download') || decodeURIComponent(new URL(a.href).pathname.split('/').pop() || '') || 'file');
      return true;
    };
    // A file the dashboard links to in a new tab (a to-do's files, a chat's pictures): a WebView has no tabs, and
    // in place it would leave the dashboard; the phone opens it in an app instead
    const fileLink = a => { try { const u = new URL(a.href); return a.target === '_blank' && u.origin === origin && u.pathname.indexOf('/api/') >= 0; } catch (e) { return false; } };
    const linkName = a => { try { const u = new URL(a.href); return u.searchParams.get('name') || (u.searchParams.get('path') || '').split('/').pop() || (a.title || a.textContent || '').trim(); } catch (e) { return ''; } };
    document.addEventListener('click', e => {
      const a = e.target && e.target.closest && e.target.closest('a[href]');
      if (!a || e.defaultPrevented) return;
      if (take(a)) e.preventDefault();
      else if (fileLink(a)) { e.preventDefault(); give(a.href, linkName(a), true); }
    }, true);
    const click = HTMLAnchorElement.prototype.click;  // an export clicks a link that isn't on the page
    HTMLAnchorElement.prototype.click = function () { if (!this.isConnected && take(this)) return; return click.call(this); };
  }

  if (payload.share) {
    const share = payload.share;
    const files = (share.files || []).map(f => {
      const bytes = Uint8Array.from(atob(f.data), c => c.charCodeAt(0));
      return new File([bytes], f.name || 'file', {type: f.type || 'application/octet-stream'});
    });
    const text = String(share.text || '').trim();
    try {
      // The dashboard may still be starting: give it a moment to define machineShare
      for (let i = 0; i < 40 && typeof window.machineShare !== 'function'; i++) await new Promise(r => setTimeout(r, 100));
      if (typeof window.machineShare === 'function' && window.machineShare({text, files}) !== false) out.share = 'opened';
      else if (text) { await action('card_new', {text, scope: null, due: null, due_at: null, about: [], attach: []}); out.share = 'added'; }
      else out.share = 'failed';
    } catch (e) { out.share = 'failed'; }
  }
  return out;
})
