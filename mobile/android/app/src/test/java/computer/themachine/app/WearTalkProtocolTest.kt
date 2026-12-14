package computer.themachine.app

import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.io.EOFException
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Test

class WearTalkProtocolTest {
    @Test
    fun keepMessageRenewsTheShortServiceWellBeforeItsThreeMinutes() {
        // WearBridgeService's MESSAGE_RECEIVED filter takes paths under /machine; the keep message is no Talk channel
        assertTrue(WearTalkProtocol.PATH_TALK_KEEP.startsWith("/machine/"))
        assertNull(WearTalkProtocol.parseTalkChannelPath(WearTalkProtocol.PATH_TALK_KEEP))
        // Android 14+ gives a shortService about 3 minutes; a renewal at 2 leaves a minute for a slow Bluetooth link
        assertTrue(WearTalkProtocol.KEEP_EVERY_MS <= 120_000L)
        assertTrue(WearTalkProtocol.KEEP_EVERY_MS >= 60_000L)
    }

    @Test
    fun parseTalkChannelPathAcceptsValidAndRejectsMalformed() {
        assertEquals("talk_abc12345", WearTalkProtocol.parseTalkChannelPath("/machine/wear/talk/audio/talk_abc12345"))
        assertEquals("sess-0123456789", WearTalkProtocol.parseTalkChannelPath("/machine/wear/talk/audio/sess-0123456789"))
        assertNull(WearTalkProtocol.parseTalkChannelPath("/machine/wear/meeting/chunk/sess_12345678/0"))
        assertNull(WearTalkProtocol.parseTalkChannelPath("/machine/wear/talk/audio/short"))
        assertNull(WearTalkProtocol.parseTalkChannelPath("/machine/wear/talk/audio/bad/slash12345"))
        assertNull(WearTalkProtocol.parseTalkChannelPath("/machine/wear/talk/audio/../../etc/passwd"))
    }

    @Test
    fun roundTripAllFrameTypes() {
        val pcm = ByteArray(WearTalkProtocol.FRAME_PCM_BYTES) { i -> ((i * 31) and 0xFF).toByte() }
        val control = """{"op":"start","main":true}"""

        val out = ByteArrayOutputStream()
        WearTalkProtocol.writeJsonFrame(out, 1, 1000, control)
        WearTalkProtocol.writeFrame(out, WearTalkProtocol.TYPE_AUDIO_PCM16, 2, 1020, pcm)
        WearTalkProtocol.writeFrame(out, WearTalkProtocol.TYPE_CLEAR_AUDIO, 3, 1040)
        WearTalkProtocol.writeFrame(out, WearTalkProtocol.TYPE_PING, 4, 1060)
        WearTalkProtocol.writeFrame(out, WearTalkProtocol.TYPE_PONG, 5, 1060)

        val input = ByteArrayInputStream(out.toByteArray())
        val f1 = WearTalkProtocol.readFrame(input)!!
        assertEquals(WearTalkProtocol.TYPE_CONTROL_JSON, f1.type)
        assertEquals(1, f1.seq)
        assertEquals(1000, f1.timestampMs)
        assertEquals(control, f1.jsonText())

        val f2 = WearTalkProtocol.readFrame(input)!!
        assertEquals(WearTalkProtocol.TYPE_AUDIO_PCM16, f2.type)
        assertEquals(2, f2.seq)
        assertEquals(1020, f2.timestampMs)
        assertArrayEquals(pcm, f2.payload)

        val f3 = WearTalkProtocol.readFrame(input)!!
        assertEquals(WearTalkProtocol.TYPE_CLEAR_AUDIO, f3.type)
        assertEquals(0, f3.payload.size)

        val f4 = WearTalkProtocol.readFrame(input)!!
        assertEquals(WearTalkProtocol.TYPE_PING, f4.type)
        assertEquals(1060, f4.timestampMs)

        val f5 = WearTalkProtocol.readFrame(input)!!
        assertEquals(WearTalkProtocol.TYPE_PONG, f5.type)
        assertEquals(1060, f5.timestampMs)

        assertNull(WearTalkProtocol.readFrame(input))
    }

    @Test
    fun rejectsBadMagicUnknownTypeOversizedAndTruncated() {
        val badMagic = byteArrayOf(0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0)
        try {
            WearTalkProtocol.readFrame(ByteArrayInputStream(badMagic))
            fail("Expected bad magic rejection")
        } catch (e: IllegalArgumentException) {
            assertTrue(e.message!!.contains("magic"))
        }

        val unknownType = byteArrayOf(WearTalkProtocol.MAGIC_0, WearTalkProtocol.MAGIC_1, 99, 0, 0, 1, 0, 0, 0, 1, 0, 0)
        try {
            WearTalkProtocol.readFrame(ByteArrayInputStream(unknownType))
            fail("Expected unknown type rejection")
        } catch (e: IllegalArgumentException) {
            assertTrue(e.message!!.contains("type"))
        }

        // Oversized audio payload (> 4096 bytes)
        val tooBig = byteArrayOf(
            WearTalkProtocol.MAGIC_0,
            WearTalkProtocol.MAGIC_1,
            WearTalkProtocol.TYPE_AUDIO_PCM16,
            0,
            0,
            1,
            0,
            0,
            0,
            1,
            0x20,
            0x00, // 8192 bytes
        )
        try {
            WearTalkProtocol.readFrame(ByteArrayInputStream(tooBig))
            fail("Expected oversized rejection")
        } catch (e: IllegalArgumentException) {
            assertTrue(e.message!!.contains("large"))
        }

        // Truncated header mid-frame
        try {
            WearTalkProtocol.readFrame(ByteArrayInputStream(byteArrayOf(WearTalkProtocol.MAGIC_0, WearTalkProtocol.MAGIC_1, 1)))
            fail("Expected EOFException on truncated header")
        } catch (_: EOFException) {
            // expected
        }
    }

    /** A channel stream hands out whatever has arrived: [step] bytes a read, so frames split at any byte (odd too). */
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
    fun framesSplitAtAnyByteComeOutWhole() {
        val out = ByteArrayOutputStream()
        val audio = List(4) { k -> ByteArray(1280) { i -> ((i * 13 + k) and 0xFF).toByte() } }
        audio.forEachIndexed { k, pcm -> WearTalkProtocol.writeFrame(out, WearTalkProtocol.TYPE_AUDIO_PCM16, k, k * 40, pcm) }
        WearTalkProtocol.writeJsonFrame(out, 9, 9, """{"op":"stats","w_under":1}""")
        val wire = out.toByteArray()
        for (step in listOf(1, 2, 3, 7, 13, 641, 1291)) {
            val input = Trickle(wire, step)
            for ((k, pcm) in audio.withIndex()) {
                val frame = WearTalkProtocol.readFrame(input)!!
                assertEquals("step $step", WearTalkProtocol.TYPE_AUDIO_PCM16, frame.type)
                assertEquals(k, frame.seq)
                assertArrayEquals("step $step frame $k", pcm, frame.payload)
            }
            assertEquals("""{"op":"stats","w_under":1}""", WearTalkProtocol.readFrame(input)!!.jsonText())
            assertNull(WearTalkProtocol.readFrame(input))
        }
    }

    @Test
    fun rttCalculationClampsNegativeAndMeasuresDelta() {
        assertEquals(14, WearTalkProtocol.rttMs(1000, 1014))
        assertEquals(0, WearTalkProtocol.rttMs(1050, 1000))
    }
}
