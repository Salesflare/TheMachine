package computer.themachine.app.wear

import android.graphics.Color
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * The little Machine (RobotFace): its mood follows the watch's to-dos, each mood has its own pose, and the always-on
 * version stays dark (thin gray lines, no color) so it is cheap on an always-on screen.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [34])
class RobotFaceTest {
    private val todo = WatchTodo(id = "a".repeat(16), title = "Reply to Sam", summary = "")
    private val context get() = org.robolectric.RuntimeEnvironment.getApplication()

    @Test
    fun theMoodFollowsWhatNeedsTheOwner() {
        assertEquals(RobotFace.Mood.ASLEEP, RobotFace.mood(WatchTodosState(signedIn = false)))
        assertEquals(RobotFace.Mood.ASLEEP, RobotFace.mood(WatchTodosState(count = 2, todos = listOf(todo))))
        assertEquals(RobotFace.Mood.HAPPY, RobotFace.mood(WatchTodosState(count = 0, updatedAt = "now")))
        assertEquals(RobotFace.Mood.CALM, RobotFace.mood(WatchTodosState(count = 3, todos = listOf(todo), updatedAt = "now")))
        assertEquals(RobotFace.Mood.BUSY, RobotFace.mood(WatchTodosState(count = 3, todos = listOf(todo), updatedAt = "now", preparing = 1)))
        assertEquals(4, RobotFace.Mood.values().map(RobotFace::pose).toSet().size)
        assertEquals(4, RobotFace.Mood.values().map(RobotFace::outline).toSet().size)
    }

    @Test
    fun whileWorkingTheTileMostlyKeepsItsUsualPose() {
        val poses = (0 until 300).map {
            RobotFace.tilePose(WatchTodosState(count = 3, todos = listOf(todo), updatedAt = "2026-12-07T13:%02d:%02d".format(it / 60, it % 60), preparing = 1))
        }
        val thinking = poses.count { it == RobotFace.Mood.BUSY }
        assertTrue("thinking in $thinking of 300", thinking in 60..140)
        assertEquals(setOf(RobotFace.Mood.BUSY, RobotFace.Mood.CALM), poses.toSet())
        assertEquals(RobotFace.Mood.HAPPY, RobotFace.tilePose(WatchTodosState(count = 0, updatedAt = "now")))
        assertEquals(RobotFace.Mood.ASLEEP, RobotFace.tilePose(WatchTodosState(signedIn = false)))
    }

    @Test
    fun thePictureIsThePoseAndAmbientIsDarkAndColorless() {
        for (mood in RobotFace.Mood.values()) {
            val awake = RobotFace.picture(context, mood, 3, 192)
            val shown = IntArray(192 * 192).also { awake.getPixels(it, 0, 192, 0, 0, 192, 192) }
            assertTrue("$mood: the pose is drawn", shown.count { Color.alpha(it) > 0 } * 100 / shown.size > 30)

            val bmp = RobotFace.ambient(context, mood, 3, 192)
            val px = IntArray(192 * 192).also { bmp.getPixels(it, 0, 192, 0, 0, 192, 192) }
            val lit = px.count { Color.red(it) + Color.green(it) + Color.blue(it) > 60 }
            assertTrue("$mood: ${lit * 100 / px.size}% lit", lit * 100 / px.size < 15)
            assertTrue("$mood: colored pixel", px.all { Math.abs(Color.red(it) - Color.green(it)) < 8 && Math.abs(Color.green(it) - Color.blue(it)) < 8 })
        }
        assertNotEquals(RobotFace.blink(RobotFace.Mood.CALM), null)
        assertEquals("99+", RobotFace.badgeText(120))
    }
}
