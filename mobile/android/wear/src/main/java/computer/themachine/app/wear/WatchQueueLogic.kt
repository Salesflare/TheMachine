package computer.themachine.app.wear

/**
 * Pure Kotlin offline action queue for the watch.
 *
 * When the phone is away:
 * - Mark done / Snooze actions and spoken Talk messages are queued on the watch (up to MAX_ITEMS).
 * - Queued Mark done / Snooze actions are optimistically hidden from the visible to-do list and count right away.
 * - Forbidden actions (Send, Do it / prepare / accept) are never accepted or queued.
 * - When the phone reconnects, pending items flush oldest-first and drop once confirmed.
 */
class WatchQueueLogic(
    private val storage: QueueStorage,
    private val clock: () -> Long = { System.currentTimeMillis() },
) {
    interface QueueStorage {
        fun load(): List<QueuedWatchAction>
        fun save(items: List<QueuedWatchAction>)
    }

    @Synchronized
    fun pending(): List<QueuedWatchAction> = storage.load()

    @Synchronized
    fun enqueueDecide(decisionId: String, todoId: String, action: String): Boolean {
        if (action !in WatchProtocol.ALLOWED_ACTIONS) return false
        if (!WatchProtocol.TODO_ID.matches(todoId) || !decisionId.startsWith("wear-")) return false
        val current = storage.load().toMutableList()
        if (current.any { it.id == decisionId || (it.kind == KIND_DECIDE && it.todoId == todoId) }) {
            return true
        }
        current.add(
            QueuedWatchAction(
                id = decisionId,
                kind = KIND_DECIDE,
                todoId = todoId,
                action = action,
                createdAtMs = clock(),
            ),
        )
        trimAndSave(current)
        return true
    }

    @Synchronized
    fun enqueueTalk(requestId: String, text: String): Boolean {
        val clean = text.trim().take(WatchProtocol.TALK_MAX_CHARS)
        if (requestId.isBlank() || clean.isEmpty()) return false
        val current = storage.load().toMutableList()
        if (current.any { it.id == requestId }) return true
        current.add(
            QueuedWatchAction(
                id = requestId,
                kind = KIND_TALK,
                text = clean,
                createdAtMs = clock(),
            ),
        )
        trimAndSave(current)
        return true
    }

    @Synchronized
    fun remove(id: String) {
        val current = storage.load()
        val next = current.filterNot { it.id == id }
        if (next.size != current.size) storage.save(next)
    }

    /** Hide to-dos that the user already marked done or snoozed offline so the watch reflects their tap immediately. */
    @Synchronized
    fun applyOptimistic(state: WatchTodosState): WatchTodosState {
        val hiddenIds = storage.load()
            .asSequence()
            .filter { it.kind == KIND_DECIDE }
            .map { it.todoId }
            .toSet()
        if (hiddenIds.isEmpty()) return state
        val kept = state.todos.filterNot { it.id in hiddenIds }
        val removed = state.todos.size - kept.size
        return state.copy(
            count = (state.count - removed).coerceAtLeast(kept.size),
            todos = kept,
        )
    }

    /**
     * Flush queued actions through [sender] oldest-first. Stops on the first transport failure (phone away again) so
     * ordering is preserved; items sent successfully stay queued for decide only until ack or are removed on send
     * according to [removeOnSend].
     */
    @Synchronized
    fun flush(sender: (QueuedWatchAction) -> Boolean): Int {
        val items = storage.load()
        var sentCount = 0
        for (item in items) {
            if (!sender(item)) break
            sentCount++
        }
        return sentCount
    }

    private fun trimAndSave(items: MutableList<QueuedWatchAction>) {
        while (items.size > MAX_ITEMS) items.removeAt(0)
        storage.save(items)
    }

    companion object {
        const val KIND_DECIDE = "decide"
        const val KIND_TALK = "talk"
        const val MAX_ITEMS = 50
    }
}
