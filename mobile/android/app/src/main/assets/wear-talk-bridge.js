// Phone-side bridge injected ONLY into the owner's saved Machine dashboard by WearTalkHost.
// Connects the dashboard's real Talk live session (dashboard/todos-chat-talk-live.js) to the paired Wear OS watch
// over MachineWearTalk (WebViewCompat WebMessageListener), streaming 16 kHz mono PCM16 audio in 20 ms frames with
// zero phone-mic capture and zero audio stored on disk.
(function wearTalkBridge(base) {
  'use strict';
  if (!base || !location.href.startsWith(base)) return;
  if (window.__wearTalkBridgeInstalled) return;
  window.__wearTalkBridgeInstalled = true;

  const native = window.MachineWearTalk;
  if (!native) return;

  const TARGET_RATE = 16000;
  // 40 ms at 16 kHz = 1280 bytes PCM16 LE: half the packets of 20 ms frames over the Data Layer (each one a Bluetooth
  // round of its own), still well under the watch's jitter buffer
  const FRAME_SAMPLES = 640;
  const SILENCE_TAIL_FRAMES = 2;
  // The watch's audio arrives in bursts (Bluetooth, a busy phone): it plays out of a small buffer that starts once
  // JITTER_MS is queued, and again after running dry, so a late packet is a short fade, never a click per packet
  const JITTER_MS = 80;
  const MAX_QUEUE_MS = 300; // more than this queued (the watch's clock runs a little fast): skipped back to JITTER_MS
  const FADE = 48; // samples a gap or a skip fades over (3 ms at 16 kHz)

  // The playout buffer for the watch's microphone: push() as packets arrive, pull() fills each audio callback.
  // Exported to the page for its test (tests/test_wear_talk_bridge.mjs); it holds no speech after stop.
  function playoutBuffer(rate, block) {
    const startAt = Math.ceil((rate * JITTER_MS) / 1000) + block;
    const maxLen = Math.ceil((rate * MAX_QUEUE_MS) / 1000) + block;
    const cap = maxLen + rate; // room for a burst of up to a second before pull() skips
    const ring = new Float32Array(cap);
    let head = 0, len = 0, playing = false, last = 0, underruns = 0;
    function push(sample) {
      if (len >= cap) { head = (head + 1) % cap; len--; }
      ring[(head + len) % cap] = sample;
      len++;
    }
    function pull(out) {
      let i = 0, splice = false;
      if (!playing && len >= startAt) playing = splice = true;
      if (playing) {
        if (len > maxLen) { // too far behind: skip to the jitter target, spliced so it doesn't click
          const drop = len - startAt;
          head = (head + drop) % cap;
          len -= drop;
          splice = true;
        }
        const take = Math.min(out.length, len);
        const jump = splice && take ? last - ring[head] : 0; // a new stretch starts from the last sample played
        for (; i < take; i++) {
          const s = ring[head];
          head = (head + 1) % cap;
          out[i] = i < FADE ? s + jump * (1 - i / FADE) : s;
        }
        len -= take;
        if (take) last = out[take - 1];
        if (take < out.length) { playing = false; underruns++; }
      }
      // dry: fade from the last sample to silence, then silence until JITTER_MS is queued again
      for (let k = 0; i < out.length; i++, k++) out[i] = k < FADE ? last * (1 - k / FADE) : 0;
      last = out[out.length - 1];
    }
    function clear() { head = len = 0; playing = false; }
    return {push, pull, clear, get queued() { return len; }, get underruns() { return underruns; }};
  }
  window.__wearTalkPlayout = playoutBuffer;

  let active = null;
  let binaryOut = true;

  function postJson(obj) {
    try {
      native.postMessage(JSON.stringify(obj));
    } catch (e) {
      // bridge closed
    }
  }

  function postPcm(int16) {
    if (binaryOut) {
      try {
        native.postMessage(int16.buffer.slice(int16.byteOffset, int16.byteOffset + int16.byteLength));
        return;
      } catch (e) {
        binaryOut = false;
      }
    }
    const bytes = new Uint8Array(int16.buffer, int16.byteOffset, int16.byteLength);
    let bin = '';
    for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    postJson({type: 'audio', b64: btoa(bin)});
  }

  function decodeBase64(b64) {
    const bin = atob(b64);
    const out = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out.buffer;
  }

  function createAudioBridge() {
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) throw new Error('Audio is not available on this phone.');
    let ac;
    try {
      ac = new Ctx({sampleRate: TARGET_RATE});
    } catch (e) {
      ac = new Ctx();
    }
    if (ac.state === 'suspended') ac.resume().catch(() => {});

    const rate = ac.sampleRate || TARGET_RATE;
    // ScriptProcessorNode runs on the page's main thread: at 256 samples (16 ms) a busy phone missed callbacks and
    // both directions crackled. About 64 ms per callback at any rate; the jitter buffer sits on top of it.
    // (An AudioWorklet would need a script the Machine's page policy loads; this page's policy stays as it is.)
    const procSize = rate <= 16000 ? 1024 : rate <= 32000 ? 2048 : 4096;
    const up = playoutBuffer(rate, procSize);
    let upPrev = 0; // the last sample of the previous packet: resampling runs on across packets

    function pushUplinkPcm16(buffer) {
      if (!buffer || buffer.byteLength < 2) return;
      const pcm = new Int16Array(buffer, 0, Math.floor(buffer.byteLength / 2));
      if (rate === TARGET_RATE) {
        for (let i = 0; i < pcm.length; i++) up.push(pcm[i] / 32768);
        return;
      }
      const ratio = rate / TARGET_RATE;
      const outLen = Math.max(1, Math.round(pcm.length * ratio));
      for (let i = 0; i < outLen; i++) {
        const pos = (i + 1) / ratio - 1; // -1: between the previous packet's last sample and this one's first
        const idx = Math.floor(pos);
        const frac = pos - idx;
        const a = idx < 0 ? upPrev : pcm[Math.min(idx, pcm.length - 1)] / 32768;
        const b = pcm[Math.min(idx + 1, pcm.length - 1)] / 32768;
        up.push(a + (b - a) * frac);
      }
      upPrev = pcm[pcm.length - 1] / 32768;
    }

    const dest = ac.createMediaStreamDestination();
    const zero = ac.createGain();
    zero.gain.value = 0;
    zero.connect(ac.destination);

    const upNode = ac.createScriptProcessor(procSize, 1, 1);
    upNode.onaudioprocess = ev => {
      const out = ev.outputBuffer.getChannelData(0);
      if (!active || active.muted) {
        up.clear();
        out.fill(0);
        return;
      }
      up.pull(out);
    };
    upNode.connect(dest);
    upNode.connect(zero);

    let downSource = null;
    let downNode = null;
    let downAcc = new Int16Array(FRAME_SAMPLES);
    let downPos = 0;
    let downFrac = 0;
    let silentFrames = SILENCE_TAIL_FRAMES;

    function resetDownlink() {
      downPos = 0;
      downFrac = 0;
      silentFrames = SILENCE_TAIL_FRAMES;
    }

    function attachOutput(remoteStream) {
      if (!remoteStream) return;
      if (ac.state === 'suspended') ac.resume().catch(() => {});
      if (downNode) {
        try { downNode.disconnect(); } catch (e) {}
      }
      if (downSource) {
        try { downSource.disconnect(); } catch (e) {}
      }
      resetDownlink();
      downSource = ac.createMediaStreamSource(remoteStream);
      downNode = ac.createScriptProcessor(procSize, 1, 1);
      const step = rate / TARGET_RATE;
      downNode.onaudioprocess = ev => {
        if (!active || active.closed) return;
        const inp = ev.inputBuffer.getChannelData(0);
        let pos = downFrac;
        while (pos < inp.length) {
          const idx = Math.floor(pos);
          let s;
          if (step > 1) {
            // Down to 16 kHz: the average over the samples this one stands for (a plain pick folds the voice's
            // upper range back down as a harsh fizz)
            const end = Math.min(inp.length, Math.max(idx + 1, Math.floor(pos + step)));
            let sum = 0;
            for (let k = idx; k < end; k++) sum += inp[k];
            s = sum / (end - idx);
          } else {
            const frac = pos - idx;
            const a = inp[idx];
            const b = inp[Math.min(idx + 1, inp.length - 1)];
            s = a + (b - a) * frac;
          }
          s = Math.max(-1, Math.min(1, s));
          downAcc[downPos++] = s < 0 ? Math.round(s * 32768) : Math.round(s * 32767);
          if (downPos === FRAME_SAMPLES) {
            let peak = 0;
            for (let i = 0; i < FRAME_SAMPLES; i++) {
              const v = Math.abs(downAcc[i]);
              if (v > peak) peak = v;
            }
            if (peak > 0) {
              silentFrames = 0;
              postPcm(downAcc);
            } else if (silentFrames < SILENCE_TAIL_FRAMES) {
              silentFrames++;
              postPcm(downAcc);
            }
            downAcc = new Int16Array(FRAME_SAMPLES);
            downPos = 0;
          }
          pos += step;
        }
        downFrac = pos - inp.length;
      };
      downSource.connect(downNode);
      downNode.connect(zero);
    }

    function stop() {
      up.clear();
      resetDownlink();
      try { upNode.disconnect(); } catch (e) {}
      try { if (downNode) downNode.disconnect(); } catch (e) {}
      try { if (downSource) downSource.disconnect(); } catch (e) {}
      try { zero.disconnect(); } catch (e) {}
      try { dest.stream.getTracks().forEach(t => t.stop()); } catch (e) {}
      try { ac.close(); } catch (e) {}
    }

    return {
      stream: dest.stream,
      pushUplinkPcm16,
      attachOutput,
      resetDownlink,
      stop,
      up,
      sampleRate: rate,
    };
  }

  function titleOf(v) {
    const sid = v && v.sid;
    if (!sid) return '';
    if (typeof state === 'object' && Array.isArray(state.suggestions)) {
      const hit = state.suggestions.find(x => x && x.id === sid);
      if (hit && hit.title) return String(hit.title).slice(0, 120);
    }
    if (typeof talkLog !== 'undefined' && Array.isArray(talkLog)) {
      for (let i = talkLog.length - 1; i >= 0; i--) {
        if (talkLog[i] && talkLog[i].about === sid && talkLog[i].title) {
          return String(talkLog[i].title).slice(0, 120);
        }
      }
    }
    if (v.done && v.done[sid] && v.done[sid].title) return String(v.done[sid].title).slice(0, 120);
    return active && active.fallbackTitle ? active.fallbackTitle : '';
  }

  function undoPayload(v, kind, wait) {
    if (!kind) return null;
    const x = v.sent;
    const items = (x && Array.isArray(x.items)) ? x.items : [];
    const recipient = items.length === 1 ? String(items[0].to || '') : '';
    let label = '';
    if (kind === 'undo') {
      label = typeof talkSendingText === 'function' ? talkSendingText(x, Math.max(0, wait || 0)) : 'Sending…';
    } else if (kind === 'sent') {
      label = typeof talkSendingText === 'function' ? talkSendingText(x) : 'Sent';
    } else if (kind === 'going') {
      label = typeof t === 'function' ? t('Sending…') : 'Sending…';
    } else if (kind === 'failed') {
      label = typeof t === 'function' ? t('Didn’t go out.') : 'Didn’t go out.';
    } else if (kind === 'undone') {
      label = typeof t === 'function' ? t('Canceled. It won’t be sent.') : 'Canceled. It won’t be sent.';
    }
    return {
      kind,
      label: String(label).slice(0, 120),
      seconds_left: kind === 'undo' ? Math.max(0, Math.ceil(wait || 0)) : 0,
      recipient: recipient.slice(0, 60),
      count: items.length,
    };
  }

  function sendState(v, kind, wait) {
    if (!active || !v) return;
    const stateName = v.state === 'live' ? 'live' : v.state === 'error' ? 'error' : 'connecting';
    const asking = typeof talkAsking === 'function' ? !!talkAsking(v) : false;
    const payload = {
      type: 'state',
      state: stateName,
      main: !!v.main,
      muted: !!v.muted,
      todo_id: String(v.sid || ''),
      todo_title: titleOf(v),
      secs: v.state === 'live' ? Math.max(0, Math.floor(v.secs || 0)) : 0,
      limit: Math.max(60, Math.floor(v.limit || (v.main ? 1800 : 600))),
      warn: Math.max(0, Math.floor(v.warn || (v.main ? 1740 : 540))),
      asking,
      per_use: !!v.per_use,
      undo: undoPayload(v, kind || '', wait || 0),
      error: stateName === 'error' ? String(v.error || '').slice(0, 240) : '',
    };
    const key = JSON.stringify(payload);
    if (active.lastKey === key) return;
    active.lastKey = key;
    postJson(payload);
    if (stateName === 'error') {
      active.closed = true;
      active.audio.stop();
    }
  }

  async function waitForDashboard(timeoutMs) {
    const deadline = Date.now() + timeoutMs;
    while (Date.now() < deadline) {
      if (typeof state === 'object' && state && Array.isArray(state.suggestions) && typeof talkLoad === 'function') {
        return true;
      }
      await new Promise(r => setTimeout(r, 120));
    }
    return false;
  }

  async function ensureTalkReady(timeoutMs) {
    if (typeof talkLoad !== 'function' || typeof talkInfo !== 'object') return false;
    const deadline = Date.now() + timeoutMs;
    while (Date.now() < deadline) {
      if (talkInfo.ready === true) return true;
      if (talkInfo.ready === false) return false;
      try { await talkLoad(); } catch (e) {}
      if (talkInfo.ready === true) return true;
      if (talkInfo.ready === false) return false;
      await new Promise(r => setTimeout(r, 400));
    }
    return talkInfo.ready === true;
  }

  async function handleStart(msg) {
    if (active && !active.closed) {
      try { if (typeof talkEnd === 'function') talkEnd(); } catch (e) {}
      try { active.audio.stop(); } catch (e) {}
      active = null;
    }
    const main = msg.main !== false;
    const todoId = typeof msg.todo_id === 'string' ? msg.todo_id.trim() : '';
    const fallbackTitle = typeof msg.todo_title === 'string' ? msg.todo_title.slice(0, 120) : '';
    const langs = Array.isArray(msg.languages) ? msg.languages.filter(x => typeof x === 'string').slice(0, 8) : [];

    postJson({type: 'state', state: 'connecting', main, muted: false, todo_id: todoId, todo_title: fallbackTitle, secs: 0, limit: main ? 1800 : 600, warn: main ? 1740 : 540, asking: false, per_use: false, undo: null, error: ''});

    const loaded = await waitForDashboard(15000);
    if (!loaded) {
      postJson({type: 'error', message: 'Couldn’t reach your Machine. Sign in on your phone and try again.'});
      return;
    }

    const ready = await ensureTalkReady(10000);
    if (!ready || !window.RTCPeerConnection) {
      postJson({type: 'error', message: 'Talk live isn’t ready on your Machine. Check Settings, General, Voice input.'});
      return;
    }

    try {
      if (typeof lazyPart === 'function') await lazyPart('talk');
    } catch (e) {
      postJson({type: 'error', message: 'Talk live couldn’t load on your Machine.'});
      return;
    }

    if (typeof talkStart !== 'function' || !/\([^)]*\bwear\b/.test(String(talkStart).slice(0, 120))) {
      postJson({type: 'error', message: 'Update your Machine for Talk on your watch.'});
      return;
    }

    if (typeof talk !== 'undefined' && talk) {
      try { talkEnd(); } catch (e) {}
    }

    // Open on another device (a computer's page)? The owner decides: "End it and start here" sends replace. One the
    // watch itself lost (the phone went away before it could end it) the Machine ends by itself (surface 'wear').
    const replace = msg.replace === true;
    if (!replace) {
      let open = '';
      try {
        const st = await micPost('talk_status', {open: true, ...(main ? {} : {suggestion_id: todoId})});
        open = st && typeof st.open === 'string' ? st.open : '';
      } catch (e) {}
      if (open === 'page') {
        postJson({type: 'state', state: 'busy', main, muted: false, todo_id: todoId, todo_title: fallbackTitle, secs: 0, limit: main ? 1800 : 600, warn: main ? 1740 : 540, asking: false, per_use: false, undo: null, error: ''});
        return;
      }
    }

    let audio;
    try {
      audio = createAudioBridge();
    } catch (e) {
      postJson({type: 'error', message: e && e.message ? String(e.message) : 'Audio isn’t available on this phone.'});
      return;
    }

    const session = {
      wear: null,
      audio,
      muted: false,
      closed: false,
      lastKey: '',
      fallbackTitle,
    };
    active = session;

    const wear = {
      args: replace ? {surface: 'wear', replace: true} : {surface: 'wear'},
      langs: langs.length ? langs : [...(navigator.languages || [])].slice(0, 8),
      mic: async () => audio.stream,
      out: remoteStream => audio.attachOutput(remoteStream),
      ev: type => {
        if (active !== session || session.closed) return;
        if (type === 'input_audio_buffer.speech_started' || type === 'output_audio_buffer.cleared') {
          audio.resetDownlink();
          postJson({type: 'clear'});
        }
      },
      sync: (v, kind, wait) => {
        if (active !== session) return;
        if (v.id) session.talkId = v.id;
        session.muted = !!v.muted;
        sendState(v, kind, wait);
      },
      close: v => {
        if (active !== session || session.closed) return;
        session.closed = true;
        audio.stop();
        const isGoodbye = !!(v && v.ending);
        const isLimit = !!(v && v.secs >= v.limit);
        const reason = isGoodbye ? 'goodbye' : isLimit ? 'limit' : 'user';
        let message = '';
        if (isLimit) {
          message = v.main
            ? (typeof t === 'function' ? t('Talk ends after 30 minutes. Start it again to go on.') : 'Talk ends after 30 minutes. Start it again to go on.')
            : (typeof t === 'function' ? t('Talk live ends after 10 minutes. Start it again to go on.') : 'Talk live ends after 10 minutes. Start it again to go on.');
        }
        postJson({type: 'ended', reason, message});
      },
    };

    session.wear = wear;
    try {
      if (main && typeof talkLog !== 'undefined' && Array.isArray(talkLog)) talkLog = [];
      await talkStart(main, main ? null : todoId, wear);
    } catch (e) {
      if (active === session && !session.closed) {
        session.closed = true;
        audio.stop();
        postJson({type: 'error', message: (e && e.message) ? String(e.message) : 'Talk live couldn’t start. Try again.'});
      }
    }
  }

  // The watch is gone for good (its channel didn't come back): end the conversation on the Machine too, and say
  // when that went out so the phone can close this page (closing it first left the Machine's side open, and the
  // watch's next start found Talk "already open").
  async function release() {
    const v = typeof talk !== 'undefined' ? talk : null;
    const ours = v && active && v.wear === active.wear;
    // Ended already (End on the watch, the limit) still counts: its own talk_end may not have gone out yet
    const id = (ours && v.id) || (active && active.talkId) || '';
    if (ours) {
      v.ended = true; // ended below, and waited for (the Machine takes a second end as done)
      try { talkEnd(); } catch (e) {}
    }
    if (id && typeof micPost === 'function') {
      try { await micPost('talk_end', {id}); } catch (e) {}
    }
    postJson({type: 'released'});
  }

  native.onmessage = event => {
    const data = event && event.data;
    if (data instanceof ArrayBuffer) {
      if (active && !active.closed) active.audio.pushUplinkPcm16(data);
      return;
    }
    if (typeof data !== 'string') return;
    let msg;
    try { msg = JSON.parse(data); } catch (e) { return; }
    if (!msg || typeof msg !== 'object') return;
    switch (msg.op) {
      case 'start':
        handleStart(msg);
        break;
      case 'audio':
        if (active && !active.closed && typeof msg.b64 === 'string') {
          active.audio.pushUplinkPcm16(decodeBase64(msg.b64));
        }
        break;
      case 'mute':
        if (active && !active.closed) {
          active.muted = !!msg.muted;
          if (typeof talk !== 'undefined' && talk && typeof talkMute === 'function') {
            talkMute(talk, !!msg.muted);
          }
        }
        break;
      case 'undo':
        if (typeof talk !== 'undefined' && talk && typeof talkUndoSend === 'function') {
          talkUndoSend(talk).catch(() => {});
        }
        break;
      case 'end':
        if (typeof talkEnd === 'function' && typeof talk !== 'undefined' && talk) {
          talkEnd();
        } else if (active && !active.closed) {
          active.closed = true;
          active.audio.stop();
          postJson({type: 'ended', reason: 'user', message: ''});
        }
        break;
      case 'release':
        release();
        break;
      case 'ping':
        postJson({type: 'pong', ts: msg.ts || 0});
        break;
      default:
        break;
    }
  };

  postJson({type: 'ready'});
})
