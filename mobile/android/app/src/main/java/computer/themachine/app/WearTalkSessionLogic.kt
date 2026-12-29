package computer.themachine.app

import computer.themachine.app.talk.TalkSender
import computer.themachine.app.talk.VoiceCodec
import java.io.InputStream
import java.io.OutputStream
import java.util.concurrent.ArrayBlockingQueue
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicBoolean
import java.util.concurrent.atomic.AtomicInteger

/**
 * Pure Kotlin coordinator for one full-duplex Talk live session between the paired Wear OS watch and the phone app's
 * TalkHost (WearTalkHost). Kept free of Android classes so JVM tests exercise audio streaming, control messages,
 * confirmation/Undo forwarding, mute, goodbye, disconnect cleanup, reconnects, and round-trip latency directly.
 *
 * A session outlives its channel: when the channel drops (Bluetooth hiccup, the watch's radio switching), the Talk on
 * the Machine keeps going and the watch opens a new channel for the same session ([resume]) within [resumeGraceMs].
 * Only after that does the session end, and with it the Machine's side (the host's close).
 *
 * Security & privacy invariants:
 * - Watch never receives Machine URLs, cookies, tokens, or OpenAI secrets.
 * - Audio frames are streamed in memory only and never written to disk.
 * - No user speech, titles, or transcripts are logged. The words the watch shows are kept in memory for a reconnect
 *   ([Words]) and go with the session.
 */
class WearTalkSessionLogic(
    private val signedIn: () -> Boolean,
    private val host: TalkHost,
    private val parseJson: (String) -> Map<String, Any?>,
    private val encodeJson: (Map<String, Any?>) -> String,
    private val clockMs: () -> Long = { System.nanoTime() / 1_000_000L },
    private val onFinished: () -> Unit = {},
    private val resumeGraceMs: Long = RESUME_GRACE_MS,
    /** Small sound for the link, or null where this phone can't make it. */
    private val voice: () -> VoiceCodec? = { null },
) {
    interface HostCallbacks {
        fun onAudio(pcm16: ByteArray)
        fun onStateJson(json: String)
        fun onClearAudio()

        /** Lines for the watch's Talk screen, each with its key and JSON, and what the voice is looking up ("": nothing). */
        fun onWords(items: List<Pair<String, String>>, doing: String) {}

        /** Typed words the voice didn't get: "aloud" (a question waits for a spoken yes) or "gone". */
        fun onTyped(how: String) {}

        /** A draft of this to-do waits for the owner's OK: the watch opens its page. */
        fun onScreen(todoId: String) {}
        fun onEnded(reason: String, message: String)
        fun onError(message: String)
    }

    interface TalkHost {
        /** [replace]: the owner chose "End it and start here" for a Talk open on another device. */
        fun start(main: Boolean, todoId: String, todoTitle: String, languages: List<String>, callbacks: HostCallbacks, replace: Boolean)
        fun sendAudio(pcm16: ByteArray)
        fun setMuted(muted: Boolean)
        fun undoSend()

        /** Said before [start]: the sound comes small, so the link keeps up and little needs to wait. */
        fun quickLink() {}

        /** Said before [start]: the watch shows both sides' words. */
        fun wantWords() {}

        /** Said before [start]: the watch can open a draft's page when asked to. */
        fun opensDrafts() {}

        /** What the owner typed on the watch, for the voice to answer. */
        fun typed(text: String) {}
        fun end()
        fun close()

        /** The latest audio summary (numbers only), handed on with the close for the Machine's log. */
        fun stats(json: String) {}
    }

    /** One channel's streams; [done] once the session no longer uses them (their owner may close the channel then). */
    private class Link(val input: InputStream, val output: OutputStream) {
        val done = CountDownLatch(1)
    }

    private val writeLock = Any()
    private val seqOut = AtomicInteger(0)
    private val closed = AtomicBoolean(false)
    private val handover = ArrayBlockingQueue<Link>(1)
    private val stats = WearTalkStats(clockMs)

    private fun handStats() {
        runCatching { host.stats(encodeJson(stats.summary())) }
    }

    @Volatile
    private var readerThread: Thread? = null

    @Volatile
    private var link: Link? = null

    @Volatile
    private var lastState: String? = null

    private val words = Words(parseJson, encodeJson)

    private val codec = lazy { voice() }

    /** What the watch said it knows: that packets are confirmed, and small sound. Null: a watch app from before this. */
    @Volatile
    private var watchReads: Boolean? = null

    private val sender = TalkSender(clockMs) { packet, small, ts, asks ->
        write { WearTalkProtocol.writeFrame(it, if (small) WearTalkProtocol.TYPE_AUDIO_SMALL else WearTalkProtocol.TYPE_AUDIO_PCM16, seqOut.getAndIncrement(), ts, packet, asks) }
    }

    /** Tells the watch what goes over this channel from now on. */
    private fun agree() {
        val small = watchReads ?: return
        val made = if (small) codec.value else null
        sendJson(mapOf("op" to "link", "small" to (made != null)))
        sender.start(made)
    }

    @Volatile
    var lastRttMs: Int = -1
        private set

    private fun nowTs(): Int = (clockMs() and 0x7FFFFFFFL).toInt()

    /** Writes on the current channel; a failed write means it is gone: the reader stops and waits for the watch. */
    private fun write(block: (OutputStream) -> Unit) {
        if (closed.get()) return
        synchronized(writeLock) {
            val current = link ?: return
            if (closed.get()) return
            runCatching { block(current.output) }.onFailure { runCatching { current.input.close() } }
        }
    }

    private fun sendJson(map: Map<String, Any?>) {
        val json = encodeJson(map)
        write { WearTalkProtocol.writeJsonFrame(it, seqOut.getAndIncrement(), nowTs(), json) }
    }

    private fun writeWords(frames: List<String>) {
        for (json in frames) write { WearTalkProtocol.writeJsonFrame(it, seqOut.getAndIncrement(), nowTs(), json) }
    }

    private fun finish() {
        closed.set(true)
        link?.let { runCatching { it.output.close() }; runCatching { it.input.close() } }
        readerThread?.interrupt()
    }

    private val callbacks = object : HostCallbacks {
        override fun onAudio(pcm16: ByteArray) {
            if (pcm16.isEmpty() || pcm16.size > WearTalkProtocol.MAX_AUDIO_PAYLOAD_BYTES) return
            val before = clockMs()
            sender.send(pcm16, nowTs())
            stats.cut(sender.cutMs)
            stats.down(clockMs() - before)
        }

        override fun onStateJson(json: String) {
            if (json.isEmpty()) return
            lastState = json // said again to a watch that comes back, so it leaves Reconnecting at once
            write { WearTalkProtocol.writeJsonFrame(it, seqOut.getAndIncrement(), nowTs(), json) }
        }

        override fun onWords(items: List<Pair<String, String>>, doing: String) {
            writeWords(words.add(items, doing))
        }

        override fun onTyped(how: String) {
            sendJson(mapOf("op" to "typed", "how" to how))
        }

        override fun onScreen(todoId: String) {
            if (WearTalkProtocol.TODO_ID.matches(todoId)) sendJson(mapOf("op" to "screen", "todo_id" to todoId))
        }

        override fun onClearAudio() {
            sender.clear()
            write { WearTalkProtocol.writeFrame(it, WearTalkProtocol.TYPE_CLEAR_AUDIO, seqOut.getAndIncrement(), nowTs()) }
        }

        override fun onEnded(reason: String, message: String) {
            sendJson(mapOf("op" to "ended", "reason" to reason, "message" to message))
            finish()
        }

        override fun onError(message: String) {
            sendJson(mapOf("op" to "error", "message" to message))
            finish()
        }
    }

    /**
     * Run the session from its first channel ([input] watch -> phone, [output] phone -> watch) until either side ends,
     * or the channel drops and no [resume] comes within [resumeGraceMs]. [first] is the start frame when the caller
     * read it already. Always cleans up [host] and invokes [onFinished].
     */
    fun run(input: InputStream, output: OutputStream, first: WearTalkProtocol.TalkFrame? = null) {
        readerThread = Thread.currentThread()
        var current = Link(input, output)
        link = current
        try {
            val start = first ?: WearTalkProtocol.readFrame(input) ?: return
            val startMsg = if (start.type == WearTalkProtocol.TYPE_CONTROL_JSON) {
                runCatching { parseJson(start.jsonText()) }.getOrDefault(emptyMap())
            } else {
                emptyMap()
            }
            if (startMsg["op"] != "start") {
                sendJson(mapOf("op" to "error", "message" to "Talk live couldn't start. Try again."))
                return
            }
            if (!signedIn()) {
                sendJson(mapOf("op" to "error", "message" to "Sign in on your phone first."))
                return
            }

            val main = startMsg["main"] != false
            val rawTodoId = (startMsg["todo_id"] as? String)?.trim().orEmpty()
            val todoId = if (!main && WearTalkProtocol.TODO_ID.matches(rawTodoId)) rawTodoId else ""
            if (!main && todoId.isEmpty()) {
                sendJson(mapOf("op" to "error", "message" to "Pick a to-do first."))
                return
            }
            val todoTitle = PushText.clip((startMsg["todo_title"] as? String).orEmpty(), 120)
            val languages = (startMsg["languages"] as? List<*>)
                ?.mapNotNull { (it as? String)?.trim()?.take(20) }
                ?.filter { it.isNotEmpty() }
                ?.take(8)
                .orEmpty()

            if (startMsg["words"] == true) host.wantWords()
            if (startMsg["screen"] == true) host.opensDrafts()
            words.grows = startMsg["grows"] == true
            if (startMsg["confirms"] == true) watchReads = startMsg["small"] == true
            agree()
            if (watchReads == true && codec.value != null) host.quickLink()
            host.start(main, todoId, todoTitle, languages, callbacks, startMsg["replace"] == true)

            while (!closed.get()) {
                val ended = pump(current.input)
                current.done.countDown()
                if (ended || closed.get()) break
                // The channel dropped: the Talk goes on while the watch comes back on a new one
                synchronized(writeLock) { link = null }
                sender.stop()
                val next = handover.poll(resumeGraceMs, TimeUnit.MILLISECONDS) ?: break
                Thread.interrupted() // an interrupt meant for the old channel's read
                current = next
                stats.reconnected()
                synchronized(writeLock) { link = next }
                if (closed.get()) break
                agree()
                lastState?.let { state -> write { WearTalkProtocol.writeJsonFrame(it, seqOut.getAndIncrement(), nowTs(), state) } }
                writeWords(words.all())
            }
        } catch (_: Exception) {
            // Channel closed, interrupted or malformed frame: clean up below without logging user data
        } finally {
            closed.set(true)
            synchronized(writeLock) { link = null }
            words.clear()
            sender.stop()
            if (codec.isInitialized()) runCatching { codec.value?.close() }
            current.done.countDown()
            handover.poll()?.done?.countDown()
            handStats()
            runCatching { host.close() }
            runCatching { output.close() }
            runCatching { input.close() }
            runCatching { onFinished() }
        }
    }

    /** Reads one channel until it ends: true when the session ends (the watch's End), false when the channel dropped. */
    private fun pump(input: InputStream): Boolean {
        try {
            while (!closed.get()) {
                val frame = WearTalkProtocol.readFrame(input) ?: return false
                when (frame.type) {
                    WearTalkProtocol.TYPE_AUDIO_PCM16, WearTalkProtocol.TYPE_AUDIO_SMALL -> {
                        if (frame.asks) write { WearTalkProtocol.writeFrame(it, WearTalkProtocol.TYPE_HERE, seqOut.getAndIncrement(), frame.timestampMs) }
                        val pcm = if (frame.type == WearTalkProtocol.TYPE_AUDIO_PCM16) frame.payload else codec.value?.decode(frame.payload) ?: ByteArray(0)
                        if (pcm.isNotEmpty()) {
                            stats.up()
                            host.sendAudio(pcm)
                        }
                    }
                    WearTalkProtocol.TYPE_HERE -> sender.confirmed(frame.timestampMs)
                    WearTalkProtocol.TYPE_CONTROL_JSON -> {
                        val msg = runCatching { parseJson(frame.jsonText()) }.getOrDefault(emptyMap())
                        when (msg["op"]) {
                            "stats" -> {
                                stats.watch(msg)
                                handStats()
                            }
                            "mute" -> host.setMuted(msg["muted"] == true)
                            "undo" -> host.undoSend()
                            "typed" -> (msg["text"] as? String)?.trim()?.take(TYPED_MOST)?.takeIf { it.isNotEmpty() }?.let { host.typed(it) }
                            "end" -> {
                                host.end()
                                return true
                            }
                        }
                    }
                    WearTalkProtocol.TYPE_PING -> {
                        write { WearTalkProtocol.writeFrame(it, WearTalkProtocol.TYPE_PONG, seqOut.getAndIncrement(), frame.timestampMs) }
                    }
                    WearTalkProtocol.TYPE_PONG -> {
                        lastRttMs = WearTalkProtocol.rttMs(frame.timestampMs, nowTs())
                    }
                }
            }
        } catch (e: IllegalArgumentException) {
            throw e // a malformed frame is no dropped channel
        } catch (_: Exception) {
            // the channel's stream closed or failed
        }
        return closed.get()
    }

    /**
     * The watch came back on a new channel for this session: the session reads and writes there from now on. Blocks
     * until the session is done with it (the caller closes that channel afterwards). False when the session is over.
     */
    fun resume(input: InputStream, output: OutputStream): Boolean {
        if (closed.get()) return false
        val next = Link(input, output)
        // The old channel may not have noticed yet that it's gone: stop its read so the session takes this one. Read
        // before the handover: after it the session may already have switched to the new one, which must stay open.
        val old = link
        if (!handover.offer(next)) return false
        old?.let { runCatching { it.input.close() } }
        while (!next.done.await(1, TimeUnit.SECONDS)) {
            if (closed.get() && handover.remove(next)) return false
        }
        return true
    }

    fun close() {
        if (closed.compareAndSet(false, true)) {
            handStats()
            runCatching { host.close() }
            readerThread?.interrupt()
        }
    }

    val isClosed: Boolean get() = closed.get()

    companion object {
        /** How long a dropped channel's Talk waits for the watch to come back (the watch tries for less than this). */
        const val RESUME_GRACE_MS = 20_000L

        /** The most letters of one typed line (the page cuts at the same). */
        const val TYPED_MOST = 300
    }

    /**
     * The last lines the watch shows, in memory, so one that comes back on a new channel gets them again. A line that grew goes
     * as what is new in it (at: the letters that stay, text: what follows them) to a watch that knows how ([grows]).
     */
    internal class Words(private val parse: (String) -> Map<String, Any?> = { emptyMap() }, private val encode: (Map<String, Any?>) -> String = { "" }) {
        @Volatile
        var grows = false
        private val said = HashMap<String, String>()
        private val kept = LinkedHashMap<String, String>()
        private var doing = ""

        /** The frames for what is new. */
        @Synchronized
        fun add(items: List<Pair<String, String>>, doing: String): List<String> {
            this.doing = if (DOING.matches(doing)) doing else ""
            for ((key, json) in items) kept[key] = json
            while (kept.size > KEEP) kept.keys.first().let { kept.remove(it); said.remove(it) }
            return frames(items.map { (key, json) -> if (grows) grown(key, json) else json })
        }

        private fun grown(key: String, json: String): String {
            val line = runCatching { parse(json) }.getOrNull() ?: return json
            val text = line["text"] as? String ?: return json
            val had = said.put(key, text).orEmpty()
            var same = text.commonPrefixWith(had).length
            if (same < had.length && same < SAME_LEAST) return json // another line in its place
            if (same > 0 && text[same - 1].isHighSurrogate()) same--
            return if (same < SAME_LEAST) json else encode(mapOf("k" to key, "at" to same, "text" to text.substring(same)))
        }

        @Synchronized
        fun all(): List<String> = if (kept.isEmpty() && doing.isEmpty()) emptyList() else frames(kept.values.toList())

        @Synchronized
        fun clear() {
            kept.clear()
            said.clear()
        }

        private fun frames(items: List<String>): List<String> {
            val out = mutableListOf<String>()
            var part = mutableListOf<String>()
            var size = 0
            for (json in items) {
                val bytes = json.toByteArray(Charsets.UTF_8).size + 1
                if (bytes > FRAME) continue
                if (size + bytes > FRAME) {
                    out.add(frame(part))
                    part = mutableListOf()
                    size = 0
                }
                part.add(json)
                size += bytes
            }
            out.add(frame(part))
            return out
        }

        private fun frame(items: List<String>) = "{\"op\":\"words\",\"doing\":\"$doing\",\"items\":[${items.joinToString(",")}]}"

        private companion object {
            const val KEEP = 40
            const val SAME_LEAST = 12
            const val FRAME = WearTalkProtocol.MAX_CONTROL_PAYLOAD_BYTES - 100
            val DOING = Regex("[a-z]{0,12}")
        }
    }
}

/**
 * The phone's one Talk session from the watch, by the watch's session ID (the channel's path): a channel that starts
 * with "resume" joins the session it names; one that starts with "start" replaces whatever was open (a new Talk on the
 * watch means the old one is gone there).
 */
class WearTalkSessions(
    private val create: () -> WearTalkSessionLogic,
    private val parseJson: (String) -> Map<String, Any?>,
    private val encodeJson: (Map<String, Any?>) -> String,
) {
    private var active: Pair<String, WearTalkSessionLogic>? = null

    @Synchronized
    fun busy(): Boolean = active?.second?.isClosed == false

    fun handle(sessionId: String, input: InputStream, output: OutputStream) {
        val first = WearTalkProtocol.readFrame(input) ?: return
        val op = if (first.type == WearTalkProtocol.TYPE_CONTROL_JSON) {
            runCatching { parseJson(first.jsonText())["op"] }.getOrNull()
        } else {
            null
        }
        if (op == "resume") {
            val session = synchronized(this) { active?.takeIf { it.first == sessionId }?.second }
            if (session == null || !session.resume(input, output)) {
                // Gone (ended, or the phone app restarted): the watch says the connection was lost
                val json = encodeJson(mapOf("op" to "error", "code" to "gone", "message" to "Talk live lost its connection. Start it again to go on."))
                runCatching { WearTalkProtocol.writeJsonFrame(output, 0, 0, json) }
            }
            return
        }
        val session = create()
        val old = synchronized(this) { active.also { active = sessionId to session } }
        old?.second?.close()
        try {
            session.run(input, output, first)
        } finally {
            synchronized(this) { if (active?.second === session) active = null }
        }
    }

    fun closeActive() {
        val old = synchronized(this) { active.also { active = null } }
        old?.second?.close()
    }
}
