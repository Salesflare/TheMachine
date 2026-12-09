package computer.themachine.app.wear

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Unit tests for RecordingSessionTracker: explicit start, 2-hour auto-stop cap, per-chunk ack tracking, and completion.
 */
class RecordingSessionStateTest {
    @Test
    fun tracksRecordingChunksAcksAndTwoHourCap() {
        val tracker = RecordingSessionTracker()
        assertEquals(RecordingUiState.Idle, tracker.state)
        assertFalse(tracker.shouldAutoStop(0L))

        // Invalid session id rejected
        assertFalse(tracker.start("bad", 1000L, "2026-12-07T14:00:00Z"))
        assertEquals(RecordingUiState.Idle, tracker.state)

        // Explicit start succeeds; second start while recording rejected
        assertTrue(tracker.start("wear_abcdef12", 1000L, "2026-12-07T14:00:00Z"))
        assertFalse(tracker.start("wear_99999999", 2000L, "2026-12-07T14:00:01Z"))

        assertFalse(tracker.shouldAutoStop(1000L + WatchProtocol.MAX_RECORDING_MS - 1L))
        assertTrue(tracker.shouldAutoStop(1000L + WatchProtocol.MAX_RECORDING_MS))

        tracker.onChunkSaved("wear_abcdef12", 0)
        tracker.onChunkSaved("wear_abcdef12", 1)
        tracker.onChunkAcked("wear_abcdef12", 0)
        val rec = tracker.state as RecordingUiState.Recording
        assertEquals(2, rec.chunksSaved)
        assertEquals(1, rec.chunksAcked)

        tracker.onStopping("wear_abcdef12", totalChunks = 2, waitingForPhone = false)
        tracker.onChunkAcked("wear_abcdef12", 1)
        val fin = tracker.state as RecordingUiState.Finalizing
        assertEquals(2, fin.chunksAcked)

        tracker.onCompleted("wear_abcdef12", matched = true, title = "Product sync", writingNotes = true, empty = false)
        val done = tracker.state as RecordingUiState.Completed
        assertTrue(done.matched)
        assertEquals("Product sync", done.title)

        tracker.reset()
        assertEquals(RecordingUiState.Idle, tracker.state)
    }

    @Test
    fun pauseStopsTheTimerAndTheCapAndResumeGoesOnInTheSameRecording() {
        val tracker = RecordingSessionTracker()
        assertFalse(tracker.setPaused(true, 0L)) // nothing recording
        assertTrue(tracker.start("wear_abcdef12", 1_000L, "2026-12-08T10:00:00Z"))
        tracker.onChunkSaved("wear_abcdef12", 0)

        assertTrue(tracker.setPaused(true, 31_000L)) // 30 s recorded
        assertFalse(tracker.setPaused(true, 32_000L)) // already paused
        assertTrue(tracker.paused)
        val paused = tracker.state as RecordingUiState.Recording
        assertEquals(30_000L, paused.recordedMs(31_000L))
        assertEquals(30_000L, paused.recordedMs(600_000L)) // the timer stands still while paused
        assertFalse(tracker.shouldAutoStop(1_000L + WatchProtocol.MAX_RECORDING_MS + 60_000L))

        tracker.onResumeFailed() // the mic didn't come back: still paused, and it says so
        assertTrue((tracker.state as RecordingUiState.Recording).let { it.paused && it.resumeFailed })
        assertTrue(tracker.setPaused(false, 91_000L)) // a minute paused
        assertFalse((tracker.state as RecordingUiState.Recording).resumeFailed)
        val resumed = tracker.state as RecordingUiState.Recording
        assertEquals("wear_abcdef12", resumed.sessionId)
        assertEquals(1, resumed.chunksSaved) // the same recording, its clips kept in order
        assertEquals(40_000L, resumed.recordedMs(101_000L))
        // the 2-hour cap counts time recorded, not the minute paused
        assertFalse(tracker.shouldAutoStop(1_000L + WatchProtocol.MAX_RECORDING_MS + 59_999L))
        assertTrue(tracker.shouldAutoStop(1_000L + WatchProtocol.MAX_RECORDING_MS + 60_000L))
    }
}
