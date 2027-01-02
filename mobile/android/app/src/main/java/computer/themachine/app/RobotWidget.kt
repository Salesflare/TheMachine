package computer.themachine.app

import android.app.AlarmManager
import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.BlurMaskFilter
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.Typeface
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.util.SizeF
import android.util.TypedValue
import android.view.View
import android.widget.RemoteViews
import java.util.Calendar
import kotlin.math.roundToInt
import computer.themachine.app.RobotWidgetLogic as Logic

/**
 * The little Machine on the home screen, as on our watch face: in the pose the face has at that moment, with the number of
 * open to-dos on his shoulder. Never a title or a name, as anyone can look along. He opens Chat, the number To-dos.
 *
 * It shows what the phone hears for the watch (WearSync): a push, a notification's button, the app opened or left, and the
 * 15-minute refresh, which also runs without a watch while a widget is there, except in battery saver. He stands still: the
 * home screen would have to draw a movement all the time. An answer of two hours ago is asked once more, by an alarm that
 * waits until someone uses the phone, and without one he sleeps.
 */
class RobotWidget : AppWidgetProvider() {
    override fun onUpdate(context: Context, manager: AppWidgetManager, ids: IntArray) {
        draw(context) // also right after the phone started
        WearSync.onWidget(context)
    }

    override fun onAppWidgetOptionsChanged(context: Context, manager: AppWidgetManager, id: Int, options: Bundle) = draw(context)

    override fun onDisabled(context: Context) {
        context.getSystemService(AlarmManager::class.java)?.cancel(old(context))
        WearSync.onWidgetGone(context)
    }

    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action != OLD) return super.onReceive(context, intent)
        val pending = goAsync()
        WearSync.onWidget(context) { pending.finish() }
    }

    companion object {
        /** The card behind him. Without it he stands loose on the wallpaper. */
        private const val CARD = true

        private const val OLD = "computer.themachine.app.WIDGET_OLD"
        private const val PREFS = "robot_widget"
        private const val BADGE = 0xFFC7B2F2.toInt() // the face's badge, its ink and its edge
        private const val INK = 0xFF1B1530.toInt()
        private const val EDGE = 0xFFF4F1EA.toInt()

        private fun prefs(c: Context) = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
        private fun ids(c: Context): IntArray =
            runCatching { AppWidgetManager.getInstance(c).getAppWidgetIds(ComponentName(c, RobotWidget::class.java)) }.getOrNull() ?: IntArray(0) // no widgets on this phone

        @JvmStatic
        fun placed(c: Context): Boolean = ids(c).isNotEmpty()

        /** What the Machine said just now, or that the phone is signed out. */
        internal fun told(c: Context, signedIn: Boolean, count: Int, preparing: Int) {
            prefs(c).edit().clear().putInt("count", count).putInt("preparing", preparing)
                .putLong("at", if (signedIn) System.currentTimeMillis() else 0L).apply()
            draw(c)
        }

        /** No answer: [status] is what came instead, 0 for nothing. */
        internal fun missed(c: Context, status: Int) {
            prefs(c).edit().putBoolean("asks_app", status in 300..399 || status == 401).apply() // its sign-in ended, say
            draw(c)
        }

        private fun read(c: Context): Logic.Told {
            val p = prefs(c)
            return Logic.Told(
                MachinePushService.machine(c) != null, p.getInt("count", 0), p.getInt("preparing", 0),
                p.getLong("at", 0L).takeIf { it > 0 }, p.getBoolean("asks_app", false),
            )
        }

        fun draw(context: Context) {
            val c = context.applicationContext
            val ids = ids(c)
            if (ids.isEmpty()) return
            val told = read(c)
            val now = Calendar.getInstance()
            val look = Logic.look(
                told, now.timeInMillis, now.get(Calendar.MONTH) + 1, now.get(Calendar.DAY_OF_MONTH), now.get(Calendar.HOUR_OF_DAY),
                now.get(Calendar.MINUTE), now.get(Calendar.DAY_OF_WEEK),
            )
            val manager = AppWidgetManager.getInstance(c)
            for (id in ids) runCatching { manager.updateAppWidget(id, views(c, look, told.preparing, manager.getAppWidgetOptions(id))) }
            if (told.signedIn && told.at != null && Logic.fresh(told, now.timeInMillis)) {
                c.getSystemService(AlarmManager::class.java)?.set(AlarmManager.RTC, told.at + Logic.FRESH_MS, old(c)) // never wakes the phone
            }
        }

        private fun old(c: Context) = PendingIntent.getBroadcast(
            c, 0, Intent(c, RobotWidget::class.java).setAction(OLD), PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
        )

        /** One look for each size the launcher may give it: upright and on its side, folded and open. */
        private fun views(c: Context, look: Logic.Look, preparing: Int, options: Bundle): RemoteViews {
            if (Build.VERSION.SDK_INT >= 31) {
                @Suppress("DEPRECATION")
                val sizes = options.getParcelableArrayList<SizeF>(AppWidgetManager.OPTION_APPWIDGET_SIZES)
                if (!sizes.isNullOrEmpty()) return RemoteViews(sizes.distinct().take(6).associateWith { one(c, look, preparing, it.width.roundToInt(), it.height.roundToInt()) })
            }
            fun dp(name: String) = options.getInt(name, 0).takeIf { it > 0 } ?: 150
            val upright = one(c, look, preparing, dp(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH), dp(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT))
            return RemoteViews(one(c, look, preparing, dp(AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH), dp(AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT)), upright)
        }

        internal fun one(c: Context, look: Logic.Look, preparing: Int, width: Int, height: Int): RemoteViews {
            val kind = Logic.kind(width, height)
            val wide = kind == Logic.Kind.WIDE
            val v = RemoteViews(c.packageName, if (wide) R.layout.robot_widget_wide else R.layout.robot_widget)
            val px = c.resources.displayMetrics.density
            val h = height.coerceIn(30, 400) * px
            val w = if (wide) h * 1.06f else width.coerceIn(30, 400) * px
            v.setImageViewBitmap(R.id.robot_widget_robot, robot(c, look, kind, w, h, (if (kind == Logic.Kind.SQUARE) 12 else 6) * px))
            if (!CARD) v.setInt(android.R.id.background, "setBackgroundResource", 0)
            val todos = c.getString(R.string.push_channel)
            val number = if (look.count > 0) "$todos: ${Logic.number(look.count)}" else todos
            v.setContentDescription(R.id.robot_widget_todos, if (look.count > 0) number else words(c, look, preparing) ?: todos)
            v.setOnClickPendingIntent(R.id.robot_widget_todos, open(c, "todos"))
            if (kind == Logic.Kind.SMALL) { // too small for two places to press
                v.setViewVisibility(R.id.robot_widget_corner, View.GONE)
                v.setContentDescription(android.R.id.background, if (look.count > 0) number else words(c, look, preparing) ?: todos)
                v.setOnClickPendingIntent(android.R.id.background, open(c, "todos"))
            } else {
                val chat = if (wide) R.id.robot_widget_robot else android.R.id.background
                v.setContentDescription(chat, c.getString(R.string.widget_chat))
                v.setOnClickPendingIntent(chat, open(c, "chat"))
                if (!wide && look.count == 0) v.setViewVisibility(R.id.robot_widget_corner, View.GONE) // no number to press
            }
            if (wide) {
                v.setViewVisibility(R.id.robot_widget_number, if (look.count > 0) View.VISIBLE else View.GONE)
                if (look.count > 0) v.setImageViewBitmap(R.id.robot_widget_number, disc(look.count, (40 * px).roundToInt()))
                val words = words(c, look, preparing)
                val title = if (look.count > 0 || words == null) todos else words
                val large = c.resources.configuration.fontScale
                val room = width * px - w - (if (look.count > 0) 72 else 20) * px // the layout's own margins, and the number's
                val size = fit(title, room, 17 * large, px)
                val beside = look.count == 0 || size != null // no room: he and his number say enough
                v.setViewVisibility(R.id.robot_widget_title, if (beside) View.VISIBLE else View.GONE)
                v.setTextViewText(R.id.robot_widget_title, title)
                v.setTextViewTextSize(R.id.robot_widget_title, TypedValue.COMPLEX_UNIT_DIP, size ?: 12f)
                v.setInt(R.id.robot_widget_title, "setMaxLines", if (size == null) 2 else 1)
                val under = if (beside && look.count > 0 && words != null && height >= 56 * large) fit(words, room, 13 * large, px) else null
                v.setViewVisibility(R.id.robot_widget_line, if (under != null) View.VISIBLE else View.GONE)
                if (under != null) {
                    v.setTextViewText(R.id.robot_widget_line, words)
                    v.setTextViewTextSize(R.id.robot_widget_line, TypedValue.COMPLEX_UNIT_DIP, under)
                }
            }
            return v
        }

        private const val SMALLEST = 11f

        /** The size a text fits [room] pixels with, at most [size]; null under [SMALLEST]. */
        private fun fit(text: String, room: Float, size: Float, px: Float): Float? {
            val wide = Paint().apply { typeface = Typeface.create("sans-serif-medium", Typeface.NORMAL); textSize = size * px }.measureText(text)
            return (size * minOf(1f, room / (wide * 1.03f))).takeIf { it >= SMALLEST }
        }

        private fun words(c: Context, look: Logic.Look, preparing: Int): String? = when (look.words) {
            Logic.Words.NONE -> null
            Logic.Words.WORKING -> c.getString(R.string.widget_working, preparing)
            Logic.Words.ALL_DONE -> c.getString(R.string.widget_all_done)
            Logic.Words.SIGN_IN -> c.getString(R.string.widget_sign_in)
            Logic.Words.NO_CONNECTION -> c.getString(R.string.widget_no_connection)
            Logic.Words.OPEN_APP -> c.getString(R.string.push_open).trimEnd('.', '\u3002')
        }

        /** The app at Chat or To-dos (MachineShellPlugin.handleIntent). */
        private fun open(c: Context, place: String): PendingIntent = PendingIntent.getActivity(
            c, 0,
            Intent(Intent.ACTION_VIEW, Uri.parse("computer.themachine.app://go?to=$place"), c, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK),
            PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
        )

        private fun still(pose: String) = when (pose) {
            "butterfly" -> R.drawable.robot_rest_butterfly
            "coffee" -> R.drawable.robot_rest_coffee
            "happy" -> R.drawable.robot_rest_happy
            "music" -> R.drawable.robot_rest_music
            "paper" -> R.drawable.robot_rest_paper
            "party" -> R.drawable.robot_rest_party
            "plant" -> R.drawable.robot_rest_plant
            "read" -> R.drawable.robot_rest_read
            "santa" -> R.drawable.robot_rest_santa
            "sleepy" -> R.drawable.robot_rest_sleepy
            "think" -> R.drawable.robot_rest_think
            "typing" -> R.drawable.robot_rest_typing
            "wiggle" -> R.drawable.robot_rest_wiggle
            else -> R.drawable.robot_rest_calm
        }

        /** Him on his shadow, with the number on his shoulder (the wide one has it beside him). */
        private fun robot(c: Context, look: Logic.Look, kind: Logic.Kind, width: Float, height: Float, margin: Float): Bitmap {
            val out = Bitmap.createBitmap(width.roundToInt(), height.roundToInt(), Bitmap.Config.ARGB_8888)
            val canvas = Canvas(out)
            val picture = BitmapFactory.decodeResource(c.resources, still(look.pose), BitmapFactory.Options().apply { inScaled = false })
            val unit = picture.width / 192f
            val at = Logic.place(seen(picture, unit), look.count, kind, width, height, margin)
            canvas.translate(at.x, at.y)
            canvas.scale(at.scale, at.scale)
            val shade = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = 0x47000000; maskFilter = BlurMaskFilter(4f, BlurMaskFilter.Blur.NORMAL) }
            canvas.drawOval(RectF(46f, 134f, 138f, 148f), shade)
            canvas.drawBitmap(picture, null, RectF(0f, 0f, 192f, picture.height / unit), Paint(Paint.FILTER_BITMAP_FLAG or Paint.ANTI_ALIAS_FLAG))
            picture.recycle()
            if (look.count > 0 && kind != Logic.Kind.WIDE) number(canvas, Logic.BADGE_X, Logic.BADGE_Y, Logic.badge(kind), look.count, edge = true)
            return out
        }

        /** The part of the picture's box with something in it. */
        private fun seen(picture: Bitmap, unit: Float): Logic.Box {
            val w = picture.width
            val h = picture.height
            val pixels = IntArray(w * h).also { picture.getPixels(it, 0, w, 0, 0, w, h) }
            var left = w; var top = h; var right = 0; var bottom = 0
            for (i in pixels.indices) if (pixels[i] ushr 24 > 24) {
                val x = i % w; val y = i / w
                if (x < left) left = x; if (x > right) right = x; if (y < top) top = y; if (y > bottom) bottom = y
            }
            return Logic.Box(left / unit, top / unit, (right + 1) / unit, maxOf((bottom + 1) / unit, 148f))
        }

        private fun disc(count: Int, size: Int): Bitmap = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888).also {
            number(Canvas(it), size / 2f, size / 2f, size / 2f, count, edge = false)
        }

        private fun number(canvas: Canvas, x: Float, y: Float, r: Float, count: Int, edge: Boolean) {
            val text = Logic.number(count)
            val paint = Paint(Paint.ANTI_ALIAS_FLAG)
            if (edge) canvas.drawCircle(x, y, r, paint.apply { color = EDGE })
            canvas.drawCircle(x, y, if (edge) r * 0.9f else r, paint.apply { color = BADGE })
            paint.apply {
                color = INK
                textAlign = Paint.Align.CENTER
                typeface = Typeface.create("sans-serif-medium", Typeface.NORMAL)
                textSize = r * when (text.length) { 1 -> 1.2f; 2 -> 1.02f; else -> 0.78f }
            }
            canvas.drawText(text, x, y - (paint.ascent() + paint.descent()) / 2, paint)
        }
    }
}
