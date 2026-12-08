package computer.themachine.app.wear

/**
 * The watch's playout buffer for Talk's voice (16 kHz mono PCM16 from the phone). Packets arrive in bursts over the
 * Data Layer (Bluetooth rounds, a busy phone); writing each one straight to the AudioTrack ran it dry between bursts,
 * and every underrun was a click. Here:
 * - playback starts once [targetMs] is queued, and again after running dry (a short gap, never a click per packet);
 * - a gap fades the last sample to silence and the next stretch fades in from it ([FADE] samples);
 * - the target adapts between [minMs] and [maxMs]: up after a gap, slowly back down after a calm stretch;
 * - more than [maxMs] + [SKEW_MS] queued (the phone's clock a little ahead) skips back to the target, spliced the same way;
 * - [pull] always fills its chunk (silence when dry), so the AudioTrack plays on without stopping.
 * Pure Kotlin, so JVM tests feed it jittery packet timing directly.
 */
class TalkPlayout(
    private val sampleRate: Int = WatchTalkProtocol.SAMPLE_RATE_HZ,
    private val minMs: Int = 60,
    private val maxMs: Int = 120,
) {
    private val cap = sampleRate // one second: a longer burst loses its oldest samples
    private val ring = ShortArray(cap)
    private var head = 0
    private var len = 0
    private var playing = false
    private var splice = false
    private var last = 0
    private var targetMs = minMs
    private var calmSamples = 0L

    @get:Synchronized
    var underruns = 0
        private set

    /** Skipped back to the target (the phone's clock ahead). */
    @get:Synchronized
    var skips = 0
        private set

    /** Samples lost to a full ring (a burst of more than a second). */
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

    /** Fills [out] with what plays next. Returns true when any of it was voice. */
    @Synchronized
    fun pull(out: ShortArray): Boolean {
        var i = 0
        if (!playing && len >= samplesFor(targetMs)) {
            playing = true
            splice = true
        }
        if (playing) {
            if (len > samplesFor(maxMs + SKEW_MS)) {
                val drop = len - samplesFor(targetMs)
                head = (head + drop) % cap
                len -= drop
                splice = true
                skips++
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
                calmSamples = 0
                targetMs = minOf(maxMs, targetMs + STEP_MS)
            } else {
                calmSamples += take
                if (calmSamples >= sampleRate * CALM_SECONDS && targetMs > minMs) {
                    targetMs = maxOf(minMs, targetMs - STEP_MS / 2)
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
        last = out[out.size - 1].toInt()
        return voiced
    }

    /** Barge-in: what's queued goes; what's playing fades out (no hard cut). */
    @Synchronized
    fun clear() {
        head = 0
        len = 0
        playing = false
    }

    private fun clip(v: Int): Short = v.coerceIn(Short.MIN_VALUE.toInt(), Short.MAX_VALUE.toInt()).toShort()

    companion object {
        const val FADE = 48 // 3 ms at 16 kHz
        const val STEP_MS = 20
        const val SKEW_MS = 200
        const val CALM_SECONDS = 10
    }
}
