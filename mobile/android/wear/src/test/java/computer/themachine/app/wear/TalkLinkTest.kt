package computer.themachine.app.wear

import java.io.InputStream
import java.io.OutputStream
import java.io.PipedInputStream
import java.io.PipedOutputStream
import java.util.concurrent.CopyOnWriteArrayList
import java.util.concurrent.atomic.AtomicBoolean
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** End on the watch, over a made-up channel with a made-up phone at the other side. */
class TalkLinkTest {
    private class Wire {
        val watchOut = PipedOutputStream()
        val phoneIn = PipedInputStream(watchOut, 65_536)
        val phoneOut = PipedOutputStream()
        val watchIn = PipedInputStream(phoneOut, 65_536)
    }

    /** What the phone heard on each channel; it closes its side at an End, as the phone app does. */
    private val heard = CopyOnWriteArrayList<CopyOnWriteArrayList<String>>()
    private val running = AtomicBoolean(true)
    private var seq = 0

    /** Whether the phone takes a new channel now, answers an End, and lets the watch open it at all. */
    @Volatile
    private var reachable = true

    @Volatile
    private var deaf = false

    @Volatile
    private var current: Wire? = null

    private fun phone(wire: Wire) {
        val lines = CopyOnWriteArrayList<String>().also { heard.add(it) }
        Thread {
            runCatching {
                while (true) {
                    val frame = WatchTalkProtocol.readFrame(wire.phoneIn) ?: break
                    val text = if (frame.type == WatchTalkProtocol.TYPE_CONTROL_JSON) frame.jsonText() else continue
                    lines.add(text)
                    if (text.contains("\"end\"") && !deaf) {
                        wire.phoneOut.close()
                        break
                    }
                }
            }
        }.apply { isDaemon = true }.start()
    }

    private val side = object : TalkLink.Side {
        private var input: InputStream? = null

        @Volatile
        private var output: OutputStream? = null

        private fun say(json: String) = output?.let { out ->
            runCatching { WatchTalkProtocol.writeJsonFrame(out, seq++, 0, json); out.flush() }.isSuccess
        } ?: false

        override fun open() {
            check(reachable) { "the phone is away" }
            val wire = Wire()
            phone(wire)
            input = wire.watchIn
            output = wire.watchOut
            current = wire
        }

        override fun hello(resuming: Boolean) {
            say(if (resuming) """{"op":"resume"}""" else """{"op":"start"}""")
        }

        override fun ping() = Unit

        override fun read() {
            while (WatchTalkProtocol.readFrame(input!!) != null) Unit
        }

        override fun close() {
            runCatching { input?.close() }
            runCatching { output?.close() }
            output = null
            current = null
        }

        override fun writeEnd() = say("""{"op":"end"}""")
        override fun dropped() = true
        override fun again() = Thread.sleep(100)
    }

    private val link = TalkLink(running, { System.nanoTime() / 1_000_000L })

    private fun until(what: String, is_: () -> Boolean) {
        val limit = System.currentTimeMillis() + 5_000
        while (!is_()) {
            assertTrue(what, System.currentTimeMillis() < limit)
            Thread.sleep(5)
        }
    }

    private fun talk(): Thread = Thread { link.run(side) }.apply { isDaemon = true; start() }

    private fun started() = until("started") { heard.any { """{"op":"start"}""" in it } }

    @Test
    fun endKeepsTheChannelUntilThePhoneHasIt() {
        val talk = talk()
        started()
        assertTrue(link.end())
        assertFalse("pressed twice", link.end())
        link.finishEnd(connected = true)
        talk.join(2_000)
        assertFalse(talk.isAlive)
        assertEquals(listOf(listOf("""{"op":"start"}""", """{"op":"end"}""")), heard.map { it.toList() })
        assertFalse(running.get())
    }

    @Test
    fun endWithTheLinkDownGoesOnANewChannel() {
        val talk = talk()
        started()
        reachable = false
        current!!.phoneOut.close()
        until("dropped") { current == null }
        assertTrue(link.end())
        val waiting = Thread { link.finishEnd(connected = false) }.apply { start() }
        Thread.sleep(300)
        assertEquals("nothing reached the phone yet", 1, heard.size)
        reachable = true
        waiting.join(3_000)
        talk.join(2_000)
        assertFalse(talk.isAlive)
        assertEquals(listOf("""{"op":"resume"}""", """{"op":"end"}"""), heard.last().toList())
        assertEquals(2, heard.size)
    }

    @Test
    fun aPhoneThatNeverAnswersIsLeftAfterFourSeconds() {
        deaf = true
        val talk = talk()
        started()
        link.end()
        val from = System.nanoTime()
        link.finishEnd(connected = true)
        val waited = (System.nanoTime() - from) / 1_000_000L
        assertTrue("$waited ms", waited in TalkLink.END_WAIT_MS - 100..TalkLink.END_WAIT_MS + 1_500)
        current?.phoneOut?.close() // the service closes the channel then
        talk.join(2_000)
        assertFalse(talk.isAlive)
        assertEquals(1, heard.size)
    }

    @Test
    fun talkPressedAgainDoesNotWaitForTheEnd() {
        deaf = true
        val talk = talk()
        started()
        link.end()
        val from = System.nanoTime()
        link.finishEnd(connected = true, hurry = { true })
        assertTrue((System.nanoTime() - from) / 1_000_000L < 1_000)
        current?.phoneOut?.close() // the service closes the channel then
        talk.join(2_000)
        assertFalse(talk.isAlive)
        until("the End was written first") { """{"op":"end"}""" in heard.single() }
    }

    @Test
    fun endBeforeThePhoneHeardOfTheTalkStartsNothing() {
        link.end()
        val talk = talk()
        talk.join(2_000)
        assertFalse(talk.isAlive)
        assertTrue(heard.all { it.isEmpty() })
    }
}
