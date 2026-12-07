package computer.themachine.app

import java.io.InputStream
import java.io.OutputStream
import java.util.concurrent.atomic.AtomicBoolean
import java.util.concurrent.atomic.AtomicInteger

/**
 * Pure Kotlin coordinator for one full-duplex Talk live session between the paired Wear OS watch and the phone app's
 * TalkHost (WearTalkHost). Kept free of Android classes so JVM tests exercise audio streaming, control messages,
 * confirmation/Undo forwarding, mute, goodbye, disconnect cleanup, and round-trip latency directly.
 *
 * Security & privacy invariants:
 * - Watch never receives Machine URLs, cookies, tokens, or OpenAI secrets.
 * - Audio frames are streamed in memory only and never written to disk.
 * - No user speech, titles, or transcripts are logged.
 */
class WearTalkSessionLogic(
    private val signedIn: () -> Boolean,
    private val host: TalkHost,
    private val parseJson: (String) -> Map<String, Any?>,
    private val encodeJson: (Map<String, Any?>) -> String,
    private val clockMs: () -> Long = { System.nanoTime() / 1_000_000L },
    private val onFinished: () -> Unit = {},
) {
    interface HostCallbacks {
        fun onAudio(pcm16: ByteArray)
        fun onStateJson(json: String)
        fun onClearAudio()
        fun onEnded(reason: String, message: String)
        fun onError(message: String)
    }

    interface TalkHost {
        fun start(main: Boolean, todoId: String, todoTitle: String, languages: List<String>, callbacks: HostCallbacks)
        fun sendAudio(pcm16: ByteArray)
        fun setMuted(muted: Boolean)
        fun undoSend()
        fun end()
        fun close()
    }

    private val writeLock = Any()
    private val seqOut = AtomicInteger(0)
    private val closed = AtomicBoolean(false)

    @Volatile
    private var readerThread: Thread? = null

    @Volatile
    var lastRttMs: Int = -1
        private set

    /**
     * Run the full-duplex session over [input] (watch -> phone) and [output] (phone -> watch) until either side ends
     * or the channel closes. Always cleans up [host] and invokes [onFinished].
     */
    fun run(input: InputStream, output: OutputStream) {
        readerThread = Thread.currentThread()
        fun nowTs(): Int = (clockMs() and 0x7FFFFFFFL).toInt()

        fun safeWrite(block: () -> Unit) {
            if (closed.get()) return
            synchronized(writeLock) {
                if (closed.get()) return
                runCatching(block)
            }
        }

        fun sendError(message: String) {
            val json = encodeJson(mapOf("op" to "error", "message" to message))
            safeWrite { WearTalkProtocol.writeJsonFrame(output, seqOut.getAndIncrement(), nowTs(), json) }
        }

        fun sendEnded(reason: String, message: String) {
            val json = encodeJson(mapOf("op" to "ended", "reason" to reason, "message" to message))
            safeWrite { WearTalkProtocol.writeJsonFrame(output, seqOut.getAndIncrement(), nowTs(), json) }
        }

        val callbacks = object : HostCallbacks {
            override fun onAudio(pcm16: ByteArray) {
                if (pcm16.isEmpty() || pcm16.size > WearTalkProtocol.MAX_AUDIO_PAYLOAD_BYTES) return
                safeWrite {
                    WearTalkProtocol.writeFrame(output, WearTalkProtocol.TYPE_AUDIO_PCM16, seqOut.getAndIncrement(), nowTs(), pcm16)
                }
            }

            override fun onStateJson(json: String) {
                if (json.isEmpty()) return
                safeWrite {
                    WearTalkProtocol.writeJsonFrame(output, seqOut.getAndIncrement(), nowTs(), json)
                }
            }

            override fun onClearAudio() {
                safeWrite {
                    WearTalkProtocol.writeFrame(output, WearTalkProtocol.TYPE_CLEAR_AUDIO, seqOut.getAndIncrement(), nowTs())
                }
            }

            override fun onEnded(reason: String, message: String) {
                sendEnded(reason, message)
                closed.set(true)
                runCatching { output.close() }
                runCatching { input.close() }
                readerThread?.interrupt()
            }

            override fun onError(message: String) {
                sendError(message)
                closed.set(true)
                runCatching { output.close() }
                runCatching { input.close() }
                readerThread?.interrupt()
            }
        }

        try {
            val first = WearTalkProtocol.readFrame(input) ?: return
            if (first.type != WearTalkProtocol.TYPE_CONTROL_JSON) {
                sendError("Talk live couldn't start. Try again.")
                return
            }
            val startMsg = runCatching { parseJson(first.jsonText()) }.getOrDefault(emptyMap())
            if (startMsg["op"] != "start") {
                sendError("Talk live couldn't start. Try again.")
                return
            }
            if (!signedIn()) {
                sendError("Sign in on your phone first.")
                return
            }

            val main = startMsg["main"] != false
            val rawTodoId = (startMsg["todo_id"] as? String)?.trim().orEmpty()
            val todoId = if (!main && WearTalkProtocol.TODO_ID.matches(rawTodoId)) rawTodoId else ""
            if (!main && todoId.isEmpty()) {
                sendError("Pick a to-do first.")
                return
            }
            val todoTitle = PushText.clip((startMsg["todo_title"] as? String).orEmpty(), 120)
            val languages = (startMsg["languages"] as? List<*>)
                ?.mapNotNull { (it as? String)?.trim()?.take(20) }
                ?.filter { it.isNotEmpty() }
                ?.take(8)
                .orEmpty()

            host.start(main, todoId, todoTitle, languages, callbacks)

            while (!closed.get()) {
                val frame = WearTalkProtocol.readFrame(input) ?: break
                when (frame.type) {
                    WearTalkProtocol.TYPE_AUDIO_PCM16 -> {
                        if (frame.payload.isNotEmpty()) host.sendAudio(frame.payload)
                    }
                    WearTalkProtocol.TYPE_CONTROL_JSON -> {
                        val msg = runCatching { parseJson(frame.jsonText()) }.getOrDefault(emptyMap())
                        when (msg["op"]) {
                            "mute" -> host.setMuted(msg["muted"] == true)
                            "undo" -> host.undoSend()
                            "end" -> {
                                host.end()
                                break
                            }
                        }
                    }
                    WearTalkProtocol.TYPE_PING -> {
                        safeWrite {
                            WearTalkProtocol.writeFrame(output, WearTalkProtocol.TYPE_PONG, seqOut.getAndIncrement(), frame.timestampMs)
                        }
                    }
                    WearTalkProtocol.TYPE_PONG -> {
                        lastRttMs = WearTalkProtocol.rttMs(frame.timestampMs, nowTs())
                    }
                }
            }
        } catch (_: Exception) {
            // Channel closed or malformed frame: clean up below without logging user data
        } finally {
            closed.set(true)
            runCatching { host.close() }
            runCatching { output.close() }
            runCatching { input.close() }
            runCatching { onFinished() }
        }
    }

    fun close() {
        if (closed.compareAndSet(false, true)) {
            runCatching { host.close() }
            readerThread?.interrupt()
        }
    }
}
