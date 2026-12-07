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
    const val PATH_DECIDE = "/machine/wear/decide"
    const val PATH_ACTION_ACK = "/machine/wear/action/ack"
    const val PATH_REFRESH = "/machine/wear/refresh"
    const val PATH_MEETING_CHUNK_PREFIX = "/machine/wear/meeting/chunk/"
    const val PATH_MEETING_ACK = "/machine/wear/meeting/ack"
    const val PATH_MEETING_FINISH = "/machine/wear/meeting/finish"
    const val PATH_MEETING_DONE = "/machine/wear/meeting/done"
    const val PATH_MEETING_DISCARD = "/machine/wear/meeting/discard"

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

    val SESSION_ID = Regex("[A-Za-z0-9_-]{8,64}")
    val TODO_ID = Regex("[A-Za-z0-9_-]{1,64}")

    /** Opaque id of the Machine the phone was signed in to (from the phone's to-dos push); never a URL. */
    val PAIRING = Regex("[a-f0-9]{16}")

    /** The channel path for one chunk, naming the pairing the recording was made under. */
    fun chunkChannelPath(pairing: String, sessionId: String, seq: Int): String {
        require(PAIRING.matches(pairing)) { "Invalid pairing" }
        require(SESSION_ID.matches(sessionId)) { "Invalid session id" }
        require(seq in 0 until MAX_CHUNKS) { "Invalid chunk seq" }
        return "$PATH_MEETING_CHUNK_PREFIX$pairing/$sessionId/$seq"
    }

    /** When a to-do is due, in words: overdue, today, tomorrow, a weekday this week in [locale], else its date. */
    fun dueWords(due: String, today: java.time.LocalDate, locale: java.util.Locale): DueWords? {
        val day = runCatching { java.time.LocalDate.parse(due.take(10)) }.getOrNull() ?: return null
        val days = java.time.temporal.ChronoUnit.DAYS.between(today, day)
        return when {
            days < 0 -> DueWords.Overdue
            days == 0L -> DueWords.Today
            days == 1L -> DueWords.Tomorrow
            days < 7 -> DueWords.On(day.dayOfWeek.getDisplayName(java.time.format.TextStyle.SHORT, locale))
            else -> DueWords.Date(day) // the screen formats it with the locale's own short date (no year)
        }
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

sealed class DueWords {
    data object Overdue : DueWords()
    data object Today : DueWords()
    data object Tomorrow : DueWords()
    data class On(val day: String) : DueWords()
    data class Date(val day: java.time.LocalDate) : DueWords()
}

data class WatchTodosState(
    val signedIn: Boolean = true,
    val count: Int = 0,
    val todos: List<WatchTodo> = emptyList(),
    val updatedAt: String = "",
    /** The Machine the phone is signed in to ([WatchProtocol.PAIRING]); "" until the phone first says. */
    val pairing: String = "",
)

data class QueuedWatchAction(
    val id: String,
    val kind: String, // "decide"
    val todoId: String = "",
    val action: String = "",
    val createdAtMs: Long = 0L,
    /** The Machine it was made for; "" when the watch didn't know yet (it takes the first one the phone names). */
    val pairing: String = "",
)

/** A meeting recording on the watch that hasn't reached the Machine yet. */
data class PendingRecording(val sessionId: String, val startedAt: String)
