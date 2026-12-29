package computer.themachine.app.wear

/**
 * The watch's playout buffer for Talk's voice (16 kHz mono PCM16 from the phone). Packets arrive in bursts over the
 * Data Layer: measured on a watch, 40 ms packets came ~100 ms apart at p95 and up to ~600 ms apart at worst. A 60-120
 * ms buffer that skipped anything over 320 ms ran dry mid-word and then threw whole stretches of words away. Here:
 * - playback starts once [target] ms is queued, and again after running dry;
 * - the target follows how late packets come ([push], LateMeter): what the latest one lately was, and [ROOM_MS] more, up to
 *   [maxMs]; it comes down [CALM_MS_A_SECOND] a second, to [minMs]. So the buffer grows before it runs dry, not only after;
 * - running dry within speech (the voice back within [MID_DRY_MS], no silence before it: a late link) raises it by
 *   [STEP_UP_MS] too: late for a reason the packets' own times don't show;
 * - with more than [GROW_UNDER_MS] below the target waiting, silences play longer (every other chunk of one twice);
 * - a gap fades the last sample to silence over [FADE] samples (10 ms) and the next stretch fades in from it;
 * - only a backlog past [maxMs] + [SKIP_OVER_MS] (a stuck link, or the phone's clock far ahead) skips back to the
 *   target, spliced the same way; a burst after a stall plays on in full, and the pause after the reply drains it;
 * - with more than [DRAIN_OVER_MS] above the target waiting, silences play shorter: 10 ms of one goes for every 20 ms played;
 * - [pull] always fills its chunk (silence when dry), so the AudioTrack plays on without stopping.
 * Pure Kotlin, so JVM tests feed it jittery packet timing directly.
 */
class TalkPlayout(
    private val sampleRate: Int = WatchTalkProtocol.SAMPLE_RATE_HZ,
    private var minMs: Int = 160,
    startMs: Int = 300,
    private var maxMs: Int = 600,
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
    private var lateMs = (startMs - ROOM_MS).toDouble()
    private val targetMs: Int get() = (lateMs.toInt() + ROOM_MS).coerceIn(minMs, maxMs)
    private var held = false
    private var calm = CALM_MS_A_SECOND
    private var hushed = 0 // samples of silence just played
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

    /** Silence played longer to have more waiting, in ms. */
    @get:Synchronized
    var grownMs = 0
        private set

    /** The target to begin with: what the last talk on this link came to. */
    @Synchronized
    fun startFrom(ms: Int) {
        lateMs = (ms.coerceIn(minMs, maxMs) - ROOM_MS).toDouble()
    }

    /** Small sound on the link (Opus): a late packet is the exception, so less waits, and it comes down sooner.
     * What comes later than [QUICK_MAX_MS] is a stall: a break then, and not every answer later for the next one. */
    @Synchronized
    fun quick(startMs: Int) {
        minMs = QUICK_MIN_MS
        maxMs = QUICK_MAX_MS
        calm = QUICK_CALM
        startFrom(startMs)
    }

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

    /** A packet of little-endian PCM16 as it arrived, [late] ms after the quickest ones would have. */
    @Synchronized
    fun push(pcm16le: ByteArray, late: Int = 0) {
        lateMs = maxOf(late.coerceAtMost(maxMs - ROOM_MS).toDouble(), lateMs - calm * (pcm16le.size / 2.0 / sampleRate))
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
                lateMs = minOf(maxMs, targetMs + STEP_UP_MS).toDouble() - ROOM_MS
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
            val silent = len > maxOf(ten, out.size) && quiet(maxOf(ten, out.size))
            // Too little waits, and this is a silence: it plays now, and once more after
            held = silent && !held && len < samplesFor(targetMs - GROW_UNDER_MS)
            if (silent && len > samplesFor(targetMs + DRAIN_OVER_MS) + out.size) {
                head = (head + ten) % cap
                len -= ten
                splice = true
                drainedMs += 10
            }
            val take = minOf(out.size, len)
            val jump = if (splice && take > 0) last - ring[head] else 0
            splice = held
            var at = head
            while (i < take) {
                val s = ring[at].toInt()
                at = (at + 1) % cap
                out[i] = clip(if (i < FADE) s + jump * (FADE - i) / FADE else s)
                i++
            }
            if (held) {
                grownMs += take * 1000 / sampleRate
            } else {
                head = at
                len -= take
            }
            if (take > 0) last = out[take - 1].toInt()
            hushed = if ((0 until take).all { kotlin.math.abs(out[it].toInt()) <= HUSH_PEAK }) hushed + take else 0
            if (take < out.size) {
                playing = false
                underruns++
                // After a silence nobody hears it: the phone sends none past the first second, so this is no late link
                drySamples = if (hushed >= samplesFor(HUSHED_MS)) Long.MAX_VALUE else 0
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
        const val ROOM_MS = 40 // a packet
        const val GROW_UNDER_MS = 20
        const val MID_DRY_MS = 800 // the page sends a second of silence after a reply: dry for less is a late link
        const val HUSHED_MS = 400
        const val HUSH_PEAK = 33 // the page's own line for silence (wear-talk-bridge.js SILENCE_PEAK)
        const val SKIP_OVER_MS = 800
        const val CALM_MS_A_SECOND = 5 // stalls come every 8 to 12 s on a bad link: the next one still fits
        const val DRAIN_OVER_MS = 40
        const val QUICK_MIN_MS = 100
        const val QUICK_MAX_MS = 300
        const val QUICK_START_MS = 140
        const val QUICK_CALM = 20
        const val QUIET_MOST = 650.0 // never taken for silence above this (-34 dB)
    }
}
