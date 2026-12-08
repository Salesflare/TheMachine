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
  // Silent frames still sent after the reply goes quiet (a second): a pause inside a reply arrives as the pause it is,
  // so the watch's buffer only runs dry when the link is late, and then grows
  const SILENCE_TAIL_FRAMES = 25;
  // The watch's audio arrives in bursts over Bluetooth: measured, 40 ms packets ~45 ms apart typically, ~100 ms at
  // p95 and up to ~600 ms apart now and then. 80 ms of buffer (and skipping past 300) ran dry and spliced every few
  // seconds. It plays out of a buffer that starts once its target is queued, and again after running dry:
  // - running dry mid-speech (the voice back within MID_DRY_MS) raises the target by STEP_UP_MS up to MAX_MS;
  //   CALM_SECONDS without one lowers it by STEP_DOWN_MS to MIN_MS;
  // - a gap fades out and the next stretch fades in from the last sample played (FADE, 10 ms): no click;
  // - only a backlog past MAX_MS + SKIP_OVER_MS (a stuck link) skips back to the target, spliced the same way.
  const MIN_MS = 160;
  const START_MS = 200;
  const MAX_MS = 500;
  const STEP_UP_MS = 100;
  const STEP_DOWN_MS = 20;
  const MID_DRY_MS = 800;
  const SKIP_OVER_MS = 800;
  const CALM_SECONDS = 20;
  const FADE = 160;

  // The playout buffer for the watch's microphone: push() as packets arrive, pull() fills each audio callback.
  // Exported to the page for its test (tests/test_wear_talk_bridge.mjs); it holds no speech after stop.
  function playoutBuffer(rate, block) {
    const samples = ms => Math.ceil((rate * ms) / 1000);
    const cap = samples(MAX_MS + SKIP_OVER_MS) + block + rate; // room for a burst of a second past the skip line
    const ring = new Float32Array(cap);
    let head = 0, len = 0, playing = false, last = 0, underruns = 0, mid = 0, skips = 0, drops = 0;
    let target = START_MS, calm = 0, dry = Infinity; // dry: silence played since running dry (Infinity: not dry)
    function push(sample) {
      if (len >= cap) { head = (head + 1) % cap; len--; drops++; }
      ring[(head + len) % cap] = sample;
      len++;
    }
    function pull(out) {
      let i = 0, splice = false;
      if (!playing && len >= samples(target) + block) {
        if (dry < samples(MID_DRY_MS)) { mid++; target = Math.min(MAX_MS, target + STEP_UP_MS); calm = 0; }
        playing = splice = true;
        dry = Infinity;
      }
      if (playing) {
        if (len > samples(MAX_MS + SKIP_OVER_MS) + block) { // a stuck link: back to the target, spliced
          const drop = len - samples(target) - block;
          head = (head + drop) % cap;
          len -= drop;
          splice = true;
          skips++;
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
        if (take < out.length) {
          playing = false;
          underruns++;
          dry = 0;
        } else if ((calm += take) >= rate * CALM_SECONDS && target > MIN_MS) {
          target = Math.max(MIN_MS, target - STEP_DOWN_MS);
          calm = 0;
        }
      }
      // dry: fade from the last sample to silence, then silence until the target is queued again
      let k = 0;
      for (; i < out.length; i++, k++) out[i] = k < FADE ? last * (1 - k / FADE) : 0;
      if (!playing && dry !== Infinity) dry += k;
      last = out[out.length - 1];
    }
    // barge-in or mute: not a late link, so the target stays
    function clear() { head = len = 0; playing = false; dry = Infinity; }
    return {
      push, pull, clear,
      get queued() { return len; }, get target() { return target; }, get underruns() { return underruns; },
      get midUnderruns() { return mid; }, get skips() { return skips; }, get drops() { return drops; },
    };
  }
  window.__wearTalkPlayout = playoutBuffer;

  // Watch (16 kHz) -> the page's rate: linear, and it runs on across packets (the first output point of a packet sits
  // between the previous packet's last sample and this one's first), so a packet edge is no step in the wave.
  function upsampler(rate) {
    const ratio = rate / TARGET_RATE;
    let prev = 0;
    return (pcm, push) => {
      if (!pcm.length) return;
      if (rate === TARGET_RATE) {
        for (let i = 0; i < pcm.length; i++) push(pcm[i] / 32768);
        return;
      }
      const outLen = Math.max(1, Math.round(pcm.length * ratio));
      for (let i = 0; i < outLen; i++) {
        const pos = (i + 1) / ratio - 1;
        const idx = Math.floor(pos);
        const frac = pos - idx;
        const a = idx < 0 ? prev : pcm[Math.min(idx, pcm.length - 1)] / 32768;
        const b = pcm[Math.min(idx + 1, pcm.length - 1)] / 32768;
        push(a + (b - a) * frac);
      }
      prev = pcm[pcm.length - 1] / 32768;
    };
  }

  // The page's rate -> 16 kHz PCM16 frames of FRAME_SAMPLES for the watch. Down: the average over the samples one
  // output stands for (a plain pick folds the voice's upper range back down as a harsh fizz). The average, the read
  // position and a part-filled frame all carry over to the next block: an average cut short at each block's end (as
  // before) put a small step in the wave every block, a faint click train at 44.1 and 48 kHz.
  function downsampler(rate, onFrame) {
    const step = rate / TARGET_RATE;
    let acc = new Int16Array(FRAME_SAMPLES), at = 0;
    let sum = 0, count = 0, phase = 0; // averaging: input samples so far; an output is due when phase reaches rate
    let pos = 0, prev = 0; // interpolating (a page slower than 16 kHz): the next output's place, the last sample
    let last = 0, jump = 0, fade = 0; // after a lost block: the next outputs start from the last one sent
    const SPLICE = FADE / 2; // 5 ms at 16 kHz
    function emit(s) {
      if (fade > 0) { s += jump * (fade / SPLICE); fade--; }
      last = s;
      s = Math.max(-1, Math.min(1, s));
      acc[at++] = s < 0 ? Math.round(s * 32768) : Math.round(s * 32767);
      if (at === FRAME_SAMPLES) {
        onFrame(acc);
        acc = new Int16Array(FRAME_SAMPLES);
        at = 0;
      }
    }
    return {
      push(inp) {
        if (step > 1) {
          for (let i = 0; i < inp.length; i++) {
            sum += inp[i];
            count++;
            phase += TARGET_RATE; // whole numbers: no drift however long it runs
            if (phase >= rate) {
              emit(sum / count);
              sum = 0;
              count = 0;
              phase -= rate;
            }
          }
          return;
        }
        while (pos <= inp.length - 1) {
          const idx = Math.floor(pos), f = pos - idx;
          const a = idx < 0 ? prev : inp[idx];
          emit(f ? a + (inp[idx + 1] - a) * f : a);
          pos += step;
        }
        pos -= inp.length;
        prev = inp[inp.length - 1];
      },
      // The page lost a block (its main thread was late): blend the wave across the hole instead of a step in it
      splice(next) { if (Number.isFinite(next)) { jump = last - next; fade = SPLICE; } },
      reset() { at = 0; sum = 0; count = 0; phase = 0; pos = 0; prev = 0; last = 0; jump = 0; fade = 0; },
    };
  }
  window.__wearTalkResample = {upsampler, downsampler};

  // Audio diagnostics for the summary the Machine logs at the end (numbers only: no audio, no words).
  // Milliseconds 0-1000 (a longer one counts as 1000), for p50/p95 without keeping every value.
  function msHist() {
    const c = new Uint32Array(1001);
    let n = 0, max = 0;
    return {
      add(ms) {
        const v = Math.max(0, Math.min(1000, Math.round(ms)));
        c[v]++;
        n++;
        if (v > max) max = v;
      },
      p(q) {
        if (!n) return 0;
        const k = Math.ceil(q * n);
        for (let i = 0, s = 0; i < c.length; i++) if ((s += c[i]) >= k) return i;
        return 1000;
      },
      get n() { return n; },
      get max() { return max; },
    };
  }
  // A ScriptProcessorNode's callbacks: their spacing, and blocks it skipped (its playbackTime jumped by more than one
  // block: the main thread came too late and that block's audio was lost, a click)
  function blockClock(rate, block) {
    const gaps = msHist(), period = block / rate;
    let lastAt = -1, lastPt = -1, skipped = 0, calls = 0;
    return {
      tick(playbackTime) { // returns the blocks lost since the last call
        const now = performance.now();
        calls++;
        if (lastAt >= 0) gaps.add(now - lastAt);
        let lost = 0;
        if (lastPt >= 0 && playbackTime - lastPt > period * 1.5) lost = Math.round((playbackTime - lastPt) / period) - 1;
        skipped += lost;
        lastAt = now;
        lastPt = playbackTime;
        return lost;
      },
      get calls() { return calls; },
      get skipped() { return skipped; },
      gaps,
    };
  }
  window.__wearTalkDiag = {msHist, blockClock};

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
    const upsample = upsampler(rate);
    const t0 = performance.now();
    // Diagnostics (numbers only): what arrives from the watch, how full the buffer runs, what the callbacks do
    const upGaps = msHist(), upFill = msHist(), upClock = blockClock(rate, procSize), downClock = blockClock(rate, procSize);
    let upPackets = 0, upIn = 0, upOut = 0, upLastAt = -1, odd = 0;
    let downIn = 0, downOut = 0, downPackets = 0, downGated = 0, downPeak = 0, downClips = 0, clears = 0, downAt = -1;
    const pushUp = s => { upOut++; up.push(s); };

    function pushUplinkPcm16(buffer) {
      if (!buffer || buffer.byteLength < 2) return;
      if (buffer.byteLength % 2) odd++;
      const now = performance.now();
      if (upLastAt >= 0) upGaps.add(now - upLastAt);
      upLastAt = now;
      upPackets++;
      const pcm = new Int16Array(buffer, 0, Math.floor(buffer.byteLength / 2));
      upIn += pcm.length;
      upsample(pcm, pushUp);
    }

    const dest = ac.createMediaStreamDestination();
    const zero = ac.createGain();
    zero.gain.value = 0;
    zero.connect(ac.destination);

    const upNode = ac.createScriptProcessor(procSize, 1, 1);
    upNode.onaudioprocess = ev => {
      upClock.tick(ev.playbackTime);
      const out = ev.outputBuffer.getChannelData(0);
      if (!active || active.muted) {
        up.clear();
        up.pull(out); // fades from the last sample to silence: a mute mid-word is no click
        return;
      }
      upFill.add((up.queued * 1000) / rate);
      up.pull(out);
    };
    upNode.connect(dest);
    upNode.connect(zero);

    let downSource = null;
    let downNode = null;
    let silentFrames = SILENCE_TAIL_FRAMES;
    const down = downsampler(rate, frame => {
      let peak = 0;
      for (let i = 0; i < FRAME_SAMPLES; i++) {
        const v = Math.abs(frame[i]);
        if (v > peak) peak = v;
        if (v >= 32767) downClips++;
      }
      downOut += FRAME_SAMPLES;
      if (peak > downPeak) downPeak = peak;
      if (peak > 0) {
        silentFrames = 0;
      } else if (silentFrames < SILENCE_TAIL_FRAMES) {
        silentFrames++;
      } else {
        downGated += FRAME_SAMPLES;
        return;
      }
      downPackets++;
      postPcm(frame);
    });

    function resetDownlink() {
      down.reset();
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
      if (downAt < 0) downAt = performance.now();
      downNode.onaudioprocess = ev => {
        const lost = downClock.tick(ev.playbackTime);
        if (!active || active.closed) return;
        const inp = ev.inputBuffer.getChannelData(0);
        if (lost) down.splice(inp[0]);
        downIn += inp.length;
        down.push(inp);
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

    // The page's part of the summary (j_): per second figures over the Talk's length
    function stats() {
      const secs = Math.max(0.001, (performance.now() - t0) / 1000);
      const ms = s => Math.round(s * 1000);
      const dnSecs = downAt < 0 ? secs : Math.max(0.001, (performance.now() - downAt) / 1000);
      return {
        j_secs: Math.round(secs),
        j_rate: rate,
        j_block: procSize,
        j_base_lat: ms(ac.baseLatency || 0),
        j_out_lat: ms(ac.outputLatency || 0),
        j_hidden: document.visibilityState === 'hidden' ? 1 : 0,
        j_up_pps: Math.round((upPackets / secs) * 10) / 10,
        j_up_gap50: upGaps.p(0.5), j_up_gap95: upGaps.p(0.95), j_up_gapmax: upGaps.max,
        j_up_in_hz: Math.round(upIn / secs), j_up_out_hz: Math.round(upOut / secs),
        j_up_fill50: upFill.p(0.5), j_up_fill95: upFill.p(0.95),
        j_up_under: up.underruns, j_up_mid: up.midUnderruns, j_up_target: up.target,
        j_up_skip: up.skips, j_up_drop: up.drops, j_odd: odd,
        j_up_cb95: upClock.gaps.p(0.95), j_up_cbmax: upClock.gaps.max, j_up_lost: upClock.skipped,
        j_dn_cb95: downClock.gaps.p(0.95), j_dn_cbmax: downClock.gaps.max, j_dn_lost: downClock.skipped,
        // since the reply's audio was attached: in_hz near 16000 there means the feed keeps real time; gated is the
        // silence not sent to the watch (so the watch's w_in_hz is out_hz less gated_hz)
        j_dn_secs: downAt < 0 ? 0 : Math.round((performance.now() - downAt) / 1000),
        j_dn_in_hz: Math.round(downIn / dnSecs), j_dn_out_hz: Math.round(downOut / dnSecs),
        j_dn_gated_hz: Math.round(downGated / dnSecs),
        j_dn_pps: Math.round((downPackets / secs) * 10) / 10,
        j_dn_peak: downPeak, j_dn_clip: downClips, j_clears: clears,
      };
    }

    return {
      stream: dest.stream,
      pushUplinkPcm16,
      attachOutput,
      resetDownlink,
      cleared() { clears++; },
      stats,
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
          audio.cleared();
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
  // With it goes one audio summary for the Machine's log: the watch's (w_) and the phone's (p_) numbers the phone
  // passes in, and this page's (j_). Numbers only: no audio, no words.
  function audioSummary(passed) {
    const out = {};
    if (passed && typeof passed === 'object') {
      for (const [k, x] of Object.entries(passed)) if (/^[wp]_[a-z0-9_]{1,30}$/.test(k) && Number.isFinite(x)) out[k] = x;
    }
    try { if (active && active.audio && active.audio.stats) Object.assign(out, active.audio.stats()); } catch (e) {}
    return out;
  }

  async function release(passed) {
    const v = typeof talk !== 'undefined' ? talk : null;
    const ours = v && active && v.wear === active.wear;
    // Ended already (End on the watch, the limit) still counts: its own talk_end may not have gone out yet
    const id = (ours && v.id) || (active && active.talkId) || '';
    if (ours) {
      v.ended = true; // ended below, and waited for (the Machine takes a second end as done)
      try { talkEnd(); } catch (e) {}
    }
    if (id && typeof micPost === 'function') {
      try { await micPost('talk_end', {id, audio: audioSummary(passed)}); } catch (e) {}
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
        release(msg.stats);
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
