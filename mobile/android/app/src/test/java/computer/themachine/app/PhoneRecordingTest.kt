package computer.themachine.app

import java.nio.ByteBuffer
import java.nio.ByteOrder
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/** Record meeting on the phone (PhoneRecording): the watch's audio format and limits, calls, and recordings left behind. */
class PhoneRecordingTest {
    @Test
    fun clipsAreTheWatchsFormatAndTwoHoursAtMost() {
        val wav = PhoneRecording.wrapWav(ByteArray(PhoneRecording.CHUNK_PCM_BYTES))
        val head = ByteBuffer.wrap(wav).order(ByteOrder.LITTLE_ENDIAN)
        assertEquals("RIFF", String(wav, 0, 4, Charsets.US_ASCII))
        assertEquals("WAVE", String(wav, 8, 4, Charsets.US_ASCII))
        assertEquals(1, head.getShort(22).toInt()) // mono
        assertEquals(16_000, head.getInt(24))
        assertEquals(16, head.getShort(34).toInt())
        assertEquals(PhoneRecording.CHUNK_PCM_BYTES, head.getInt(40))
        assertEquals(30_000L, PhoneRecording.recordedMs(PhoneRecording.CHUNK_PCM_BYTES.toLong()))
        // 2 hours of audio fits the Machine's clip limit (wear.py MAX_CHUNKS), with the last clip shorter
        val clips = (PhoneRecording.MAX_PCM_BYTES + PhoneRecording.CHUNK_PCM_BYTES - 1) / PhoneRecording.CHUNK_PCM_BYTES
        assertEquals(240L, clips)
        assertTrue(clips < WearBridgeLogic.MAX_CHUNKS)
    }

    @Test
    fun sessionIdsAreThePhonesAndTheMachineTakesThem() {
        val id = PhoneRecording.newSessionId()
        assertTrue(PhoneRecording.isPhone(id))
        assertTrue(WearBridgeLogic.SESSION_ID.matches(id))
        assertFalse(PhoneRecording.isPhone("wear_0123456789abcdef"))
    }

    @Test
    fun timesAreUtcIsoTheMachineReads() {
        assertEquals("2026-12-08T10:00:30Z", PhoneRecording.iso(1_796_724_030_000L))
        assertEquals(1_796_724_030_000L, PhoneRecording.parseIso("2026-12-08T10:00:30Z"))
        assertEquals(null, PhoneRecording.parseIso("not a time"))
    }

    @Test
    fun aCallPausesButRingingDoesNot() {
        assertFalse(PhoneRecording.inCall(0)) // normal
        assertFalse(PhoneRecording.inCall(1)) // ringing
        for (mode in 2..6) assertTrue(PhoneRecording.inCall(mode)) // a call, a call app, screening, redirect
    }

    @Test
    fun recordingsLeftBehindAreFinishedButNotTheOneRecordingOrTheWatchs() {
        val progress = mapOf(
            "phone_aaaaaaaaaaaaaaaa" to PhoneRecording.Progress("2026-12-08T10:00:00Z", "2026-12-08T10:20:00Z", 40),
            "phone_bbbbbbbbbbbbbbbb" to PhoneRecording.Progress("2026-12-08T11:00:00Z", "2026-12-08T11:01:00Z", 2),
            "phone_cccccccccccccccc" to PhoneRecording.Progress("2026-12-08T12:00:00Z", "2026-12-08T12:00:00Z", 0),
            "phone_dddddddddddddddd" to PhoneRecording.Progress("2026-12-08T09:00:00Z", "2026-12-08T09:30:00Z", 60),
        )
        val sessions = progress.keys.toList() + "wear_0123456789abcdef"
        val left = PhoneRecording.toFinish(sessions, active = "phone_bbbbbbbbbbbbbbbb", progress = progress::get) { it == "phone_dddddddddddddddd" }
        assertEquals(listOf("phone_aaaaaaaaaaaaaaaa", "phone_cccccccccccccccc"), left.map { it.first })
        assertEquals(40, left[0].second.chunks)
        assertEquals(0, left[1].second.chunks) // no clip yet: PhoneRecorder deletes it
    }

    @Test
    fun eachInPersonMeetingIsOfferedOnceAtItsStart() {
        val m = 60_000L
        val standup = PhoneRecording.Meeting(1, 600 * m, 630 * m, "Standup")
        val lunch = PhoneRecording.Meeting(2, 720 * m, 780 * m, "Lunch")
        val overlap = PhoneRecording.Meeting(3, 610 * m, 640 * m, "")
        val day = listOf(standup, lunch, overlap)
        assertEquals(599 * m, PhoneRecording.nextOffer(day, emptySet(), 500 * m)) // a minute before the first start
        assertTrue(PhoneRecording.dueNow(day, emptySet(), 598 * m).isEmpty())
        assertEquals(listOf(standup), PhoneRecording.dueNow(day, emptySet(), 599 * m))
        // Two going on: the one that began last first, both counted as offered after
        assertEquals(listOf(overlap, standup), PhoneRecording.dueNow(day, emptySet(), 615 * m))
        assertTrue(PhoneRecording.dueNow(day, setOf(1L, 3L), 615 * m).isEmpty())
        assertEquals(719 * m, PhoneRecording.nextOffer(day, setOf(1L, 3L), 615 * m))
        // A late alarm still offers a meeting going on; an ended one never
        assertEquals(listOf(lunch), PhoneRecording.dueNow(day, setOf(1L, 3L), 760 * m))
        assertTrue(PhoneRecording.dueNow(day, setOf(1L, 3L), 780 * m).isEmpty())
        assertNull(PhoneRecording.nextOffer(day, setOf(1L, 2L, 3L), 615 * m))
        assertEquals(615 * m, PhoneRecording.nextOffer(day, setOf(1L, 2L), 615 * m)) // one going on not offered yet: now
    }
}
