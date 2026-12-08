package computer.themachine.app.wear

/**
 * Pure Kotlin offline action queue for the watch.
 *
 * - Add a to-do (spoken words) is queued the same way, under its own wear-add- id, so the phone and the Machine take
 *   it once however often it is sent.
 * - Mark done / Snooze are queued on the watch (up to MAX_ITEMS) under one decision id, with the pairing (the Machine
 *   the phone was signed in to) they were made for.
 * - Queued Mark done / Snooze actions are optimistically hidden from the visible to-do list and count right away.
 * - Forbidden actions (Send, Do it / prepare / accept) are never accepted or queued.
 * - Each flush sends every pending item, oldest first, with its own id; an item leaves only when the phone acks it as
 *   done, refused, or made for another Machine. A failure to get through keeps it for the next flush (phone back, app
 *   opened), and the Machine takes the same decision id only once.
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
    fun enqueueDecide(decisionId: String, todoId: String, action: String, pairing: String = ""): Boolean {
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
                pairing = pairing,
            ),
        )
        trimAndSave(current)
        return true
    }

    @Synchronized
    fun enqueueAdd(addId: String, text: String, pairing: String = ""): Boolean {
        val words = text.trim()
        if (!addId.startsWith("wear-add-") || words.isEmpty() || words.length > WatchProtocol.ADD_TEXT_MAX) return false
        val current = storage.load().toMutableList()
        if (current.any { it.id == addId }) return true
        current.add(QueuedWatchAction(id = addId, kind = KIND_ADD, text = words, createdAtMs = clock(), pairing = pairing))
        trimAndSave(current)
        return true
    }

    @Synchronized
    fun remove(id: String): QueuedWatchAction? {
        val current = storage.load()
        val gone = current.firstOrNull { it.id == id } ?: return null
        storage.save(current.filterNot { it.id == id })
        return gone
    }

    /** Items queued before the watch knew any pairing belong to the first one the phone names. */
    @Synchronized
    fun bindUnpaired(pairing: String) {
        if (!WatchProtocol.PAIRING.matches(pairing)) return
        val current = storage.load()
        if (current.none { it.pairing.isEmpty() }) return
        storage.save(current.map { if (it.pairing.isEmpty()) it.copy(pairing = pairing) else it })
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
     * Send queued actions through [sender] oldest-first. Stops on the first transport failure (phone away again).
     * Items stay queued until the phone's ack removes them ([remove]).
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
        const val KIND_ADD = "add"
        val KINDS = setOf(KIND_DECIDE, KIND_ADD)
        const val MAX_ITEMS = 50
    }
}
