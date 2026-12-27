package computer.themachine.app.wear

/**
 * The watch's playout buffer for Talk's voice (16 kHz mono PCM16 from the phone). Packets arrive in bursts over the
 * Data Layer: measured on a watch, 40 ms packets came ~100 ms apart at p95 and up to ~600 ms apart at worst. A 60-120
 * ms buffer that skipped anything over 320 ms ran dry mid-word and then threw whole stretches of words away. Here:
 * - playback starts once [target] ms is queued, and again after running dry;
 * - running dry within speech (the voice back within [MID_DRY_MS]: a late link, not the end of a reply) raises the
 *   target by [STEP_UP_MS] up to [maxMs]; [CALM_SECONDS] without one lowers it by [STEP_DOWN_MS] to [minMs];
 * - a gap fades the last sample to silence over [FADE] samples (10 ms) and the next stretch fades in from it;
 * - only a backlog past [maxMs] + [SKIP_OVER_MS] (a stuck link, or the phone's clock far ahead) skips back to the
 *   target, spliced the same way; a burst after a stall plays on in full, and the pause after the reply drains it;
 * - with more than [DRAIN_OVER_MS] above the target waiting, silences play shorter: 10 ms of one goes for every 20 ms played;
 * - [pull] always fills its chunk (silence when dry), so the AudioTrack plays on without stopping.
 * Pure Kotlin, so JVM tests feed it jittery packet timing directly.
 */
class TalkPlayout(
    private val sampleRate: Int = WatchTalkProtocol.SAMPLE_RATE_HZ,
    private val minMs: Int = 160,
    startMs: Int = 200,
    private val maxMs: Int = 500,
) {
    private val cap = sampleRate * 2 // two seconds; past that the oldest samples go
    private val ring = ShortArray(cap)
    private var head = 0
    private var len = 0
    private var playing = false
    private var splice = false
    private var last = 0
    private var floor = QUIET_MOST
    private var worst = 0
    private var targetMs = startMs
    private var calmSamples = 0L
    private var drySamples = Long.MAX_VALUE // silence played since the voice ran dry (MAX: not after a dry run)

    @get:Synchronized
    var underruns = 0
        private set

    /** Ran dry and the voice came back within [MID_DRY_MS]: the link was late mid-speech. */
    @get:Synchronized
    var midUnderruns = 0
        private set

    /** Skipped back to the target (a backlog of more than [maxMs] + [SKIP_OVER_MS]). */
    @get:Synchronized
    var skips = 0
        private set

    /** Silence that went to catch up, in ms. */
    @get:Synchronized
    var drainedMs = 0
        private set

    /** The most that waited (ms) since this was last asked. */
    @Synchronized
    fun worstQueueMs(): Int = worst.also { worst = 0 }

    /** Samples lost to a full ring. */
    @get:Synchronized
    var drops = 0
        private set

    @get:Synchronized
    val queuedSamples: Int get() = len

    @get:Synchronized
    val target: Int get() = targetMs

    private fun samplesFor(ms: Int): Int = sampleRate * ms / 1000

    /** A packet of little-endian PCM16 as it arrived. */
    @Synchronized
    fun push(pcm16le: ByteArray) {
        var i = 0
        while (i + 1 < pcm16le.size) {
            val s = ((pcm16le[i].toInt() and 0xFF) or (pcm16le[i + 1].toInt() shl 8)).toShort()
            if (len == cap) {
                head = (head + 1) % cap
                len--
                splice = true
                drops++
            }
            ring[(head + len) % cap] = s
            len++
            i += 2
        }
    }

    /** Whether the next [n] samples are as quiet as this sound's own silences: the quietest lately, and a little above. */
    private fun quiet(n: Int): Boolean {
        var peak = 0
        for (i in 0 until n) peak = maxOf(peak, kotlin.math.abs(ring[(head + i) % cap].toInt()))
        floor = minOf(QUIET_MOST, maxOf(16.0, minOf(peak.toDouble(), floor * 1.005)))
        return peak <= minOf(QUIET_MOST, floor * 2.5)
    }

    /** Fills [out] with what plays next. Returns true when any of it was voice. */
    @Synchronized
    fun pull(out: ShortArray): Boolean {
        var i = 0
        if (!playing && len >= samplesFor(targetMs)) {
            if (drySamples < samplesFor(MID_DRY_MS)) {
                midUnderruns++
                targetMs = minOf(maxMs, targetMs + STEP_UP_MS)
                calmSamples = 0
            }
            playing = true
            splice = true
            drySamples = Long.MAX_VALUE
        }
        if (playing) {
            if (len > samplesFor(maxMs + SKIP_OVER_MS)) {
                val drop = len - samplesFor(targetMs)
                head = (head + drop) % cap
                len -= drop
                splice = true
                skips++
            }
            worst = maxOf(worst, len * 1000 / sampleRate)
            val ten = samplesFor(10)
            if (len > ten && quiet(ten) && len > samplesFor(targetMs + DRAIN_OVER_MS) + out.size) {
                head = (head + ten) % cap
                len -= ten
                splice = true
                drainedMs += 10
            }
            val take = minOf(out.size, len)
            val jump = if (splice && take > 0) last - ring[head] else 0
            splice = false
            while (i < take) {
                val s = ring[head].toInt()
                head = (head + 1) % cap
                out[i] = clip(if (i < FADE) s + jump * (FADE - i) / FADE else s)
                i++
            }
            len -= take
            if (take > 0) last = out[take - 1].toInt()
            if (take < out.size) {
                playing = false
                underruns++
                drySamples = 0
            } else {
                calmSamples += take
                if (calmSamples >= sampleRate.toLong() * CALM_SECONDS && targetMs > minMs) {
                    targetMs = maxOf(minMs, targetMs - STEP_DOWN_MS)
                    calmSamples = 0
                }
            }
        }
        val voiced = i > 0
        var k = 0
        while (i < out.size) {
            out[i] = clip(if (k < FADE) last * (FADE - k) / FADE else 0)
            i++
            k++
        }
        if (!playing && drySamples != Long.MAX_VALUE) drySamples += k
        last = out[out.size - 1].toInt()
        return voiced
    }

    /** Barge-in: what's queued goes; what's playing fades out (no hard cut). Not a late link: the target stays. */
    @Synchronized
    fun clear() {
        head = 0
        len = 0
        playing = false
        drySamples = Long.MAX_VALUE
    }

    private fun clip(v: Int): Short = v.coerceIn(Short.MIN_VALUE.toInt(), Short.MAX_VALUE.toInt()).toShort()

    companion object {
        const val FADE = 160 // 10 ms at 16 kHz: a gap is a soft dip, not a click
        const val STEP_UP_MS = 100
        const val STEP_DOWN_MS = 20
        const val MID_DRY_MS = 800 // the page sends a second of silence after a reply: dry for less is a late link
        const val SKIP_OVER_MS = 800
        const val CALM_SECONDS = 20
        const val DRAIN_OVER_MS = 40
        const val QUIET_MOST = 650.0 // never taken for silence above this (-34 dB)
    }
}
