package computer.themachine.app

import android.appwidget.AppWidgetManager
import android.content.ComponentName
import android.content.Context
import android.content.res.Configuration
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.drawable.AnimationDrawable
import android.os.Build
import android.view.View
import android.widget.FrameLayout
import android.widget.ImageView
import android.widget.ProgressBar
import android.widget.TextView
import android.widget.RemoteViews
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import java.util.Locale
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** The robot widget as a launcher draws it, in every size, light and dark and with large text. Its pictures are in the app's files/widget. */
@RunWith(AndroidJUnit4::class)
class RobotWidgetTest {
    private val app: Context = InstrumentationRegistry.getInstrumentation().targetContext
    private val three = RobotWidgetLogic.Look("coffee", 3, RobotWidgetLogic.Words.NONE)

    private fun context(dark: Boolean, text: Float, language: String = "en-US"): Context = app.createConfigurationContext(Configuration(app.resources.configuration).apply {
        uiMode = uiMode and Configuration.UI_MODE_NIGHT_MASK.inv() or if (dark) Configuration.UI_MODE_NIGHT_YES else Configuration.UI_MODE_NIGHT_NO
        fontScale = text
        setLocale(Locale.forLanguageTag(language))
    })

    private fun view(c: Context, look: RobotWidgetLogic.Look, w: Int, h: Int): View {
        val px = c.resources.displayMetrics.density
        lateinit var view: View
        InstrumentationRegistry.getInstrumentation().runOnMainSync {
            view = RobotWidget.one(c, look, 1, w, h).apply(c, FrameLayout(c))
            view.measure(View.MeasureSpec.makeMeasureSpec((w * px).toInt(), View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec((h * px).toInt(), View.MeasureSpec.EXACTLY))
            view.layout(0, 0, view.measuredWidth, view.measuredHeight)
        }
        return view
    }

    private fun save(view: View, name: String) {
        val picture = Bitmap.createBitmap(view.width, view.height, Bitmap.Config.ARGB_8888)
        InstrumentationRegistry.getInstrumentation().runOnMainSync { view.draw(Canvas(picture)) }
        File(app.getExternalFilesDir(null), "widget").apply { mkdirs() }.resolve("$name.png").outputStream().use { picture.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    @Test
    fun itFitsEverySize() {
        val sizes = listOf(57 to 66, 73 to 97, 110 to 57, 160 to 160, 175 to 210, 130 to 300, 255 to 210, 200 to 73, 350 to 66, 350 to 97, 350 to 220)
        for (dark in listOf(false, true)) for (text in listOf(1f, 2f)) for ((w, h) in sizes) {
            val c = context(dark, text)
            val px = c.resources.displayMetrics.density
            val look = if (w > h * 2) RobotWidgetLogic.Look("typing", 12, RobotWidgetLogic.Words.WORKING) else three
            val view = view(c, look, w, h)
            val name = "$w x $h, text $text"
            val todos = view.findViewById<View>(R.id.robot_widget_todos)
            if (RobotWidgetLogic.kind(w, h) != RobotWidgetLogic.Kind.SMALL) {
                assertTrue("$name: the number is large enough to press", todos.width >= 48 * px && todos.height >= 48 * px)
            }
            wordsFit(view, name)
            save(view, "${w}x$h-${if (dark) "dark" else "light"}-${if (text > 1) "large" else "normal"}")
        }
    }

    private fun wordsFit(view: View, name: String) =
        listOf(R.id.robot_widget_words).mapNotNull { view.findViewById<TextView>(it) }.filter { it.visibility == View.VISIBLE }.forEach {
            assertTrue("$name: a word has its room", it.height <= view.height && it.right <= (it.parent as View).width && (0 until it.layout.lineCount).all { l -> it.layout.getEllipsisCount(l) == 0 })
        }

    @Test
    fun everyLanguageFits() {
        for (language in listOf("en-US", "de", "es", "fr", "it", "ja", "ko", "nl", "pt-BR", "ru", "zh-CN")) for (words in RobotWidgetLogic.Words.entries) for (text in listOf(1f, 2f)) {
            for ((w, h) in listOf(200 to 73, 260 to 73, 350 to 66, 350 to 97)) {
                val look = if (words == RobotWidgetLogic.Words.WORKING) RobotWidgetLogic.Look("paper", 12, words) else RobotWidgetLogic.Look("sleepy", 0, words)
                val view = view(context(false, text, language), look, w, h)
                if (text == 1f && (words == RobotWidgetLogic.Words.NO_CONNECTION || words == RobotWidgetLogic.Words.WORKING)) save(view, "say-$language-$words-${w}x$h")
                wordsFit(view, "$language $words $w x $h, text $text")
            }
        }
    }

    @Test
    fun everyPoseAndWord() {
        for (pose in RobotWidgetPoses.ALL.keys) {
            for ((w, h) in listOf(160 to 160, 73 to 73)) save(view(context(false, 1f), RobotWidgetLogic.Look(pose, 3, RobotWidgetLogic.Words.NONE), w, h), "pose-$pose-$w")
        }
        for (words in RobotWidgetLogic.Words.entries) {
            val pose = if (words == RobotWidgetLogic.Words.ALL_DONE) "happy" else "sleepy"
            val look = if (words == RobotWidgetLogic.Words.WORKING) RobotWidgetLogic.Look("paper", 3, words) else RobotWidgetLogic.Look(pose, 0, words)
            save(view(context(false, 1f), look, 350, 97), "words-$words")
            save(view(context(true, 1f), look, 160, 160), "square-$words")
        }
    }

    /** As [view], in the 1x1. */
    private fun small(make: (Context) -> RemoteViews): View {
        val c = context(false, 1f)
        val px = c.resources.displayMetrics.density
        lateinit var view: View
        InstrumentationRegistry.getInstrumentation().runOnMainSync {
            view = make(c).apply(c, FrameLayout(c)).apply {
                measure(View.MeasureSpec.makeMeasureSpec((67 * px).toInt(), View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec((97 * px).toInt(), View.MeasureSpec.EXACTLY))
                layout(0, 0, measuredWidth, measuredHeight)
            }
        }
        return view
    }

    @Test
    fun heMovesUnderHisNumberAndStandsStillWithoutAnimations() {
        for ((name, pose) in RobotWidgetPoses.ALL) for (moves in listOf(true, false)) {
            val view = small { RobotWidget.one(it, RobotWidgetLogic.Look(name, 3, RobotWidgetLogic.Words.NONE), 0, 67, 97, moves) }
            val him = view.findViewById<FrameLayout>(R.id.robot_widget_place).getChildAt(0)
            assertEquals(name, moves && pose.moves != null, him is ProgressBar)
            if (him is ProgressBar) assertTrue(name, him.isIndeterminate && him.indeterminateDrawable is AnimationDrawable)
            assertEquals("$name: not stretched", pose.picture.width / pose.picture.height, him.width.toFloat() / him.height, .02f)
            save(view, "small-$name-${if (moves) "moving" else "still"}")
        }
    }

    @Test
    fun fromPoseToPoseHisPicturesComeBeforeWhatFloatsAroundHim() {
        val view = small { RobotWidget.one(it, RobotWidgetLogic.Look("happy", 0, RobotWidgetLogic.Words.ALL_DONE), 0, 67, 97, true, RobotWidget.Companion.Before("coffee", 3)) }
        for (id in listOf(R.id.robot_change_0, R.id.robot_change_5, R.id.robot_change_10, R.id.robot_change_loose_before, R.id.robot_change_loose, R.id.robot_change_number_before))
            assertNotNull(view.findViewById<ImageView>(id).drawable)
        assertNull("no number any more", view.findViewById<ImageView>(R.id.robot_change_number).drawable)
        save(view, "change-first-moment")
    }

    @Test
    fun theLauncherOffersIt() {
        val info = AppWidgetManager.getInstance(app).installedProviders.find { it.provider == ComponentName(app, RobotWidget::class.java) }
        assertNotNull(info)
        assertEquals("The Machine", info!!.loadLabel(app.packageManager))
        if (Build.VERSION.SDK_INT >= 31) assertEquals("as large as an app's icon", 1 to 1, info.targetCellWidth to info.targetCellHeight)
    }
}
