package computer.themachine.app

import android.media.MediaCodec
import android.media.MediaFormat
import java.io.ByteArrayOutputStream

/**
 * A watch's AAC chunk (AAC-LC in ADTS frames, 16 kHz mono, from its own encoder) back to the WAV the Machine reads.
 * The watch sends AAC to save its radio; the phone decodes with its own MediaCodec, so every Machine, hosted ones too,
 * gets what it always did and needs no decoder. The phone says it does this with the machine_phone_aac capability.
 */
object WearAac {
    private const val ADTS_HEADER = 7 // the watch writes no CRC
    /** AudioSpecificConfig: AAC-LC (2), 16 kHz (index 8), mono. */
    private val AAC_LC_16K_MONO = byteArrayOf(0x14, 0x08)

    fun toWav(bytes: ByteArray): ByteArray? {
        val frames = WearBridgeLogic.adtsFrames(bytes) ?: return null
        val codec = runCatching { MediaCodec.createDecoderByType(MediaFormat.MIMETYPE_AUDIO_AAC) }.getOrNull() ?: return null
        return try {
            // Raw frames with their AudioSpecificConfig, as MediaExtractor hands them over: every AAC decoder reads that
            // (Codec2's software decoder gave no audio for ADTS frames as they are, KEY_IS_ADTS or not)
            val format = MediaFormat.createAudioFormat(MediaFormat.MIMETYPE_AUDIO_AAC, PhoneRecording.SAMPLE_RATE_HZ, 1).apply {
                setByteBuffer("csd-0", java.nio.ByteBuffer.wrap(AAC_LC_16K_MONO))
            }
            codec.configure(format, null, null, 0)
            codec.start()
            val pcm = ByteArrayOutputStream(frames.size * 2048)
            val info = MediaCodec.BufferInfo()
            var next = 0
            val deadline = System.nanoTime() + 20_000_000_000L // never stuck on a codec that stops answering
            while (System.nanoTime() < deadline) {
                if (next <= frames.size) {
                    val index = codec.dequeueInputBuffer(10_000)
                    if (index >= 0) {
                        val buffer = codec.getInputBuffer(index) ?: return null
                        buffer.clear()
                        if (next == frames.size) {
                            codec.queueInputBuffer(index, 0, 0, 0, MediaCodec.BUFFER_FLAG_END_OF_STREAM)
                        } else {
                            val frame = frames[next]
                            val size = frame.last - frame.first + 1 - ADTS_HEADER
                            buffer.put(bytes, frame.first + ADTS_HEADER, size)
                            codec.queueInputBuffer(index, 0, size, next * 64_000L, 0) // 1024 samples each
                        }
                        next++
                    }
                }
                val index = codec.dequeueOutputBuffer(info, 10_000)
                if (index == MediaCodec.INFO_OUTPUT_FORMAT_CHANGED) {
                    val out = codec.outputFormat
                    if (out.getInteger(MediaFormat.KEY_SAMPLE_RATE) != PhoneRecording.SAMPLE_RATE_HZ || out.getInteger(MediaFormat.KEY_CHANNEL_COUNT) != 1) return null
                }
                if (index < 0) continue
                val buffer = codec.getOutputBuffer(index)
                if (buffer != null && info.size > 0) {
                    val chunk = ByteArray(info.size)
                    buffer.position(info.offset)
                    buffer.get(chunk)
                    pcm.write(chunk)
                }
                codec.releaseOutputBuffer(index, false)
                if (info.flags and MediaCodec.BUFFER_FLAG_END_OF_STREAM != 0) {
                    return if (pcm.size() == 0) null else PhoneRecording.wrapWav(pcm.toByteArray())
                }
            }
            null
        } catch (_: Exception) {
            null
        } finally {
            runCatching { codec.stop() }
            runCatching { codec.release() }
        }
    }
}
