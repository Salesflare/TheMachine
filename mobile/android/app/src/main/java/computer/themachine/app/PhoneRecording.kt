package computer.themachine.app

import java.nio.ByteBuffer
import java.nio.ByteOrder
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.TimeZone
import java.util.UUID

/**
 * The pure parts of recording a meeting on the phone (PhoneRecorderService, PhoneRecorder), free of Android so
 * PhoneRecordingTest runs them on the JVM. The audio is what the watch sends (wear WatchProtocol): 16 kHz mono 16-bit
 * WAV clips of 30 seconds, at most 2 hours, so the Machine's wear_meeting_chunk and wear_meeting_finish take both.
 */
object PhoneRecording {
    /** The phone's sessions start with this; the watch's with "wear_". */
    const val PREFIX = "phone_"
    const val SAMPLE_RATE_HZ = 16_000
    const val BYTES_PER_SECOND = SAMPLE_RATE_HZ * 2
    const val CHUNK_PCM_BYTES = BYTES_PER_SECOND * 30
    const val MAX_RECORDING_MS = 2L * 3_600_000L
    /** Audio kept, not time passed: a paused recording goes on until it holds 2 hours. */
    const val MAX_PCM_BYTES = MAX_RECORDING_MS / 1000L * BYTES_PER_SECOND

    data class Progress(val startedAt: String, val endedAt: String, val chunks: Int)

    fun newSessionId(id: UUID = UUID.randomUUID()): String = PREFIX + id.toString().replace("-", "").take(16)

    fun isPhone(sessionId: String): Boolean = sessionId.startsWith(PREFIX)

    fun recordedMs(pcmBytes: Long): Long = pcmBytes * 1000L / BYTES_PER_SECOND

    /**
     * Whether a call has the microphone ([android.media.AudioManager.getMode]: in a call, in a voice or video call app,
     * screening or redirecting one). Android gives other apps silence then, so the recording pauses instead and goes on
     * when the call ends. Ringing (1) is not a call yet.
     */
    fun inCall(audioMode: Int): Boolean = audioMode in 2..6

    /**
     * The phone's recordings to finish now: not the one recording, none finished yet, at least one clip kept. A
     * recording the app was closed during keeps its clips and is finished with what it has; one with no clip yet goes.
     */
    fun toFinish(sessions: List<String>, active: String?, progress: (String) -> Progress?, finished: (String) -> Boolean): List<Pair<String, Progress>> =
        sessions.filter { isPhone(it) && it != active && !finished(it) }.mapNotNull { sid -> progress(sid)?.let { sid to it } }

    /** A calendar meeting in person the Machine named (wear_meetings): its events id, start and end in ms, title or "". */
    data class Meeting(val event: Long, val at: Long, val end: Long, val title: String)

    /** How early before its start a meeting is offered, and how long a meeting already going on still is. */
    const val OFFER_EARLY_MS = 60_000L

    /**
     * The meetings to offer to record at [now]: started (or starting within OFFER_EARLY_MS), not ended, not offered yet,
     * the one that began last first. RecordOffer offers that one and counts them all as offered, also when the phone
     * records already, so each meeting is offered once.
     */
    fun dueNow(meetings: List<Meeting>, offered: Set<Long>, now: Long): List<Meeting> =
        meetings.filter { it.event !in offered && it.at - OFFER_EARLY_MS <= now && now < it.end }.sortedByDescending { it.at }

    /** When to look again for one to offer: the next start not offered yet, or null for none. */
    fun nextOffer(meetings: List<Meeting>, offered: Set<Long>, now: Long): Long? =
        meetings.filter { it.event !in offered && it.end > now }.minOfOrNull { maxOf(it.at - OFFER_EARLY_MS, now) }

    /** A moment as the Machine reads it (UTC ISO 8601); java.time needs Android 8 and this app runs from 7. */
    fun iso(ms: Long): String = isoFormat().format(Date(ms))

    fun parseIso(text: String): Long? = runCatching { isoFormat().parse(text)?.time }.getOrNull()

    private fun isoFormat() = SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss'Z'", Locale.US).apply { timeZone = TimeZone.getTimeZone("UTC") }

    /** Raw 16 kHz mono 16-bit little-endian PCM in a 44-byte RIFF/WAVE header, as the watch's WatchProtocol.wrapWav. */
    fun wrapWav(pcm: ByteArray): ByteArray {
        val out = ByteArray(44 + pcm.size)
        val buf = ByteBuffer.wrap(out).order(ByteOrder.LITTLE_ENDIAN)
        buf.put("RIFF".toByteArray(Charsets.US_ASCII))
        buf.putInt(36 + pcm.size)
        buf.put("WAVE".toByteArray(Charsets.US_ASCII))
        buf.put("fmt ".toByteArray(Charsets.US_ASCII))
        buf.putInt(16)
        buf.putShort(1)
        buf.putShort(1)
        buf.putInt(SAMPLE_RATE_HZ)
        buf.putInt(BYTES_PER_SECOND)
        buf.putShort(2)
        buf.putShort(16)
        buf.put("data".toByteArray(Charsets.US_ASCII))
        buf.putInt(pcm.size)
        System.arraycopy(pcm, 0, out, 44, pcm.size)
        return out
    }
}
