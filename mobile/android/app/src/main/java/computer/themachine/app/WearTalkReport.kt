package computer.themachine.app

import java.util.concurrent.atomic.AtomicBoolean

/**
 * A watch Talk's audio numbers, from the phone app itself to the Machine's log: every [EVERY_MS] while it runs, and the last
 * ones with its end. The hidden page used to send them, so a page that was paused, stopped or closed too early took them
 * along, and a Talk that went wrong was the one that left nothing. The page only hands over the Talk's ID and its own
 * numbers (j_) now, and the latest it gave count when it is gone. Numbers only: no audio, no words.
 *
 * [post] sends one action and gives the HTTP status, 0 when it didn't get there. [later] runs it off the audio's thread.
 */
class WearTalkReport(
    private val post: (action: String, args: Map<String, Any?>) -> Int,
    private val later: (() -> Unit) -> Unit,
    private val clockMs: () -> Long = { System.nanoTime() / 1_000_000L },
    private val pause: (Long) -> Unit = { Thread.sleep(it) },
) {
    private val busy = AtomicBoolean(false)
    private var id = ""
    private var page: Map<String, Any?> = emptyMap()
    private var phone: Map<String, Any?> = emptyMap()
    private var toldMs = clockMs()
    private var ended = false

    /** From the page: which Talk this is on the Machine, and its own numbers so far. */
    @Synchronized
    fun page(talkId: String, numbers: Map<String, Any?>) {
        if (!TALK_ID.matches(talkId)) return
        id = talkId
        if (numbers.isNotEmpty()) page = numbers.filter { (k, v) -> PAGE_KEY.matches(k) && v is Number }
    }

    /** The watch's (w_) and the phone's (p_) numbers so far. */
    fun numbers(latest: Map<String, Any?>) {
        val args = synchronized(this) {
            phone = latest
            if (id.isEmpty() || ended || clockMs() - toldMs < EVERY_MS || !busy.compareAndSet(false, true)) return
            toldMs = clockMs()
            args()
        }
        later {
            try {
                post("talk_alive", args)
            } finally {
                busy.set(false)
            }
        }
    }

    /** The Talk is over: ends it on the Machine with the last numbers. Blocks until that got there, or a few tries didn't. */
    fun end() {
        val args = synchronized(this) {
            if (id.isEmpty() || ended) return
            ended = true
            args()
        }
        for (attempt in 1..TRIES) {
            if (post("talk_end", args) != 0) return
            if (attempt < TRIES) pause(RETRY_MS)
        }
    }

    private fun args() = mapOf("id" to id, "audio" to phone + page)

    companion object {
        const val EVERY_MS = 15_000L
        const val TRIES = 3
        const val RETRY_MS = 1_000L
        private val TALK_ID = Regex("[A-Za-z0-9_-]{8,64}")
        private val PAGE_KEY = Regex("j_[a-z0-9_]{1,30}")
    }
}
