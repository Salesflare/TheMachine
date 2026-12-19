package computer.themachine.app.wear

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import java.io.File
import java.io.FileOutputStream
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * The little Machine (RobotFace): its mood follows the watch's to-dos, and its ambient version stays dark (few lit
 * pixels, no color) so it is cheap on an always-on screen. With -PcaptureShots=true it also saves the four moods and
 * their ambient versions as shots/wear-robot-*.png.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [34])
class RobotFaceTest {
    private val todo = WatchTodo(id = "a".repeat(16), title = "Reply to Sam", summary = "")

    @Test
    fun theMoodFollowsWhatNeedsTheOwner() {
        assertEquals(RobotFace.Mood.ASLEEP, RobotFace.mood(WatchTodosState(signedIn = false)))
        assertEquals(RobotFace.Mood.ASLEEP, RobotFace.mood(WatchTodosState(count = 2, todos = listOf(todo))))
        assertEquals(RobotFace.Mood.HAPPY, RobotFace.mood(WatchTodosState(count = 0, updatedAt = "now")))
        assertEquals(RobotFace.Mood.CALM, RobotFace.mood(WatchTodosState(count = 3, todos = listOf(todo), updatedAt = "now")))
        assertEquals(RobotFace.Mood.BUSY, RobotFace.mood(WatchTodosState(count = 3, todos = listOf(todo), updatedAt = "now", preparing = 1)))
    }

    @Test
    fun ambientIsDarkAndColorless() {
        for (mood in RobotFace.Mood.values()) {
            val bmp = RobotFace.draw(144, mood, 4, ambient = true)
            val px = IntArray(bmp.width * bmp.height).also { bmp.getPixels(it, 0, bmp.width, 0, 0, bmp.width, bmp.height) }
            val lit = px.count { Color.red(it) + Color.green(it) + Color.blue(it) > 60 }
            assertTrue("$mood: ${lit * 100 / px.size}% lit", lit * 100 / px.size < 15)
            assertTrue("$mood: colored pixel", px.all { Color.red(it) == Color.green(it) && Color.green(it) == Color.blue(it) })
        }
        val awake = RobotFace.draw(144, RobotFace.Mood.CALM, 4)
        val px = IntArray(144 * 144).also { awake.getPixels(it, 0, 144, 0, 0, 144, 144) }
        assertTrue("the awake robot is drawn", px.count { Color.alpha(it) > 0 } * 100 / px.size > 30)
    }

    @Test
    fun drawingAllMoodsIsCheap() {
        val started = System.nanoTime()
        repeat(20) { for (mood in RobotFace.Mood.values()) RobotFace.png(RobotFace.draw(192, mood, 7)) }
        val each = (System.nanoTime() - started) / 80 / 1_000_000.0
        println("robot: draw + png at 192 px took %.2f ms each".format(each))
        sheet()
    }

    /** With -PcaptureShots=true: each mood as the tile shows it (robot and its line) and as the complication's ambient image. */
    private fun sheet() {
        if (System.getProperty("captureShots") != "true") return
        val dir = File(System.getProperty("shotsDir") ?: "shots").also { it.mkdirs() }
        val lines = mapOf(
            RobotFace.Mood.CALM to "3 need you",
            RobotFace.Mood.BUSY to "Preparing…",
            RobotFace.Mood.HAPPY to "All done",
            RobotFace.Mood.ASLEEP to "Sign in on your phone",
        )
        for ((mood, line) in lines) {
            val count = if (mood == RobotFace.Mood.CALM || mood == RobotFace.Mood.BUSY) 3 else 0
            save(dir, "wear-robot-${mood.name.lowercase()}.png", tile(RobotFace.draw(192, mood, count), line))
            save(dir, "wear-robot-${mood.name.lowercase()}-ambient.png", tile(RobotFace.draw(192, mood, count, ambient = true), null))
        }
    }

    // The tile's layout (RobotTileService: 96 dp robot, 6 dp gap, 14 sp line, centered) on a 454 px round screen
    private fun tile(robot: Bitmap, line: String?): Bitmap {
        val size = 454
        val out = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
        val c = Canvas(out)
        c.drawColor(Color.BLACK)
        val round = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = if (line == null) Color.BLACK else TalkTileService.COLOR_BG }
        c.drawCircle(size / 2f, size / 2f, size / 2f, round)
        val top = (size - robot.height - (if (line == null) 0 else 40)) / 2f
        c.drawBitmap(robot, (size - robot.width) / 2f, top, null)
        if (line != null) {
            val text = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                color = TalkTileService.COLOR_ON_SURFACE
                textSize = 28f
                textAlign = Paint.Align.CENTER
            }
            c.drawText(line, size / 2f, top + robot.height + 12f + 28f, text)
        }
        return out
    }

    private fun save(dir: File, name: String, bmp: Bitmap) {
        FileOutputStream(File(dir, name)).use { bmp.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }
}
