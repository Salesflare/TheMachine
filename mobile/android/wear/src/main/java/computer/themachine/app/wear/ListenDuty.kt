package computer.themachine.app.wear

/**
 * Listen all day's microphone while it is quiet (pure Kotlin, tested without a microphone). Most of a day is quiet, and
 * an open microphone costs battery all the while, even when nothing is kept: the microphone, the audio path and the
 * gate's sums, and above all a watch that can't sleep. So while it's quiet the microphone samples: [SAMPLE_MS] on, then
 * [REST_MS] off (stopped, not just unread) with the watch asleep, woken by an alarm (Android fires none sooner than 5
 * seconds). Possible voice in a sample (the gate's cheap check: loud, not music) keeps it on: through the whole piece
 * the gate holds open, then [STAY_MS] more, before sampling again.
 *
 * What that loses: talk that starts while the microphone rests is heard from the next sample on, so up to [REST_MS]
 * (about two and a half seconds on average) of its start. The first [WARMUP_MS] of each sample are left out: a
 * microphone just started can give silence first, which would look like a very quiet room to the gate.
 *
 * Away (paused off the wrist, at bedtime or in theater mode, ListenAway) is the service's own; this only cycles.
 */
class ListenDuty {
    /** The microphone stays on (possible voice, or a piece going on). */
    var awake = false
        private set
    private var calmMs = 0

    /**
     * One read of [ms] of audio is done: [loud] when some frame of it was, [inPiece] when the gate holds a piece open.
     * Returns how long the microphone rests now (stopped), or 0 to read on.
     */
    fun next(ms: Int, loud: Boolean, inPiece: Boolean): Long {
        if (loud || inPiece) {
            awake = true
            calmMs = 0
            return 0
        }
        if (awake) {
            calmMs += ms
            if (calmMs < STAY_MS) return 0
            awake = false
            calmMs = 0
        }
        return REST_MS
    }

    /** Listening starts again (a start, resume or back on the wrist): it samples first, as when quiet. */
    fun reset() {
        awake = false
        calmMs = 0
    }

    companion object {
        const val SAMPLE_MS = 500 // one read
        const val WARMUP_MS = 100 // of each sample, after the microphone starts
        const val REST_MS = 5_000L // Android's shortest alarm: the watch sleeps in between
        const val STAY_MS = 5_000

        /** The share of a quiet hour the microphone is on. */
        const val QUIET_MIC_SHARE = SAMPLE_MS.toDouble() / (SAMPLE_MS + REST_MS)
    }
}

/**
 * When listening can't be useful, the microphone stays off and the service waits, without waking the watch: the watch
 * is off the wrist (its off-body sensor), or in bedtime or theater mode. It comes back by itself when none holds.
 */
object ListenAway {
    enum class Why { OFF_WRIST, BEDTIME }

    /** Pure: why it waits now, or null to listen. Off the wrist first: it says most about why. */
    fun why(offWrist: Boolean, bedtime: Boolean, theater: Boolean): Why? = when {
        offWrist -> Why.OFF_WRIST
        bedtime || theater -> Why.BEDTIME
        else -> null
    }
}
