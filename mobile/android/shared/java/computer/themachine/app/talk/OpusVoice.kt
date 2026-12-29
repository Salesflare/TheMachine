package computer.themachine.app.talk

import android.media.MediaCodec
import android.media.MediaFormat
import java.nio.ByteBuffer
import java.nio.ByteOrder

/**
 * Opus by Android's own codecs, for speech at 16 kHz: about 24 kbit/s where raw sound is 256. A packet on the link holds the
 * Opus packets of its 20 ms frames, each behind its length (2 bytes). [create] is null where Android can't do it (no encoder
 * before Android 10, and a watch maker may leave it out): the sound then goes as it is.
 */
class OpusVoice private constructor(private val encoder: MediaCodec, private val decoder: MediaCodec) : VoiceCodec {
    private val info = MediaCodec.BufferInfo()
    private val heard = MediaCodec.BufferInfo()
    private var encodedUs = 0L
    private var decodedUs = 0L
    private var rate = 48_000
    private var channels = 1
    private var closed = false

    private val writes = Any()
    private val reads = Any()

    override fun encode(pcm16: ByteArray): ByteArray = synchronized(writes) {
        if (closed) return ByteArray(0)
        val packets = mutableListOf<ByteArray>()
        for (at in pcm16.indices step FRAME) {
            val slot = encoder.dequeueInputBuffer(WAIT_US)
            if (slot < 0) continue
            val n = minOf(FRAME, pcm16.size - at)
            encoder.getInputBuffer(slot)!!.apply { clear(); put(pcm16, at, n) }
            encoder.queueInputBuffer(slot, 0, n, encodedUs, 0)
            encodedUs += FRAME_US
            drain(encoder, info) { packets += it }
        }
        pack(packets)
    }

    override fun decode(packet: ByteArray): ByteArray = synchronized(reads) {
        if (closed) return ByteArray(0)
        val pcm = java.io.ByteArrayOutputStream()
        for (one in unpack(packet)) {
            val slot = decoder.dequeueInputBuffer(WAIT_US)
            if (slot < 0) continue
            decoder.getInputBuffer(slot)!!.apply { clear(); put(one) }
            decoder.queueInputBuffer(slot, 0, one.size, decodedUs, 0)
            decodedUs += FRAME_US
            drain(decoder, heard) { pcm.write(to16k(it, rate, channels)) }
        }
        pcm.toByteArray()
    }

    /** What the codec has ready: waits shortly for the first, takes what there is of the rest. */
    private fun drain(codec: MediaCodec, about: MediaCodec.BufferInfo, take: (ByteArray) -> Unit) {
        var wait = WAIT_US
        while (true) {
            val slot = codec.dequeueOutputBuffer(about, wait)
            if (slot == MediaCodec.INFO_OUTPUT_FORMAT_CHANGED) {
                if (codec === decoder) {
                    rate = codec.outputFormat.getInteger(MediaFormat.KEY_SAMPLE_RATE)
                    channels = codec.outputFormat.getInteger(MediaFormat.KEY_CHANNEL_COUNT).coerceAtLeast(1)
                }
                continue
            }
            if (slot < 0) return
            if (about.size > 0 && about.flags and MediaCodec.BUFFER_FLAG_CODEC_CONFIG == 0) {
                val bytes = ByteArray(about.size)
                codec.getOutputBuffer(slot)!!.apply { position(about.offset); get(bytes) }
                take(bytes)
                wait = 0
            }
            codec.releaseOutputBuffer(slot, false)
        }
    }

    override fun close() {
        synchronized(writes) { synchronized(reads) {
            if (closed) return
            closed = true
            for (codec in listOf(encoder, decoder)) {
                runCatching { codec.stop() }
                runCatching { codec.release() }
            }
        } }
    }

    companion object {
        const val BITS = 24_000
        private const val RATE = 16_000
        private const val FRAME = 640 // 20 ms
        private const val FRAME_US = 20_000L
        private const val WAIT_US = 20_000L
        private const val SKIP = 312 // the samples at 48 kHz an Opus decoder leaves out at its start

        fun create(): OpusVoice? {
            val made = mutableListOf<MediaCodec>()
            return try {
                val encoder = MediaCodec.createEncoderByType(MediaFormat.MIMETYPE_AUDIO_OPUS).also { made += it }
                encoder.configure(
                    MediaFormat.createAudioFormat(MediaFormat.MIMETYPE_AUDIO_OPUS, RATE, 1).apply {
                        setInteger(MediaFormat.KEY_BIT_RATE, BITS)
                        setInteger(MediaFormat.KEY_COMPLEXITY, 5)
                        setInteger(MediaFormat.KEY_MAX_INPUT_SIZE, FRAME * 2)
                        setInteger(MediaFormat.KEY_PRIORITY, 0)
                    },
                    null, null, MediaCodec.CONFIGURE_FLAG_ENCODE,
                )
                encoder.start()
                val decoder = MediaCodec.createDecoderByType(MediaFormat.MIMETYPE_AUDIO_OPUS).also { made += it }
                decoder.configure(
                    MediaFormat.createAudioFormat(MediaFormat.MIMETYPE_AUDIO_OPUS, 48_000, 1).apply {
                        setByteBuffer("csd-0", head())
                        setByteBuffer("csd-1", nanos(SKIP * 1_000_000_000L / 48_000))
                        setByteBuffer("csd-2", nanos(80_000_000L))
                        setInteger(MediaFormat.KEY_PRIORITY, 0)
                    },
                    null, null, 0,
                )
                decoder.start()
                OpusVoice(encoder, decoder)
            } catch (_: Exception) {
                for (codec in made) runCatching { codec.release() }
                null
            }
        }

        private fun head() = ByteBuffer.allocate(19).order(ByteOrder.LITTLE_ENDIAN).apply {
            put("OpusHead".toByteArray(Charsets.US_ASCII))
            put(1).put(1).putShort(SKIP.toShort()).putInt(RATE).putShort(0).put(0)
            flip()
        }

        private fun nanos(n: Long) = ByteBuffer.allocate(8).order(ByteOrder.nativeOrder()).apply { putLong(n); flip() }

        internal fun pack(packets: List<ByteArray>): ByteArray {
            val out = ByteBuffer.allocate(packets.sumOf { it.size + 2 })
            for (p in packets) out.putShort(p.size.toShort()).put(p)
            return out.array()
        }

        internal fun unpack(packet: ByteArray): List<ByteArray> {
            val from = ByteBuffer.wrap(packet)
            val out = mutableListOf<ByteArray>()
            while (from.remaining() > 2) {
                val n = from.short.toInt() and 0xFFFF
                if (n == 0 || n > from.remaining()) break
                out += ByteArray(n).also { from.get(it) }
            }
            return out
        }

        /** The decoder's sound (48 kHz) at 16: the average of the samples one stands for. A speech packet has nothing above 8 kHz. */
        internal fun to16k(pcm16: ByteArray, rate: Int, channels: Int): ByteArray {
            val step = (rate / RATE).coerceAtLeast(1) * channels
            if (step == 1) return pcm16
            val from = ByteBuffer.wrap(pcm16).order(ByteOrder.LITTLE_ENDIAN).asShortBuffer()
            val out = ByteBuffer.allocate(from.remaining() / step * 2).order(ByteOrder.LITTLE_ENDIAN)
            for (i in 0 until from.remaining() / step) {
                var sum = 0
                for (k in 0 until step) sum += from.get(i * step + k)
                out.putShort((sum / step).toShort())
            }
            return out.array()
        }
    }
}
