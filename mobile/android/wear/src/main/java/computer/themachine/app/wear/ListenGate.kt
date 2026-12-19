package computer.themachine.app.wear

import kotlin.math.log10
import kotlin.math.sqrt

/**
 * Listen all day (an owner-only experiment): which of the watch's microphone audio is kept. Pure Kotlin, fed 20 ms
 * frames of 16 kHz mono 16-bit PCM, so it is tested without a microphone.
 *
 * - Voice: a frame louder than the room's own level (the quietest frame of the last seconds) by [MARGIN_DB], and
 *   above [MIN_DB]. Quiet and steady noise are never kept: only voice, with [PRE_ROLL_MS] before it and [HANG_MS] after.
 * - Pieces: voice starts one; it ends after [QUIET_MS] without voice, or once it holds [MAX_PIECE_MS] of audio. Each piece
 *   goes to the Machine as its own recording; one with less than [MIN_KEEP_MS] of voice is dropped on the watch.
 */
class ListenGate {
    sealed class Event {
        /** A piece starts: its audio follows. */
        data object Start : Event()
        data class Audio(val pcm: ByteArray) : Event()
        /** The piece ends; [keep]: send it, else drop what the watch has of it. */
        data class End(val keep: Boolean) : Event()
    }

    private val blocks = ArrayDeque<Double>()
    private var blockMin = Double.MAX_VALUE
    private var blockFrames = 0
    private val preRoll = ArrayDeque<ByteArray>()
    private var inPiece = false
    private var hangLeftMs = 0
    private var quietMs = 0
    private var pieceAudioMs = 0
    private var voiceMs = 0

    /** One frame ([FRAME_BYTES] of PCM): what it starts, adds or ends. */
    fun feed(frame: ByteArray): List<Event> {
        val db = levelDb(frame)
        // The room's level: the quietest frame of the last few seconds. Speech always dips between words, so a long
        // talk never becomes the floor; a steady sound (a fan, traffic) does within [FLOOR_WINDOW_MS].
        blockMin = minOf(blockMin, db)
        if (++blockFrames == BLOCK_MS / FRAME_MS) {
            blocks.addLast(blockMin)
            while (blocks.size > FLOOR_WINDOW_MS / BLOCK_MS) blocks.removeFirst()
            blockMin = Double.MAX_VALUE
            blockFrames = 0
        }
        val floorDb = minOf(blocks.minOrNull() ?: db, blockMin)
        val voice = db >= MIN_DB && db >= floorDb + MARGIN_DB
        val out = mutableListOf<Event>()
        if (voice) {
            hangLeftMs = HANG_MS
            quietMs = 0
            voiceMs += FRAME_MS
            if (!inPiece) {
                inPiece = true
                pieceAudioMs = 0
                out += Event.Start
            }
            while (preRoll.isNotEmpty()) out += audio(preRoll.removeFirst())
            out += audio(frame)
        } else if (inPiece && hangLeftMs > 0) {
            hangLeftMs -= FRAME_MS
            out += audio(frame)
        } else {
            preRoll.addLast(frame)
            while (preRoll.size > PRE_ROLL_MS / FRAME_MS) preRoll.removeFirst()
            if (inPiece) quietMs += FRAME_MS
        }
        if (inPiece && (quietMs >= QUIET_MS || pieceAudioMs >= MAX_PIECE_MS)) out += end()
        return out
    }

    /** Pause or stop: the piece going on ends here (kept when it has enough voice). */
    fun flush(): List<Event> {
        preRoll.clear()
        return if (inPiece) listOf(end()) else emptyList()
    }

    private fun audio(frame: ByteArray): Event {
        pieceAudioMs += FRAME_MS
        return Event.Audio(frame)
    }

    private fun end(): Event {
        val keep = voiceMs >= MIN_KEEP_MS
        inPiece = false
        hangLeftMs = 0
        quietMs = 0
        voiceMs = 0
        pieceAudioMs = 0
        return Event.End(keep)
    }

    companion object {
        const val FRAME_MS = 20
        const val FRAME_BYTES = WatchProtocol.SAMPLE_RATE_HZ / 1000 * FRAME_MS * 2
        const val MARGIN_DB = 12.0
        const val MIN_DB = -55.0
        const val BLOCK_MS = 500
        const val FLOOR_WINDOW_MS = 3_000
        const val PRE_ROLL_MS = 300
        const val HANG_MS = 600
        const val QUIET_MS = 60_000
        const val MAX_PIECE_MS = 10 * 60_000
        const val MIN_KEEP_MS = 5_000

        /** The frame's level in dB below full scale (-100 for silence). */
        fun levelDb(frame: ByteArray): Double {
            var sum = 0.0
            var n = 0
            var i = 0
            while (i + 1 < frame.size) {
                val s = ((frame[i + 1].toInt() shl 8) or (frame[i].toInt() and 0xff)).toShort().toDouble()
                sum += s * s
                n++
                i += 2
            }
            if (n == 0 || sum == 0.0) return -100.0
            return 20 * log10(sqrt(sum / n) / 32768.0)
        }
    }
}
