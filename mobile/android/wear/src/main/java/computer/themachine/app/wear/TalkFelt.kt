package computer.themachine.app.wear

/**
 * What the person waits for in a Talk, both from the end of their own words: until the first sound of the answer plays, and
 * until their words stand on the screen. Only how loud the microphone is tells when they spoke; nothing is kept but times.
 * The microphone isn't listened to while the voice sounds: that would time the voice's own echo.
 */
class TalkFelt(private val clockMs: () -> Long) {
    private var floor = LOUD
    private var spokenMs = 0
    private var endedMs = -1L
    private var soundedMs = -QUIET_MS
    private var answered = true
    private var wordsMs = -1L

    val sound = MsHistogram()
    val words = MsHistogram()

    /** [ms] of the microphone, as loud as [peak] at most. */
    @Synchronized
    fun mic(peak: Int, ms: Int) {
        val now = clockMs()
        if (now - soundedMs < QUIET_MS) return
        floor = minOf(LOUD, maxOf(100.0, minOf(peak.toDouble(), floor * 1.01)))
        if (peak < maxOf(LOUD, floor * 4)) return
        if (now - endedMs > GAP_MS) {
            // a new sentence: the last one's words are all there now
            tellWords(now = true)
            spokenMs = 0
        }
        spokenMs += ms
        endedMs = now
        if (spokenMs >= WORD_MS) answered = false
    }

    /** The voice sounds: [inMs] from now, for what the speaker still has to play. */
    @Synchronized
    fun voice(inMs: Int) {
        val now = clockMs()
        val starts = now - soundedMs >= QUIET_MS
        soundedMs = now
        if (starts && !answered) sound.add(now + inMs - endedMs)
        answered = true
    }

    /** The person's own words came in, or grew. */
    @Synchronized
    fun ownWords() {
        if (spokenMs >= WORD_MS) wordsMs = clockMs()
    }

    /** Counts the last sentence once its words are all there: none came for a while, or the next one began ([now]). */
    @Synchronized
    fun tellWords(now: Boolean = false) {
        if (wordsMs < 0 || !now && clockMs() - maxOf(wordsMs, endedMs) < SETTLED_MS) return
        if (spokenMs >= WORD_MS) words.add((wordsMs - endedMs).coerceAtLeast(0))
        wordsMs = -1
        spokenMs = 0
    }

    private companion object {
        const val LOUD = 700.0
        const val GAP_MS = 1_200L
        const val WORD_MS = 200
        const val QUIET_MS = 600L
        const val SETTLED_MS = 1_500L
    }
}
