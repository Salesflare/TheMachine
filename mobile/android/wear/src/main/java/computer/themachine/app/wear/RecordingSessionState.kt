package computer.themachine.app.wear

/**
 * Pure Kotlin state machine for watch meeting recording.
 *
 * Guarantees:
 * - Recording starts only via explicit [start] call.
 * - Hard 2-hour cap via [shouldAutoStop].
 * - Tracks every saved WAV chunk and confirmed Machine ack so audio can be deleted per-chunk as soon as confirmed.
 */
sealed class RecordingUiState {
    data object Idle : RecordingUiState()

    data class Recording(
        val sessionId: String,
        val startedAtElapsedMs: Long,
        val startedAtIso: String,
        val chunksSaved: Int = 0,
        val chunksAcked: Int = 0,
    ) : RecordingUiState()

    data class Finalizing(
        val sessionId: String,
        val totalChunks: Int,
        val chunksAcked: Int,
        val waitingForPhone: Boolean = false,
    ) : RecordingUiState()

    data class Completed(
        val sessionId: String,
        val matched: Boolean,
        val title: String,
        val writingNotes: Boolean,
        val empty: Boolean,
    ) : RecordingUiState()

    data class Error(val message: String) : RecordingUiState()
}

class RecordingSessionTracker {
    @Volatile
    var state: RecordingUiState = RecordingUiState.Idle
        private set

    private val ackedBySession = mutableMapOf<String, MutableSet<Int>>()

    @Synchronized
    fun start(sessionId: String, startedAtElapsedMs: Long, startedAtIso: String): Boolean {
        if (!WatchProtocol.SESSION_ID.matches(sessionId)) return false
        if (state is RecordingUiState.Recording) return false
        ackedBySession[sessionId] = mutableSetOf()
        state = RecordingUiState.Recording(
            sessionId = sessionId,
            startedAtElapsedMs = startedAtElapsedMs,
            startedAtIso = startedAtIso,
        )
        return true
    }

    fun shouldAutoStop(nowElapsedMs: Long): Boolean {
        val current = state as? RecordingUiState.Recording ?: return false
        return nowElapsedMs - current.startedAtElapsedMs >= WatchProtocol.MAX_RECORDING_MS
    }

    @Synchronized
    fun onChunkSaved(sessionId: String, seq: Int) {
        val current = state as? RecordingUiState.Recording ?: return
        if (current.sessionId != sessionId) return
        val nextSaved = maxOf(current.chunksSaved, seq + 1)
        state = current.copy(chunksSaved = nextSaved)
    }

    @Synchronized
    fun onChunkAcked(sessionId: String, seq: Int) {
        val set = ackedBySession.getOrPut(sessionId) { mutableSetOf() }
        set.add(seq)
        when (val current = state) {
            is RecordingUiState.Recording -> if (current.sessionId == sessionId) {
                state = current.copy(chunksAcked = set.size)
            }
            is RecordingUiState.Finalizing -> if (current.sessionId == sessionId) {
                state = current.copy(chunksAcked = set.size)
            }
            else -> Unit
        }
    }

    @Synchronized
    fun onStopping(sessionId: String, totalChunks: Int, waitingForPhone: Boolean) {
        val acked = ackedBySession[sessionId]?.size ?: 0
        state = RecordingUiState.Finalizing(
            sessionId = sessionId,
            totalChunks = totalChunks,
            chunksAcked = acked,
            waitingForPhone = waitingForPhone,
        )
    }

    @Synchronized
    fun onCompleted(sessionId: String, matched: Boolean, title: String, writingNotes: Boolean, empty: Boolean) {
        ackedBySession.remove(sessionId)
        val current = state
        if (current is RecordingUiState.Finalizing && current.sessionId == sessionId ||
            current is RecordingUiState.Recording && current.sessionId == sessionId
        ) {
            state = RecordingUiState.Completed(
                sessionId = sessionId,
                matched = matched,
                title = title,
                writingNotes = writingNotes,
                empty = empty,
            )
        }
    }

    @Synchronized
    fun onError(message: String) {
        state = RecordingUiState.Error(message)
    }

    @Synchronized
    fun reset() {
        if (state !is RecordingUiState.Recording) {
            state = RecordingUiState.Idle
        }
    }
}
