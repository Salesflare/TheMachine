package computer.themachine.app.wear

import kotlin.math.PI
import kotlin.math.sin
import kotlin.random.Random
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Listen all day samples the microphone while it's quiet (ListenDuty): run as ListenService does, against a clock, so the
 * microphone's time on, the watch's wake-ups and what's lost of a start of talk are counted without a watch.
 */
class ListenDutyTest {
    private val random = Random(11)
    private var phase = 0.0

    /** The 20 ms frame at [ms]: room noise, with a voice moving between 150 and 250 Hz in syllables while [talk]. */
    private fun frameAt(ms: Long, talkFrom: Long?, music: Boolean = false): ByteArray {
        val out = ByteArray(ListenGate.FRAME_BYTES)
        val since = if (talkFrom == null) -1 else ms - talkFrom
        // Music: notes held for seconds, a short break between phrases
        val speaking = if (music) since >= 0 && since % 4000 < 3800 else since >= 0 && since % 300 < 200 && since % 2000 < 1600
        val noise = 32768 * Math.pow(10.0, -70.0 / 20) * 1.7
        val tone = if (speaking) 32768 * Math.pow(10.0, -30.0 / 20) * 1.41 else 0.0
        val pitch = 200 + 50 * sin(2 * PI * ms / 1500.0)
        for (i in 0 until out.size / 2) {
            phase += 2 * PI * pitch / 16_000.0
            val s = ((random.nextDouble() * 2 - 1) * noise + tone * sin(phase)).toInt().coerceIn(-32768, 32767)
            out[2 * i] = (s and 0xff).toByte()
            out[2 * i + 1] = (s shr 8).toByte()
        }
        return out
    }

    class Run(val micMs: Long, val wakes: Int, val gateFrames: Int, val keptFromMs: Long?, val kept: Boolean)

    /**
     * [totalMs] of audio through ListenService's loop: reads of [ListenDuty.SAMPLE_MS] (its warm-up left out), the
     * microphone stopped for what ListenDuty says. [cycle] false: the microphone always on, as before.
     */
    private fun simulate(totalMs: Long, talkFrom: Long? = null, cycle: Boolean = true, music: Boolean = false): Run {
        val gate = ListenGate()
        val duty = ListenDuty()
        var t = 0L
        var micMs = 0L
        var wakes = 0
        var frames = 0
        var keptFrom: Long? = null
        var kept = false
        var warmup = ListenDuty.WARMUP_MS / ListenGate.FRAME_MS
        while (t < totalMs) {
            var loud = false
            for (f in 0 until ListenDuty.SAMPLE_MS / ListenGate.FRAME_MS) {
                val at = t + f * ListenGate.FRAME_MS
                if (warmup > 0) {
                    warmup--
                    continue
                }
                val events = gate.feed(frameAt(at, talkFrom, music))
                frames++
                loud = loud || gate.possibleVoice
                if (keptFrom == null && events.firstOrNull() == ListenGate.Event.Start) {
                    keptFrom = at - (events.count { it is ListenGate.Event.Audio } - 1) * ListenGate.FRAME_MS
                }
                if (events.any { it is ListenGate.Event.End && it.keep }) kept = true
            }
            micMs += ListenDuty.SAMPLE_MS
            wakes++ // the read's return
            t += ListenDuty.SAMPLE_MS
            val rest = if (cycle) duty.next(ListenDuty.SAMPLE_MS, loud, gate.inPiece) else 0
            if (rest > 0) {
                gate.gap()
                t += rest
                wakes++ // the rest's end
                warmup = ListenDuty.WARMUP_MS / ListenGate.FRAME_MS
            }
        }
        if (gate.flush().any { it is ListenGate.Event.End && it.keep }) kept = true
        return Run(micMs, wakes, frames, keptFrom, kept)
    }

    @Test
    fun quietSamplesAndAnythingLoudOrAPieceKeepsItOn() {
        val duty = ListenDuty()
        assertEquals(ListenDuty.REST_MS, duty.next(500, loud = false, inPiece = false))
        assertEquals(0L, duty.next(500, loud = true, inPiece = false))
        assertTrue(duty.awake)
        repeat(ListenDuty.STAY_MS / 500 - 1) { assertEquals(0L, duty.next(500, loud = false, inPiece = false)) }
        assertEquals(ListenDuty.REST_MS, duty.next(500, loud = false, inPiece = false)) // calm long enough: sampling again
        assertEquals(0L, duty.next(500, loud = false, inPiece = true)) // a piece going on: on until it ends
        repeat(100) { assertEquals(0L, duty.next(500, loud = false, inPiece = true)) }
        duty.reset()
        assertEquals(ListenDuty.REST_MS, duty.next(500, loud = false, inPiece = false))
    }

    @Test
    fun aQuietHourHasTheMicrophoneOnUnderATenthOfTheTime() {
        val hour = 3_600_000L
        val before = simulate(hour, cycle = false)
        val after = simulate(hour)
        assertEquals(hour, before.micMs)
        val share = after.micMs.toDouble() / hour
        assertEquals(ListenDuty.QUIET_MIC_SHARE, share, 0.01)
        assertTrue("mic on $share of a quiet hour", share <= 0.1)
        assertTrue(after.gateFrames * 10 < before.gateFrames)
        assertNull(after.keptFromMs) // and keeps nothing, as before
        writeBench("quiet hour: mic on ${before.micMs / 1000} s before, ${after.micMs / 1000} s after; " +
            "gate frames ${before.gateFrames} before, ${after.gateFrames} after; wake-ups ${before.wakes} before, ${after.wakes} after")
    }

    @Test
    fun talkIsKeptLosingAtMostTheRestOfItsStart() {
        // What sampling loses on top of the gate itself (which needs a few voiced frames before a piece starts, the
        // pre-roll covering most of that): each start of talk, across a whole sample-and-rest cycle
        val alwaysOn = mutableListOf<Long>()
        val losses = (0 until 30).map { i ->
            val onset = 10_000L + i * 100L
            val run = simulate(90_000L, talkFrom = onset)
            assertTrue("talk from $onset kept", run.kept)
            val before = simulate(90_000L, talkFrom = onset, cycle = false).keptFromMs!! - onset
            alwaysOn += before
            run.keptFromMs!! - onset - before
        }
        // Heard from the first sample after it starts, or the one after when a sample falls in a pause between words
        val worst = losses.max()
        val average = losses.average()
        val cycle = ListenDuty.SAMPLE_MS + ListenDuty.REST_MS
        assertTrue("worst $worst ms", worst <= cycle + ListenDuty.REST_MS + ListenDuty.WARMUP_MS)
        assertTrue("average $average ms", average < 3_000) // about the first two and a half seconds
        writeBench("start of talk lost to sampling: average %.0f ms, worst %d ms (the gate itself, always on: average %.0f ms, worst %d ms)".format(
            average, worst, alwaysOn.average(), alwaysOn.max()))
    }

    @Test
    fun musicIsNeverKeptAndTheMicrophoneMostlySamplesThroughIt() {
        val hour = 3_600_000L
        val run = simulate(hour, talkFrom = 0L, music = true)
        assertTrue("music kept", !run.kept)
        val share = run.micMs.toDouble() / hour
        assertTrue("mic on $share of an hour of music", share < 0.3)
        writeBench("hour of music: mic on ${run.micMs / 1000} s (always on before: 3600 s), nothing kept")
    }

    private fun writeBench(line: String) {
        val file = System.getenv("LISTEN_BENCH") ?: return
        java.io.File(file).appendText("$line\n")
    }

    @Test
    fun awayIsOffTheWristFirstThenBedtimeOrTheater() {
        assertNull(ListenAway.why(offWrist = false, bedtime = false, theater = false))
        assertEquals(ListenAway.Why.OFF_WRIST, ListenAway.why(offWrist = true, bedtime = true, theater = false))
        assertEquals(ListenAway.Why.BEDTIME, ListenAway.why(offWrist = false, bedtime = true, theater = false))
        assertEquals(ListenAway.Why.BEDTIME, ListenAway.why(offWrist = false, bedtime = false, theater = true))
    }
}
