package computer.themachine.app.wear

import android.media.MediaCodec
import android.media.MediaCodecInfo
import android.media.MediaFormat
import java.io.ByteArrayOutputStream

/**
 * A recorded chunk as it is stored and sent: AAC-LC in ADTS frames when the phone decodes them (a tenth of the bytes
 * over the radio), else WAV as before. Encoded with the watch's own MediaCodec AAC encoder; when that fails, WAV.
 */
object WatchAudio {
    data class Chunk(val bytes: ByteArray, val ext: String)

    fun chunk(pcm: ByteArray, aac: Boolean): Chunk {
        if (aac) encodeAac(pcm)?.let { return Chunk(it, WatchProtocol.EXT_AAC) }
        return Chunk(WatchProtocol.wrapWav(pcm), WatchProtocol.EXT_WAV)
    }

    /** 16 kHz mono 16-bit PCM as ADTS AAC-LC at [WatchProtocol.AAC_BIT_RATE], or null when the encoder fails. */
    fun encodeAac(pcm: ByteArray): ByteArray? {
        if (pcm.isEmpty()) return null
        val codec = runCatching { MediaCodec.createEncoderByType(MediaFormat.MIMETYPE_AUDIO_AAC) }.getOrNull() ?: return null
        return try {
            val format = MediaFormat.createAudioFormat(MediaFormat.MIMETYPE_AUDIO_AAC, WatchProtocol.SAMPLE_RATE_HZ, WatchProtocol.CHANNELS).apply {
                setInteger(MediaFormat.KEY_AAC_PROFILE, MediaCodecInfo.CodecProfileLevel.AACObjectLC)
                setInteger(MediaFormat.KEY_BIT_RATE, WatchProtocol.AAC_BIT_RATE)
            }
            codec.configure(format, null, null, MediaCodec.CONFIGURE_FLAG_ENCODE)
            codec.start()
            val out = ByteArrayOutputStream(pcm.size / 8)
            val info = MediaCodec.BufferInfo()
            var offset = 0
            var inputDone = false
            val deadline = System.nanoTime() + 20_000_000_000L // never stuck on a codec that stops answering
            while (System.nanoTime() < deadline) {
                if (!inputDone) {
                    val index = codec.dequeueInputBuffer(10_000)
                    if (index >= 0) {
                        val buffer = codec.getInputBuffer(index) ?: return null
                        buffer.clear()
                        val n = minOf(buffer.remaining(), pcm.size - offset) and 1.inv() // whole samples
                        buffer.put(pcm, offset, n)
                        val ptsUs = offset * 1_000_000L / WatchProtocol.BYTES_PER_SECOND
                        offset += n
                        inputDone = offset >= pcm.size - 1
                        codec.queueInputBuffer(index, 0, n, ptsUs, if (inputDone) MediaCodec.BUFFER_FLAG_END_OF_STREAM else 0)
                    }
                }
                val index = codec.dequeueOutputBuffer(info, 10_000)
                if (index < 0) continue
                val buffer = codec.getOutputBuffer(index)
                if (buffer != null && info.size > 0 && info.flags and MediaCodec.BUFFER_FLAG_CODEC_CONFIG == 0) {
                    val frame = ByteArray(info.size)
                    buffer.position(info.offset)
                    buffer.get(frame)
                    out.write(WatchProtocol.adtsHeader(frame.size + 7))
                    out.write(frame)
                }
                codec.releaseOutputBuffer(index, false)
                if (info.flags and MediaCodec.BUFFER_FLAG_END_OF_STREAM != 0) return out.toByteArray().takeIf { it.isNotEmpty() }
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
