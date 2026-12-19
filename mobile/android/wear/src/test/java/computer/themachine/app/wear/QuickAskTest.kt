package computer.themachine.app.wear

import java.time.Instant
import java.time.LocalDate
import java.util.Locale
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/** Instant answers on the watch (QuickAsk): the fixed asks, matched whole, answered from what the watch already has. */
class QuickAskTest {
    private val en = QuickAsk.Phrases(
        asks = mapOf(
            QuickAsk.Ask.LIST to listOf("What's on my list", "My to-dos"),
            QuickAsk.Ask.NEXT to listOf("What's next"),
            QuickAsk.Ask.URGENT to listOf("Anything urgent"),
            QuickAsk.Ask.MEETING to listOf("What's my next meeting"),
        ),
        add = listOf("Add %s to my list", "Remind me to %s"),
    )
    private val ja = QuickAsk.Phrases(asks = mapOf(QuickAsk.Ask.MEETING to listOf("次の会議は")), add = listOf("%sをリストに追加して"))

    private val todos = listOf(
        WatchTodo("a".repeat(16), "Reply to the landlord", "", due = "2026-12-06"),
        WatchTodo("b".repeat(16), "Book the dentist", ""),
        WatchTodo("c".repeat(16), "Send the invoice", "", due = "2026-12-07"),
        WatchTodo("d".repeat(16), "Plan the trip", "", due = "2026-12-09"),
    )
    private val today = LocalDate.parse("2026-12-07")
    private val now = Instant.parse("2026-12-07T14:30:00Z")
    private val state = WatchTodosState(
        count = 6,
        todos = todos,
        updatedAt = "2026-12-07T14:20:00+00:00",
        meetings = listOf(
            WatchMeeting("Standup", "2026-12-07T09:00:00+00:00", "2026-12-07T09:15:00+00:00"),
            WatchMeeting("Client call", "2026-12-07T16:00:00+00:00", "2026-12-07T16:30:00+00:00"),
        ),
    )

    private fun heard(said: String, phrases: QuickAsk.Phrases = en, locale: Locale = Locale.ENGLISH) = QuickAsk.heard(said, phrases, locale)

    @Test
    fun theFixedAsksMatchWholeWhateverTheCaseAndPunctuation() {
        assertEquals(QuickAsk.Heard.Asked(QuickAsk.Ask.NEXT), heard("What's next?"))
        assertEquals(QuickAsk.Heard.Asked(QuickAsk.Ask.NEXT), heard("whats next"))
        assertEquals(QuickAsk.Heard.Asked(QuickAsk.Ask.LIST), heard("WHAT'S ON MY LIST."))
        assertEquals(QuickAsk.Heard.Asked(QuickAsk.Ask.MEETING), heard("次の会議は？", ja, Locale.JAPANESE))
        // Only the whole of it: anything more is for Talk (or, from Add a to-do, the to-do itself)
        assertEquals(QuickAsk.Heard.Other, heard("What's next for the Berlin project"))
        assertEquals(QuickAsk.Heard.Other, heard("Is anything urgent from the bank"))
        assertEquals(QuickAsk.Heard.Other, heard(""))
    }

    @Test
    fun addToMyListTakesTheWordsInBetweenAsSaid() {
        assertEquals(QuickAsk.Heard.Add("buy oat milk"), heard("Add buy oat milk to my list"))
        assertEquals(QuickAsk.Heard.Add("Call Sam about the Q1 plan"), heard("remind me to Call Sam about the Q1 plan."))
        assertEquals(QuickAsk.Heard.Add("牛乳を買う"), heard("牛乳を買うをリストに追加して", ja, Locale.JAPANESE))
        assertEquals(QuickAsk.Heard.Other, heard("Add to my list"))
    }

    @Test
    fun answersComeFromTheWatchsOwnToDosAndMeetings() {
        assertEquals(QuickAsk.Answer.Todos(6, todos.take(3)), QuickAsk.answer(QuickAsk.Ask.LIST, state, now, today))
        assertEquals(QuickAsk.Answer.Next(todos[0]), QuickAsk.answer(QuickAsk.Ask.NEXT, state, now, today))
        // Overdue and due today, in For you's order; tomorrow's and undated ones aren't urgent
        assertEquals(QuickAsk.Answer.Urgent(listOf(todos[0], todos[2])), QuickAsk.answer(QuickAsk.Ask.URGENT, state, now, today))
        // The morning's standup is over: the client call is next
        val meeting = QuickAsk.answer(QuickAsk.Ask.MEETING, state, now, today) as QuickAsk.Answer.Meeting
        assertEquals("Client call", meeting.title)
        assertEquals(Instant.parse("2026-12-07T16:00:00Z"), meeting.start!!.toInstant())
        // A meeting going on now is the one
        val during = QuickAsk.answer(QuickAsk.Ask.MEETING, state, Instant.parse("2026-12-07T16:10:00Z"), today) as QuickAsk.Answer.Meeting
        assertEquals("Client call", during.title)
        val after = QuickAsk.answer(QuickAsk.Ask.MEETING, state, Instant.parse("2026-12-07T17:00:00Z"), today) as QuickAsk.Answer.Meeting
        assertNull(after.start)
    }

    @Test
    fun withNothingToAnswerFromTheAskGoesOn() {
        assertNull(QuickAsk.answer(QuickAsk.Ask.NEXT, WatchTodosState(), now, today)) // no to-dos from the phone yet
        assertNull(QuickAsk.answer(QuickAsk.Ask.LIST, state.copy(signedIn = false), now, today))
        assertNull(QuickAsk.answer(QuickAsk.Ask.MEETING, state.copy(meetings = null), now, today)) // an older Machine
        assertEquals(QuickAsk.Answer.Next(null), QuickAsk.answer(QuickAsk.Ask.NEXT, state.copy(count = 0, todos = emptyList()), now, today))
    }

    @Test
    fun answeringTakesWellUnderAMillisecond() {
        val many = state.copy(count = 100, todos = (0 until 100).map { WatchTodo("%016x".format(it), "To-do $it", "", due = "2026-12-0${it % 9 + 1}") })
        repeat(2_000) { QuickAsk.answer(QuickAsk.Ask.URGENT, many, now, today) } // warm up
        val runs = 1_000
        val start = System.nanoTime()
        repeat(runs) {
            val asked = heard("Anything urgent?") as QuickAsk.Heard.Asked
            QuickAsk.answer(asked.ask, many, now, today)
        }
        val each = (System.nanoTime() - start) / runs / 1_000.0
        println("quick ask: match + answer over 100 to-dos took $each µs each")
        assertTrue("took $each µs", each < 1_000.0)
    }
}
