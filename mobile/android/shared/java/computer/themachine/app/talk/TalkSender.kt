package computer.themachine.app.talk

/** Sound made small for the watch's link, and back: PCM16 at 16 kHz on this side of it. */
interface VoiceCodec {
    /** One packet for a whole number of 20 ms frames. Empty: nothing came out yet. */
    fun encode(pcm16: ByteArray): ByteArray

    fun decode(packet: ByteArray): ByteArray

    fun close()
}

/**
 * Sends Talk's sound over the Bluetooth link between the watch and the phone without a queue building up in it, for both
 * apps. Play services takes what is written at once and keeps it, so a link that falls behind can't be seen from the writes:
 * in one talk raw sound stood there for two seconds, with the words and the pings behind it. So about ten times a second a
 * packet asks the other side to confirm it ([asks] in [out]); with one unconfirmed for [AHEAD_MS], new sound waits here. What waits
 * longer than [WAITS_MS] is late sound nobody is helped with: a silence goes first, else the oldest.
 *
 * Until [start], and with an app from before this on the other side, every packet goes out at once as it always did.
 */
class TalkSender(
    private val clockMs: () -> Long,
    private val out: (packet: ByteArray, small: Boolean, ts: Int, asks: Boolean) -> Unit,
) {
    private class Waiting(val pcm: ByteArray, val ts: Int)
    private class Asked(val ts: Int, val atMs: Long)

    private val waiting = ArrayDeque<Waiting>()
    private val asked = ArrayDeque<Asked>()
    private var askedMs = -ASK_MS
    private var paced = false
    private var codec: VoiceCodec? = null

    /** Late sound left out so far. */
    @get:Synchronized
    var cutMs = 0
        private set

    /** The other side confirms packets, and reads small ones when [codec] is given. */
    @Synchronized
    fun start(codec: VoiceCodec?) {
        stop()
        paced = true
        this.codec = codec
    }

    /** A new channel, or none: nothing known of the other side. */
    @Synchronized
    fun stop() {
        waiting.clear()
        asked.clear()
        askedMs = clockMs() - ASK_MS
        paced = false
        codec = null
    }

    @Synchronized
    fun send(pcm16: ByteArray, ts: Int) {
        if (!paced) return out(pcm16, false, ts, false)
        waiting.addLast(Waiting(pcm16, ts))
        go()
        while (waiting.sumOf { ms(it.pcm) } > WAITS_MS) {
            val gone = waiting.firstOrNull { quiet(it.pcm) } ?: waiting.first()
            waiting.remove(gone)
            cutMs += ms(gone.pcm)
        }
    }

    /** The other side has everything up to the packet of [ts]. */
    @Synchronized
    fun confirmed(ts: Int) {
        while (asked.isNotEmpty() && ((ts - asked.first().ts) shl 1) >= 0) asked.removeFirst() // times run in 31 bits
        go()
    }

    /** Barge-in: what waits is not wanted any more. */
    @Synchronized
    fun clear() = waiting.clear()

    private fun go() {
        while (waiting.isNotEmpty()) {
            val now = clockMs()
            if (asked.isNotEmpty() && now - asked.first().atMs >= AHEAD_MS) return
            val next = waiting.removeFirst()
            val small = codec?.let { runCatching { it.encode(next.pcm) }.getOrElse { ByteArray(0) } }
            if (small != null && small.isEmpty()) continue
            val asks = now - askedMs >= ASK_MS
            if (asks) {
                askedMs = now
                asked.addLast(Asked(next.ts, now))
            }
            out(small ?: next.pcm, small != null, next.ts, asks)
        }
    }

    private fun ms(pcm: ByteArray) = pcm.size / BYTES_MS

    private fun quiet(pcm: ByteArray): Boolean {
        for (i in 0 until pcm.size - 1 step 2) {
            val s = ((pcm[i].toInt() and 0xFF) or (pcm[i + 1].toInt() shl 8))
            if (s > QUIET || s < -QUIET) return false
        }
        return true
    }

    companion object {
        const val AHEAD_MS = 250L
        const val WAITS_MS = 300
        const val ASK_MS = 100L
        const val QUIET = 400
        private const val BYTES_MS = 32 // 16 kHz, 16 bits
    }
}
