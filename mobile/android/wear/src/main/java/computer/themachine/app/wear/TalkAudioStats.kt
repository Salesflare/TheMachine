package computer.themachine.app.wear

/** Milliseconds 0-10000 counted per value (a longer one counts as 10000): p50/p95/max in 10001 counters. */
class MsHistogram {
    private val counts = IntArray(MOST + 1)
    var n = 0
        private set
    var max = 0
        private set

    @Synchronized
    fun add(ms: Long) {
        val v = ms.coerceIn(0L, MOST.toLong()).toInt()
        counts[v]++
        n++
        if (v > max) max = v
    }

    @Synchronized
    fun p(q: Double): Int {
        if (n == 0) return 0
        val k = kotlin.math.ceil(q * n).toInt().coerceAtLeast(1)
        var s = 0
        for (i in counts.indices) {
            s += counts[i]
            if (s >= k) return i
        }
        return MOST
    }

    private companion object {
        const val MOST = 10_000 // a second hid how far behind a link really was
    }
}

/**
 * The watch's part (w_) of a Talk's audio summary, sent to the phone now and then and before the end; the phone
 * passes it on to the Machine's log. Numbers only: no audio, no words.
 * - the link: how late the voice's packets came (late: against the quickest ones, so pauses don't count), and a ping's round
 *   trip while the voice comes in (rttv) and while it doesn't (rttq): slower with it means the sound is too much for the link;
 * - voice in from the phone: packets and their spacing, odd-sized payloads (a half sample: a click), peak and
 *   full-scale samples, the playout buffer's fill each 20 ms, its underruns, skips and overflow drops, clears;
 * - the AudioTrack: its real rate and buffer, how long each write blocked, Android's own underrun count;
 * - felt: from the end of the person's words to the first sound of the answer, and own: to their words on the screen (TalkFelt);
 * - the microphone: its real rate, frames sent, the spacing of full frames, how long a send blocked (a long one
 *   overruns the recorder), peak and full-scale samples; echo canceller and noise suppressor state.
 */
class TalkAudioStats(private val clockMs: () -> Long, private val sampleRate: Int = WatchTalkProtocol.SAMPLE_RATE_HZ) {
    private val startedMs = clockMs()
    private val inGaps = MsHistogram()
    private val fill = MsHistogram()
    private val lates = MsHistogram()
    private val tripsVoice = MsHistogram()
    private val tripsQuiet = MsHistogram()
    private val trackWrites = MsHistogram()
    private val micGaps = MsHistogram()
    private val micSends = MsHistogram()
    private var inPackets = 0
    private var inSamples = 0L
    private var inLast = -1L
    private var odd = 0
    private var inPeak = 0
    private var inClips = 0
    private var outSamples = 0L
    private var micFrames = 0
    private var micLast = -1L
    private var micPeak = 0
    private var micClips = 0
    private var clears = 0
    private var reconnects = 0
    private val fixed = LinkedHashMap<String, Number>()

    /** What the person waits for. */
    val felt = TalkFelt(clockMs)

    @Synchronized
    fun voiceIn(pcm16le: ByteArray, late: Int = 0) {
        val now = clockMs()
        lates.add(late.toLong())
        if (inLast >= 0) inGaps.add(now - inLast)
        inLast = now
        inPackets++
        if (pcm16le.size % 2 != 0) odd++
        inSamples += pcm16le.size / 2
        val (peak, clips) = levels(pcm16le)
        if (peak > inPeak) inPeak = peak
        inClips += clips
    }

    /** A ping's round trip. */
    @Synchronized
    fun trip(ms: Int) {
        (if (inLast >= 0 && clockMs() - inLast < 500) tripsVoice else tripsQuiet).add(ms.toLong())
    }

    /**
     * One 20 ms write to the AudioTrack: what was queued before it (-1: silence played, not counted in the fill),
     * and how long the write blocked.
     */
    @Synchronized
    fun played(samples: Int, queuedSamples: Int, blockedMs: Long) {
        if (queuedSamples >= 0) fill.add(queuedSamples * 1000L / sampleRate)
        trackWrites.add(blockedMs)
        outSamples += samples
    }

    @Synchronized
    fun micFrame(pcm16le: ByteArray, sendBlockedMs: Long) {
        val now = clockMs()
        if (micLast >= 0) micGaps.add(now - micLast)
        micLast = now
        micFrames++
        micSends.add(sendBlockedMs)
        val (peak, clips) = levels(pcm16le)
        if (peak > micPeak) micPeak = peak
        felt.mic(peak, pcm16le.size / 2 * 1000 / sampleRate)
        micClips += clips
    }

    /** The mic stopped (mute, reconnect): the next frame's spacing doesn't count the pause. */
    @Synchronized
    fun micPaused() {
        micLast = -1
    }

    @Synchronized
    fun cleared() {
        clears++
    }

    @Synchronized
    fun reconnected() {
        reconnects++
        inLast = -1
    }

    /** Settings as they really came out (rates, buffer, route, effects), and counters Android keeps. */
    @Synchronized
    fun set(key: String, value: Number) {
        fixed["w_$key"] = value
    }

    @Synchronized
    fun summary(underruns: Int, skips: Int, drops: Int): Map<String, Number> {
        val secs = ((clockMs() - startedMs).coerceAtLeast(1L)) / 1000.0
        fun rate(n: Long) = Math.round(n / secs)
        fun perSec(n: Int) = Math.round(n / secs * 10.0) / 10.0
        return LinkedHashMap<String, Number>(fixed).apply {
            put("w_secs", Math.round(secs))
            put("w_in_pps", perSec(inPackets))
            put("w_in_gap50", inGaps.p(0.5))
            put("w_in_gap95", inGaps.p(0.95))
            put("w_in_gapmax", inGaps.max)
            put("w_late50", lates.p(0.5))
            put("w_late95", lates.p(0.95))
            put("w_latemax", lates.max)
            put("w_rttv50", tripsVoice.p(0.5))
            put("w_rttv95", tripsVoice.p(0.95))
            put("w_rttq50", tripsQuiet.p(0.5))
            put("w_rttq95", tripsQuiet.p(0.95))
            put("w_in_hz", rate(inSamples))
            put("w_out_hz", rate(outSamples))
            put("w_odd", odd)
            put("w_in_peak", inPeak)
            put("w_in_clip", inClips)
            put("w_fill50", fill.p(0.5))
            put("w_fill95", fill.p(0.95))
            put("w_under", underruns)
            put("w_skip", skips)
            put("w_drop", drops)
            put("w_clears", clears)
            put("w_wr95", trackWrites.p(0.95))
            put("w_wrmax", trackWrites.max)
            put("w_mic_fps", perSec(micFrames))
            put("w_mic_gap95", micGaps.p(0.95))
            put("w_mic_gapmax", micGaps.max)
            put("w_mic_send95", micSends.p(0.95))
            put("w_mic_sendmax", micSends.max)
            put("w_mic_peak", micPeak)
            put("w_mic_clip", micClips)
            put("w_reconn", reconnects)
            put("w_felt50", felt.sound.p(0.5))
            put("w_felt95", felt.sound.p(0.95))
            put("w_felt_n", felt.sound.n)
            put("w_own50", felt.words.p(0.5))
            put("w_own95", felt.words.p(0.95))
        }
    }

    private fun levels(pcm16le: ByteArray): Pair<Int, Int> {
        var peak = 0
        var clips = 0
        var i = 0
        while (i + 1 < pcm16le.size) {
            val s = (pcm16le[i].toInt() and 0xFF) or (pcm16le[i + 1].toInt() shl 8)
            val a = kotlin.math.abs(s.toShort().toInt())
            if (a > peak) peak = a
            if (a >= Short.MAX_VALUE) clips++
            i += 2
        }
        return peak to clips
    }
}
