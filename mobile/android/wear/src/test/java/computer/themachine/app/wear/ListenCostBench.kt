package computer.themachine.app.wear

import java.lang.management.ManagementFactory
import kotlin.math.PI
import kotlin.math.sin
import kotlin.random.Random
import org.junit.Test

/** Not a check: the gate's CPU per minute of audio, run by hand with LISTEN_BENCH=<file to write the numbers to>. */
class ListenCostBench {
    private val random = Random(7)

    private fun frame(noiseDb: Double, voiceDb: Double?, t: Int): ByteArray {
        val out = ByteArray(ListenGate.FRAME_BYTES)
        val noise = 32768 * Math.pow(10.0, noiseDb / 20) * 1.7
        val tone = voiceDb?.let { 32768 * Math.pow(10.0, it / 20) * 1.41 } ?: 0.0
        for (i in 0 until out.size / 2) {
            val n = (random.nextDouble() * 2 - 1) * noise + tone * sin(2 * PI * 140 * (t * 320 + i) / 16_000.0)
            val s = n.toInt().coerceIn(-32768, 32767)
            out[2 * i] = (s and 0xff).toByte()
            out[2 * i + 1] = (s shr 8).toByte()
        }
        return out
    }

    /** One minute as one byte stream: quiet, loud bursts, or speech. */
    private fun minute(kind: String): ByteArray {
        val frames = 60_000 / ListenGate.FRAME_MS
        val out = ByteArray(frames * ListenGate.FRAME_BYTES)
        for (t in 0 until frames) {
            val ms = t * ListenGate.FRAME_MS
            val on = ms % 300 < 200 && ms % 2000 < 1600
            val f = when (kind) {
                "quiet" -> frame(-70.0, null, t)
                "bursts" -> frame(if (on) -25.0 else -70.0, null, t)
                else -> frame(-70.0, if (on) -30.0 else null, t)
            }
            System.arraycopy(f, 0, out, t * f.size, f.size)
        }
        return out
    }

    private fun cpuMs(block: () -> Unit): Double {
        val bean = ManagementFactory.getThreadMXBean()
        val start = bean.currentThreadCpuTime
        block()
        return (bean.currentThreadCpuTime - start) / 1e6
    }

    @Test
    fun gateCpuPerMinute() {
        val file = System.getenv("LISTEN_BENCH") ?: return
        val lines = mutableListOf<String>()
        for (kind in listOf("quiet", "bursts", "speech")) {
            val audio = minute(kind)
            val minutes = 30
            repeat(3) { run(audio, 5) } // warm up the JIT
            val ms = cpuMs { run(audio, minutes) }
            lines += "gate $kind: %.1f ms CPU per minute of audio".format(ms / minutes)
        }
        java.io.File(file).appendText(lines.joinToString("\n", postfix = "\n")) // ListenDutyTest adds its own lines
    }

    /** As ListenService reads: [BENCH_READ] bytes at a time, each frame fed to the gate. */
    private fun run(audio: ByteArray, minutes: Int) {
        val gate = ListenGate()
        var sink = 0
        repeat(minutes) {
            var off = 0
            while (off < audio.size) {
                val frame = audio.copyOfRange(off, off + ListenGate.FRAME_BYTES)
                sink += gate.feed(frame).size
                off += ListenGate.FRAME_BYTES
            }
        }
        if (sink < 0) println(sink)
    }
    /** What the gate keeps of real or synthesized audio: LISTEN_AUDIO=<dir of 16 kHz mono s16le .raw files>. */
    @Test
    fun keptPerMinute() {
        val dir = System.getenv("LISTEN_AUDIO") ?: return
        val out = StringBuilder()
        for (f in java.io.File(dir).listFiles().orEmpty().filter { it.name.endsWith(".raw") }.sortedBy { it.name }) {
            val audio = f.readBytes()
            val gate = ListenGate()
            var kept = 0
            var pieces = 0
            var keptPieces = 0
            val rounds = 3 // the same minute three times over: the gate's floor has settled after the first
            repeat(rounds) {
                var off = 0
                while (off + ListenGate.FRAME_BYTES <= audio.size) {
                    for (e in gate.feed(audio.copyOfRange(off, off + ListenGate.FRAME_BYTES))) {
                        when (e) {
                            is ListenGate.Event.Audio -> kept++
                            ListenGate.Event.Start -> pieces++
                            is ListenGate.Event.End -> if (e.keep) keptPieces++
                        }
                    }
                    off += ListenGate.FRAME_BYTES
                }
            }
            for (e in gate.flush()) if (e is ListenGate.Event.End && e.keep) keptPieces++
            val seconds = audio.size / 32_000.0 * rounds
            out.append("%-16s kept %5.1f s per minute, pieces %d, kept %d\n".format(f.name, kept * 0.02 * 60 / seconds, pieces, keptPieces))
        }
        java.io.File(dir, "kept.txt").writeText(out.toString())
    }
}
