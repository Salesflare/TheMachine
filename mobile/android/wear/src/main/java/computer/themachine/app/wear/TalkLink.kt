package computer.themachine.app.wear

import java.util.concurrent.atomic.AtomicBoolean

/**
 * The watch's channel to the phone through one Talk: opened, opened again when it drops, and kept after End until the phone
 * has it. Free of Android classes, so the unit tests run it over a made-up channel ([Side] is the real one, WearTalkService).
 */
internal class TalkLink(
    private val running: AtomicBoolean,
    private val clockMs: () -> Long,
    private val sleep: (Long) -> Unit = { Thread.sleep(it) },
) {
    interface Side {
        /** Opens a channel; throws when the phone can't be reached. */
        fun open()

        /** The first words on it: this Talk's start, or that it goes on ([resuming]). */
        fun hello(resuming: Boolean)
        fun ping()

        /** Reads until the channel closes. */
        fun read()
        fun close()

        /** End for the phone, with the last numbers. False when it couldn't be written: the channel is gone. */
        fun writeEnd(): Boolean

        /** The channel dropped with no End pressed. True: keep trying. */
        fun dropped(): Boolean

        /** A moment before the next try. */
        fun again()
    }

    @Volatile
    private var side: Side? = null

    @Volatile
    private var endedMs = -1L

    @Volatile
    private var endWritten = false

    /** End was pressed: the channel stays until the phone has it. */
    val ending: Boolean get() = endedMs >= 0

    fun run(side: Side) {
        this.side = side
        var resuming = false
        while (running.get()) {
            try {
                side.open()
                if (ending && !resuming) return // ended before the phone heard of it: nothing to end there
                side.hello(resuming)
                if (ending) writeEnd() else side.ping()
                side.read()
            } catch (_: Exception) {
                // the channel couldn't open, or dropped
            } finally {
                side.close()
            }
            if (!running.get()) return
            if (ending) {
                // The phone closed its side: it has the End. Or the link was down when it was pressed: once more on a new one
                if (endWritten || clockMs() - endedMs > END_WAIT_MS) return
            } else if (!side.dropped()) {
                return
            }
            resuming = true
            side.again()
        }
    }

    /** End was pressed. False when it was already. */
    @Synchronized
    fun end(): Boolean {
        if (ending) return false
        endedMs = clockMs()
        return true
    }

    /**
     * Tells the phone, and waits until it has closed its side: at most [END_WAIT_MS], or until [hurry]. Closing the channel at
     * once threw away what still waited in it, the End with it: the Talk on the Machine then went on for 20 more seconds.
     */
    fun finishEnd(connected: Boolean, hurry: () -> Boolean = { false }) {
        if (connected) writeEnd()
        while (running.get() && !hurry() && clockMs() - endedMs < END_WAIT_MS) sleep(50)
        running.set(false)
    }

    private fun writeEnd() {
        if (side?.writeEnd() == true) endWritten = true
    }

    companion object {
        const val END_WAIT_MS = 4_000L
    }
}
