package computer.themachine.app.wear

import computer.themachine.app.talk.TalkSender
import computer.themachine.app.talk.VoiceCodec
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * A Talk over a Bluetooth link that is too slow for raw sound both ways, in made-up time: the watch's microphone up, the voice
 * and the words down, with the real sender, buffers and numbers. Only the link, the voice and the codec's size are stand-ins.
 */
class TalkSlowLinkTest {
    private var now = 0L

    /** One link for both directions: bytes go in the order they were written, and what doesn't fit waits (Play services' buffer). */
    private inner class Link(private val kbits: Int, private val stalls: List<LongRange>) {
        inner class Way {
            val queue = ArrayDeque<Pair<Int, () -> Unit>>()
            var left = 0
            fun write(bytes: Int, arrives: () -> Unit) {
                queue.addLast(bytes + OVERHEAD to arrives)
                if (queue.size == 1) left = bytes + OVERHEAD
            }
        }

        val up = Way()
        val down = Way()
        private val air = mutableListOf<Pair<Long, () -> Unit>>()
        private var room = 0.0

        fun tick() {
            if (stalls.none { now in it }) room = minOf(room + kbits / 8.0, 2000.0)
            while (room >= 1) {
                val busy = listOf(up, down).filter { it.queue.isNotEmpty() }
                if (busy.isEmpty()) { room = minOf(room, kbits / 8.0); break }
                for (way in busy) {
                    val n = minOf(way.left, 100, room.toInt())
                    way.left -= n
                    room -= n
                    if (way.left == 0) {
                        air += now + 25 to way.queue.removeFirst().second
                        way.left = way.queue.firstOrNull()?.first ?: 0
                    }
                    if (room < 1) break
                }
            }
            val here = air.filter { it.first <= now }
            air.removeAll(here)
            here.forEach { it.second() }
        }
    }

    /** The size Opus has at 24 kbit/s; the sound itself stays. */
    private class Small : VoiceCodec {
        override fun encode(pcm16: ByteArray) = pcm16
        override fun decode(packet: ByteArray) = packet
        override fun close() {}
    }

    private class Seen(val felt: Int, val own: Int, val late50: Int, val late95: Int, val cut: Int, val breaks: Int) {
        override fun toString() = "end of the words to the first sound $felt ms, to the words on the screen $own ms, late $late50 / $late95 ms, left out $cut ms, breaks $breaks"
    }

    private fun sound(loud: Int, at: Int) = ByteArray(1280).also {
        for (i in 0 until 640) {
            val s = if (loud == 0) 0 else (loud * kotlin.math.sin(2 * Math.PI * 200 * (at * 640 + i) / 16000)).toInt()
            it[2 * i] = s.toByte()
            it[2 * i + 1] = (s shr 8).toByte()
        }
    }

    private fun talk(kbits: Int, new: Boolean, stalls: List<LongRange> = emptyList()): Seen {
        now = 0
        val link = Link(kbits, stalls)
        fun size(small: Boolean) = 12 + if (small) 124 else 1280
        val stats = TalkAudioStats({ now })
        val watchPlays = TalkPlayout().apply { if (new) quick(TalkPlayout.QUICK_START_MS) }
        val phonePlays = TalkPlayout(maxMs = 500).apply { if (new) quick(TalkPlayout.QUICK_START_MS) }
        val watchLate = LateMeter()
        val phoneLate = LateMeter()
        lateinit var fromPhone: TalkSender
        val fromWatch = TalkSender({ now }) { pcm, small, ts, asks ->
            link.up.write(size(small)) {
                if (asks) link.down.write(12) { confirmed?.invoke(ts) }
                phonePlays.push(pcm, phoneLate.late(ts, now.toInt()))
            }
        }
        confirmed = { fromWatch.confirmed(it) }
        fromPhone = TalkSender({ now }) { pcm, small, ts, asks ->
            link.down.write(size(small)) {
                if (asks) link.up.write(12) { fromPhone.confirmed(ts) }
                val late = watchLate.late(ts, now.toInt())
                stats.voiceIn(pcm, late)
                watchPlays.push(pcm, late)
            }
        }
        if (new) { fromWatch.start(Small()); fromPhone.start(Small()) }

        // The person speaks two seconds of every forty; the voice hears the end, thinks 800 ms and answers for six seconds
        var heardAt = 0L
        var spoke = false
        var answerAt = Long.MAX_VALUE
        var wordsAt = Long.MAX_VALUE
        var answerEnds = 0L
        val chunk = ShortArray(320)
        val waits = mutableListOf<Int>()
        for (t in 0L until 200_000L) {
            now = t
            link.tick()
            if (t % 40 == 0L) {
                val frame = sound(if (t % 40_000 in 1000..2999) 8000 else 20, (t / 40).toInt())
                stats.micFrame(frame, 0)
                fromWatch.send(frame, t.toInt())
                if (t >= answerAt) {
                    fromPhone.send(sound(if (t < answerEnds) 9000 else 0, (t / 40).toInt()), t.toInt())
                    if (t >= answerEnds + 1000) answerAt = Long.MAX_VALUE
                }
            }
            if (t >= wordsAt) {
                wordsAt = Long.MAX_VALUE
                link.down.write(180) { stats.felt.ownWords() }
            }
            if (t % 20 == 0L) {
                phonePlays.pull(chunk)
                if (chunk.any { it > 4000 }) { heardAt = t; spoke = true }
                if (spoke && t - heardAt > 200) {
                    spoke = false
                    answerAt = heardAt / 40 * 40 + 800
                    answerEnds = answerAt + 6000
                    wordsAt = heardAt + 300
                }
                if (watchPlays.pull(chunk) && chunk.any { it > TalkPlayout.HUSH_PEAK }) {
                    stats.felt.voice(160)
                    if (waits.size <= t / 40_000) waits += (t + 160 - (t / 40_000 * 40_000 + 3000)).toInt()
                }
            }
            if (t % 6000 == 5999L) stats.felt.tellWords()
        }
        stats.felt.tellWords(now = true)
        val s = stats.summary(watchPlays.underruns, watchPlays.skips, watchPlays.drops)
        assertEquals("every turn was answered", 5, waits.size)
        if (new) assertEquals("the watch's own number says the same", waits.sorted()[2].toDouble(), stats.felt.sound.p(0.5).toDouble(), 60.0)
        return Seen(waits.sorted()[2], stats.felt.words.p(0.5), s["w_late50"]!!.toInt(), s["w_late95"]!!.toInt(), fromWatch.cutMs + fromPhone.cutMs, watchPlays.midUnderruns)
    }

    private var confirmed: ((Int) -> Unit)? = null

    private companion object {
        const val OVERHEAD = 20 // what Bluetooth and Play services put around a packet, about
    }

    @Test
    fun aLinkTooSlowForRawSoundIsQuickWithSmallSound() {
        for (kbits in listOf(600, 400, 340)) {
            val before = talk(kbits, new = false)
            val after = talk(kbits, new = true)
            println("LINK $kbits kbit/s\n  before: $before\n  after:  $after")
            assertTrue("the first sound within 1.5 s at $kbits: $after", after.felt < 1500)
            assertTrue("no queue at $kbits: $after", after.late95 < 100 && after.cut == 0)
            assertTrue("the words soon at $kbits: $after", after.own < 700)
        }
        assertTrue("less than raw sound needs one way", talk(250, new = true).felt < 1500)
        assertTrue("a test that shows the fault", talk(340, new = false).felt > 2000)
    }

    @Test
    fun aStallIsCaughtUp() {
        // Half a second of nothing in the middle of every answer
        val stalls = (0..4).map { (it * 40_000L + 6000).let { from -> from..from + 500 } }
        val before = talk(340, new = false, stalls)
        val after = talk(340, new = true, stalls)
        println("LINK 340 kbit/s, half a second gone in every answer\n  before: $before\n  after:  $after")
        assertTrue("$after", after.felt < 1500 && after.late95 < 300)
        assertTrue("a pause's worth at most is left out: $after", after.cut <= 5 * 300)
    }
}
