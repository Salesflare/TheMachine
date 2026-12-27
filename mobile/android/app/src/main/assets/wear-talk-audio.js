// Watch Talk audio on the phone, shared by two places: WearTalkHost injects it into the Machine's page ahead of
// wear-talk-bridge.js, and serves it at the page's own address (WEAR_TALK_AUDIO_PATH) for the page's AudioWorklet.
// In the worklet both directions run on the audio thread. The page's main thread used to move the audio itself
// (ScriptProcessorNode): whenever it came late (measured up to ~350 ms), a whole 64 ms block of the reply or of the
// watch's microphone was lost, a click every few seconds. Numbers only leave here: no audio is kept.
(function wearTalkAudio() {
  'use strict';
  // The watch's audio arrives in bursts over Bluetooth: measured, 40 ms packets ~45 ms apart typically, ~100 ms at
  // p95 and up to ~600 ms apart now and then. It plays out of a buffer that starts once its target is queued, and again
  // after running dry:
  // - running dry mid-speech (the voice back within MID_DRY_MS) raises the target by STEP_UP_MS up to MAX_MS;
  //   CALM_SECONDS without one lowers it by STEP_DOWN_MS to MIN_MS;
  // - a gap fades out and the next stretch fades in from the last sample played (FADE, 10 ms): no click;
  // - only a backlog past MAX_MS + SKIP_OVER_MS (a stuck link) skips back to the target, spliced the same way;
  // - with more than DRAIN_OVER_MS above the target waiting, silences play shorter: 10 ms of one goes for every 20 ms played.
  //   The microphone never pauses, so without this a late packet's delay stayed for the rest of the Talk.
  const MIN_MS = 160;
  const START_MS = 200;
  const MAX_MS = 500;
  const STEP_UP_MS = 100;
  const STEP_DOWN_MS = 20;
  const MID_DRY_MS = 800;
  const SKIP_OVER_MS = 800;
  const CALM_SECONDS = 20;
  const FADE = 160;
  const DRAIN_OVER_MS = 40;
  const QUIET_MOST = 0.02; // never taken for silence above this, however loud the room (full scale is 1)

  // The playout buffer for the watch's microphone: push() as packets arrive, pull() fills each audio block.
  function playoutBuffer(rate, block) {
    const samples = ms => Math.ceil((rate * ms) / 1000);
    const cap = samples(MAX_MS + SKIP_OVER_MS) + block + rate; // room for a burst of a second past the skip line
    const ring = new Float32Array(cap);
    let head = 0, len = 0, playing = false, last = 0, underruns = 0, mid = 0, skips = 0, drops = 0, drained = 0;
    let floor = QUIET_MOST, since = 0; // floor: how loud its silence is; since: samples played since the last 10 ms that went
    let target = START_MS, calm = 0, dry = Infinity; // dry: silence played since running dry (Infinity: not dry)
    function push(sample) {
      if (len >= cap) { head = (head + 1) % cap; len--; drops++; }
      ring[(head + len) % cap] = sample;
      len++;
    }
    // Whether the next 10 ms are as quiet as this sound's own silences: the quietest lately, and a little above
    function quiet(n) {
      let peak = 0;
      for (let i = 0; i < n; i++) peak = Math.max(peak, Math.abs(ring[(head + i) % cap]));
      floor = Math.min(QUIET_MOST, Math.max(0.0005, Math.min(peak, floor * 1.002)));
      return peak <= Math.min(QUIET_MOST, floor * 2.5);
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
        since += out.length;
        const ten = samples(10);
        if (len > ten && quiet(ten) && since >= 2 * ten && len > samples(target + DRAIN_OVER_MS) + block) {
          head = (head + ten) % cap;
          len -= ten;
          splice = true;
          drained++;
          since = 0;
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
      get drainedMs() { return drained * 10; },
    };
  }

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

  if (typeof registerProcessor === 'function') {
    // The watch's microphone into the Talk: the page posts each packet (Float32Array at this rate) as it arrives, and
    // {muted}; the audio thread plays them out of the buffer, so a late main thread only delays a packet.
    registerProcessor('wear-talk-up', class extends AudioWorkletProcessor {
      constructor() {
        super();
        this.buf = playoutBuffer(sampleRate, 128);
        this.fill = msHist();
        this.muted = false;
        this.blocks = 0;
        this.port.onmessage = e => {
          const d = e.data;
          if (d instanceof Float32Array) {
            for (let i = 0; i < d.length; i++) this.buf.push(d[i]);
          } else if (d && typeof d.muted === 'boolean') {
            this.muted = d.muted;
          }
        };
      }
      process(inputs, outputs) {
        const out = outputs[0] && outputs[0][0];
        if (!out) return true;
        if (this.muted) {
          this.buf.clear();
          this.buf.pull(out); // fades from the last sample to silence: a mute mid-word is no click
        } else {
          this.fill.add((this.buf.queued * 1000) / sampleRate);
          this.buf.pull(out);
        }
        // its numbers for the summary: at once, then about once a second
        if (this.blocks++ % Math.round(sampleRate / 128) === 0) {
          const b = this.buf;
          this.port.postMessage({under: b.underruns, mid: b.midUnderruns, target: b.target, skip: b.skips, drop: b.drops, drain: b.drainedMs,
            queue: Math.round((b.queued * 1000) / sampleRate),
            fill50: this.fill.p(0.5), fill95: this.fill.p(0.95)});
        }
        return true;
      }
    });
    // The reply for the watch: copied off the audio thread in blocks of about 40 ms and posted to the page, which
    // makes the watch's frames. A late main thread only gets them late; none are lost.
    registerProcessor('wear-talk-down', class extends AudioWorkletProcessor {
      constructor() {
        super();
        this.size = 128 * Math.max(1, Math.round((sampleRate * 0.04) / 128));
        this.acc = new Float32Array(this.size);
        this.at = 0;
      }
      process(inputs) {
        const ch = inputs[0] && inputs[0][0];
        if (!ch) return true;
        for (let i = 0; i < ch.length; i++) {
          this.acc[this.at++] = ch[i];
          if (this.at === this.size) {
            this.port.postMessage(this.acc, [this.acc.buffer]);
            this.acc = new Float32Array(this.size);
            this.at = 0;
          }
        }
        return true;
      }
    });
  } else if (typeof window === 'object') {
    // The page: the bridge's fallback (a WebView without AudioWorklet) and its tests use the same buffer
    window.__wearTalkPlayout = playoutBuffer;
    window.__wearTalkHist = msHist;
  }
})();
