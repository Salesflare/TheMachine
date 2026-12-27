package computer.themachine.app

import java.util.concurrent.CopyOnWriteArrayList
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class WearTalkReportTest {
    private var now = 0L
    private var status = 200
    private val posts = CopyOnWriteArrayList<Pair<String, Map<String, Any?>>>()
    private val waiting = ArrayList<() -> Unit>()
    private val report = WearTalkReport(
        post = { action, args -> posts.add(action to args); status },
        later = { waiting.add(it) },
        clockMs = { now },
        pause = { now += it },
    )

    private fun audio(i: Int) = posts[i].second["audio"] as Map<*, *>

    private fun send() {
        waiting.toList().also { waiting.clear() }.forEach { it() }
    }

    @Test
    fun theNumbersGoEvery15SecondsWithoutThePage() {
        now = 20_000
        report.numbers(mapOf("w_under" to 1))
        assertTrue("no Talk on the Machine yet", waiting.isEmpty())
        report.page("feedfeedfeedfeed", mapOf("j_rate" to 16000, "j_said" to "hello", "other" to 1))
        report.numbers(mapOf("w_under" to 2, "p_dn_pps" to 25))
        send()
        assertEquals("talk_alive", posts[0].first)
        assertEquals("feedfeedfeedfeed", posts[0].second["id"])
        assertEquals(mapOf("w_under" to 2, "p_dn_pps" to 25, "j_rate" to 16000), audio(0))
        // From here on the page says nothing any more
        now += 14_000
        report.numbers(mapOf("w_under" to 3))
        assertTrue(waiting.isEmpty())
        now += 1_000
        report.numbers(mapOf("w_under" to 4))
        now += 15_000
        report.numbers(mapOf("w_under" to 5))
        assertEquals("one at a time while the Machine is slow", 1, waiting.size)
        send()
        assertEquals(mapOf("w_under" to 4, "j_rate" to 16000), audio(1))
    }

    @Test
    fun theEndGoesOnceWithTheLastNumbersAndIsTriedAgainWithoutAConnection() {
        report.page("feedfeedfeedfeed", emptyMap())
        report.numbers(mapOf("w_under" to 7))
        status = 0
        report.end()
        assertEquals(WearTalkReport.TRIES, posts.size)
        assertTrue(posts.all { it.first == "talk_end" })
        assertEquals(mapOf("w_under" to 7), audio(0))
        report.end()
        now += 60_000
        report.numbers(mapOf("w_under" to 8))
        assertEquals(WearTalkReport.TRIES, posts.size)
        assertTrue(waiting.isEmpty())
    }

    @Test
    fun aTalkThatNeverStartedReportsNothing() {
        report.page("no id", mapOf("j_rate" to 1))
        report.end()
        assertTrue(posts.isEmpty())
    }
}
