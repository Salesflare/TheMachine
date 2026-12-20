package computer.themachine.app.wear

/**
 * When Listen all day's finished audio leaves the watch. Each send wakes the radio, finds the phone and opens a channel,
 * so it goes in batches, not every 30 seconds: at most [BATCH_MS] after the first audio began waiting, at once when
 * [BATCH_CHUNKS] chunks wait (a long talk), and right away while the watch charges or listening pauses or stops. Notes
 * come a few minutes later than before; a piece dropped for too little voice before then never leaves at all.
 */
object ListenBatch {
    const val BATCH_MS = 5 * 60_000L
    const val BATCH_CHUNKS = 10 // five minutes of audio

    /** Send now, rather than when the batch's time comes. */
    fun sendNow(waitingChunks: Int, charging: Boolean): Boolean = charging || waitingChunks >= BATCH_CHUNKS
}
