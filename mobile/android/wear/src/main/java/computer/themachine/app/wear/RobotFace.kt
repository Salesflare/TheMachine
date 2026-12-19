package computer.themachine.app.wear

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.Typeface
import java.io.ByteArrayOutputStream

/**
 * The little Machine on the wrist: our robot (the desktop app's, a small sage screen on feet) drawn for the robot tile
 * and complication, with an LED face that says how things are, calm, never loud.
 *
 * - [Mood]: happy when nothing needs the owner, busy while to-dos are being prepared, calm when some wait (the count
 *   sits on its shoulder), asleep without the phone's word (signed out, or nothing from the phone yet).
 * - Glass: a soft sheen over the body and the screen, the dashboard's wash colors (sage and lavender).
 * - Ambient ([draw] ambient = true): outline and LED dots only, in gray on black, so few pixels are lit.
 * Drawn once per change (a push from the phone), never animated: nothing runs between updates.
 */
object RobotFace {
    enum class Mood { CALM, BUSY, HAPPY, ASLEEP }

    /** How the robot looks for the watch's to-dos: [preparing] of them are being prepared right now. */
    fun mood(state: WatchTodosState): Mood = when {
        !state.signedIn || state.updating -> Mood.ASLEEP
        state.preparing > 0 -> Mood.BUSY
        state.count == 0 -> Mood.HAPPY
        else -> Mood.CALM
    }

    // The LED screen: 11 x 7 dots, '#' lit
    private val FACES = mapOf(
        Mood.CALM to listOf(
            "...........",
            "..##...##..",
            "..##...##..",
            "...........",
            "...........",
            "....###....",
            "...........",
        ),
        Mood.HAPPY to listOf(
            "...........",
            "..#.....#..",
            ".#.#...#.#.",
            "...........",
            "..#.....#..",
            "...#####...",
            "...........",
        ),
        Mood.BUSY to listOf(
            "...........",
            "...##...##.",
            "...##...##.",
            "...........",
            "...........",
            "...#.#.#...",
            "...........",
        ),
        Mood.ASLEEP to listOf(
            "...........",
            "...........",
            "..##...##..",
            "...........",
            "...........",
            "....##.....",
            "...........",
        ),
    )

    private const val SAGE_TOP = 0xFFD6E4C4.toInt()
    private const val SAGE_BOTTOM = 0xFF9BB386.toInt()
    private const val SAGE_EDGE = 0xFF6F8662.toInt()
    private const val SCREEN_TOP = 0xFF1A211D.toInt()
    private const val SCREEN_BOTTOM = 0xFF2A352E.toInt()
    private const val LED = 0xFFFFC960.toInt()
    private const val LAVENDER = 0xFFC7B2F2.toInt()
    private const val INK = 0xFF1F1A2E.toInt()
    private const val AMBIENT = 0xFFA0A0A0.toInt()

    /** The robot on a transparent (or, [ambient], black) square [size] px; [count] on its shoulder when above 0. */
    fun draw(size: Int, mood: Mood, count: Int, ambient: Boolean = false): Bitmap {
        val bmp = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
        val c = Canvas(bmp)
        if (ambient) c.drawColor(Color.BLACK)
        val s = size.toFloat()
        val fill = Paint(Paint.ANTI_ALIAS_FLAG)
        val line = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
            strokeWidth = s * 0.018f
        }

        val body = RectF(s * 0.14f, s * 0.12f, s * 0.86f, s * 0.76f)
        val screen = RectF(s * 0.22f, s * 0.20f, s * 0.70f, s * 0.60f)
        val bodyR = s * 0.13f
        val screenR = s * 0.07f

        // Feet first, under the body
        for (x in listOf(0.28f, 0.60f)) {
            // (ambient: outlines only, so the feet start below the body's line)
            val foot = RectF(s * x, s * (if (ambient) 0.77f else 0.72f), s * (x + 0.13f), s * 0.86f)
            if (ambient) {
                line.color = AMBIENT
                c.drawRoundRect(foot, s * 0.04f, s * 0.04f, line)
            } else {
                fill.shader = null
                fill.color = SAGE_EDGE
                c.drawRoundRect(foot, s * 0.04f, s * 0.04f, fill)
            }
        }

        if (ambient) {
            line.color = AMBIENT
            c.drawRoundRect(body, bodyR, bodyR, line)
            c.drawRoundRect(screen, screenR, screenR, line)
        } else {
            // The body: sage, lit from above, with a darker edge
            fill.shader = LinearGradient(0f, body.top, 0f, body.bottom, SAGE_TOP, SAGE_BOTTOM, Shader.TileMode.CLAMP)
            c.drawRoundRect(body, bodyR, bodyR, fill)
            fill.shader = null
            line.color = SAGE_EDGE
            c.drawRoundRect(body, bodyR, bodyR, line)
            // Glass: a sheen over the body's top, fading out
            fill.shader = LinearGradient(0f, body.top, 0f, body.top + body.height() * 0.45f, 0x8CFFFFFF.toInt(), 0x00FFFFFF, Shader.TileMode.CLAMP)
            c.drawRoundRect(RectF(body.left + s * 0.02f, body.top + s * 0.015f, body.right - s * 0.02f, body.top + body.height() * 0.45f), bodyR * 0.8f, bodyR * 0.8f, fill)
            // The screen, dark, with the wash's lavender faintly in its lower corner
            fill.shader = LinearGradient(0f, screen.top, 0f, screen.bottom, SCREEN_TOP, SCREEN_BOTTOM, Shader.TileMode.CLAMP)
            c.drawRoundRect(screen, screenR, screenR, fill)
            fill.shader = LinearGradient(screen.left, screen.top, screen.right, screen.bottom, 0x00000000, 0x30C7B2F2, Shader.TileMode.CLAMP)
            c.drawRoundRect(screen, screenR, screenR, fill)
            fill.shader = null
            // The knobs beside the screen
            fill.color = SAGE_EDGE
            c.drawCircle(s * 0.78f, s * 0.30f, s * 0.035f, fill)
            c.drawCircle(s * 0.78f, s * 0.42f, s * 0.025f, fill)
        }

        // The LED face: every dot faintly there, the lit ones glowing
        val face = FACES.getValue(mood)
        val cols = face[0].length
        val rows = face.size
        val pitch = minOf(screen.width() * 0.84f / cols, screen.height() * 0.84f / rows)
        val x0 = screen.centerX() - pitch * (cols - 1) / 2f
        val y0 = screen.centerY() - pitch * (rows - 1) / 2f
        fill.shader = null
        for (r in 0 until rows) {
            for (col in 0 until cols) {
                val lit = face[r][col] == '#'
                if (!lit && ambient) continue
                val cx = x0 + col * pitch
                val cy = y0 + r * pitch
                if (lit && !ambient) {
                    fill.color = (LED and 0x00FFFFFF) or 0x40000000 // the glow
                    c.drawCircle(cx, cy, pitch * 0.55f, fill)
                }
                fill.color = when {
                    ambient -> AMBIENT
                    lit -> LED
                    else -> 0x14FFFFFF
                }
                c.drawCircle(cx, cy, pitch * 0.32f, fill)
            }
        }

        if (!ambient) {
            // Glass over the screen: one soft diagonal reflection
            fill.shader = LinearGradient(screen.left, screen.top, screen.left + screen.width() * 0.6f, screen.top + screen.height() * 0.6f, 0x26FFFFFF, 0x00FFFFFF, Shader.TileMode.CLAMP)
            c.drawRoundRect(screen, screenR, screenR, fill)
            fill.shader = null
        }

        if (count > 0) {
            // The count on its shoulder: lavender, or an outline when ambient
            val r = s * 0.13f
            val cx = s * 0.80f
            val cy = s * 0.16f
            val text = if (count > 99) "99+" else count.toString()
            if (ambient) {
                line.color = AMBIENT
                c.drawCircle(cx, cy, r, line)
            } else {
                fill.color = LAVENDER
                c.drawCircle(cx, cy, r, fill)
                line.color = 0x66FFFFFF
                c.drawCircle(cx, cy, r, line)
            }
            val label = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                color = if (ambient) AMBIENT else INK
                typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD)
                textAlign = Paint.Align.CENTER
                textSize = r * (if (text.length > 2) 0.85f else 1.15f)
            }
            c.drawText(text, cx, cy - (label.descent() + label.ascent()) / 2f, label)
        }
        return bmp
    }

    fun png(bitmap: Bitmap): ByteArray = ByteArrayOutputStream().also { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) }.toByteArray()
}
