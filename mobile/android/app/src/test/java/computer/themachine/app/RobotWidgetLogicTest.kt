package computer.themachine.app

import java.io.File
import java.util.Calendar
import java.util.GregorianCalendar
import javax.xml.parsers.DocumentBuilderFactory
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.w3c.dom.Element

/** The robot widget: the watch face's pose at every moment, an honest number, and the same room on every side. */
class RobotWidgetLogicTest {
    private val now = 1_800_000_000_000L
    private fun look(told: RobotWidgetLogic.Told, hour: Int = 10) = RobotWidgetLogic.look(told, now, 3, 10, hour, 0, 4)
    private fun told(count: Int, preparing: Int = 0, age: Long = 0, asks: Boolean = false) = RobotWidgetLogic.Told(true, count, preparing, now - age, asks)

    /** The face's own rules: {pose: the still it draws}, by the expressions of watchface.xml, in their order, with the last for none. */
    private fun face(group: String): (Map<String, Double>) -> String {
        val file = listOf("../watchface", "watchface").map { File(it, "src/main/res/raw/watchface.xml") }.first { it.exists() }
        val doc = DocumentBuilderFactory.newInstance().newDocumentBuilder().parse(file)
        fun all(e: Element, tag: String) = e.getElementsByTagName(tag).let { l -> (0 until l.length).map { l.item(it) as Element } }
        val node = all(doc.documentElement, "Group").first { it.getAttribute("name") == group }
        val rules = all(node, "Expression").associate { it.getAttribute("name") to Rule(it.textContent) }
        val still = { e: Element -> all(e, "Image").first().getAttribute("resource").removePrefix("robot_rest_") }
        val cases = all(node, "Compare").map { rules.getValue(it.getAttribute("expression")) to still(it) }
        val other = still(all(node, "Default").first())
        return { at -> cases.filter { it.first.of(at) != 0.0 }.also { assertTrue(it.size < 2) }.firstOrNull()?.second ?: other }
    }

    /** One expression of the face: numbers, [SOURCES], floor() and the usual signs. */
    private class Rule(text: String) {
        private val parts = Regex("""\[\w+]|floor|\d+|&&|\|\||[=<>]=|[-+*/%<>?:()]""").findAll(text).map { it.value }.toList()
        private var i = 0
        private lateinit var at: Map<String, Double>
        fun of(at: Map<String, Double>): Double { this.at = at; i = 0; return choice().also { check(i == parts.size) } }
        private fun eat(p: String) = (parts.getOrNull(i) == p).also { if (it) i++ }
        private fun choice(): Double {
            val yes = level(0)
            if (!eat("?")) return yes
            val a = choice(); check(eat(":")); val b = choice()
            return if (yes != 0.0) a else b
        }
        private fun level(n: Int): Double {
            if (n == SIGNS.size) return one()
            var a = level(n + 1)
            while (parts.getOrNull(i) in SIGNS[n]) { val sign = parts[i++]; val b = level(n + 1); a = count(sign, a, b) }
            return a
        }
        private fun count(sign: String, a: Double, b: Double): Double {
            fun yes(v: Boolean) = if (v) 1.0 else 0.0
            return when (sign) {
                "||" -> yes(a != 0.0 || b != 0.0); "&&" -> yes(a != 0.0 && b != 0.0); "==" -> yes(a == b)
                "<=" -> yes(a <= b); ">=" -> yes(a >= b); "<" -> yes(a < b); ">" -> yes(a > b)
                "+" -> a + b; "-" -> a - b; "*" -> a * b; "/" -> a / b; else -> a % b
            }
        }
        private fun one(): Double {
            val p = parts[i++]
            return when {
                p == "floor" -> kotlin.math.floor(one())
                p == "(" -> choice().also { check(eat(")")) }
                p.startsWith("[") -> at.getValue(p)
                else -> p.toDouble()
            }
        }
        private companion object { val SIGNS = listOf(listOf("||"), listOf("&&"), listOf("=="), listOf("<=", ">=", "<", ">"), listOf("+", "-"), listOf("*", "/", "%")) }
    }

    @Test
    fun hisPoseIsTheWatchFacesAtEveryMoment() {
        val face = face("lit_no_data")
        val busy = face("needs_you_working")
        val seen = mutableSetOf<String>()
        val day = GregorianCalendar(2026, Calendar.DECEMBER, 15)
        repeat(24) { // over Christmas and New Year, with weekends and ordinary days
            val (month, date, weekday) = Triple(day.get(Calendar.MONTH) + 1, day.get(Calendar.DAY_OF_MONTH), day.get(Calendar.DAY_OF_WEEK))
            for (hour in 0..23) for (minute in 0..59 step 3) {
                val at = mapOf("[MONTH]" to month, "[DAY]" to date, "[HOUR_0_23]" to hour, "[MINUTE]" to minute, "[DAY_OF_WEEK]" to weekday).mapValues { it.value.toDouble() }
                val pose = RobotWidgetLogic.pose(month, date, hour, minute, weekday)
                assertEquals("$month-$date $hour:$minute", face(at), pose)
                assertEquals("$hour:$minute", busy(at), RobotWidgetLogic.working(hour, minute))
                seen += pose
            }
            day.add(Calendar.DAY_OF_MONTH, 1)
        }
        assertEquals(setOf("calm", "coffee", "wiggle", "read", "music", "plant", "santa", "butterfly", "party"), seen)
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
    fun everyPoseMovesButAsleep() {
        val calendar = mutableSetOf("happy")
        for (month in 1..12) for (day in 1..28) for (hour in 0..23) for (minute in 0..59 step 3) calendar += RobotWidgetLogic.pose(month, day, hour, minute, day % 7 + 1)
        for (hour in 0..23) for (minute in 0..59 step 3) calendar += RobotWidgetLogic.working(hour, minute)
        assertEquals(calendar + "party", RobotWidgetMoves.ALL.keys)
        assertEquals("calm", RobotWidgetLogic.pose("plant", RobotWidgetLogic.Kind.SMALL))
        assertEquals("plant", RobotWidgetLogic.pose("plant", RobotWidgetLogic.Kind.SQUARE))
        for ((pose, move) in RobotWidgetMoves.ALL) {
            val a = move.picture; val b = move.seen
            assertTrue("$pose: all of him is in the picture", a.left <= b.left && a.top <= b.top && a.right >= b.right && a.bottom >= b.bottom)
            val at = RobotWidgetLogic.place(b, 3, RobotWidgetLogic.Kind.SMALL, 67f, 97f, 3f, 1f)
            if (RobotWidgetLogic.pose(pose, RobotWidgetLogic.Kind.SMALL) == pose) assertTrue("$pose: as large as the others, little less at most: ${at.scale}", at.scale in .4f.. .43f)
        }
    }
}
