package computer.themachine.app.wear

import kotlin.math.PI
import kotlin.math.sin
import kotlin.random.Random
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** Listen all day keeps only voice (ListenGate): quiet, steady and loud noise never leave the watch. */
class ListenGateTest {
    private val random = Random(7)

    /** A 20 ms frame: room noise at about [noiseDb], plus a voice-like tone at [voiceDb] when given. */
    private fun frame(noiseDb: Double = -70.0, voiceDb: Double? = null, t: Int = 0): ByteArray {
        val out = ByteArray(ListenGate.FRAME_BYTES)
        val noise = 32768 * Math.pow(10.0, noiseDb / 20) * 1.7
        val tone = voiceDb?.let { 32768 * Math.pow(10.0, it / 20) * 1.41 } ?: 0.0
        for (i in 0 until out.size / 2) {
            val n = (random.nextDouble() * 2 - 1) * noise + tone * sin(2 * PI * 220 * (t * 320 + i) / 16_000.0)
            val s = n.toInt().coerceIn(-32768, 32767)
            out[2 * i] = (s and 0xff).toByte()
            out[2 * i + 1] = (s shr 8).toByte()
        }
        return out
    }

    private fun run(gate: ListenGate, frames: List<ByteArray>): List<ListenGate.Event> = frames.flatMap { gate.feed(it) }

    /** [s] seconds of room noise, with speech in it when [voiceDb] is given: 200 ms syllables, a short dip between
     *  them and a pause every two seconds, as speech dips between words. */
    private fun seconds(s: Int, voiceDb: Double? = null, noiseDb: Double = -70.0) =
        (0 until s * 1000 / ListenGate.FRAME_MS).map { t ->
            val ms = t * ListenGate.FRAME_MS
            val speaking = voiceDb != null && ms % 300 < 200 && ms % 2000 < 1600
            frame(noiseDb, if (speaking) voiceDb else null, t)
        }

    @Test
    fun quietAndSteadyNoiseKeepNothing() {
        val gate = ListenGate()
        assertEquals(emptyList<ListenGate.Event>(), run(gate, seconds(120)))
        // A fan going on is loud, but no voice: nothing at all
        assertEquals(emptyList<ListenGate.Event>(), run(gate, seconds(120, noiseDb = -40.0)))
    }

    @Test
    fun loudNoiseAtTheRhythmOfSpeechKeepsNothing() {
        // A sleeve, steps, a clatter: loud bursts that come and go like syllables, far above the room. Loudness alone
        // kept all of it, and the Machine transcribed half a minute of nothing at a time.
        val gate = ListenGate()
        val bursts = (0 until 120 * 1000 / ListenGate.FRAME_MS).map { t ->
            val ms = t * ListenGate.FRAME_MS
            frame(noiseDb = if (ms % 300 < 200 && ms % 2000 < 1600) -25.0 else -70.0)
        }
        assertEquals(emptyList<ListenGate.Event>(), run(gate, seconds(5) + bursts))
    }

    @Test
    fun voicedMeansARepeatingPitch() {
        assertTrue(ListenGate.periodic(frame(voiceDb = -30.0, t = 0), frame(voiceDb = -30.0, t = 1)))
        assertFalse(ListenGate.periodic(frame(noiseDb = -25.0), frame(noiseDb = -25.0)))
        assertFalse(ListenGate.periodic(null, frame(voiceDb = -30.0)))
    }

    @Test
    fun voiceStartsAPieceThatEndsAfterAMinuteOfQuietAndIsKept() {
        val gate = ListenGate()
        val events = run(gate, seconds(10) + seconds(20, voiceDb = -30.0) + seconds(61))
        assertEquals(ListenGate.Event.Start, events.first())
        assertEquals(ListenGate.Event.End(keep = true), events.last())
        // Only the voice, with a little before and after it, is kept: not the minute of quiet
        val audioMs = events.count { it is ListenGate.Event.Audio } * ListenGate.FRAME_MS
        assertTrue("kept $audioMs ms", audioMs in 19_000..21_000)
    }

    @Test
    fun aShortSoundIsDropped() {
        val gate = ListenGate()
        val events = run(gate, seconds(5) + seconds(1, voiceDb = -30.0) + seconds(61))
        assertEquals(ListenGate.Event.End(keep = false), events.last())
    }

    @Test
    fun aLongTalkComesInTenMinutePieces() {
        val gate = ListenGate()
        val events = run(gate, seconds(2) + seconds(12 * 60, voiceDb = -30.0))
        assertEquals(2, events.count { it == ListenGate.Event.Start })
        assertEquals(ListenGate.Event.End(keep = true), events.first { it is ListenGate.Event.End })
        assertEquals(listOf(ListenGate.Event.End(keep = true)), gate.flush())
    }
}
