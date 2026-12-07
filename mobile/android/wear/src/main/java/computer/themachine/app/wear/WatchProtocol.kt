package computer.themachine.app.wear

import java.nio.ByteBuffer
import java.nio.ByteOrder

/**
 * Pure Kotlin protocol constants, data models, and 16 kHz mono 16-bit WAV framing shared between the Wear OS app and
 * the phone's WearBridgeLogic. Kept free of Android imports so JVM unit tests run directly.
 *
 * Security invariants:
 * - The watch never holds Machine URLs, cookies, or tokens; it talks only to the phone app over Wearable Data Layer.
 * - Watch to-do actions only permit "done" and "snooze" (never Send or Do it).
 */
object WatchProtocol {
    const val CAPABILITY_PHONE = "machine_phone"
    const val CAPABILITY_WATCH = "machine_watch"

    const val DATA_TODOS = "/machine/todos"
    const val PATH_TALK = "/machine/wear/talk"
    const val PATH_TALK_REPLY = "/machine/wear/talk/reply"
    const val PATH_DECIDE = "/machine/wear/decide"
    const val PATH_ACTION_ACK = "/machine/wear/action/ack"
    const val PATH_REFRESH = "/machine/wear/refresh"
    const val PATH_MEETING_CHUNK_PREFIX = "/machine/wear/meeting/chunk/"
    const val PATH_MEETING_ACK = "/machine/wear/meeting/ack"
    const val PATH_MEETING_FINISH = "/machine/wear/meeting/finish"
    const val PATH_MEETING_DONE = "/machine/wear/meeting/done"

    const val ACTION_DONE = "done"
    const val ACTION_SNOOZE = "snooze"
    val ALLOWED_ACTIONS: Set<String> = setOf(ACTION_DONE, ACTION_SNOOZE)

    const val SAMPLE_RATE_HZ = 16_000
    const val CHANNELS = 1
    const val BITS_PER_SAMPLE = 16
    const val BYTES_PER_SECOND = SAMPLE_RATE_HZ * CHANNELS * (BITS_PER_SAMPLE / 8)
    const val CHUNK_SECONDS = 30
    const val CHUNK_PCM_BYTES = BYTES_PER_SECOND * CHUNK_SECONDS
    const val MAX_RECORDING_MS = 2L * 3_600_000L // hard 2-hour cap
    const val MAX_CHUNKS = 245
    const val TALK_MAX_CHARS = 2000

    val SESSION_ID = Regex("[A-Za-z0-9_-]{8,64}")
    val TODO_ID = Regex("[A-Za-z0-9_-]{1,64}")

    fun chunkChannelPath(sessionId: String, seq: Int): String {
        require(SESSION_ID.matches(sessionId)) { "Invalid session id" }
        require(seq in 0 until MAX_CHUNKS) { "Invalid chunk seq" }
        return "$PATH_MEETING_CHUNK_PREFIX$sessionId/$seq"
    }

    /** Wrap raw 16 kHz mono 16-bit little-endian PCM bytes in a valid 44-byte RIFF/WAVE header. */
    fun wrapWav(pcm: ByteArray): ByteArray {
        val dataSize = pcm.size
        val byteRate = SAMPLE_RATE_HZ * CHANNELS * (BITS_PER_SAMPLE / 8)
        val blockAlign = (CHANNELS * (BITS_PER_SAMPLE / 8)).toShort()
        val out = ByteArray(44 + dataSize)
        val buf = ByteBuffer.wrap(out).order(ByteOrder.LITTLE_ENDIAN)
        buf.put("RIFF".toByteArray(Charsets.US_ASCII))
        buf.putInt(36 + dataSize)
        buf.put("WAVE".toByteArray(Charsets.US_ASCII))
        buf.put("fmt ".toByteArray(Charsets.US_ASCII))
        buf.putInt(16) // PCM fmt chunk size
        buf.putShort(1) // PCM audio format
        buf.putShort(CHANNELS.toShort())
        buf.putInt(SAMPLE_RATE_HZ)
        buf.putInt(byteRate)
        buf.putShort(blockAlign)
        buf.putShort(BITS_PER_SAMPLE.toShort())
        buf.put("data".toByteArray(Charsets.US_ASCII))
        buf.putInt(dataSize)
        System.arraycopy(pcm, 0, out, 44, dataSize)
        return out
    }

    fun formatElapsed(elapsedMs: Long): String {
        val totalSec = (elapsedMs.coerceAtLeast(0L) / 1000L).toInt()
        val hours = totalSec / 3600
        val minutes = (totalSec % 3600) / 60
        val seconds = totalSec % 60
        return if (hours > 0) {
            "%d:%02d:%02d".format(java.util.Locale.US, hours, minutes, seconds)
        } else {
            "%02d:%02d".format(java.util.Locale.US, minutes, seconds)
        }
    }

    fun formatComplicationCount(count: Int, signedIn: Boolean): String = when {
        !signedIn -> "--"
        count <= 0 -> "0"
        count > 99 -> "99+"
        else -> count.toString()
    }
}

data class WatchTodo(
    val id: String,
    val title: String,
    val summary: String,
    val due: String? = null,
)

data class WatchTodosState(
    val signedIn: Boolean = true,
    val count: Int = 0,
    val todos: List<WatchTodo> = emptyList(),
    val updatedAt: String = "",
)

sealed class TalkUiState {
    data object Idle : TalkUiState()
    data class Sending(val spokenText: String, val queuedOffline: Boolean = false) : TalkUiState()
    data class Replied(
        val spokenText: String,
        val kind: String, // "chat" or "todo"
        val reply: String,
        val title: String = "",
    ) : TalkUiState()
    data class Error(val spokenText: String, val message: String) : TalkUiState()
}

data class QueuedWatchAction(
    val id: String,
    val kind: String, // "decide" or "talk"
    val todoId: String = "",
    val action: String = "",
    val text: String = "",
    val createdAtMs: Long = 0L,
)
