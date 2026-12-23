package computer.themachine.app.wear

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Rect
import android.graphics.Typeface
import androidx.annotation.DrawableRes
import java.io.ByteArrayOutputStream

/**
 * The little Machine on the wrist: our mascot (the brand's own rendered stickers, the same character as the app icon
 * and the dashboard), one pose per mood:
 *
 * - CALM: waves, with a count of what needs the owner on its shoulder.
 * - BUSY: a run for a Do it is going. The tile thinks now and then and waves otherwise ([tilePose]), with the count.
 * - HAPPY: celebrates when nothing needs the owner.
 * - ASLEEP: dozes until the phone's word (signed out, or nothing from the phone yet).
 *
 * The poses are pre-rendered images, so nothing is drawn per frame; the tile only blinks and bobs while it is on
 * screen (RobotTileService). For an always-on screen, [ambient] turns a pose into its gray outline on black.
 */
object RobotFace {
    enum class Mood { CALM, BUSY, HAPPY, ASLEEP }

    /** How the robot looks for the watch's to-dos. */
    fun mood(state: WatchTodosState): Mood = when {
        !state.signedIn || state.updating -> Mood.ASLEEP
        state.preparing > 0 -> Mood.BUSY
        state.count == 0 -> Mood.HAPPY
        else -> Mood.CALM
    }

    /** The mood whose pose the tile shows: while The Machine works, thinking about one update in three, else as usual. */
    fun tilePose(state: WatchTodosState): Mood {
        val mood = mood(state)
        return if (mood == Mood.BUSY && Math.floorMod(state.updatedAt.hashCode(), 3) != 0) Mood.CALM else mood
    }

    @DrawableRes
    fun pose(mood: Mood): Int = when (mood) {
        Mood.CALM -> R.drawable.robot_wave
        Mood.BUSY -> R.drawable.robot_thinking
        Mood.HAPPY -> R.drawable.robot_party
        Mood.ASLEEP -> R.drawable.robot_sleepy
    }

    /** The same pose with its eyes closed, for the tile's blink (only the waving pose has one). */
    @DrawableRes
    fun blink(mood: Mood): Int? = if (mood == Mood.CALM) R.drawable.robot_wave_blink else null

    const val BADGE = 0xFFC7B2F2.toInt() // the dashboard wash's lavender
    const val BADGE_INK = 0xFF1F1A2E.toInt()
    private const val AMBIENT = 0xFF9A9A9A.toInt()

    fun badgeText(count: Int): String = if (count > 99) "99+" else count.toString()

    /** The pose at [size] px, with the count on its shoulder when above 0 (the complication's picture). */
    fun picture(context: Context, mood: Mood, count: Int, size: Int): Bitmap {
        val out = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
        val c = Canvas(out)
        val pose = BitmapFactory.decodeResource(context.resources, pose(mood))
        c.drawBitmap(pose, null, Rect(0, 0, size, size), Paint(Paint.FILTER_BITMAP_FLAG or Paint.ANTI_ALIAS_FLAG))
        pose.recycle()
        if (count > 0) badge(c, size.toFloat(), count, ambient = false)
        return out
    }

    /** The pose as gray line art (an edge trace of the same brand sticker), for always-on screens. */
    @DrawableRes
    fun outline(mood: Mood): Int = when (mood) {
        Mood.CALM -> R.drawable.robot_wave_outline
        Mood.BUSY -> R.drawable.robot_thinking_outline
        Mood.HAPPY -> R.drawable.robot_party_outline
        Mood.ASLEEP -> R.drawable.robot_sleepy_outline
    }

    /**
     * The always-on version: the pose's line art in gray on black, nothing filled, so only thin lines are lit (and the
     * count, in outline too).
     */
    fun ambient(context: Context, mood: Mood, count: Int, size: Int): Bitmap {
        val out = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
        val c = Canvas(out)
        c.drawColor(Color.BLACK)
        val lines = BitmapFactory.decodeResource(context.resources, outline(mood))
        c.drawBitmap(lines, null, Rect(0, 0, size, size), Paint(Paint.FILTER_BITMAP_FLAG or Paint.ANTI_ALIAS_FLAG))
        lines.recycle()
        if (count > 0) badge(c, size.toFloat(), count, ambient = true)
        return out
    }

    private fun badge(c: Canvas, s: Float, count: Int, ambient: Boolean) {
        val r = s * 0.13f
        val cx = s * 0.84f
        val cy = s * 0.16f
        val text = badgeText(count)
        val paint = Paint(Paint.ANTI_ALIAS_FLAG)
        if (ambient) {
            paint.color = Color.BLACK
            c.drawCircle(cx, cy, r, paint)
            paint.style = Paint.Style.STROKE
            paint.strokeWidth = s * 0.014f
            paint.color = AMBIENT
            c.drawCircle(cx, cy, r, paint)
        } else {
            paint.color = BADGE
            c.drawCircle(cx, cy, r, paint)
            paint.style = Paint.Style.STROKE
            paint.strokeWidth = s * 0.014f
            paint.color = Color.WHITE
            c.drawCircle(cx, cy, r, paint)
        }
        val label = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            color = if (ambient) AMBIENT else BADGE_INK
            typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD)
            textAlign = Paint.Align.CENTER
            textSize = r * (if (text.length > 2) 0.85f else 1.15f)
        }
        c.drawText(text, cx, cy - (label.descent() + label.ascent()) / 2f, label)
    }

    fun png(bitmap: Bitmap): ByteArray = ByteArrayOutputStream().also { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) }.toByteArray()
}
