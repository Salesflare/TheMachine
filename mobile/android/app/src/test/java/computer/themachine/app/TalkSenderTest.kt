package computer.themachine.app

import computer.themachine.app.talk.TalkSender
import computer.themachine.app.talk.VoiceCodec
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** Talk's sound waits here and not in the Bluetooth link, and an app from before this gets what it always got. */
class TalkSenderTest {
    private var now = 0L
    private class Sent(val ts: Int, val small: Boolean, val asks: Boolean, val size: Int)
    private val sent = mutableListOf<Sent>()
    private val sender = TalkSender({ now }) { packet, small, ts, asks -> sent += Sent(ts, small, asks, packet.size) }
    private val half = object : VoiceCodec {
        override fun encode(pcm16: ByteArray) = pcm16.copyOf(100)
        override fun decode(packet: ByteArray) = packet
        override fun close() {}
    }

    private fun sound(loud: Int) = ByteArray(1280).also { for (i in it.indices step 2) { it[i] = loud.toByte(); it[i + 1] = (loud shr 8).toByte() } }

    private fun run(packets: Int, loud: (Int) -> Int = { 5000 }) = repeat(packets) {
        sender.send(sound(loud(it)), now.toInt())
        now += 40
    }

    @Test
    fun anOlderAppGetsEveryPacketAtOnceAndIsAskedNothing() {
        run(100)
        assertEquals(100, sent.size)
        assertTrue(sent.none { it.small || it.asks })
        assertEquals(0, sender.cutMs)
    }

    @Test
    fun aLinkThatKeepsUpWaitsForNothing() {
        sender.start(half)
        repeat(50) {
            run(1)
            sent.last().let { p -> if (p.asks) sender.confirmed(p.ts) }
        }
        assertEquals(50, sent.size)
        assertTrue(sent.all { it.small && it.size == 100 })
        assertEquals("about ten a second", 17, sent.count { it.asks })
    }

    @Test
    fun aStuckLinkGetsAQuarterSecondAndThenTheNewestSound() {
        sender.start(half)
        run(50) { if (it in 12..30) 5 else 5000 } // two seconds, nothing confirmed; a pause in it
        assertEquals("240 ms are on their way", 7, sent.size)
        assertEquals("300 ms wait at most", 2000 - 7 * 40 - 280, sender.cutMs)
        sender.confirmed(sent.last { it.asks }.ts)
        assertEquals("what waited goes at once", 7 + 7, sent.size)
        assertEquals("up to the newest", 49 * 40, sent.last().ts)
    }

    @Test
    fun aPauseGoesBeforeWords() {
        sender.start(null)
        run(7)
        val before = sent.size
        run(12) { if (it in 3..7) 5 else 5000 }
        assertEquals(before, sent.size)
        sender.confirmed(sent.last { it.asks }.ts)
        assertEquals("the words around the pause", listOf(0, 1, 2, 8, 9, 10, 11).map { (7 + it) * 40 }, sent.drop(before).map { it.ts })
    }

    @Test
    fun aNewChannelStartsAsAnOlderOne() {
        sender.start(half)
        run(20)
        sender.stop()
        sent.clear()
        run(3)
        assertEquals(3, sent.size)
        assertFalse(sent.any { it.small || it.asks })
    }

    @Test
    fun theClockRunsRound() {
        now = 0x7FFFFFF0L
        sender.start(half)
        repeat(20) {
            sender.send(sound(5000), (now and 0x7FFFFFFFL).toInt())
            sent.last().let { p -> if (p.asks) sender.confirmed(p.ts) }
            now += 40
        }
        assertEquals(20, sent.size)
    }
}
