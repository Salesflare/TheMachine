package computer.themachine.app

import java.io.EOFException
import java.io.InputStream
import java.io.OutputStream
import java.nio.ByteBuffer
import java.nio.ByteOrder
import java.nio.charset.StandardCharsets

/**
 * Pure Kotlin binary framing protocol for full-duplex Talk live streaming between the Wear OS watch and the phone app
 * over Wearable Data Layer ChannelClient (/machine/wear/talk/audio/<sessionId>).
 *
 * Frame layout (12-byte big-endian header + payload):
 * - bytes 0..1: magic 'T' (0x54), 'K' (0x4B)
 * - byte 2: frame type (1=PCM16 audio, 2=control JSON, 3=clear audio, 4=ping, 5=pong)
 * - byte 3: flags (0)
 * - bytes 4..5: unsigned 16-bit sequence number
 * - bytes 6..9: 32-bit monotonic timestamp (ms)
 * - bytes 10..11: unsigned 16-bit payload byte length (bounded per frame type)
 * - bytes 12..12+length-1: payload
 *
 * Audio format: 16 kHz mono 16-bit signed little-endian PCM, 20 ms frames (320 samples = 640 bytes).
 * Zero Android dependencies so JVM unit tests run directly.
 */
object WearTalkProtocol {
    const val PATH_TALK_AUDIO_PREFIX = "/machine/wear/talk/audio/"

    /** The watch's message during Talk, every [KEEP_EVERY_MS]: renews the phone's shortService (about 3 minutes). */
    const val PATH_TALK_KEEP = "/machine/wear/talk/keep"
    const val KEEP_EVERY_MS = 120_000L

    const val SAMPLE_RATE_HZ = 16_000
    const val CHANNELS = 1
    const val BITS_PER_SAMPLE = 16
    const val FRAME_MS = 20
    const val FRAME_SAMPLES = (SAMPLE_RATE_HZ * FRAME_MS) / 1000 // 320 samples
    const val FRAME_PCM_BYTES = FRAME_SAMPLES * CHANNELS * (BITS_PER_SAMPLE / 8) // 640 bytes

    const val HEADER_BYTES = 12
    const val MAGIC_0: Byte = 0x54 // 'T'
    const val MAGIC_1: Byte = 0x4B // 'K'

    const val TYPE_AUDIO_PCM16: Byte = 1
    const val TYPE_CONTROL_JSON: Byte = 2
    const val TYPE_CLEAR_AUDIO: Byte = 3
    const val TYPE_PING: Byte = 4
    const val TYPE_PONG: Byte = 5

    /** Sound as Opus (OpusVoice), and "it is here" for a packet that asked ([FLAG_ASKS]) with that packet's time: only once both sides said
     * they know them (link in the watch's start, "link" from the phone). */
    const val TYPE_AUDIO_SMALL: Byte = 6
    const val TYPE_HERE: Byte = 7
    const val FLAG_ASKS: Byte = 1

    const val MAX_AUDIO_PAYLOAD_BYTES = 4096
    const val MAX_CONTROL_PAYLOAD_BYTES = 16_384
    const val MAX_SESSION_MS = 31L * 60_000L

    private val EMPTY = ByteArray(0)
    private val SESSION_ID = Regex("[A-Za-z0-9_-]{8,64}")
    val TODO_ID = Regex("[a-f0-9]{16}")

    data class TalkFrame(
        val type: Byte,
        val seq: Int,
        val timestampMs: Int,
        val payload: ByteArray,
        val flags: Byte = 0,
    ) {
        val asks: Boolean get() = flags.toInt() and FLAG_ASKS.toInt() != 0

        fun jsonText(): String = String(payload, StandardCharsets.UTF_8)

        override fun equals(other: Any?): Boolean {
            if (this === other) return true
            if (other !is TalkFrame) return false
            return type == other.type &&
                seq == other.seq &&
                timestampMs == other.timestampMs &&
                payload.contentEquals(other.payload)
        }

        override fun hashCode(): Int {
            var h = type.toInt()
            h = 31 * h + seq
            h = 31 * h + timestampMs
            h = 31 * h + payload.contentHashCode()
            return h
        }
    }

    /** Parse "/machine/wear/talk/audio/<sessionId>", or null if malformed. */
    fun parseTalkChannelPath(path: String): String? {
        if (!path.startsWith(PATH_TALK_AUDIO_PREFIX)) return null
        val sid = path.removePrefix(PATH_TALK_AUDIO_PREFIX)
        return if (SESSION_ID.matches(sid)) sid else null
    }

    fun maxPayloadFor(type: Byte): Int = when (type) {
        TYPE_AUDIO_PCM16, TYPE_AUDIO_SMALL -> MAX_AUDIO_PAYLOAD_BYTES
        TYPE_CONTROL_JSON -> MAX_CONTROL_PAYLOAD_BYTES
        TYPE_CLEAR_AUDIO, TYPE_PING, TYPE_PONG, TYPE_HERE -> 0
        else -> -1
    }

    fun encodeFrame(type: Byte, seq: Int, timestampMs: Int, payload: ByteArray = EMPTY, asks: Boolean = false): ByteArray {
        val max = maxPayloadFor(type)
        require(max >= 0) { "Unknown frame type" }
        require(payload.size <= max) { "Frame payload exceeds limit" }
        val out = ByteArray(HEADER_BYTES + payload.size)
        val buf = ByteBuffer.wrap(out).order(ByteOrder.BIG_ENDIAN)
        buf.put(MAGIC_0)
        buf.put(MAGIC_1)
        buf.put(type)
        buf.put(if (asks) FLAG_ASKS else 0)
        buf.putShort((seq and 0xFFFF).toShort())
        buf.putInt(timestampMs)
        buf.putShort((payload.size and 0xFFFF).toShort())
        if (payload.isNotEmpty()) System.arraycopy(payload, 0, out, HEADER_BYTES, payload.size)
        return out
    }

    fun writeFrame(out: OutputStream, type: Byte, seq: Int, timestampMs: Int, payload: ByteArray = EMPTY, asks: Boolean = false) {
        out.write(encodeFrame(type, seq, timestampMs, payload, asks))
        out.flush()
    }

    fun writeJsonFrame(out: OutputStream, seq: Int, timestampMs: Int, json: String) {
        writeFrame(out, TYPE_CONTROL_JSON, seq, timestampMs, json.toByteArray(StandardCharsets.UTF_8))
    }

    /**
     * Read the next binary frame from [input]. Returns null on clean EOF before the first header byte.
     * Throws IllegalArgumentException on bad magic, unknown type, or out-of-bounds length, and EOFException on
     * truncated mid-frame EOF.
     */
    fun readFrame(input: InputStream): TalkFrame? {
        val first = input.read()
        if (first < 0) return null
        val header = ByteArray(HEADER_BYTES)
        header[0] = first.toByte()
        readFully(input, header, 1, HEADER_BYTES - 1)
        if (header[0] != MAGIC_0 || header[1] != MAGIC_1) {
            throw IllegalArgumentException("Bad frame magic")
        }
        val buf = ByteBuffer.wrap(header).order(ByteOrder.BIG_ENDIAN)
        buf.position(2)
        val type = buf.get()
        val flags = buf.get()
        val seq = buf.short.toInt() and 0xFFFF
        val ts = buf.int
        val length = buf.short.toInt() and 0xFFFF
        val max = maxPayloadFor(type)
        if (max < 0) throw IllegalArgumentException("Unknown frame type")
        if (length > max) throw IllegalArgumentException("Frame payload too large")
        val payload = if (length == 0) EMPTY else ByteArray(length).also { readFully(input, it, 0, length) }
        return TalkFrame(type = type, seq = seq, timestampMs = ts, payload = payload, flags = flags)
    }

    private fun readFully(input: InputStream, dest: ByteArray, offset: Int, length: Int) {
        var pos = offset
        var remaining = length
        while (remaining > 0) {
            val n = input.read(dest, pos, remaining)
            if (n <= 0) throw EOFException("Truncated Talk frame")
            pos += n
            remaining -= n
        }
    }

    /** Compute wrapped 32-bit monotonic millisecond round-trip time, clamped >= 0. */
    fun rttMs(sentTs: Int, nowTs: Int): Int = (nowTs - sentTs).coerceAtLeast(0)
}
