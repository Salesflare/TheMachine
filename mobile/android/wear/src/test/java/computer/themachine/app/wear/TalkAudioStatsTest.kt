package computer.themachine.app.wear

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/** The watch's audio numbers for the Machine's log: percentiles, per second rates, levels; numbers only. */
class TalkAudioStatsTest {
    private fun pcm(vararg samples: Int): ByteArray {
        val out = ByteArray(samples.size * 2)
        samples.forEachIndexed { i, s ->
            out[2 * i] = (s and 0xFF).toByte()
            out[2 * i + 1] = (s shr 8).toByte()
        }
        return out
    }

    @Test
    fun histogramPercentilesAndCap() {
        val h = MsHistogram()
        assertEquals(0, h.p(0.95))
        for (v in 1..100) h.add(v.toLong())
        h.add(-5)
        h.add(60_000)
        assertEquals(50, h.p(0.5))
        assertEquals(10_000, h.max)
    }

    @Test
    fun summaryCountsTimingLevelsAndSettings() {
        var now = 0L
        val stats = TalkAudioStats({ now })
        stats.set("trk_hz", 16_000)
        repeat(26) {
            now += 40
            stats.voiceIn(pcm(100, -32768, 32767, 5))
        }
        stats.voiceIn(ByteArray(3)) // an odd-sized payload is counted
        repeat(50) { stats.played(320, 1600, 20) } // 100 ms queued while voice plays
        stats.played(320, -1, 20) // silence: not in the fill
        stats.micFrame(pcm(1000, -1000), 3)
        now += 40
        stats.micFrame(pcm(1000, -1000), 250)
        stats.cleared()
        val s = stats.summary(underruns = 2, skips = 1, drops = 0)
        assertEquals(16_000, s["w_trk_hz"])
        assertEquals(40, s["w_in_gap50"])
        assertEquals(1, s["w_odd"])
        assertEquals(32768, s["w_in_peak"])
        assertEquals(52, s["w_in_clip"])
        assertEquals(100, s["w_fill50"])
        assertEquals(100, s["w_fill95"])
        assertEquals(2, s["w_under"])
        assertEquals(1, s["w_skip"])
        assertEquals(1, s["w_clears"])
        assertEquals(40, s["w_mic_gapmax"])
        assertEquals(250, s["w_mic_sendmax"])
        assertEquals(1000, s["w_mic_peak"])
        assertTrue(s.keys.all { Regex("w_[a-z0-9_]{1,30}").matches(it) })
    }
}
