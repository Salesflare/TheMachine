package computer.themachine.app.wear

import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.io.EOFException
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Test

class WatchTalkProtocolTest {
    @Test
    fun keepMessageMatchesThePhone() {
        // Same path and pace as the phone's WearTalkProtocol: it renews the phone's shortService (about 3 minutes)
        assertEquals("/machine/wear/talk/keep", WatchTalkProtocol.PATH_TALK_KEEP)
        assertEquals(120_000L, WatchTalkProtocol.KEEP_EVERY_MS)
    }

    @Test
    fun channelPathValidationMatchesPhone() {
        assertEquals("/machine/wear/talk/audio/talk_12345678", WatchTalkProtocol.talkChannelPath("talk_12345678"))
        try {
            WatchTalkProtocol.talkChannelPath("bad")
            fail("Expected invalid session id rejection")
        } catch (_: IllegalArgumentException) {
            // expected
        }
    }

    @Test
    fun encodesAndDecodesAudioControlClearAndPingFrames() {
        val pcm = ByteArray(WatchTalkProtocol.FRAME_PCM_BYTES) { (it * 13).toByte() }
        val out = ByteArrayOutputStream()
        WatchTalkProtocol.writeJsonFrame(out, 10, 500, """{"op":"start","main":true}""")
        WatchTalkProtocol.writeFrame(out, WatchTalkProtocol.TYPE_AUDIO_PCM16, 11, 520, pcm)
        WatchTalkProtocol.writeFrame(out, WatchTalkProtocol.TYPE_CLEAR_AUDIO, 12, 540)
        WatchTalkProtocol.writeFrame(out, WatchTalkProtocol.TYPE_PING, 13, 560)
        WatchTalkProtocol.writeFrame(out, WatchTalkProtocol.TYPE_PONG, 14, 560)

        val input = ByteArrayInputStream(out.toByteArray())
        val f1 = WatchTalkProtocol.readFrame(input)!!
        assertEquals(WatchTalkProtocol.TYPE_CONTROL_JSON, f1.type)
        assertEquals("""{"op":"start","main":true}""", f1.jsonText())

        val f2 = WatchTalkProtocol.readFrame(input)!!
        assertEquals(WatchTalkProtocol.TYPE_AUDIO_PCM16, f2.type)
        assertArrayEquals(pcm, f2.payload)

        assertEquals(WatchTalkProtocol.TYPE_CLEAR_AUDIO, WatchTalkProtocol.readFrame(input)!!.type)
        assertEquals(WatchTalkProtocol.TYPE_PING, WatchTalkProtocol.readFrame(input)!!.type)
        assertEquals(WatchTalkProtocol.TYPE_PONG, WatchTalkProtocol.readFrame(input)!!.type)
        assertNull(WatchTalkProtocol.readFrame(input))
    }

    @Test
    fun rejectsMalformedOrTruncatedFrames() {
        try {
            WatchTalkProtocol.readFrame(ByteArrayInputStream(byteArrayOf(0x54, 0x4B, 1)))
            fail("Expected EOFException")
        } catch (_: EOFException) {
            // expected
        }
        try {
            WatchTalkProtocol.encodeFrame(WatchTalkProtocol.TYPE_AUDIO_PCM16, 1, 0, ByteArray(WatchTalkProtocol.MAX_AUDIO_PAYLOAD_BYTES + 1))
            fail("Expected oversized rejection")
        } catch (_: IllegalArgumentException) {
            // expected
        }
        assertTrue(WatchTalkProtocol.rttMs(100, 118) == 18)
    }
}
