package computer.themachine.app.wear

/**
 * How late each packet of a steady stream is (ms): against the quickest one of the last 15 to 30 seconds, from the sender's
 * time in the frame. The two clocks needn't agree, and a pause in the stream counts for nothing, as spacing between
 * packets would.
 */
class LateMeter {
    private var first = 0
    private var started = false
    private var quickest = 0
    private var before = 0
    private var sinceMs = 0

    @Synchronized
    fun late(sentTs: Int, nowTs: Int): Int {
        if (!started) {
            started = true
            first = nowTs - sentTs
            quickest = 0
            before = 0
            sinceMs = nowTs
        }
        // both times run in 31 bits: so does their difference
        val off = ((nowTs - sentTs - first) shl 1) shr 1
        if (((nowTs - sinceMs) and Int.MAX_VALUE) > WINDOW_MS) {
            before = quickest
            quickest = off
            sinceMs = nowTs
        }
        quickest = minOf(quickest, off)
        return off - minOf(quickest, before)
    }

    /** A new channel: nothing known of it yet. */
    @Synchronized
    fun reset() {
        started = false
    }

    private companion object {
        const val WINDOW_MS = 15_000
    }
}
