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
  // A frame no louder than this (-60 dB) is silence: GPT-Live's pauses aren't all zeros
  const SILENCE_PEAK = 33;
  // GPT-Live goes quiet by itself when talked over, and the watch would play on from its buffer. The page says so when the
  // owner's words come in, over a second after they began: the watch is emptied then, and once more when the voice goes quiet
  // (HUSH_FRAMES) within HUSH_MS. A voice that began less than WORDS_LATE_MS before those words is the answer to them: it stays.
  // This only follows the voice; when to stop is the model's.
  const HUSH_FRAMES = 3;
  const HUSH_MS = 1500;
  const WORDS_LATE_MS = 1050;
  const WORDS_MS = 400;
  const WORDS_QUICK_MS = 120; // where only what is new in a line goes over the link
  const WORDS_MOST = 1500; // letters of one side's turn (its end)
  const WORDS_FRAME = 5000; // a frame holds 16 KB, and a letter can take three bytes
  // What the voice is busy with, by the tool it runs (the watch has one fixed line for each)
  const STEPS = {
    calendar: 'calendar', search: 'messages', filter_messages: 'messages', read_around: 'messages', recall: 'messages',
    open_record: 'messages', list_todos: 'todos', find_todos: 'todos', todo_details: 'todos', open_todo: 'todos',
    create_todo: 'write', todo_action: 'write', undo_last_action: 'write', do_it: 'make', ask_chat: 'ask', ask_machine: 'ask',
  };
  // The jitter buffer and histograms live in wear-talk-audio.js, injected ahead of this script (and run in the
  // page's AudioWorklet); FADE matches its 10 ms fades.
  const playoutBuffer = window.__wearTalkPlayout;
  const msHist = window.__wearTalkHist;
  if (!playoutBuffer || !msHist) return;
  const FADE = 160;
  const LINK_KEY = 'machine-wear-link-ms';
  const QUICK_KEY = 'machine-wear-quick-ms'; // the same, with small sound on the link
  // Where the page's AudioWorklet loads wear-talk-audio.js: WearTalkHost answers this one address on the Machine's
  // origin from the app (the page's policy loads scripts from its own origin only)
  const WORKLET_PATH = '/__machine-wear-talk-audio.js';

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
  window.__wearTalkDiag = {msHist, blockClock, voiceTimes};

  let active = null;
  let binaryOut = true;

  // What the voice itself takes, seen from this page: from the owner's last loud packet to the voice's first sound (look: when
  // something was looked up in between), and to their own words. So what the watch felt beyond that is the link and the buffers.
  function voiceTimes(clock) {
    const LOUD = 700, WORD_MS = 200, GAP_MS = 1200, QUIET_MS = 600;
    const all = {ans: msHist(), look: msHist(), own: msHist()};
    let floor = LOUD, spoken = 0, ended = -Infinity, sounded = -Infinity, open = false, looked = false, own = -1;
    function tell() {
      if (own >= 0) all.own.add(Math.max(0, own - ended));
      own = -1;
    }
    return {
      all,
      mic(peak, ms) {
        const now = clock();
        if (now - sounded < QUIET_MS) return;
        floor = Math.min(LOUD, Math.max(100, Math.min(peak, floor * 1.01)));
        if (peak < Math.max(LOUD, floor * 4)) return;
        if (now - ended > GAP_MS) { tell(); spoken = 0; }
        spoken += ms;
        ended = now;
        if (spoken >= WORD_MS) { open = true; looked = false; }
      },
      looks() { looked = true; },
      own() { if (spoken >= WORD_MS) own = clock(); },
      voice() {
        const now = clock();
        if (now - sounded >= QUIET_MS && open) { all[looked ? 'look' : 'ans'].add(now - ended); open = false; }
        sounded = now;
      },
    };
  }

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

  // The page's two audio paths run in an AudioWorklet (wear-talk-audio.js), on the audio thread. A WebView where it
  // doesn't load falls back to ScriptProcessorNodes on the main thread, where each late callback loses a block.
  async function createAudioBridge(quick) {
    const linkKey = quick ? QUICK_KEY : LINK_KEY;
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
    let worklet = false;
    try {
      if (ac.audioWorklet && window.AudioWorkletNode) {
        await ac.audioWorklet.addModule(new URL(WORKLET_PATH, location.origin).href);
        worklet = true;
      }
    } catch (e) {
      // the fallback below
    }
    // Fallback: about 64 ms per ScriptProcessorNode callback at any rate (at 16 ms a busy phone missed most of them)
    const procSize = worklet ? 128 : rate <= 16000 ? 1024 : rate <= 32000 ? 2048 : 4096;
    // The link is about as it was in the last talk: the buffer begins where that one ended
    let start;
    try { start = Number(localStorage.getItem(linkKey)) || undefined; } catch (e) {}
    const up = worklet ? null : playoutBuffer(rate, procSize, start, quick);
    const upsample = upsampler(rate);
    const t0 = performance.now();
    // Diagnostics (numbers only): what arrives from the watch, how full the buffer runs, what the callbacks do
    const upGaps = msHist(), upFill = msHist(), upClock = blockClock(rate, procSize), downClock = blockClock(rate, procSize);
    let upPackets = 0, upIn = 0, upOut = 0, upLastAt = -1, odd = 0;
    let downIn = 0, downOut = 0, downPackets = 0, downGated = 0, downPeak = 0, downClips = 0, clears = 0, downAt = -1;
    let upNums = {}; // the worklet's buffer numbers, posted about once a second
    let upPort = null, sentMuted = false;
    // How late each packet of the microphone is, against the quickest of the last 15 to 30 seconds: by the sound that came
    // before it, as it never pauses. A mute or a dropped channel starts it over.
    const upLates = msHist(), downGaps = msHist();
    const times = voiceTimes(() => performance.now());
    let sound = 0, quickest = Infinity, before = Infinity, windowAt = 0, downLast = -1, rtc = {};
    function lateness(now, long) {
      sound += long;
      const off = now - sound;
      if (off - Math.min(quickest, before) > 1500) quickest = before = Infinity;
      if (now - windowAt > 15000) { before = quickest; quickest = Infinity; windowAt = now; }
      quickest = Math.min(quickest, off);
      return off - Math.min(quickest, before);
    }

    // The connection to the voice, in the browser's own numbers: packets lost, sound made up for them (per 1000, silence not
    // counted) and how long the browser holds it back. What goes wrong here is wrong before the watch has any part in it.
    async function look(pc) {
      if (!pc || !pc.getStats) return;
      const out = {}, n = x => (Number.isFinite(x) ? x : 0);
      for (const s of (await pc.getStats()).values()) {
        if (s.type === 'inbound-rtp' && s.kind === 'audio') {
          Object.assign(out, {
            j_rtc_got: n(s.packetsReceived), j_rtc_lost: n(s.packetsLost), j_rtc_jit: Math.round(n(s.jitter) * 1000),
            j_rtc_hold: Math.round((n(s.jitterBufferDelay) / Math.max(1, n(s.jitterBufferEmittedCount))) * 1000),
            j_rtc_made: Math.round(((n(s.concealedSamples) - n(s.silentConcealedSamples)) * 10000) / Math.max(1, n(s.totalSamplesReceived))) / 10,
            j_rtc_holes: n(s.concealmentEvents),
          });
        } else if (s.type === 'remote-inbound-rtp' && s.kind === 'audio') {
          out.j_rtc_up_lost = n(s.packetsLost);
          out.j_rtc_rtt = Math.round(n(s.roundTripTime) * 1000);
        }
      }
      rtc = out;
    }

    function pushUplinkPcm16(buffer) {
      if (!buffer || buffer.byteLength < 2) return;
      if (buffer.byteLength % 2) odd++;
      const now = performance.now();
      if (upLastAt >= 0) upGaps.add(now - upLastAt);
      upLastAt = now;
      upPackets++;
      const pcm = new Int16Array(buffer, 0, Math.floor(buffer.byteLength / 2));
      upIn += pcm.length;
      let peak = 0;
      for (const v of pcm) if (Math.abs(v) > peak) peak = Math.abs(v);
      times.mic(peak, (pcm.length * 1000) / TARGET_RATE);
      const samples = [];
      upsample(pcm, s => samples.push(s));
      upOut += samples.length;
      const long = (pcm.length * 1000) / TARGET_RATE, late = lateness(now, long);
      upLates.add(late);
      if (upPort) upPort.postMessage({late, long});
      else up.late(late, long);
      if (upPort) {
        upPort.postMessage(Float32Array.from(samples));
      } else {
        for (let i = 0; i < samples.length; i++) up.push(samples[i]);
      }
    }

    const dest = ac.createMediaStreamDestination();
    const zero = ac.createGain();
    zero.gain.value = 0;
    zero.connect(ac.destination);

    let upNode;
    if (worklet) {
      upNode = new AudioWorkletNode(ac, 'wear-talk-up', {numberOfInputs: 0, numberOfOutputs: 1, outputChannelCount: [1], processorOptions: {start, quick}});
      upNode.port.onmessage = e => { if (e.data && typeof e.data === 'object') upNums = e.data; };
      upPort = upNode.port;
    } else {
      upNode = ac.createScriptProcessor(procSize, 1, 1);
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
    }
    upNode.connect(dest);
    upNode.connect(zero);

    // Mute on the watch or the Machine: the worklet's buffer clears and fades out (the fallback reads active.muted)
    function mute(muted) {
      if (muted !== sentMuted) quickest = before = Infinity;
      if (!upPort || muted === sentMuted) {
        sentMuted = muted;
        return;
      }
      sentMuted = muted;
      upPort.postMessage({muted});
    }

    let downSource = null;
    let downNode = null;
    let silentFrames = SILENCE_TAIL_FRAMES;
    let voiceFrom = 0, voiceAt = -Infinity, hushUntil = 0;
    const down = downsampler(rate, frame => {
      let peak = 0;
      for (let i = 0; i < FRAME_SAMPLES; i++) {
        const v = Math.abs(frame[i]);
        if (v > peak) peak = v;
        if (v >= 32767) downClips++;
      }
      downOut += FRAME_SAMPLES;
      if (peak > downPeak) downPeak = peak;
      if (peak > SILENCE_PEAK) {
        silentFrames = 0;
        const now = performance.now();
        if (now - voiceAt > 700) voiceFrom = now;
        if (peak > 300) times.voice();
        voiceAt = now;
      } else if (hushUntil && silentFrames >= HUSH_FRAMES - 1) {
        const late = performance.now() > hushUntil;
        hushUntil = 0;
        if (!late) {
          empty();
          return;
        }
      } else if (silentFrames < SILENCE_TAIL_FRAMES) {
        silentFrames++;
      } else {
        downGated += FRAME_SAMPLES;
        downLast = -1;
        return;
      }
      downPackets++;
      const sent = performance.now();
      if (downLast >= 0) downGaps.add(sent - downLast);
      downLast = sent;
      postPcm(frame);
    });

    function resetDownlink() {
      down.reset();
      silentFrames = SILENCE_TAIL_FRAMES;
    }

    // What the watch still has to play goes
    function empty() {
      resetDownlink();
      clears++;
      postJson({type: 'clear'});
    }

    // The owner's words came in over the voice, or (Realtime) the voice was cut off
    function talkedOver(gpt) {
      if (gpt) {
        const now = performance.now();
        if (now - voiceFrom < WORDS_LATE_MS) return;
        hushUntil = now + HUSH_MS;
      }
      empty();
    }

    function fromReply(inp) {
      if (!active || active.closed) return;
      downIn += inp.length;
      down.push(inp);
    }

    function detachOutput() {
      if (downNode) {
        if (downNode.port) downNode.port.onmessage = null;
        try { downNode.disconnect(); } catch (e) {}
      }
      if (downSource) {
        try { downSource.disconnect(); } catch (e) {}
      }
    }

    function attachOutput(remoteStream) {
      if (!remoteStream) return;
      if (ac.state === 'suspended') ac.resume().catch(() => {});
      detachOutput();
      resetDownlink();
      downSource = ac.createMediaStreamSource(remoteStream);
      if (downAt < 0) downAt = performance.now();
      if (worklet) {
        downNode = new AudioWorkletNode(ac, 'wear-talk-down', {
          numberOfInputs: 1, numberOfOutputs: 1, outputChannelCount: [1],
          channelCount: 1, channelCountMode: 'explicit', channelInterpretation: 'speakers',
        });
        downNode.port.onmessage = e => { if (e.data instanceof Float32Array) fromReply(e.data); };
      } else {
        downNode = ac.createScriptProcessor(procSize, 1, 1);
        downNode.onaudioprocess = ev => {
          const lost = downClock.tick(ev.playbackTime);
          if (!active || active.closed) return;
          const inp = ev.inputBuffer.getChannelData(0);
          if (lost) down.splice(inp[0]);
          fromReply(inp);
        };
      }
      downSource.connect(downNode);
      downNode.connect(zero);
    }

    function stop() {
      const end = up ? up.target : upNums.target;
      try { if (performance.now() - t0 > 20000 && end > 0) localStorage.setItem(linkKey, String(Math.round(end))); } catch (e) {}
      if (up) up.clear();
      if (upPort) upPort.onmessage = null;
      resetDownlink();
      try { upNode.disconnect(); } catch (e) {}
      detachOutput();
      try { zero.disconnect(); } catch (e) {}
      try { dest.stream.getTracks().forEach(t => t.stop()); } catch (e) {}
      try { ac.close(); } catch (e) {}
    }

    // The page's part of the summary (j_): per second figures over the Talk's length. j_wk first: the Machine keeps
    // the summary's first 120 numbers (80 before December 2026, which cut the reply's own off).
    function stats() {
      const secs = Math.max(0.001, (performance.now() - t0) / 1000);
      const ms = s => Math.round(s * 1000);
      const dnSecs = downAt < 0 ? secs : Math.max(0.001, (performance.now() - downAt) / 1000);
      const n = x => (Number.isFinite(x) ? x : 0);
      const u = up
        ? {under: up.underruns, mid: up.midUnderruns, target: up.target, skip: up.skips, drop: up.drops, drain: up.drainedMs, grow: up.grownMs, fill50: upFill.p(0.5), fill95: upFill.p(0.95)}
        : upNums;
      return {
        j_wk: worklet ? 1 : 0,
        j_secs: Math.round(secs),
        j_rate: rate,
        j_block: procSize,
        j_base_lat: ms(ac.baseLatency || 0),
        j_out_lat: ms(ac.outputLatency || 0),
        j_hidden: document.visibilityState === 'hidden' ? 1 : 0,
        j_up_pps: Math.round((upPackets / secs) * 10) / 10,
        j_up_gap50: upGaps.p(0.5), j_up_gap95: upGaps.p(0.95), j_up_gapmax: upGaps.max,
        j_up_late50: upLates.p(0.5), j_up_late95: upLates.p(0.95), j_up_latemax: upLates.max,
        j_up_in_hz: Math.round(upIn / secs), j_up_out_hz: Math.round(upOut / secs),
        j_up_fill50: n(u.fill50), j_up_fill95: n(u.fill95),
        j_up_under: n(u.under), j_up_mid: n(u.mid), j_up_target: n(u.target),
        j_up_skip: n(u.skip), j_up_drop: n(u.drop), j_up_drain: n(u.drain), j_up_grow: n(u.grow), j_odd: odd,
        // the fallback's callbacks only (the worklet loses none)
        ...(worklet ? {} : {
          j_up_cb95: upClock.gaps.p(0.95), j_up_cbmax: upClock.gaps.max, j_up_lost: upClock.skipped,
          j_dn_cb95: downClock.gaps.p(0.95), j_dn_cbmax: downClock.gaps.max, j_dn_lost: downClock.skipped,
        }),
        // since the reply's audio was attached: in_hz near 16000 there means the feed keeps real time; gated is the
        // silence not sent to the watch (so the watch's w_in_hz is out_hz less gated_hz)
        j_dn_secs: downAt < 0 ? 0 : Math.round((performance.now() - downAt) / 1000),
        j_dn_in_hz: Math.round(downIn / dnSecs), j_dn_out_hz: Math.round(downOut / dnSecs),
        j_dn_gated_hz: Math.round(downGated / dnSecs),
        // between two frames of the voice, its silences left out: over 60 ms means this page was held up
        j_dn_gap95: downGaps.p(0.95), j_dn_gapmax: downGaps.max,
        j_dn_pps: Math.round((downPackets / secs) * 10) / 10,
        j_dn_peak: downPeak, j_dn_clip: downClips, j_clears: clears,
        j_ans50: times.all.ans.p(0.5), j_ans_n: times.all.ans.n, j_look50: times.all.look.p(0.5), j_look_n: times.all.look.n, j_own50: times.all.own.p(0.5),
        ...rtc,
      };
    }

    // How far the watch is behind (ms): from the voice sounding here, through the watch's speaker and the owner's answer, to
    // their words reaching the voice. The watch's numbers come every 6 seconds; null without fresh ones.
    let far = null, farAt = 0;
    function watchNumbers(s) {
      const queue = s && (Number.isFinite(s.w_queue) ? s.w_queue : s.w_fill95);
      if (!Number.isFinite(queue) || !(s.w_rtt >= 0)) return;
      far = s.w_rtt + queue + (Number.isFinite(s.w_trk_buf) ? s.w_trk_buf : 160);
      farAt = performance.now();
    }
    function lag() {
      if (far === null || performance.now() - farAt > 20000) return null;
      const waits = up ? (up.queued * 1000) / rate : upNums.queue;
      return Math.max(400, Math.round(far + (Number.isFinite(waits) ? waits : 500) + 120)); // 120: a packet's own length, up and down
    }

    return {
      times,
      watchNumbers,
      lag,
      stream: dest.stream,
      pushUplinkPcm16,
      attachOutput,
      look,
      talkedOver,
      mute,
      stats,
      stop,
      worklet,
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
      // The voice's service ended the call and a new session goes on (gptAgain): the watch keeps what it shows
      ...(stateName === 'connecting' && v.from ? {again: true} : {}),
      main: !!v.main,
      muted: !!v.muted,
      todo_id: String(v.sid || ''),
      todo_title: titleOf(v),
      secs: v.state === 'live' ? Math.max(0, Math.floor(v.secs || 0)) : 0,
      limit: Math.max(60, Math.floor(v.limit || (v.main ? 1800 : 600))),
      warn: Math.max(0, Math.floor(v.warn || (v.main ? 1740 : 540))),
      asking,
      typing: typeof talkTyped === 'function',
      per_use: !!v.per_use,
      ...(typeof state === 'object' && state && state.robot_moods ? {moods: true, heard: !!v.speaking && !v.muted} : {}),
      undo: undoPayload(v, kind || '', wait || 0),
      error: stateName === 'error' ? String(v.error || '').slice(0, 240) : '',
    };
    if (active.words && stateName === 'live') {
      if (payload.main && payload.todo_id && payload.todo_title && active.about !== payload.todo_id) {
        active.about = payload.todo_id;
        active.wear.say({did: 'about', title: payload.todo_title});
      }
      if (active.undoKind !== kind && (kind === 'sent' || kind === 'failed' || kind === 'undone')) {
        active.wear.say({did: kind, title: payload.undo.label});
      }
      active.undoKind = kind;
    }
    const key = JSON.stringify(payload);
    if (active.lastKey === key) return;
    active.lastKey = key;
    postJson(payload);
    if (stateName === 'error') {
      active.closed = true;
      active.audio.stop();
    }
  }

  // What both sides said, what was done and what is being looked up, for the watch's Talk screen (it asks for them: words in
  // its start). At most every wordsMs, only what changed: a sentence that grows goes again as a whole. In memory only.
  function wordsFor(session) {
    const waiting = new Map();
    let count = 0, doing = '', sentDoing = '', timer = 0, last = 0;
    function flush() {
      timer = 0;
      if (active !== session) return;
      last = Date.now();
      const items = [];
      let size = 0;
      for (const [k, item] of waiting) {
        const n = JSON.stringify(item).length;
        if (items.length && size + n > WORDS_FRAME) break;
        items.push(item);
        size += n;
        waiting.delete(k);
      }
      if (!items.length && doing === sentDoing) return;
      sentDoing = doing;
      postJson({type: 'words', items, doing});
      if (waiting.size) later();
    }
    function later() {
      if (!timer) timer = setTimeout(flush, Math.max(0, session.wordsMs - (Date.now() - last)));
    }
    return {
      say(item) {
        const text = String(item.text || '');
        const out = item.did
          ? {k: 'd' + ++count, did: String(item.did), title: String(item.title || '').slice(0, 120), ...(item.until ? {until: String(item.until).slice(0, 40)} : {})}
          : {k: item.k || 'm' + ++count, mine: !!item.mine, ...(item.typed ? {typed: true} : {}), text: text.length > WORDS_MOST ? '…' + text.slice(-WORDS_MOST) : text};
        waiting.set(out.k, out);
        if (out.mine && !out.typed) session.audio?.times?.own();
        later();
      },
      step(name) {
        doing = STEPS[name] || (name ? 'look' : '');
        if (STEPS[name]) session.audio?.times?.looks(); // not 'look': the voice hands nearly every turn over to think
        later();
      },
      flush,
    };
  }

  async function typed(text) {
    if (!active || active.closed || typeof talk === 'undefined' || !talk || typeof talkTyped !== 'function') return;
    let how = 'gone';
    try { how = await talkTyped(talk, text); } catch (e) {}
    if (how !== 'sent') postJson({type: 'typed', how});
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
      audio = await createAudioBridge(msg.quick === true);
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
      words: null,
      wordsMs: msg.quick === true ? WORDS_QUICK_MS : WORDS_MS,
    };
    active = session;
    if (msg.words === true) session.words = wordsFor(session);

    const wear = {
      args: replace ? {surface: 'wear', replace: true} : {surface: 'wear'},
      langs: langs.length ? langs : [...(navigator.languages || [])].slice(0, 8),
      mic: async () => audio.stream,
      out: remoteStream => audio.attachOutput(remoteStream),
      lag: () => audio.lag(),
      ...(session.words ? {say: item => session.words.say(item), step: name => session.words.step(name)} : {}),
      // A draft waits for their OK: its page opens on the watch. Only with one that can (screen in its start): without
      // this the voice says that it is in the to-do
      ...(msg.screen === true ? {screen: id => { if (active === session && !session.closed) postJson({type: 'screen', todo_id: String(id || '')}); }} : {}),
      ev: type => {
        if (active !== session || session.closed) return;
        if (type === 'input_audio_buffer.speech_started' || type === 'output_audio_buffer.cleared') {
          audio.talkedOver(typeof talk !== 'undefined' && !!talk && !!talk.gpt);
        }
      },
      sync: (v, kind, wait) => {
        if (active !== session) return;
        if (v.id && v.id !== session.talkId) {
          session.talkId = v.id;
          passNumbers(session);
        }
        session.muted = !!v.muted;
        audio.mute(session.muted);
        sendState(v, kind, wait);
      },
      close: v => {
        if (active !== session || session.closed) return;
        if (session.words) session.words.flush();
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
  // The sound's numbers go to the Machine's log from the phone app itself (WearTalkReport), so they get there without
  // this page too: it only hands over which Talk this is, and its own numbers (j_). Numbers only: no audio, no words.
  async function passNumbers(session) {
    if (!session.talkId) return;
    try { await session.audio.look(typeof talk !== 'undefined' && talk ? talk.pc : null); } catch (e) {}
    let audio = {};
    try { audio = session.audio.stats(); } catch (e) {}
    postJson({type: 'numbers', id: session.talkId, audio});
  }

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
          active.audio.mute(active.muted);
          if (typeof talk !== 'undefined' && talk && typeof talkMute === 'function') {
            talkMute(talk, !!msg.muted);
          }
        }
        break;
      case 'stats':
        if (active && !active.closed) {
          active.audio.watchNumbers(msg.stats);
          passNumbers(active);
        }
        break;
      case 'undo':
        if (typeof talk !== 'undefined' && talk && typeof talkUndoSend === 'function') {
          talkUndoSend(talk).catch(() => {});
        }
        break;
      case 'typed':
        typed(typeof msg.text === 'string' ? msg.text : '');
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
