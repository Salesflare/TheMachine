package computer.themachine.app.wear

import java.nio.ByteBuffer
import java.nio.ByteOrder

/**
 * Pure Kotlin protocol constants, data models, and 16 kHz mono 16-bit WAV framing shared between the Wear OS app and
 * the phone's WearBridgeLogic. Kept free of Android imports so JVM unit tests run directly.
 *
 * Security invariants:
 * - The watch never holds Machine URLs, cookies, or tokens; it talks only to the phone app over Wearable Data Layer.
 * - What may wait on the watch for the phone is only "done" and "snooze" (never Send or Do it). A to-do's page (TodoLink)
 *   is live: one press at a time, for what the Machine offers at that moment, and a draft only after it was read here.
 */
object WatchProtocol {
    const val CAPABILITY_PHONE = "machine_phone"
    const val CAPABILITY_WATCH = "machine_watch"

    const val DATA_TODOS = "/machine/todos"
    const val PATH_DECIDE = "/machine/wear/decide"
    const val PATH_ACTION_ACK = "/machine/wear/action/ack"
    const val PATH_TODO = "/machine/wear/todo"
    const val PATH_TODO_ANSWER = "/machine/wear/todo/answer"
    const val PATH_ENDED = "/machine/wear/todo/ended"
    const val PATH_REFRESH = "/machine/wear/refresh"
    const val PATH_ADD = "/machine/wear/add"
    const val PATH_UNDO_ADD = "/machine/wear/add/undo"
    const val PATH_ADD_ACK = "/machine/wear/add/ack"
    const val ADD_TEXT_MAX = 2000 // New to-do's own limit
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

    /** A Listen all day piece's session: sent as a recording, never shown as one on the Record screen. */
    const val LISTEN_PREFIX = "listen_"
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

    /**
     * A chunk as AAC-LC at [AAC_BIT_RATE] (the watch's own MediaCodec encoder, WatchAudio): about 90 KB for 30 seconds
     * instead of the WAV's 960 KB, so the radio carries a tenth. Each access unit goes in an ADTS frame, which the
     * phone's decoder reads as it is. Only to a phone that says it decodes them ([CAPABILITY_PHONE_AAC]); else WAV.
     */
    const val AAC_BIT_RATE = 24_000
    const val CAPABILITY_PHONE_AAC = "machine_phone_aac"

    /** The file endings of a stored chunk: WAV, or AAC in ADTS frames. */
    const val EXT_WAV = "wav"
    const val EXT_AAC = "aac"
    val CHUNK_EXTS = listOf(EXT_WAV, EXT_AAC)

    /** The 7-byte ADTS header of one AAC-LC frame of [frameBytes] (header included), 16 kHz mono, no CRC. */
    fun adtsHeader(frameBytes: Int): ByteArray {
        require(frameBytes in 7..0x1FFF) { "Invalid ADTS frame size" }
        val profile = 1 // AAC-LC, minus one
        val rateIndex = 8 // 16 kHz
        return byteArrayOf(
            0xFF.toByte(),
            0xF1.toByte(), // MPEG-4, layer 0, no CRC
            ((profile shl 6) or (rateIndex shl 2) or (CHANNELS shr 2)).toByte(),
            (((CHANNELS and 3) shl 6) or (frameBytes shr 11)).toByte(),
            ((frameBytes shr 3) and 0xFF).toByte(),
            (((frameBytes and 7) shl 5) or 0x1F).toByte(),
            0xFC.toByte(),
        )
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

    fun formatComplicationCount(count: Int, signedIn: Boolean, updating: Boolean = false): String = when {
        !signedIn -> "--"
        updating -> "…"
        count <= 0 -> "0"
        count > 99 -> "99+"
        else -> count.toString()
    }

    /** The phone refreshes the watch every 15 minutes; to-dos older than that are stale. */
    const val STALE_MS = 15 * 60_000L

    /** At most one ask a minute, however often the tile, complication and app open. */
    const val ASK_GAP_MS = 60_000L

    /** Whether [now] differs from [before] only by its time and by what The Machine does on its to-dos. */
    fun onlyStep(before: WatchTodosState, now: WatchTodosState): Boolean {
        fun plain(s: WatchTodosState) = s.copy(updatedAt = "", todos = s.todos.map { it.copy(look = null, step = "") })
        return before.updating == now.updating && plain(before) == plain(now)
    }

    /** While a to-do The Machine works on is open: the next ask, once the last one is answered or [STEP_WAIT_MS] went by. */
    const val STEP_ASK_MS = 6_000L
    const val STEP_WAIT_MS = 20_000L

    /**
     * Whether opening the app, a tile or the complication asks the phone for fresh to-dos: never had any, signed out
     * (the phone may be signed in now), or older than [STALE_MS] by the Machine's own time ([WatchTodosState.updatedAt]).
     * Not again within [ASK_GAP_MS] of the last ask.
     */
    fun shouldAsk(state: WatchTodosState, nowMs: Long, lastAskMs: Long): Boolean {
        if (lastAskMs > 0L && nowMs - lastAskMs in 0 until ASK_GAP_MS) return false
        if (!state.signedIn || state.updating) return true
        val at = runCatching { java.time.OffsetDateTime.parse(state.updatedAt).toInstant().toEpochMilli() }.getOrNull() ?: return true
        return nowMs - at >= STALE_MS
    }
}

data class WatchTodo(
    val id: String,
    val title: String,
    val summary: String,
    val due: String? = null,
    /** The Machine works on it now: what its robot does (read, type or think; null: no run) and the step in words. */
    val look: String? = null,
    val step: String = "",
    /** The words of its Do it, when the list knows them already. */
    val lead: String = "",
    /** That button writes something (a pencil), else it starts the work. */
    val writes: Boolean = false,
)

/** A coming calendar meeting, as the Machine gave it (ISO times with their offset), for the watch's own answers. */
data class WatchMeeting(
    val title: String,
    val at: String,
    val end: String = "",
)

sealed class DueWords {
    data object Overdue : DueWords()
    data object Today : DueWords()
    data object Tomorrow : DueWords()
    data class On(val day: String) : DueWords()
    data class Date(val day: java.time.LocalDate) : DueWords()
}

/**
 * Listen all day on the watch (ListenService): off, listening (the microphone is on, or samples while it's quiet),
 * paused by the owner, or waiting by itself while the watch is off the wrist or at bedtime (ListenAway).
 */
enum class ListenState { OFF, LISTENING, PAUSED, OFF_WRIST, BEDTIME }

data class WatchTodosState(
    val signedIn: Boolean = true,
    val count: Int = 0,
    val todos: List<WatchTodo> = emptyList(),
    val updatedAt: String = "",
    /** The Machine the phone is signed in to ([WatchProtocol.PAIRING]); "" until the phone first says. */
    val pairing: String = "",
    /** How many The Machine is preparing right now (RobotFace: busy). */
    val preparing: Int = 0,
    /** Listen all day, the owner's own experiment: offered only while the Machine says so (wear_listen_all_day). */
    val listen: Boolean = false,
    /** The next meetings; null while the Machine hasn't said (an older one), so that ask goes to Talk. */
    val meetings: List<WatchMeeting>? = null,
) {
    /** No to-dos from the phone yet (just installed): "Updating…", never a count of 0 that isn't one. */
    val updating: Boolean get() = signedIn && updatedAt.isEmpty()
}

data class QueuedWatchAction(
    val id: String,
    val kind: String, // "decide" or "add"
    val todoId: String = "",
    val action: String = "",
    /** An add's spoken words. */
    val text: String = "",
    val createdAtMs: Long = 0L,
    /** The Machine it was made for; "" when the watch didn't know yet (it takes the first one the phone names). */
    val pairing: String = "",
)

/**
 * Add a to-do by voice: what the Add screen shows. Listening with the words so far and the voice level (0..1),
 * Adding while the phone has it (queued: the phone is away, and it
 * goes when it's back), Added with the Machine's title, Undoing, Undone, or Failed with why.
 */
sealed class AddUiState {
    data object Idle : AddUiState()
    /** [asking]: started as the watch's assistant (long-press), where anything not asked instantly goes to Talk. */
    data class Listening(val partial: String = "", val level: Float = 0f, val asking: Boolean = false) : AddUiState()
    /** An instant answer from the watch's own to-dos and meetings ([QuickAsk]), no model. */
    data class Answered(val answer: QuickAsk.Answer) : AddUiState()
    data class Adding(val id: String, val text: String, val queued: Boolean = false) : AddUiState()
    data class Added(val id: String, val title: String) : AddUiState()
    data class Undoing(val id: String, val title: String) : AddUiState()
    data object Undone : AddUiState()
    data class Failed(val message: String) : AddUiState()
}

/** A meeting recording on the watch that hasn't reached the Machine yet. */
data class PendingRecording(val sessionId: String, val startedAt: String)
