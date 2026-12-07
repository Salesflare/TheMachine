package computer.themachine.app.wear

import java.nio.ByteBuffer
import java.nio.ByteOrder
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Unit tests for WatchProtocol: 16 kHz mono 16-bit WAV header wrapping, 2-hour cap, action whitelist (no Send/Do it),
 * channel path validation, elapsed time formatting, and complication count formatting.
 */
class WatchProtocolTest {
    @Test
    fun wrapWavBuildsValid16kHzMono16BitPcmHeader() {
        val pcm = ByteArray(3200) { (it % 127).toByte() } // 100 ms of 16 kHz mono 16-bit PCM
        val wav = WatchProtocol.wrapWav(pcm)
        assertEquals(44 + pcm.size, wav.size)
        assertEquals("RIFF", String(wav, 0, 4, Charsets.US_ASCII))
        assertEquals("WAVE", String(wav, 8, 4, Charsets.US_ASCII))
        assertEquals("fmt ", String(wav, 12, 4, Charsets.US_ASCII))
        assertEquals("data", String(wav, 36, 4, Charsets.US_ASCII))

        val buf = ByteBuffer.wrap(wav).order(ByteOrder.LITTLE_ENDIAN)
        assertEquals(36 + pcm.size, buf.getInt(4))
        assertEquals(16, buf.getInt(16))
        assertEquals(1.toShort(), buf.getShort(20)) // PCM
        assertEquals(1.toShort(), buf.getShort(22)) // mono
        assertEquals(16_000, buf.getInt(24)) // 16 kHz
        assertEquals(32_000, buf.getInt(28)) // byte rate
        assertEquals(2.toShort(), buf.getShort(32)) // block align
        assertEquals(16.toShort(), buf.getShort(34)) // 16-bit
        assertEquals(pcm.size, buf.getInt(40))
    }

    @Test
    fun allowedActionsNeverIncludeSendOrDoIt() {
        assertEquals(setOf("done", "snooze"), WatchProtocol.ALLOWED_ACTIONS)
        assertFalse("send" in WatchProtocol.ALLOWED_ACTIONS)
        assertFalse("prepare" in WatchProtocol.ALLOWED_ACTIONS)
        assertFalse("accept" in WatchProtocol.ALLOWED_ACTIONS)
        assertFalse("confirm" in WatchProtocol.ALLOWED_ACTIONS)
    }

    @Test
    fun chunkChannelPathNamesThePairingAndValidatesSessionAndSequence() {
        val pairing = "0123456789abcdef"
        assertEquals(
            "/machine/wear/meeting/chunk/0123456789abcdef/wear_12345678/0",
            WatchProtocol.chunkChannelPath(pairing, "wear_12345678", 0),
        )
        assertEquals(
            "/machine/wear/meeting/chunk/0123456789abcdef/wear_12345678/244",
            WatchProtocol.chunkChannelPath(pairing, "wear_12345678", 244),
        )
        assertTrue(runCatching { WatchProtocol.chunkChannelPath("", "wear_12345678", 0) }.isFailure)
        assertTrue(runCatching { WatchProtocol.chunkChannelPath("../x", "wear_12345678", 0) }.isFailure)
        assertTrue(runCatching { WatchProtocol.chunkChannelPath(pairing, "short", 0) }.isFailure)
        assertTrue(runCatching { WatchProtocol.chunkChannelPath(pairing, "../escape", 0) }.isFailure)
        assertTrue(runCatching { WatchProtocol.chunkChannelPath(pairing, "wear_12345678", 245) }.isFailure)
    }

    @Test
    fun dueDatesReadAsWordsNotIsoDates() {
        val today = java.time.LocalDate.of(2026, 12, 7) // a Monday
        val en = java.util.Locale.US
        assertEquals(DueWords.Overdue, WatchProtocol.dueWords("2026-12-06", today, en))
        assertEquals(DueWords.Today, WatchProtocol.dueWords("2026-12-07", today, en))
        assertEquals(DueWords.Tomorrow, WatchProtocol.dueWords("2026-12-08T09:00:00Z", today, en))
        assertEquals(DueWords.On("Thu"), WatchProtocol.dueWords("2026-12-10", today, en))
        assertEquals(DueWords.On("jeu."), WatchProtocol.dueWords("2026-12-10", today, java.util.Locale.FRANCE))
        assertEquals(DueWords.Date(java.time.LocalDate.of(2026, 12, 18)), WatchProtocol.dueWords("2026-12-18", today, en))
        assertEquals(null, WatchProtocol.dueWords("someday", today, en))
    }

    @Test
    fun formatsElapsedDurationAndComplicationCounts() {
        assertEquals("00:00", WatchProtocol.formatElapsed(0))
        assertEquals("00:42", WatchProtocol.formatElapsed(42_500))
        assertEquals("12:05", WatchProtocol.formatElapsed((12 * 60 + 5) * 1000L))
        assertEquals("1:04:09", WatchProtocol.formatElapsed((3600 + 4 * 60 + 9) * 1000L))
        assertEquals("2:00:00", WatchProtocol.formatElapsed(WatchProtocol.MAX_RECORDING_MS))

        assertEquals("--", WatchProtocol.formatComplicationCount(5, signedIn = false))
        assertEquals("0", WatchProtocol.formatComplicationCount(0, signedIn = true))
        assertEquals("3", WatchProtocol.formatComplicationCount(3, signedIn = true))
        assertEquals("99+", WatchProtocol.formatComplicationCount(140, signedIn = true))
    }
}
