package computer.themachine.app.wear

import kotlin.math.PI
import kotlin.math.abs
import kotlin.math.roundToInt
import kotlin.math.sin
import kotlin.random.Random
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Talk's voice on the watch, fed with jittery packet timing as the Data Layer delivers it: no gaps once playing, and
 * no click (a jump between two samples far beyond what the voice itself makes) even when the phone stalls.
 */
class TalkPlayoutTest {
    private val rate = 16_000
    private val amp = 12_000.0
    private val hz = 440.0
    // The tone's own largest step between two samples, with a little room: anything above is a click
    private val maxStep = (2 * PI * hz / rate * amp * 1.25).roundToInt()

    private fun packet(index: Int, samples: Int = 320): ByteArray {
        val out = ByteArray(samples * 2)
        for (i in 0 until samples) {
            val n = index * samples + i
            val s = (sin(2 * PI * hz * n / rate) * amp).roundToInt()
            out[2 * i] = (s and 0xFF).toByte()
            out[2 * i + 1] = (s shr 8).toByte()
        }
        return out
    }

    /** Plays [packets] arriving at [arrivals] (ms) through a 20 ms pull clock; returns every sample played. */
    private fun play(playout: TalkPlayout, arrivals: LongArray, totalMs: Int): ShortArray {
        val chunk = ShortArray(320)
        val played = ShortArray(totalMs / 20 * 320)
        var next = 0
        var at = 0
        for (t in 0 until totalMs step 20) {
            while (next < arrivals.size && arrivals[next] <= t) playout.push(packet(next++))
            playout.pull(chunk)
            chunk.copyInto(played, at)
            at += chunk.size
        }
        return played
    }

    private fun biggestStep(samples: ShortArray): Int =
        (1 until samples.size).maxOf { abs(samples[it] - samples[it - 1]) }

    @Test
    fun jitteryPacketsPlayWithoutGapsOrClicks() {
        val random = Random(7)
        val count = 500 // 10 s of voice
        var prev = 0L
        // Each packet up to 40 ms late, never before the one ahead of it: bursts of several at once
        val arrivals = LongArray(count) { k -> maxOf(prev, k * 20L + random.nextLong(0, 41)).also { prev = it } }
        val playout = TalkPlayout()
        val played = play(playout, arrivals, count * 20 + 400)

        assertEquals("no gaps once playing: dry only when the voice ended", 1, playout.underruns)
        val start = played.indexOfFirst { it.toInt() != 0 } - 1 // the tone's first sample is 0
        val voiced = played.copyOfRange(start, start + (count - 6) * 320)
        assertTrue("no click: biggest step ${biggestStep(voiced)} > $maxStep", biggestStep(voiced) <= maxStep)
        // nothing lost or doubled: the tone comes out whole, in order
        val expected = ShortArray(voiced.size) { (sin(2 * PI * hz * it / rate) * amp).roundToInt().toShort() }
        val off = (0 until voiced.size).count { abs(voiced[it] - expected[it]) > 300 }
        assertTrue("$off samples off the tone", off < TalkPlayout.FADE)
    }

    @Test
    fun aStallFadesOutAndBackInAndTheBufferGrows() {
        val count = 300
        // Steady, then the phone stalls for 300 ms and catches up with a burst, twice
        val arrivals = LongArray(count) { k ->
            when (k) {
                in 100 until 115 -> 115 * 20L + 300
                in 200 until 215 -> 215 * 20L + 300
                else -> k * 20L
            }
        }
        val playout = TalkPlayout()
        val played = play(playout, arrivals, count * 20 + 800)

        assertTrue("the stalls ran it dry", playout.underruns >= 1)
        assertTrue("no click across the gaps: ${biggestStep(played)} > $maxStep", biggestStep(played) <= maxStep)
        assertTrue("the target grew after a gap", playout.target > 60)
    }

    @Test
    fun bargeInClearsWithoutAHardCutAndAPhoneRunningAheadIsSkippedBack() {
        val playout = TalkPlayout()
        val chunk = ShortArray(320)
        for (k in 0 until 10) playout.push(packet(k))
        val played = ArrayList<Short>()
        repeat(3) { playout.pull(chunk); played.addAll(chunk.toList()) }
        playout.clear()
        repeat(2) { playout.pull(chunk); played.addAll(chunk.toList()) }
        assertTrue(biggestStep(played.toShortArray()) <= maxStep)
        assertEquals(0, chunk.last().toInt())

        // Half a second arrives at once: played from the target, not from half a second behind
        for (k in 0 until 25) playout.push(packet(k))
        playout.pull(chunk)
        assertTrue(playout.queuedSamples <= rate * 120 / 1000)
        assertEquals(1, playout.skips)
    }

    /** Hands out [step] bytes a read, as a channel does with what has arrived: frames split at any byte. */
    private class Trickle(private val bytes: ByteArray, private val step: Int) : java.io.InputStream() {
        private var pos = 0

        override fun read(): Int = if (pos < bytes.size) bytes[pos++].toInt() and 0xFF else -1

        override fun read(b: ByteArray, off: Int, len: Int): Int {
            if (pos >= bytes.size) return -1
            val n = minOf(len, step, bytes.size - pos)
            System.arraycopy(bytes, pos, b, off, n)
            pos += n
            return n
        }
    }

    @Test
    fun aSineSplitAtOddBytesOnTheWireComesOutTheSameSine() {
        // 40 ms packets (as the phone sends them) on one stream, read back a few bytes at a time
        val wire = java.io.ByteArrayOutputStream()
        val count = 50
        for (k in 0 until count) WatchTalkProtocol.writeFrame(wire, WatchTalkProtocol.TYPE_AUDIO_PCM16, k, k * 40, packet(k, 640))
        for (step in listOf(1, 3, 7, 641)) {
            val input = Trickle(wire.toByteArray(), step)
            val playout = TalkPlayout()
            val stats = TalkAudioStats({ 0L })
            val chunk = ShortArray(320)
            val played = ArrayList<Short>()
            while (true) {
                val frame = WatchTalkProtocol.readFrame(input) ?: break
                stats.voiceIn(frame.payload)
                playout.push(frame.payload)
                // played as it arrives, never running dry
                while (playout.queuedSamples >= playout.target * rate / 1000 + chunk.size) {
                    playout.pull(chunk)
                    played.addAll(chunk.toList())
                }
            }
            assertEquals(0, playout.underruns)
            assertEquals(0, playout.skips)
            // Sample for sample the sine that went in (the first few fade in from silence)
            for (i in TalkPlayout.FADE until played.size) {
                val want = (sin(2 * PI * hz * i / rate) * amp).roundToInt()
                assertTrue("step $step sample $i: ${played[i]} vs $want", abs(played[i] - want) <= 1)
            }
            assertEquals(count * 640, played.size + playout.queuedSamples)
            assertEquals(0, stats.summary(0, 0, 0)["w_odd"])
        }
    }
}
