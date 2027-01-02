package computer.themachine.app

import android.appwidget.AppWidgetManager
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class PinTry {
    @Test
    fun pin() {
        val app = InstrumentationRegistry.getInstrumentation().targetContext
        val count = InstrumentationRegistry.getArguments().getString("count")!!.toInt()
        app.getSharedPreferences("machine_shell", Context.MODE_PRIVATE).edit().putString("machine", "https://made-up-example.app.themachine.computer/").commit()
        app.startActivity(Intent(app, RecordActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); Thread.sleep(3000)
        told(count)
        val m = AppWidgetManager.getInstance(app)
        println("supported " + m.isRequestPinAppWidgetSupported + " " + m.requestPinAppWidget(ComponentName(app, RobotWidget::class.java), null, null))
        Thread.sleep(16000)
        check(RobotWidget.placed(app)) { "not placed" }
        told(count)
        Thread.sleep(1500)
    }

    @Test
    fun wall() {
        val i = InstrumentationRegistry.getInstrumentation()
        i.uiAutomation.adoptShellPermissionIdentity()
        val b = android.graphics.Bitmap.createBitmap(1080, 2400, android.graphics.Bitmap.Config.ARGB_8888)
        val c = android.graphics.Canvas(b)
        val p = android.graphics.Paint(1)
        when (InstrumentationRegistry.getArguments().getString("wall")) {
            "light" -> c.drawColor(0xFFF1F2EE.toInt())
            "dark" -> c.drawColor(0xFF141A28.toInt())
            else -> { c.drawColor(0xFF2F5A38.toInt()); val r = java.util.Random(4); val all = intArrayOf(0xFF26542E.toInt(), 0xFF5C8E3E.toInt(), 0xFF96B650.toInt(), 0xFF183A28.toInt(), 0xFFD66058.toInt(), 0xFFF4BE46.toInt(), 0xFFEEE8D6.toInt())
                repeat(6000) { p.color = all[r.nextInt(7)]; val x = r.nextInt(1080).toFloat(); val y = r.nextInt(2400).toFloat(); c.save(); c.rotate(r.nextInt(360).toFloat(), x, y); c.drawOval(x - 40, y - 13, x + 40, y + 13, p); c.restore() } }
        }
        android.app.WallpaperManager.getInstance(i.targetContext).setBitmap(b)
        Thread.sleep(2000)
    }

    private fun told(count: Int, preparing: Int = 0) = RobotWidget.told(app, true, count, preparing, false)

    /** Chosen poses, one after the other, on the launcher's own widget: as RobotWidget.draw does it. */
    @Test
    fun poses() {
        val m = AppWidgetManager.getInstance(app)
        val ids = m.getAppWidgetIds(ComponentName(app, RobotWidget::class.java))
        val names = InstrumentationRegistry.getArguments().getString("poses")!!.split(",")
        fun look(p: String) = RobotWidgetLogic.Look(p, if (p == "happy" || p == "sleepy") 0 else 14, if (p == "happy") RobotWidgetLogic.Words.ALL_DONE else RobotWidgetLogic.Words.NONE)
        fun put(p: String, before: String?) {
            for (id in ids) {
                val o = m.getAppWidgetOptions(id)
                val w = o.getInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH, 67); val h = o.getInt(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT, 97)
                m.updateAppWidget(id, RobotWidget.one(app, look(p), 0, w, h, true, before?.let { RobotWidget.Companion.Before(it, look(it).count) }))
            }
        }
        var last = names[0]
        put(last, null); Thread.sleep(4000)
        for (p in names.drop(1)) { put(p, last); Thread.sleep(1800); put(p, null); Thread.sleep(1700); last = p }
    }

    private fun arg(name: String) = InstrumentationRegistry.getArguments().getString(name)!!.toInt()
    private val app get() = InstrumentationRegistry.getInstrumentation().targetContext
    private fun signIn() = app.getSharedPreferences("machine_shell", Context.MODE_PRIVATE).edit().putString("machine", "https://made-up-example.app.themachine.computer/").commit()

    @Test
    fun told() { signIn(); told(arg("count")); Thread.sleep(arg("wait").toLong()) }

    @Test
    fun several() {
        signIn()
        for ((count, preparing) in listOf(0 to 0, 14 to 0, 15 to 0, 15 to 1, 15 to 1)) { told(count, preparing); Thread.sleep(6000) }
    }

    @Test
    fun host() {
        signIn()
        val i = InstrumentationRegistry.getInstrumentation()
        val a = i.startActivitySync(Intent(app, RecordActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
        val m = AppWidgetManager.getInstance(app)
        val host = android.appwidget.AppWidgetHost(app, 77)
        val px = app.resources.displayMetrics.density
        i.runOnMainSync {
            val all = android.widget.FrameLayout(a).apply { setBackgroundColor(0xFF31506B.toInt()) }
            var y = 60
            for ((w, h) in listOf(67 to 97, 160 to 190, 300 to 80)) {
                val id = host.allocateAppWidgetId()
                val size = android.os.Bundle().apply { for (k in listOf("MinWidth", "MaxWidth")) putInt("appWidget$k", w); for (k in listOf("MinHeight", "MaxHeight")) putInt("appWidget$k", h) }
                check(m.bindAppWidgetIdIfAllowed(id, ComponentName(app, RobotWidget::class.java), size)) { "not allowed" }
                val v = host.createView(app, id, m.getAppWidgetInfo(id)).apply { setPadding(0, 0, 0, 0) }
                all.addView(v, android.widget.FrameLayout.LayoutParams((w * px).toInt(), (h * px).toInt()).apply { leftMargin = (20 * px).toInt(); topMargin = (y * px).toInt() })
                y += h + 20
            }
            a.setContentView(all)
            host.startListening()
        }
        told(14)
        val end = arg("seconds"); Thread.sleep((end - 25) * 1000L)
        told(0); Thread.sleep(8_000); told(14); Thread.sleep(17_000)
        host.deleteHost()
    }
}
