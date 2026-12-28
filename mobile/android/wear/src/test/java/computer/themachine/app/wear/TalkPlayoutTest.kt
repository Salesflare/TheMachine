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

    private fun packet(index: Int, samples: Int = 320, hz: Double = this.hz): ByteArray {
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
        assertTrue("the target grew after a gap mid-speech", playout.target > 300)
        assertTrue(playout.midUnderruns >= 1)
    }

    /** Delivery as measured on a watch: 40 ms packets, ~45 ms apart typically, ~100 ms at p95, a ~600 ms stall now and then. */
    @Test
    fun measuredBluetoothJitterPlaysOnceTheTargetSettles() {
        val random = Random(11)
        val count = 1500 // 60 s of voice in 40 ms packets
        val arrivals = LongArray(count)
        var t = 0L
        for (k in 0 until count) {
            // the link delivers in bursts: each packet no earlier than its time, sometimes held back
            val hold = when {
                k % 300 == 150 -> 600L
                random.nextInt(100) < 5 -> random.nextLong(60, 110)
                else -> random.nextLong(0, 25)
            }
            t = maxOf(t, k * 40L + hold)
            arrivals[k] = t
        }
        val playout = TalkPlayout()
        val chunk = ShortArray(320)
        val played = ArrayList<Short>()
        var next = 0
        for (ms in 0 until count * 40 + 1500 step 20) {
            while (next < count && arrivals[next] <= ms) playout.push(packet(next++, 640))
            playout.pull(chunk)
            played.addAll(chunk.toList())
        }
        assertTrue("runs dry a few times at most: ${playout.midUnderruns}", playout.midUnderruns <= 3)
        assertEquals(0, playout.skips)
        assertEquals(0, playout.drops)
        assertTrue("latency stays sane: ${playout.target} ms", playout.target <= 600)
        assertTrue("no click: ${biggestStep(played.toShortArray())}", biggestStep(played.toShortArray()) <= maxStep)
    }

    /** 40 s of a voice with short pauses over a link that stalls for 550 ms every 8 s: [known] passes on how late packets come. */
    private fun stalling(known: Boolean): TalkPlayout {
        val playout = TalkPlayout()
        val meter = LateMeter()
        val chunk = ShortArray(320)
        val played = ArrayList<Short>()
        val count = 1000
        val hush = ByteArray(1280) // at 400 Hz a packet is 16 whole waves: the tone's end is no click of its own
        val arrivals = LongArray(count) { k -> (k * 40L).let { t -> if (t % 8000 in 3000 until 3550) t - t % 8000 + 3550 else t } }
        var next = 0
        for (ms in 0 until count * 40 step 20) {
            while (next < count && arrivals[next] <= ms) {
                val late = meter.late(next * 40 + 5_000_000, ms + 90)
                playout.push(if (next % 40 >= 32) hush else packet(next, 640, 400.0), if (known) late else 0)
                next++
            }
            playout.pull(chunk)
            played.addAll(chunk.toList())
        }
        assertTrue("no click: ${biggestStep(played.toShortArray())}", biggestStep(played.toShortArray()) <= maxStep)
        return playout
    }

    @Test
    fun theBufferGrowsInPausesFromHowLatePacketsComeNotOnlyAfterABreak() {
        val blind = stalling(known = false)
        val knowing = stalling(known = true)
        assertTrue("${knowing.midUnderruns} against ${blind.midUnderruns}", knowing.midUnderruns <= 1 && knowing.midUnderruns <= blind.midUnderruns)
        assertTrue("grew in pauses: ${knowing.grownMs} ms", knowing.grownMs > 0)
        assertEquals(0, knowing.skips)

        // One late packet, and no break needed: from the next pauses on there is enough for another
        val playout = TalkPlayout().apply { startFrom(200) }
        val chunk = ShortArray(320)
        fun run(from: Int, to: Int): Int {
            for (k in from until to) {
                playout.push(if (k % 25 >= 18) ByteArray(1280) else packet(k, 640), if (k == 50) 450 else 0)
                repeat(2) { playout.pull(chunk) }
            }
            return playout.queuedSamples * 1000 / rate
        }
        val before = run(0, 50)
        val after = run(50, 200)
        assertTrue("$before ms, then $after ms", before < 300 && after > 400)
        assertEquals(0, playout.underruns)
    }

    @Test
    fun aPauseThePhoneDoesNotSendIsNoBreak() {
        val playout = TalkPlayout()
        val chunk = ShortArray(320)
        for (k in 0 until 25) playout.push(packet(k, 640)) // a second of a voice
        repeat(25) { playout.push(ByteArray(1280)) } // the second of silence after it, then nothing for 400 ms
        repeat(120) { playout.pull(chunk) }
        for (k in 0 until 25) playout.push(packet(k, 640))
        repeat(20) { playout.pull(chunk) }
        assertEquals(1, playout.underruns)
        assertEquals(0, playout.midUnderruns)
        assertTrue("${playout.target}", playout.target <= 300)
    }

    @Test
    fun theTargetComesDownAgainAndStartsWhereTheLastTalkEnded() {
        val playout = TalkPlayout().apply { startFrom(480) }
        assertEquals(480, playout.target)
        repeat(250) { playout.push(packet(it, 640), 20) } // 10 s without a late one
        assertTrue("${playout.target}", playout.target in 425..435)
        repeat(1500) { playout.push(packet(it, 640), 20) }
        assertEquals(160, playout.target)
        playout.push(packet(0, 640), 400)
        assertEquals(440, playout.target)
        playout.push(packet(0, 640), 5_000)
        assertEquals("never more than this", 600, playout.target)
    }

    @Test
    fun latenessIsAgainstTheQuickestPacketWhateverTheClocksSay() {
        val meter = LateMeter()
        val wrap = Int.MAX_VALUE
        // The phone's clock runs over in the middle; the watch's is far from it. A pause of 5 s is not late
        val sent = listOf(wrap - 100, wrap - 60, wrap - 20, 19, 5_019).map { it and wrap }
        val got = listOf(1_000, 1_340, 1_340, 1_120, 6_140)
        assertEquals(listOf(0, 300, 260, 0, 20), sent.zip(got).map { (s, g) -> meter.late(s, g) })
        // Two clocks that drift apart: what counted as quickest is forgotten
        for (t in 6_200..60_000 step 40) meter.late(t - 1_121, t + 80)
        assertEquals(0, meter.late(60_040 - 1_121, 60_120))
        meter.reset()
        assertEquals(0, meter.late(7, 1_000_000))
    }

    @Test
    fun whatWaitsTooLongGoesInSilencesNeverInWords() {
        val random = Random(5)
        val playout = TalkPlayout()
        val chunk = ShortArray(320)
        val played = ArrayList<Short>()
        // 2 s of a voice, then 2 s of silence that isn't all zeros, over and over; 20 ms a packet
        fun feed(k: Int) = playout.push(
            if (k / 100 % 2 == 0) packet(k) else ByteArray(640).also { b -> for (i in b.indices step 2) b[i] = random.nextInt(0, 20).toByte() },
        )
        var k = 0
        repeat(20) { feed(k++); playout.pull(chunk); played.addAll(chunk.toList()) }
        repeat(35) { feed(k++) } // 700 ms at once, after a stall
        assertTrue(playout.queuedSamples > rate * 800 / 1000)
        repeat(40) { feed(k++); playout.pull(chunk); played.addAll(chunk.toList()) }
        assertEquals("words are never shortened", 0, playout.drainedMs)
        repeat(400) { feed(k++); playout.pull(chunk); played.addAll(chunk.toList()) }
        assertTrue("the delay goes: ${playout.queuedSamples * 1000 / rate} ms wait", playout.queuedSamples <= rate * (playout.target + 90) / 1000)
        assertEquals(0, playout.underruns)
        assertTrue("no click: ${biggestStep(played.toShortArray())}", biggestStep(played.toShortArray()) <= maxStep)
        assertTrue("the most that waited, and then from anew", playout.worstQueueMs() > 800 && playout.worstQueueMs() == 0)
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

        // A burst after a stall plays on in full: no words skipped
        for (k in 0 until 50) playout.push(packet(k))
        playout.pull(chunk)
        assertEquals(0, playout.skips)
        // Only a backlog past max + 800 ms (a stuck link) is played from the target instead of from that far behind
        for (k in 0 until 50) playout.push(packet(k))
        playout.pull(chunk)
        assertTrue(playout.queuedSamples <= rate * playout.target / 1000)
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
