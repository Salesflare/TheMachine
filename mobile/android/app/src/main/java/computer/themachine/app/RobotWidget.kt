package computer.themachine.app

import android.app.AlarmManager
import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.graphics.Bitmap
import android.graphics.BlurMaskFilter
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Typeface
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.os.PowerManager
import android.os.SystemClock
import android.provider.Settings
import android.util.SizeF
import android.util.TypedValue
import android.view.View
import android.widget.RemoteViews
import java.util.Calendar
import kotlin.math.roundToInt
import computer.themachine.app.RobotWidgetLogic as Logic

/**
 * The little Machine on the home screen, as on our watch face: in the pose the face has at that moment, with the number of
 * open to-dos on his shoulder. He stands loose on the wallpaper, like a sticker: the white outline is in his pictures. Never a title or a name, as anyone can look along. He opens Chat, the number To-dos.
 *
 * It shows what the phone hears for the watch (WearSync): a push, a notification's button, the app opened or left, and the
 * 15-minute refresh, which also runs without a watch while a widget is there, except in battery saver. An answer of two hours
 * ago is asked once more, by an alarm that waits until someone uses the phone, and without one he sleeps.
 *
 * He blinks and makes his pose's movement, with long pauses, and walks from one pose into the next (RobotWidgetPoses). The home
 * screen plays both from his layout, and only while it's in sight; nothing of ours runs for it. Still with animations switched off
 * or in battery saver.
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
        private const val OLD = "computer.themachine.app.WIDGET_OLD"
        private const val PREFS = "robot_widget"
        private const val BADGE = 0xFFC7B2F2.toInt() // the face's badge and its ink
        private const val INK = 0xFF1B1530.toInt()
        private const val CHANGE_MS = 1800L // what the change takes (anim/robot_change_*), and some time for the home screen to draw it
        @Volatile private var changing = 0L

        private fun prefs(c: Context) = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
        private fun ids(c: Context): IntArray =
            runCatching { AppWidgetManager.getInstance(c).getAppWidgetIds(ComponentName(c, RobotWidget::class.java)) }.getOrNull() ?: IntArray(0) // no widgets on this phone

        @JvmStatic
        fun placed(c: Context): Boolean = ids(c).isNotEmpty()

        /** What the Machine said just now, or that the phone is signed out. */
        internal fun told(c: Context, signedIn: Boolean, count: Int, preparing: Int, hat: Boolean) {
            prefs(c).edit().remove("asks_app").putInt("count", count).putInt("preparing", preparing).putBoolean("hat", hat)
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
                p.getLong("at", 0L).takeIf { it > 0 }, p.getBoolean("asks_app", false), p.getBoolean("hat", false),
            )
        }

        fun draw(context: Context) {
            val c = context.applicationContext
            val ids = ids(c)
            if (ids.isEmpty()) return
            val told = read(c)
            val now = Calendar.getInstance()
            val look = Logic.look(told, now.timeInMillis, Logic.Moment(
                now.get(Calendar.YEAR), now.get(Calendar.MONTH) + 1, now.get(Calendar.DAY_OF_MONTH), now.get(Calendar.DAY_OF_YEAR), now.get(Calendar.DAY_OF_WEEK),
                now.get(Calendar.HOUR_OF_DAY), now.get(Calendar.MINUTE),
            ))
            if (SystemClock.elapsedRealtime() >= changing) { // else he is drawn again once he stands
                val p = prefs(c)
                val last = p.getString("drawn_pose", null)?.let { Before(it, p.getInt("drawn_count", 0)) }?.takeIf { it.pose != look.pose && moves(c) }
                val manager = AppWidgetManager.getInstance(c)
                for (id in ids) runCatching { manager.updateAppWidget(id, views(c, look, told.preparing, manager.getAppWidgetOptions(id), moves(c), last)) }
                p.edit().putString("drawn_pose", look.pose).putInt("drawn_count", look.count).apply()
                if (last != null) {
                    changing = SystemClock.elapsedRealtime() + CHANGE_MS
                    Handler(Looper.getMainLooper()).postDelayed({ draw(c) }, CHANGE_MS)
                }
            }
            if (told.signedIn && told.at != null && Logic.fresh(told, now.timeInMillis)) {
                c.getSystemService(AlarmManager::class.java)?.set(AlarmManager.RTC, told.at + Logic.FRESH_MS, old(c)) // never wakes the phone
            }
        }

        /** How he stood until now. */
        internal data class Before(val pose: String, val count: Int)

        /** Not with animations switched off in the phone's settings, or while it saves its battery. */
        private fun moves(c: Context): Boolean =
            Settings.Global.getFloat(c.contentResolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) > 0f &&
                c.getSystemService(PowerManager::class.java)?.isPowerSaveMode != true

        private fun old(c: Context) = PendingIntent.getBroadcast(
            c, 0, Intent(c, RobotWidget::class.java).setAction(OLD), PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
        )

        /** One look for each size the launcher may give it: upright and on its side, folded and open. */
        private fun views(c: Context, look: Logic.Look, preparing: Int, options: Bundle, moves: Boolean, before: Before?): RemoteViews {
            if (Build.VERSION.SDK_INT >= 31) {
                @Suppress("DEPRECATION")
                val sizes = options.getParcelableArrayList<SizeF>(AppWidgetManager.OPTION_APPWIDGET_SIZES)
                if (!sizes.isNullOrEmpty()) return RemoteViews(sizes.distinct().take(6).associateWith { one(c, look, preparing, it.width.roundToInt(), it.height.roundToInt(), moves, before) })
            }
            fun dp(name: String) = options.getInt(name, 0).takeIf { it > 0 } ?: 150
            val upright = one(c, look, preparing, dp(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH), dp(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT), moves, before)
            return RemoteViews(one(c, look, preparing, dp(AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH), dp(AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT), moves, before), upright)
        }

        /** [before]: he first walks from that pose into this one. */
        internal fun one(c: Context, look: Logic.Look, preparing: Int, width: Int, height: Int, moves: Boolean = true, before: Before? = null): RemoteViews {
            val kind = Logic.kind(width, height)
            val wide = kind == Logic.Kind.WIDE
            val v = RemoteViews(c.packageName, if (wide) R.layout.robot_widget_wide else R.layout.robot_widget)
            val px = c.resources.displayMetrics.density
            val lift = if (wide && Logic.oneHigh(height.toFloat())) ((1 - 2 * Logic.ICON_MIDDLE) * height).roundToInt() else 0 // as high as the icons, over their names
            val h = (height - lift).coerceIn(30, 400) * px
            val w = if (wide) h * 1.06f else width.coerceIn(30, 400) * px
            if (wide) v.setImageViewBitmap(R.id.robot_widget_width, Bitmap.createBitmap(106, 100, Bitmap.Config.ALPHA_8))
            v.removeAllViews(R.id.robot_widget_now)
            val room = Room(c, kind, w, h)
            if (before != null) v.addView(R.id.robot_widget_now, change(room, before, look))
            // The same pose again goes on where it was, instead of starting over
            else if (Build.VERSION.SDK_INT >= 31) v.addStableView(R.id.robot_widget_now, him(room, look, moves), 1) else v.addView(R.id.robot_widget_now, him(room, look, moves))
            val todos = c.getString(R.string.push_channel)
            val number = if (look.count > 0) "$todos: ${Logic.number(look.count)}" else todos
            v.setContentDescription(R.id.robot_widget_todos, if (look.count > 0) number else words(c, look, preparing) ?: todos)
            v.setOnClickPendingIntent(R.id.robot_widget_todos, open(c, "todos"))
            if (kind == Logic.Kind.SMALL) { // too small for two places to press
                v.setViewVisibility(R.id.robot_widget_corner, View.GONE)
                v.setContentDescription(android.R.id.background, if (look.count > 0) number else words(c, look, preparing) ?: todos)
                v.setOnClickPendingIntent(android.R.id.background, open(c, "todos"))
            } else {
                val chat = if (wide) R.id.robot_widget_now else android.R.id.background
                v.setContentDescription(chat, c.getString(R.string.widget_chat))
                v.setOnClickPendingIntent(chat, open(c, "chat"))
                if (!wide && look.count == 0) v.setViewVisibility(R.id.robot_widget_corner, View.GONE) // no number to press
            }
            if (wide) {
                v.setViewPadding(android.R.id.background, 0, 0, 0, (lift * px).roundToInt())
                v.setViewVisibility(R.id.robot_widget_number, if (look.count > 0) View.VISIBLE else View.GONE)
                if (look.count > 0) v.setImageViewBitmap(R.id.robot_widget_number, beside(look.count, px))
                val words = words(c, look, preparing)
                val free = width * px - w - (if (look.count > 0) 94 else 40) * px // the layout's own margins, and the number's
                val size = words?.let { fit(it, free, 15 * c.resources.configuration.fontScale, px) }
                val shown = words != null && (size != null || look.count == 0) // no room: he and his number say enough
                v.setViewVisibility(R.id.robot_widget_words, if (shown) View.VISIBLE else View.GONE)
                if (shown) {
                    v.setTextViewText(R.id.robot_widget_words, words)
                    v.setTextViewTextSize(R.id.robot_widget_words, TypedValue.COMPLEX_UNIT_DIP, size ?: 12f)
                    v.setInt(R.id.robot_widget_words, "setMaxLines", if (size == null) 2 else 1)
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

        /** The pixels he has to stand in. */
        private class Room(val c: Context, val kind: Logic.Kind, val width: Float, val height: Float) {
            val px = c.resources.displayMetrics.density
            val badge get() = kind != Logic.Kind.WIDE // the wide one has it beside him
            fun place(pose: RobotWidgetPoses.Pose, count: Int) = Logic.place(pose.seen, count, kind, width, height, 3 * px, px)

            /** [view]'s padding, so that what is in it covers [box]. */
            fun put(v: RemoteViews, view: Int, box: Logic.Box, at: Logic.Place) = v.setViewPadding(
                view, (at.x + box.left * at.scale).roundToInt(), (at.y + box.top * at.scale).roundToInt(),
                (width - at.x - box.right * at.scale).roundToInt(), (height - at.y - box.bottom * at.scale).roundToInt(),
            )
        }

        /** Him in his pose, and in front of him the number as a picture of its own, so that it never moves or flickers. */
        private fun him(room: Room, look: Logic.Look, moves: Boolean): RemoteViews {
            val pose = RobotWidgetPoses.of(look.pose)
            val moving = pose.moves.takeIf { moves }
            val v = RemoteViews(room.c.packageName, moving ?: R.layout.robot_pose_still)
            if (moving == null) v.setImageViewResource(R.id.robot_widget_still, pose.still)
            val at = room.place(pose, look.count)
            room.put(v, R.id.robot_widget_place, pose.picture, at)
            if (look.count > 0 && room.badge) v.setImageViewBitmap(R.id.robot_widget_badge, badge(room, look.count, at))
            return v
        }

        /** From one pose to the next, a picture at a time (layout/robot_widget_change): what floats around him and his number go, he
         *  moves back to how he stands and into his new pose, and then what floats there and his number come. */
        private fun change(room: Room, before: Before, look: Logic.Look): RemoteViews {
            val v = RemoteViews(room.c.packageName, R.layout.robot_widget_change)
            val old = RobotWidgetPoses.of(before.pose)
            val new = RobotWidgetPoses.of(look.pose)
            val from = room.place(old, before.count)
            val to = room.place(new, look.count)
            val steps = Logic.steps(old.back(), RobotWidgetPoses.of("calm").let { it to it.still }, new.into(), PICTURES.size)
            steps.forEachIndexed { i, (pose, picture) ->
                val (place, image) = PICTURES[i]
                v.setImageViewResource(image, picture)
                room.put(v, place, pose.picture, from.toward(to, i / (steps.size - 1f)))
            }
            if (old.loose != 0) v.setImageViewResource(R.id.robot_change_loose_before, old.loose)
            room.put(v, R.id.robot_change_loose_before_place, old.picture, from)
            if (new.loose != 0) v.setImageViewResource(R.id.robot_change_loose, new.loose)
            room.put(v, R.id.robot_change_loose_place, new.picture, to)
            if (before.count > 0 && room.badge) v.setImageViewBitmap(R.id.robot_change_number_before, badge(room, before.count, from))
            if (look.count > 0 && room.badge) v.setImageViewBitmap(R.id.robot_change_number, badge(room, look.count, to))
            return v
        }

        private val PICTURES = listOf(
            R.id.robot_change_0_place to R.id.robot_change_0,
            R.id.robot_change_1_place to R.id.robot_change_1,
            R.id.robot_change_2_place to R.id.robot_change_2,
            R.id.robot_change_3_place to R.id.robot_change_3,
            R.id.robot_change_4_place to R.id.robot_change_4,
            R.id.robot_change_5_place to R.id.robot_change_5,
            R.id.robot_change_6_place to R.id.robot_change_6,
            R.id.robot_change_7_place to R.id.robot_change_7,
            R.id.robot_change_8_place to R.id.robot_change_8,
            R.id.robot_change_9_place to R.id.robot_change_9,
            R.id.robot_change_10_place to R.id.robot_change_10,
        )

        /** The number on his shoulder, in a picture as large as the room. */
        private fun badge(room: Room, count: Int, at: Logic.Place): Bitmap =
            Bitmap.createBitmap(room.width.roundToInt(), room.height.roundToInt(), Bitmap.Config.ARGB_8888).also {
                val canvas = Canvas(it)
                canvas.translate(at.x, at.y)
                canvas.scale(at.scale, at.scale)
                shadow(canvas, Logic.BADGE_X, Logic.BADGE_Y, at.badge, 1f)
                number(canvas, Logic.BADGE_X, Logic.BADGE_Y, at.badge, 1f, count)
            }

        /** The number as a sticker of its own, in the wide layout's box of 54 by 54 dp. */
        private fun beside(count: Int, px: Float): Bitmap {
            val size = (54 * px).roundToInt()
            return Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888).also {
                val canvas = Canvas(it)
                shadow(canvas, size / 2f, size / 2f, 19 * px, .72f * px)
                number(canvas, size / 2f, size / 2f, 19 * px, .72f * px, count)
            }
        }

        /** [line]: the pixels of one of the face's, for an edge and a shadow as he has them (scripts/sticker.py). */
        private fun shadow(canvas: Canvas, x: Float, y: Float, r: Float, line: Float) = canvas.drawCircle(
            x, y + 2.2f * line, r + Logic.OUTLINE * line,
            Paint(Paint.ANTI_ALIAS_FLAG).apply { color = 0x6E14161E; maskFilter = BlurMaskFilter(4f * line, BlurMaskFilter.Blur.NORMAL) },
        )

        private fun number(canvas: Canvas, x: Float, y: Float, r: Float, line: Float, count: Int) {
            val text = Logic.number(count)
            val paint = Paint(Paint.ANTI_ALIAS_FLAG)
            canvas.drawCircle(x, y, r + Logic.OUTLINE * line, paint.apply { color = Color.WHITE })
            canvas.drawCircle(x, y, r, paint.apply { color = BADGE })
            paint.apply {
                color = INK
                textAlign = Paint.Align.CENTER
                typeface = Typeface.create("sans-serif-medium", Typeface.NORMAL)
                textSize = r * when (text.length) { 1 -> 1.33f; 2 -> 1.13f; else -> 0.86f }
            }
            canvas.drawText(text, x, y - (paint.ascent() + paint.descent()) / 2, paint)
        }
    }
}
