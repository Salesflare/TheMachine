package computer.themachine.app.wear

import kotlin.math.log10
import kotlin.math.sqrt

/**
 * Listen all day (an owner-only experiment): which of the watch's microphone audio is kept. Pure Kotlin, fed 20 ms
 * frames of 16 kHz mono 16-bit PCM, so it is tested without a microphone.
 *
 * - Voice: a frame louder than the room's own level (the quietest frame of the last seconds) by [MARGIN_DB], above
 *   [MIN_DB], and voiced: it repeats at a speaking pitch ([pitchLag]). Loudness alone let every rustle of a sleeve, step
 *   and clatter through on a real wrist, and a silent piece still costs a transcription. Quiet and noise are never
 *   kept: only voice, with [PRE_ROLL_MS] before it and [HANG_MS] after (which carries the consonants between).
 * - And speech-like: a voiced frame counts only among others ([MIN_VOICED_RECENT] of the last [RECENT_FRAMES]) and while
 *   the pitch moves ([MIN_PITCH_SPREAD_PERCENT] across the last voiced frames), as a voice's does. A pitch alone kept a fan's hum,
 *   a fridge, a step ringing through the watch's case: a lone voiced frame every second, with the pre-roll and hang
 *   around it, made a piece of nonstop audio, and the watch sent 30 seconds every 30 seconds that transcribed to nothing.
 * - And not music: speech falls quiet between syllables and words, music and a TV's soundtrack hardly do. A piece whose
 *   loud seconds dip under half their level in fewer than [MUSIC_LOW_PERCENT] of their frames is dropped, as soon as
 *   [MUSIC_CHECK_MS] show it (a moving pitch alone kept music on a real wrist, which transcribed to nothing). For
 *   [MUSIC_HOLD_MS] of heard audio after, no piece starts and nothing wakes the microphone, so it samples through the
 *   music instead of staying on. A TV's talk dips like talk and is kept.
 * - Pieces: voice starts one; it ends after [QUIET_MS] without voice, or once it holds [MAX_PIECE_MS] of audio. Each piece
 *   goes to the Machine as its own recording; one with less than [MIN_KEEP_MS] of voice, or voice in under
 *   [MIN_VOICE_PERCENT] of its audio, is dropped on the watch.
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
    /** A piece is going on (ListenDuty keeps the microphone on all the while). */
    var inPiece = false
        private set
    /** The last frame was loud above the room. */
    var loud = false
        private set
    /** Possible voice, the cheap check that wakes the microphone (ListenDuty): loud, and not just after music. */
    val possibleVoice: Boolean get() = loud && musicHoldMs <= 0
    private var musicHoldMs = 0 // after music was dropped: heard audio before a new piece may start
    // Music: each second of the piece's audio, its frames' levels; frames under half the second's mean are low
    private val second = DoubleArray(1000 / FRAME_MS)
    private var secondFrames = 0
    private var secondVoiced = false // any voiced frame: a second of only the room's noise says nothing
    private var lowFrames = 0 // in the piece's loud seconds
    private var loudSecondFrames = 0
    private var pieceMs = 0
    private var hangLeftMs = 0
    private var quietMs = 0
    private var pieceAudioMs = 0
    private var voiceMs = 0
    private var lastFrame: ByteArray? = null
    private var recent = 0 // the last [RECENT_FRAMES] frames, a bit each: voiced
    private val lags = ArrayDeque<Int>() // the pitch periods of the last voiced frames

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
        loud = db >= MIN_DB && db >= floorDb + MARGIN_DB
        val lag = if (loud) pitchLag(lastFrame, frame) else 0
        lastFrame = frame
        recent = ((recent shl 1) or (if (lag > 0) 1 else 0)) and ((1 shl RECENT_FRAMES) - 1)
        if (lag > 0) {
            lags.addLast(lag)
            if (lags.size > PITCH_HISTORY) lags.removeFirst()
        }
        if (musicHoldMs > 0) musicHoldMs -= FRAME_MS
        val voice = lag > 0 && musicHoldMs <= 0 && Integer.bitCount(recent) >= MIN_VOICED_RECENT && pitchMoves()
        if (!voice && !inPiece) { // the usual case, quiet or noise: nothing to say, no list made
            preRoll.addLast(frame)
            while (preRoll.size > PRE_ROLL_MS / FRAME_MS) preRoll.removeFirst()
            return emptyList()
        }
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
        if (inPiece) {
            pieceMs += FRAME_MS
            second[secondFrames++] = db
            if (lag > 0) secondVoiced = true
            if (secondFrames == second.size) countSecond()
        }
        if (inPiece && (quietMs >= QUIET_MS || pieceAudioMs >= MAX_PIECE_MS)) {
            out += end()
        } else if (inPiece && pieceMs >= MUSIC_CHECK_MS && music()) { // dropped as soon as it shows: the mic can rest
            out += end()
            musicHoldMs = MUSIC_HOLD_MS
        }
        return out
    }

    /** A second of the piece: when loud, how many of its frames dip under half its mean level (speech's do, often). */
    private fun countSecond() {
        var mean = 0.0
        for (d in second) mean += Math.pow(10.0, d / 20)
        mean /= second.size
        if (secondVoiced && 20 * log10(mean) >= MIN_DB + MUSIC_LOUD_DB) {
            for (d in second) if (Math.pow(10.0, d / 20) < mean / 2) lowFrames++
            loudSecondFrames += second.size
        }
        secondFrames = 0
        secondVoiced = false
    }

    /**
     * Music or a TV's soundtrack: hardly a dip in its loud seconds. Speech falls quiet between syllables and words
     * (a fifth to two fifths of its frames under half the second's mean on real recordings, music a tenth to a sixth).
     */
    private fun music(): Boolean =
        loudSecondFrames >= MUSIC_MIN_SECONDS * second.size && lowFrames * 100 < loudSecondFrames * MUSIC_LOW_PERCENT

    /** Pause or stop: the piece going on ends here (kept when it has enough voice). */
    fun flush(): List<Event> {
        gap()
        return if (inPiece) listOf(end()) else emptyList()
    }

    /**
     * The microphone rested between two samples (ListenDuty): the frames before it aren't next to the ones after, so
     * no pre-roll or pitch is carried over. The room's level is: it changes slowly.
     */
    fun gap() {
        preRoll.clear()
        lastFrame = null
        recent = 0
        lags.clear()
        loud = false
    }

    /**
     * A voice's pitch moves; a hum's, a tone's or a ringing case's stays put. Periods an octave apart count as one (a
     * hum's best period jumps between them), so each is folded into one octave before the spread is taken.
     */
    private fun pitchMoves(): Boolean {
        if (lags.size < MIN_VOICED_RECENT) return false
        var lo = Int.MAX_VALUE
        var hi = 0
        for (l in lags) {
            var folded = l
            while (folded * 2 <= PITCH_MAX_LAG) folded *= 2
            lo = minOf(lo, folded)
            hi = maxOf(hi, folded)
        }
        return (hi - lo) * 100 >= lo * MIN_PITCH_SPREAD_PERCENT
    }

    private fun audio(frame: ByteArray): Event {
        pieceAudioMs += FRAME_MS
        return Event.Audio(frame)
    }

    private fun end(): Event {
        val keep = voiceMs >= MIN_KEEP_MS && voiceMs * 100 >= pieceAudioMs * MIN_VOICE_PERCENT && !music()
        inPiece = false
        secondFrames = 0
        secondVoiced = false
        lowFrames = 0
        loudSecondFrames = 0
        pieceMs = 0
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
        const val MIN_VOICE_PERCENT = 10 // of the piece's audio: talk is about a third voiced, a few hits in noise far less
        const val MIN_PERIODICITY = 0.5
        const val RECENT_FRAMES = 15 // 300 ms
        const val MIN_VOICED_RECENT = 5
        const val PITCH_HISTORY = 25
        const val MIN_PITCH_SPREAD_PERCENT = 10
        const val MUSIC_LOUD_DB = 5.0 // above MIN_DB: a second this loud, with voicing in it, tells speech from music
        // Of a loud second's frames under half its mean: talk has a fifth to two fifths, steady music a tenth. Set low:
        // talk with music 10 dB behind it comes to a sixth, and losing talk is worse than sending music.
        const val MUSIC_LOW_PERCENT = 14
        const val MUSIC_MIN_SECONDS = 10 // loud seconds before a piece is judged
        const val MUSIC_CHECK_MS = 15_000 // of a piece, before it can be dropped as music while it goes on
        const val MUSIC_HOLD_MS = 10_000 // of heard audio after music (about 2 minutes while sampling) before a new piece
        private const val PITCH_MIN_LAG = 20 // 400 Hz at 8 kHz
        private const val PITCH_MAX_LAG = 114 // 70 Hz at 8 kHz

        /**
         * Voiced: the last 40 ms (the frame before and this one) repeat at a speaking pitch, 70 to 400 Hz. Its
         * normalized autocorrelation peaks at [MIN_PERIODICITY] or more at some lag in that range. Taken on the sample
         * differences (no hum or rumble, no offset) at 8 kHz, and asked only of loud frames, so it costs little.
         */
        fun periodic(before: ByteArray?, frame: ByteArray): Boolean = pitchLag(before, frame) > 0

        /** The pitch period (in 8 kHz samples) [periodic] finds, or 0 when the frame isn't voiced. */
        fun pitchLag(before: ByteArray?, frame: ByteArray): Int {
            if (before == null) return 0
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
            val top = minOf(PITCH_MAX_LAG, n / 2)
            val score = DoubleArray(top + 2)
            var best = 0.0
            for (lag in PITCH_MIN_LAG..top) {
                var cross = 0.0
                for (j in 0 until n - lag) cross += x[j] * x[j + lag]
                val norm = sqrt(energy[n - lag] * (energy[n] - energy[lag]))
                if (norm > 0) score[lag] = cross / norm
                best = maxOf(best, score[lag])
            }
            if (best < MIN_PERIODICITY) return 0
            // The period itself, not a multiple of it (those score as high): the first lag near the best, at its peak
            var lag = PITCH_MIN_LAG
            while (score[lag] < best * 0.9) lag++
            while (lag < top && score[lag + 1] > score[lag]) lag++
            return lag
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
