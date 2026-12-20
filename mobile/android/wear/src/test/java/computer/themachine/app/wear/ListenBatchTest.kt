package computer.themachine.app.wear

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** Listen all day sends in batches (ListenBatch), and AAC chunks: what an hour of talk costs the watch's radio. */
class ListenBatchTest {
    @Test
    fun sendsAtTenChunksOrWhileCharging() {
        assertFalse(ListenBatch.sendNow(waitingChunks = 1, charging = false))
        assertFalse(ListenBatch.sendNow(waitingChunks = 9, charging = false))
        assertTrue(ListenBatch.sendNow(waitingChunks = 10, charging = false))
        assertTrue(ListenBatch.sendNow(waitingChunks = 1, charging = true))
    }

    /** Radio sessions in an hour of nonstop talk (a chunk every 30 s, a piece ending every 10 minutes), as ListenService runs it. */
    private fun sendsPerHour(batched: Boolean): Int {
        var sends = 0
        var waiting = 0
        var timerAt = -1L
        for (second in 30L..3600L step 30) {
            val ms = second * 1000
            if (timerAt in 0..ms) { sends++; waiting = 0; timerAt = -1 }
            waiting++
            if (!batched) { sends++; waiting = 0 } // before: every chunk on its own
            else if (ListenBatch.sendNow(waiting, charging = false)) { sends++; waiting = 0; timerAt = -1 }
            else if (timerAt < 0) timerAt = ms + ListenBatch.BATCH_MS
            if (second % 600 == 0L) { // the piece ends: its finish
                if (!batched) sends++ else if (timerAt < 0) timerAt = ms + ListenBatch.BATCH_MS
            }
        }
        return sends
    }

    @Test
    fun anHourOfTalkWakesTheRadioAboutATenthAsOftenWithATenthOfTheBytes() {
        assertEquals(126, sendsPerHour(batched = false))
        assertEquals(12, sendsPerHour(batched = true))
        val wavPerChunk = WatchProtocol.wrapWav(ByteArray(WatchProtocol.CHUNK_PCM_BYTES)).size
        val aacPerChunk = WatchProtocol.AAC_BIT_RATE / 8 * WatchProtocol.CHUNK_SECONDS + 7 * (WatchProtocol.SAMPLE_RATE_HZ * WatchProtocol.CHUNK_SECONDS / 1024)
        assertEquals(960_044, wavPerChunk)
        assertEquals(93_276, aacPerChunk) // about 10x smaller; on a desktop's AAC encoder 30 s of speech came to 109 KB
        assertEquals(115_205_280L, wavPerChunk * 120L) // bytes per hour of talk, before
        assertEquals(11_193_120L, aacPerChunk * 120L)
    }
}
