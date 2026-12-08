package computer.themachine.app.wear

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Unit tests for WatchQueueLogic: offline queueing for Mark done / Snooze with the Machine they were made for,
 * optimistic to-do hiding, forbidden action rejection (never Send or Do it), and ordered flush on phone reconnect.
 */
class WatchQueueLogicTest {
    private class MemoryStorage : WatchQueueLogic.QueueStorage {
        var items: List<QueuedWatchAction> = emptyList()
        override fun load(): List<QueuedWatchAction> = items
        override fun save(items: List<QueuedWatchAction>) {
            this.items = items.toList()
        }
    }

    @Test
    fun rejectsForbiddenActionsAndQueuesMarkDoneAndSnoozeOptimistically() {
        val storage = MemoryStorage()
        val queue = WatchQueueLogic(storage) { 1000L }

        assertFalse(queue.enqueueDecide("wear-1234", "todo_a", "send"))
        assertFalse(queue.enqueueDecide("wear-1234", "todo_a", "prepare"))
        assertFalse(queue.enqueueDecide("wear-1234", "todo_a", "accept"))
        assertFalse(queue.enqueueDecide("bad-prefix", "todo_a", "done"))
        assertTrue(queue.pending().isEmpty())

        assertTrue(queue.enqueueDecide("wear-done1", "todo_a", "done"))
        assertTrue(queue.enqueueDecide("wear-snooze1", "todo_b", "snooze"))
        assertEquals(2, queue.pending().size)

        val raw = WatchTodosState(
            signedIn = true,
            count = 3,
            todos = listOf(
                WatchTodo("todo_a", "Reply to Sam", "Send answer"),
                WatchTodo("todo_b", "Pay invoice", "Due Friday"),
                WatchTodo("todo_c", "Review slides", "Check Q4 numbers"),
            ),
        )
        val visible = queue.applyOptimistic(raw)
        assertEquals(1, visible.count)
        assertEquals(listOf("todo_c"), visible.todos.map { it.id })
    }

    @Test
    fun flushesOldestFirstKeepsItemsUntilAckedAndStopsOnTransportFailure() {
        val storage = MemoryStorage()
        val queue = WatchQueueLogic(storage) { 2000L }
        assertTrue(queue.enqueueDecide("wear-1", "todo_a", "done", "0123456789abcdef"))
        assertTrue(queue.enqueueDecide("wear-2", "todo_b", "snooze", "0123456789abcdef"))
        assertTrue(queue.enqueueDecide("wear-3", "todo_c", "done", "0123456789abcdef"))

        val attempted = mutableListOf<String>()
        val sent = queue.flush { item ->
            attempted.add(item.id)
            item.id != "wear-2" // simulate phone dropping on 2nd item
        }
        assertEquals(1, sent)
        assertEquals(listOf("wear-1", "wear-2"), attempted)
        assertEquals(3, queue.pending().size) // sent is not done: each waits for the phone's ack

        queue.remove("wear-1")
        assertEquals(listOf("wear-2", "wear-3"), queue.pending().map { it.id })
    }

    @Test
    fun itemsQueuedBeforeTheWatchKnewItsMachineTakeTheFirstOneNamed() {
        val storage = MemoryStorage()
        val queue = WatchQueueLogic(storage) { 3000L }
        assertTrue(queue.enqueueDecide("wear-1", "todo_a", "done"))
        assertTrue(queue.enqueueDecide("wear-2", "todo_b", "done", "aaaaaaaaaaaaaaaa"))
        queue.bindUnpaired("not-a-pairing")
        assertEquals("", queue.pending().first().pairing)
        queue.bindUnpaired("bbbbbbbbbbbbbbbb")
        assertEquals(listOf("bbbbbbbbbbbbbbbb", "aaaaaaaaaaaaaaaa"), queue.pending().map { it.pairing })
    }

    @Test
    fun addsWaitOnTheWatchOnceUnderTheirOwnIdUntilThePhoneAnswers() {
        val storage = MemoryStorage()
        val queue = WatchQueueLogic(storage) { 1000L }

        assertFalse(queue.enqueueAdd("wear-add-1234", "   "))
        assertFalse(queue.enqueueAdd("wear-1234", "Call the plumber")) // not an add's id
        assertFalse(queue.enqueueAdd("wear-add-1234", "x".repeat(WatchProtocol.ADD_TEXT_MAX + 1)))
        assertTrue(queue.enqueueAdd("wear-add-1234", "  Call the plumber ", "aaaaaaaaaaaaaaaa"))
        assertTrue(queue.enqueueAdd("wear-add-1234", "Call the plumber", "aaaaaaaaaaaaaaaa")) // the same add: kept once
        assertEquals(listOf(QueuedWatchAction("wear-add-1234", WatchQueueLogic.KIND_ADD, text = "Call the plumber", createdAtMs = 1000L,
            pairing = "aaaaaaaaaaaaaaaa")), queue.pending())

        val raw = WatchTodosState(signedIn = true, count = 1, todos = listOf(WatchTodo("todo_a", "Reply to Sam", "")))
        assertEquals(raw, queue.applyOptimistic(raw)) // an add hides nothing

        assertEquals(0, queue.flush { false }) // phone away: it stays
        assertEquals(1, queue.flush { true })
        assertEquals(1, queue.pending().size) // only the phone's answer takes it off
        queue.remove("wear-add-1234")
        assertTrue(queue.pending().isEmpty())
    }
}
