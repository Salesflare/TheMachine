package computer.themachine.app.wear

import org.junit.Assert.assertEquals
import org.junit.Test

/** The owner's words are there whenever they can look at their own watch, and only then. */
class WordsShownTest {
    private var now = 0L
    private val rule = WordsRule { now }
    private fun look(onScreen: Boolean = true, displayOn: Boolean = true, locked: Boolean = false) = rule.look(onScreen, displayOn, locked)

    @Test
    fun alwaysOnKeepsThemDim() {
        assertEquals("a sensor that never said a thing", WordsLook.FULL, look())
        assertEquals(WordsLook.DIM, look(displayOn = false))
        assertEquals(WordsLook.LOCKED, look(displayOn = false, locked = true))
        assertEquals(WordsLook.AWAY, look(onScreen = false))
    }

    @Test
    fun offTheWristHidesThemAndAFlickerDoesNot() {
        repeat(20) { // a loose band: off and on again, for a minute
            rule.wrist(on = false)
            now += 2_900
            assertEquals(WordsLook.FULL, look())
            rule.wrist(on = true)
            now += 100
        }
        rule.wrist(on = false)
        now += 2_000
        rule.wrist(on = false) // said again: still the same time off
        now += 2_000
        assertEquals(WordsLook.OFF_WRIST, look())
        assertEquals(WordsLook.OFF_WRIST, look(displayOn = false))
        rule.wrist(on = true)
        assertEquals("at once", WordsLook.FULL, look())
    }

    @Test
    fun theNumbersSayHowLongAndWhy() {
        val times = WordsTimes { now }
        now += 9_000
        times.startOver()
        times.now(WordsLook.FULL)
        now += 10_000
        times.now(WordsLook.DIM)
        now += 50_000
        times.now(WordsLook.OFF_WRIST)
        now += 3_000
        assertEquals(listOf(10, 50, 0, 3, 0), WordsLook.entries.map { times.secs(it) })
    }
}
