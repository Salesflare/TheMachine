package computer.themachine.app.wear

import androidx.test.core.app.ApplicationProvider
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class RobotActorTest {
    private val looks = RobotSheets.looks(ApplicationProvider.getApplicationContext<android.content.Context>().resources)
    private fun actor() = RobotActor(looks, random = { 1f })

    /** What he shows from [from] on, each picture once in a row, looked at every [every] ms. */
    private fun RobotActor.watch(from: Long, ms: Long, every: Long = 10): List<Pair<String, Int>> =
        (from..from + ms step every).map { tick(it); drawn(it).to.let { p -> p.sheet to p.index } }.fold(emptyList()) { l, p -> if (l.lastOrNull() == p) l else l + p }

    @Test
    fun aChangeGoesThroughCalmOnePictureAtATime() {
        val a = actor()
        a.pose("speak", 0)
        assertEquals((0..2).map { "mood-speak" to it } + (3..5).map { "mood-speak" to it }, a.watch(0, 390))
        assertEquals("speak", a.at)
        a.pose("listen", 500)
        val way = a.watch(500, 800)
        val calm = way.indexOf("mood-ways" to 0)
        assertEquals(listOf(2, 1, 0).map { "mood-speak" to it }, way.subList(calm - 3, calm))
        assertEquals(listOf(0, 1, 2, 3).map { "robot-listen" to it }, way.subList(calm + 1, calm + 5))
    }

    @Test
    fun aTurnThatFlipsHalfwayNeverJumps() {
        val a = actor()
        a.pose("speak", 0)
        a.watch(0, 80)
        a.pose("listen", 90)
        assertEquals(listOf("mood-speak" to 1, "mood-speak" to 0, "mood-ways" to 0, "robot-listen" to 0), a.watch(90, 130))
    }

    @Test
    fun hisMouthIsClosedTheMomentTheyTalkOverHim() {
        val a = actor()
        a.pose("speak", 0)
        a.watch(0, 1_000)
        a.cut(1_001)
        a.tick(1_001)
        assertEquals("mood-speak" to 2, a.drawn(1_001).let { it.to.sheet to it.to.index })
        assertEquals("mood-ways" to 0, a.watch(1_001, 400).last())
    }

    @Test
    fun calmOnlyBlinksAndNothingIsDrawnInBetween() {
        val a = actor()
        a.tick(0)
        assertEquals(9_000L, a.next())
        assertFalse(a.moving(5_000))
        a.tick(9_000)
        assertTrue(a.moving(9_000))
        assertEquals(listOf(1, 2, 1, 0), listOf(9_010L, 9_060L, 9_130L, 9_200L).map { a.tick(it); a.drawn(it).to.lid })
        assertFalse(a.moving(9_200))
        assertEquals(18_000L, a.next())
    }

    @Test
    fun heLooksAndHisEyesAreBackBeforeHeLeaves() {
        val a = actor()
        a.look(0f to -1f, 0)
        (0L..300L step 10).forEach { a.tick(it) }
        assertEquals(-1f, a.drawn(300).to.y, 0.001f)
        a.pose("think", 310)
        val seen = (310L..900L step 10).map { a.tick(it); a.drawn(it).to }
        assertEquals(0f, seen.last { it.sheet == "mood-ways" && it.index == 0 }.y, 0.001f)
        assertEquals("work-think", seen.last().sheet)
    }

    @Test
    fun searchingGoesAlongTheLinesAndComparingLeftAndRight() {
        val a = actor()
        a.pose("search", 0)
        val xs = (0L..2_200L step 10).map { a.tick(it); a.drawn(it).to }.filter { it.sheet == "work-read" }.map { it.x }
        assertTrue(xs.min() < -0.85f && xs.max() > 0.85f)
        assertEquals("search", a.at)
        a.pose("read", 2_300) // the same way in: straight over
        assertTrue(a.watch(2_300, 600).all { it.first == "work-read" })
        a.pose("compare", 3_000)
        assertTrue((3_000L..5_600L step 10).map { a.tick(it); a.drawn(it).to }.filter { it.sheet == "work-think" }.map { it.x }.let { it.min() < -0.85f && it.max() > 0.85f })
    }

    @Test
    fun heWaitsWithAPoseUntilItsPicturesAreIn() {
        var there = false
        val a = RobotActor(looks, { there }, { 1f })
        a.pose("needs", 0)
        assertEquals(listOf("mood-ways" to 0), a.watch(0, 500))
        there = true
        a.pose("needs", 510)
        assertEquals("robot-needs" to 0, a.watch(510, 500).last())
        a.pose("a pose of later", 1_100)
        assertEquals("mood-ways" to 0, a.watch(1_100, 800).last())
    }

    @Test
    fun heJumpsIntoTheWrenchTheCheckAndTheThumb() {
        val a = actor()
        a.pose("done", 0)
        val seen = (0L..550L step 10).map { a.tick(it); it to a.drawn(it).own!! }
        assertEquals(listOf("calm", "done"), seen.map { it.second.pose }.distinct()) // one whole picture at a time
        val swap = seen.indexOfFirst { it.second.pose == "done" }
        assertTrue(seen[swap - 1].second.shut && seen[swap].second.shut) // behind closed eyes, with his body in the same place
        assertEquals(seen[swap - 1].second.turn, seen[swap].second.turn, 1f)
        assertTrue(seen.maxOf { it.second.up } >= looks.leap.up - 0.5f)
        a.tick(560)
        assertEquals("done", a.at)
        val still = RobotActor.still(looks, "done", null)
        assertEquals(still.own, a.drawn(561).own)
        assertFalse(a.moving(561))
        assertNull(a.next()) // nothing is drawn while he stands there
        a.pose("yes", 1_000) // straight from the one to the other
        assertEquals(setOf("done", "yes"), (1_000L..1_550L step 10).map { a.tick(it); a.drawn(it).own!!.pose }.toSet())
        a.tick(1_560)
        a.pose("read", 2_000) // and down to calm before the book
        assertEquals(listOf("mood-ways", "work-read"), (2_000L..3_000L step 10).map { a.tick(it); a.drawn(it) }.filter { it.own == null }.map { it.to.sheet }.distinct())
    }

    @Test
    fun aPoseAskedForDuringAJumpWaitsForItsEnd() {
        val a = actor()
        a.pose("on", 0)
        a.tick(100)
        a.pose("calm", 110)
        a.tick(300)
        assertEquals("on", a.drawn(300).own!!.pose)
        (300L..1_100L step 10).forEach { a.tick(it) }
        assertEquals("calm", a.at)
        assertNull(a.drawn(1_100).own)
    }

    @Test
    fun aTapIsABlinkAndASmallHop() {
        val a = actor()
        a.tick(0)
        a.tap(1_000)
        assertTrue(a.drawn(1_180).hop > 0.05f)
        assertEquals(0f, a.drawn(1_400).hop, 0f)
    }

    @Test
    fun thePoseIsWhatGoesOn() {
        fun live(muted: Boolean = false, heard: Boolean = false, reconnecting: Boolean = false, asks: Boolean = false) =
            LiveTalkUiState.Live(main = true, muted = muted, heard = heard, reconnecting = reconnecting, askingConfirm = asks)
        assertEquals("calm", RobotPose.talk(live(), false, ""))
        assertEquals("listen", RobotPose.talk(live(heard = true), false, "calendar"))
        assertEquals("speak", RobotPose.talk(live(heard = true), true, ""))
        assertEquals("needs", RobotPose.talk(live(asks = true), false, "messages"))
        assertEquals("yes", RobotPose.talk(live(), false, "messages", "yes"))
        assertEquals(listOf("read", "search", "read", "think", "think", "type", "on", "think"), listOf("calendar", "messages", "todos", "ask", "look", "write", "make", "later").map { RobotPose.talk(live(), false, it) })
        assertEquals("calm", RobotPose.talk(live(muted = true, heard = true), false, ""))
        assertEquals("calm", RobotPose.talk(live(reconnecting = true), true, ""))
        assertEquals("calm", RobotPose.talk(null, true, ""))
        assertEquals("yes", RobotPose.moment(TalkUndoKind.UNDO, null)?.first)
        assertEquals("done", RobotPose.moment(TalkUndoKind.SENT, null)?.first)
        assertEquals("on", RobotPose.moment(null, "do_it")?.first)
        assertNull(RobotPose.moment(TalkUndoKind.FAILED, null))
        assertNull(RobotPose.moment(null, "read"))
    }
}
