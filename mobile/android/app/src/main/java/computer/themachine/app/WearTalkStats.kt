package computer.themachine.app

/**
 * Milliseconds 0-10000 counted per value (a longer one counts as 10000), for p50/p95/max without keeping every value:
 * bounded at 10001 counters however long a Talk runs.
 */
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
 * The phone's part (p_) of a watch Talk's audio summary, plus the watch's latest (w_) as it sent them: packet counts
 * and timing both ways, how long a write to the watch blocked, odd-sized payloads (a half sample: a click), reconnects.
 * Numbers only: no audio, no words. The page adds its own and posts one summary to the Machine's log at the end.
 */
class WearTalkStats(private val clockMs: () -> Long) {
    private val startedMs = clockMs()
    private val upGaps = MsHistogram()
    private val downGaps = MsHistogram()
    private val downWrites = MsHistogram()
    private var upPackets = 0
    private var downPackets = 0
    private var upLast = -1L
    private var downLast = -1L
    private var odd = 0
    private var cutMs = 0
    private var reconnects = 0
    private var watch: Map<String, Number> = emptyMap()

    @Synchronized
    fun up(bytes: Int) {
        val now = clockMs()
        if (upLast >= 0) upGaps.add(now - upLast)
        upLast = now
        upPackets++
        if (bytes % 2 != 0) odd++
    }

    @Synchronized
    fun down(bytes: Int, blockedMs: Long) {
        val now = clockMs()
        if (downLast >= 0) downGaps.add(now - downLast)
        downLast = now
        downPackets++
        downWrites.add(blockedMs)
        if (bytes % 2 != 0) odd++
    }

    /** Late sound of the voice left out so far (TalkSender). */
    @Synchronized
    fun cut(ms: Int) {
        cutMs = ms
    }

    @Synchronized
    fun reconnected() {
        reconnects++
    }

    /** The watch's own numbers (its "stats" message): only w_ names with numbers, at most [MAX_WATCH_KEYS]. */
    @Synchronized
    fun watch(raw: Map<String, Any?>) {
        watch = raw.entries.asSequence()
            .filter { (k, v) -> WATCH_KEY.matches(k) && v is Number }
            .take(MAX_WATCH_KEYS)
            .associate { (k, v) -> k to v as Number }
    }

    @Synchronized
    fun summary(): Map<String, Any?> {
        val secs = ((clockMs() - startedMs).coerceAtLeast(1L)) / 1000.0
        fun rate(n: Int) = Math.round(n / secs * 10.0) / 10.0
        return watch + linkedMapOf(
            "p_secs" to Math.round(secs),
            "p_up_pps" to rate(upPackets),
            "p_up_gap50" to upGaps.p(0.5),
            "p_up_gap95" to upGaps.p(0.95),
            "p_up_gapmax" to upGaps.max,
            "p_dn_pps" to rate(downPackets),
            "p_dn_gap50" to downGaps.p(0.5),
            "p_dn_gap95" to downGaps.p(0.95),
            "p_dn_gapmax" to downGaps.max,
            "p_dn_wr95" to downWrites.p(0.95),
            "p_dn_wrmax" to downWrites.max,
            "p_odd" to odd,
            "p_cut" to cutMs,
            "p_reconn" to reconnects,
        )
    }

    companion object {
        private val WATCH_KEY = Regex("w_[a-z0-9_]{1,30}")
        private const val MAX_WATCH_KEYS = 60
    }
}
