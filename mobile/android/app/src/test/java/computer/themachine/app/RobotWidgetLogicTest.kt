package computer.themachine.app

import java.io.File
import java.util.Calendar
import java.util.GregorianCalendar
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/** The robot widget: the pose of the one list at every moment, an honest number, and the same room on every side. */
class RobotWidgetLogicTest {
    private val now = 1_800_000_000_000L
    private fun look(told: RobotWidgetLogic.Told, hour: Int = 10) = RobotWidgetLogic.look(told, now, RobotWidgetLogic.Moment(2027, 3, 10, 69, 4, hour, 0))
    private fun told(count: Int, preparing: Int = 0, age: Long = 0, asks: Boolean = false) = RobotWidgetLogic.Told(true, count, preparing, now - age, asks)

    private val poses = listOf("../../..", "../..", "..", ".").map { File(it, "brand/robot-poses.json") }.first { it.exists() }.readText()
    private fun moment(at: Calendar) = RobotWidgetLogic.Moment(at.get(Calendar.YEAR), at.get(Calendar.MONTH) + 1, at.get(Calendar.DAY_OF_MONTH),
        at.get(Calendar.DAY_OF_YEAR), at.get(Calendar.DAY_OF_WEEK), at.get(Calendar.HOUR_OF_DAY), at.get(Calendar.MINUTE))

    @Test
    fun hisPoseIsTheListsAtEveryMoment() {
        val case = Regex("""\{"at": "(\d+)-(\d+)-(\d+)T(\d+):(\d+)", "everyday": "([\w-]+)", "working": "([\w-]+)", "hat": "([\w-]+)"\}""")
        val cases = case.findAll(poses).map { it.groupValues.drop(1) }.toList()
        assertEquals(poses.split("\"at\":").size - 1, cases.size)
        for (c in cases) {
            val (year, month, day, hour, minute) = c.take(5).map { it.toInt() }
            val at = moment(GregorianCalendar(year, month - 1, day, hour, minute))
            fun pose(told: RobotWidgetLogic.Told) = RobotWidgetLogic.look(told, now, at).pose
            assertEquals(c.toString(), c.drop(5), listOf(pose(told(3)), pose(told(3, preparing = 1)), pose(told(3).copy(hat = true))))
        }
    }

    @Test
    fun theHatIsOnWhateverHeDoesButAsleep() {
        val hat = setOf("party", "cake-hat")
        for (told in listOf(told(3), told(3, preparing = 1), told(0))) assertTrue(look(told.copy(hat = true)).pose in hat)
        assertEquals("sleepy", look(told(3, age = 120 * 60_000L).copy(hat = true)).pose)
    }

    @Test
    fun fromPoseToPoseAPictureAtATime() {
        val whole = RobotWidgetLogic.steps(listOf("a", "a3", "a2", "a1", "a0"), "calm", listOf("b0", "b1", "b2", "b3", "b"), 11)
        assertEquals(listOf("a", "a3", "a2", "a1", "a0", "calm", "b0", "b1", "b2", "b3", "b"), whole)
        val fromCalm = RobotWidgetLogic.steps(listOf("calm"), "calm", listOf("b0", "b1", "b2", "b3", "b"), 11)
        assertEquals(listOf("calm", "b0", "b1", "b2", "b3", "b"), fromCalm.distinct())
        assertEquals("calm" to "b", fromCalm.first() to fromCalm.last())
    }

    @Test
    fun anOldNumberNeverLooksFresh() {
        assertEquals(3, look(told(3, age = 119 * 60_000L)).count)
        assertEquals(RobotWidgetLogic.Look("sleepy", 0, RobotWidgetLogic.Words.NO_CONNECTION), look(told(3, age = 120 * 60_000L)))
        assertEquals(RobotWidgetLogic.Words.OPEN_APP, look(told(3, age = 120 * 60_000L, asks = true)).words)
        assertEquals("the phone's clock was set back", 0, look(told(3, age = -10 * 60_000L)).count)
        assertEquals(RobotWidgetLogic.Look("sleepy", 0, RobotWidgetLogic.Words.SIGN_IN), look(RobotWidgetLogic.Told(false, 3, 0, now)))
        assertEquals(RobotWidgetLogic.Look("sleepy", 0, RobotWidgetLogic.Words.NONE), look(RobotWidgetLogic.Told(true)))
    }

    @Test
    fun atNightAFreshNumberStays() {
        val night = look(told(3), hour = 2)
        assertEquals(3, night.count)
        assertTrue(night.pose != "sleepy")
        assertEquals(RobotWidgetLogic.Look("happy", 0, RobotWidgetLogic.Words.ALL_DONE), look(told(0)))
        assertEquals(RobotWidgetLogic.Look("typing", 3, RobotWidgetLogic.Words.WORKING), look(told(3, preparing = 1)))
        assertEquals(listOf("1", "99", "99+"), listOf(1, 99, 100).map(RobotWidgetLogic::number))
    }

    @Test
    fun theSameRoomOnEverySideInEverySize() {
        val calm = RobotWidgetLogic.Box(22f, 5f, 170f, 148f)
        val plant = RobotWidgetLogic.Box(22f, 5f, 197f, 148f)
        for (w in 40..400 step 15) for (h in 40..400 step 15) for (count in listOf(0, 3)) {
            val kind = RobotWidgetLogic.kind(w, h)
            val places = listOf(calm, plant).map { seen ->
                val at = RobotWidgetLogic.place(seen, count, kind, w.toFloat(), h.toFloat(), 6f, 1f)
                val r = at.badge + RobotWidgetLogic.OUTLINE
                val all = if (count > 0 && kind != RobotWidgetLogic.Kind.WIDE)
                    seen.with(RobotWidgetLogic.Box(138 - r, 19 - r, 138 + r, 19 + r)) else seen
                val left = at.x + all.left * at.scale; val right = w - (at.x + all.right * at.scale)
                val top = at.y + all.top * at.scale; val bottom = h - (at.y + all.bottom * at.scale)
                assertTrue("$w x $h $kind", minOf(left, right, top, bottom) >= if (kind == RobotWidgetLogic.Kind.SMALL) 1.49f else 5.99f)
                assertEquals(left, right, 0.01f)
                if (kind != RobotWidgetLogic.Kind.SMALL || h >= 130) assertEquals(top, bottom, 0.01f)
                at
            }
            if (kind == RobotWidgetLogic.Kind.SMALL && h < 130) assertEquals("his feet stay on one line in every pose", places[0].y + 145 * places[0].scale, places[1].y + 145 * places[1].scale, 0.01f)
            if (kind != RobotWidgetLogic.Kind.SMALL) assertTrue("only the plant makes him smaller, and not by much", places[1].scale / places[0].scale in 0.9f..1f)
        }
        val icon = RobotWidgetLogic.place(calm, 14, RobotWidgetLogic.Kind.SMALL, 67f, 97f, 3f, 1f)
        assertEquals("the number's circle, in dp", 17.3f, 2 * icon.badge * icon.scale, 0.2f)
        assertTrue("little larger than an icon", 148 * icon.scale in 60f..64f)
        assertEquals("his feet, level with the bottom of the icons", 70.8f, icon.y + 145 * icon.scale, 0.2f)
        assertEquals(listOf(RobotWidgetLogic.Kind.SMALL, RobotWidgetLogic.Kind.SQUARE, RobotWidgetLogic.Kind.WIDE),
            listOf(73 to 90, 160 to 190, 340 to 90).map { RobotWidgetLogic.kind(it.first, it.second) })
    }

    @Test
    fun everyPoseIsThereAndAsLargeAsTheOthers() {
        val all = Regex("""\n    "([\w-]+)": "[\w-]+",?(?=\n)""").findAll(poses.substringAfter("\"fallback\"").substringBefore("\"cases\"")).map { it.groupValues[1] }.toSet() + "calm"
        assertEquals(all, RobotWidgetPoses.ALL.keys)
        for ((name, pose) in RobotWidgetPoses.ALL) {
            val a = pose.picture; val b = pose.seen
            assertTrue("$name: all of him is in the picture", a.left <= b.left && a.top <= b.top && a.right >= b.right && a.bottom >= b.bottom)
            assertEquals("$name: a way in", if (name == "calm") 0 else 4, pose.way.size)
            assertEquals("$name: what floats there has a picture of its own", pose.loose == 0, pose.body == pose.still)
            val at = RobotWidgetLogic.place(b, 3, RobotWidgetLogic.Kind.SMALL, 67f, 97f, 3f, 1f)
            assertTrue("$name: as large as the others, little less at most: ${at.scale}", at.scale in .4f.. .43f)
        }
    }
}
