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
}
