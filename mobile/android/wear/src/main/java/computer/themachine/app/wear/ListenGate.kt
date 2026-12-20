package computer.themachine.app.wear

import kotlin.math.log10
import kotlin.math.sqrt

/**
 * Listen all day (an owner-only experiment): which of the watch's microphone audio is kept. Pure Kotlin, fed 20 ms
 * frames of 16 kHz mono 16-bit PCM, so it is tested without a microphone.
 *
 * - Voice: a frame louder than the room's own level (the quietest frame of the last seconds) by [MARGIN_DB], above
 *   [MIN_DB], and voiced: it repeats at a speaking pitch ([periodic]). Loudness alone let every rustle of a sleeve, step
 *   and clatter through on a real wrist, and a silent piece still costs a transcription. Quiet and noise are never
 *   kept: only voice, with [PRE_ROLL_MS] before it and [HANG_MS] after (which carries the consonants between).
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
    private var lastFrame: ByteArray? = null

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
        val loud = db >= MIN_DB && db >= floorDb + MARGIN_DB
        val voice = loud && periodic(lastFrame, frame)
        lastFrame = frame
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
        lastFrame = null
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
        const val MIN_KEEP_MS = 3_000 // voiced sound: about 10 to 15 seconds of talk
        const val MIN_PERIODICITY = 0.5
        private const val PITCH_MIN_LAG = 20 // 400 Hz at 8 kHz
        private const val PITCH_MAX_LAG = 114 // 70 Hz at 8 kHz

        /**
         * Voiced: the last 40 ms (the frame before and this one) repeat at a speaking pitch, 70 to 400 Hz. Its
         * normalized autocorrelation peaks at [MIN_PERIODICITY] or more at some lag in that range. Taken on the sample
         * differences (no hum or rumble, no offset) at 8 kHz, and asked only of loud frames, so it costs little.
         */
        fun periodic(before: ByteArray?, frame: ByteArray): Boolean {
            if (before == null) return false
            val n = (before.size + frame.size) / 4
            val x = DoubleArray(n)
            var prev = sample(before, 0)
            for (j in 0 until n) { // pairs of 16 kHz differences, averaged: a plain low-pass down to 8 kHz
                var sum = 0.0
                for (k in 0..1) {
                    val i = 2 * j + k
                    val s = if (i < before.size / 2) sample(before, i) else sample(frame, i - before.size / 2)
                    sum += s - prev
                    prev = s
                }
                x[j] = sum / 2
            }
            val energy = DoubleArray(n + 1) // running sums of squares, for each lag's two halves
            for (j in 0 until n) energy[j + 1] = energy[j] + x[j] * x[j]
            var best = 0.0
            for (lag in PITCH_MIN_LAG..minOf(PITCH_MAX_LAG, n / 2)) {
                var cross = 0.0
                for (j in 0 until n - lag) cross += x[j] * x[j + lag]
                val norm = sqrt(energy[n - lag] * (energy[n] - energy[lag]))
                if (norm > 0) best = maxOf(best, cross / norm)
            }
            return best >= MIN_PERIODICITY
        }

        private fun sample(pcm: ByteArray, i: Int): Double =
            ((pcm[2 * i + 1].toInt() shl 8) or (pcm[2 * i].toInt() and 0xff)).toShort().toDouble()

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
