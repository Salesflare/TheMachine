package computer.themachine.app.wear

import android.content.Context
import java.io.File
import java.time.Instant
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

/** A meeting recording cut off (an empty battery, a restart, an update) becomes notes from the chunks it kept. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class LeftRecordingTest {
    private val context: Context get() = RuntimeEnvironment.getApplication()
    private val start = "2026-12-14T13:02:00Z"

    private fun dir(sid: String) = File(File(context.noBackupFilesDir, "watch-audio"), sid)

    /** What MeetingRecorderService keeps of a recording with [chunks] chunks, up to the moment it is cut off. */
    private fun record(sid: String, chunks: Int, progress: Boolean = true) {
        WatchStore.bindRecording(context, sid)
        for (seq in 0 until chunks) {
            WatchStore.saveAudioChunk(context, sid, seq, byteArrayOf(1, 2, 3))
            if (progress) WatchStore.saveMeetingProgress(context, sid, start, "2026-12-14T13:0${2 + seq}:30Z", seq + 1)
        }
    }

    @Test
    fun `one that was cut off ends with the chunks it kept`() {
        record("wear_cutoff000001", 3)
        WatchStore.onMeetingChunkAcked(context, "wear_cutoff000001", 0) // the phone already had one
        assertNull(WatchStore.readPendingMeetingFinish(context, "wear_cutoff000001"))
        WatchStore.finishLeftRecordings(context, active = emptySet())
        assertEquals(
            WatchStore.PendingMeetingFinish("wear_cutoff000001", start, "2026-12-14T13:04:30Z", 3),
            WatchStore.readPendingMeetingFinish(context, "wear_cutoff000001"),
        )
        assertEquals(start, WatchStore.pendingRecordings.value.single { it.sessionId == "wear_cutoff000001" }.startedAt)
    }

    @Test
    fun `the one being recorded, one already stopped and Listen all day stay as they are`() {
        record("wear_running00001", 2)
        record("listen_piece00001", 2)
        record("wear_stopped00001", 2)
        WatchStore.savePendingMeetingFinish(context, "wear_stopped00001", start, "2026-12-14T13:30:00Z", 56)
        WatchStore.finishLeftRecordings(context, active = setOf("wear_running00001"))
        assertNull(WatchStore.readPendingMeetingFinish(context, "wear_running00001"))
        assertNull(WatchStore.readPendingMeetingFinish(context, "listen_piece00001"))
        assertEquals(56, WatchStore.readPendingMeetingFinish(context, "wear_stopped00001")!!.totalChunks)
    }

    @Test
    fun `one left by an older version ends by its files`() {
        val sid = "wear_older0000001"
        record(sid, 4, progress = false)
        WatchStore.onMeetingChunkAcked(context, sid, 0)
        val at = Instant.parse(start).toEpochMilli()
        File(dir(sid), "pairing").setLastModified(at)
        for (seq in 1..3) File(dir(sid), "$seq.wav").setLastModified(at + (seq + 1) * 30_000L)
        WatchStore.finishLeftRecordings(context, active = emptySet())
        assertEquals(WatchStore.PendingMeetingFinish(sid, start, "2026-12-14T13:04:00Z", 4), WatchStore.readPendingMeetingFinish(context, sid))
    }
}
