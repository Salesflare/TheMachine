package computer.themachine.app

import android.content.res.Configuration
import android.graphics.Rect
import android.os.SystemClock
import android.system.Os
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.TextView
import androidx.core.view.ViewCompat
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import androidx.test.core.app.ActivityScenario
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class RecordActivityTest {
    private val instrumentation = InstrumentationRegistry.getInstrumentation()
    private val context = instrumentation.targetContext
    private val audio = WearAudioStore(context)

    @Before
    fun useSignedOutApp() {
        check(MachinePushService.machine(context) == null) { "Run on a fresh, signed-out test device" }
    }

    @Test
    fun toolbarAndTimerStayInsideSystemBars() {
        instrumentation.runOnMainSync {
            PhoneRecorder.status = PhoneRecorder.Status.RECORDING
            PhoneRecorder.recordedMs = 65_000L
        }
        try {
            ActivityScenario.launch(RecordActivity::class.java).use { scenario ->
                scenario.onActivity { activity ->
                    val decor = activity.window.decorView
                    val insets = checkNotNull(ViewCompat.getRootWindowInsets(decor))
                        .getInsets(WindowInsetsCompat.Type.systemBars() or WindowInsetsCompat.Type.displayCutout())
                    val safe = Rect(insets.left, insets.top, decor.width - insets.right, decor.height - insets.bottom)
                    val screen = activity.findViewById<ViewGroup>(android.R.id.content)
                    val toolbar = checkNotNull(findText(screen, context.getString(R.string.record_meeting))).parent as View
                    val timer = checkNotNull(findText(screen, "%d:%02d".format(1, 5)))
                    val content = timer.parent.parent as View
                    for (view in listOf(toolbar, content, timer)) {
                        val bounds = Rect()
                        assertTrue(view.getGlobalVisibleRect(bounds))
                        assertTrue("$bounds should fit inside $safe", safe.contains(bounds))
                    }
                    val toolbarBounds = Rect().also { toolbar.getGlobalVisibleRect(it) }
                    val contentBounds = Rect().also { content.getGlobalVisibleRect(it) }
                    val timerBounds = Rect().also { timer.getGlobalVisibleRect(it) }
                    assertEquals("Toolbar should start just below the top inset", safe.top, toolbarBounds.top)
                    assertEquals("Content should start directly under the toolbar", toolbarBounds.bottom, contentBounds.top)
                    assertTrue("The entire timer should be visible", timerBounds.height() == timer.height)
                    assertTrue("Timer should start below the toolbar", timerBounds.top >= toolbarBounds.bottom)
                    val isDark = activity.resources.configuration.uiMode and Configuration.UI_MODE_NIGHT_MASK ==
                        Configuration.UI_MODE_NIGHT_YES
                    assertEquals(!isDark, WindowCompat.getInsetsController(activity.window, decor).isAppearanceLightStatusBars)
                }
            }
        } finally {
            instrumentation.runOnMainSync {
                PhoneRecorder.status = PhoneRecorder.Status.IDLE
                PhoneRecorder.recordedMs = 0L
            }
        }
    }

    @Test
    fun discardingTheLastRecordingRemovesItsRowWithoutReopening() {
        val (sid, dir) = queuedRecording()
        try {
            ActivityScenario.launch(RecordActivity::class.java).use { scenario ->
                discard(scenario)
                await { !visible(scenario, R.string.record_discard) }
                assertFalse(dir.exists())
            }
        } finally {
            audio.clearSession(sid)
        }
    }

    @Test
    fun failedDiscardKeepsRecordingAndAllowsRetry() {
        val (sid, dir) = queuedRecording()
        try {
            ActivityScenario.launch(RecordActivity::class.java).use { scenario ->
                Os.chmod(dir.path, 0b101000000) // owner can read, but can't remove files
                discard(scenario)
                await { visible(scenario, R.string.record_discard_failed) }
                assertNotNull(audio.readPendingFinish(sid))
                assertNotNull(audio.readChunk(sid, 0))
                assertTrue(visible(scenario, R.string.record_send_now))

                Os.chmod(dir.path, 0b111000000)
                discard(scenario)
                await { !visible(scenario, R.string.record_discard) }
                assertFalse(visible(scenario, R.string.record_discard_failed))
                assertFalse(dir.exists())
            }
        } finally {
            if (dir.exists()) Os.chmod(dir.path, 0b111000000)
            audio.clearSession(sid)
        }
    }

    private fun queuedRecording(): Pair<String, File> {
        val sid = PhoneRecording.newSessionId()
        val time = PhoneRecording.iso(9 * 60 * 60 * 1000L)
        audio.saveChunk(sid, 0, PhoneRecording.wrapWav(byteArrayOf(0, 0)))
        audio.savePendingFinish(sid, time, time, 1)
        return sid to File(context.noBackupFilesDir, "wear-audio/$sid")
    }

    private fun discard(scenario: ActivityScenario<RecordActivity>) {
        scenario.onActivity { activity ->
            val button = findText(activity.window.decorView, context.getString(R.string.record_discard)) as Button
            assertTrue(button.isEnabled)
            assertTrue(button.performClick())
        }
    }

    private fun visible(scenario: ActivityScenario<RecordActivity>, label: Int): Boolean {
        var shown = false
        scenario.onActivity { shown = findText(it.window.decorView, context.getString(label)) != null }
        return shown
    }

    private fun findText(view: View, text: String): TextView? {
        if (!view.isShown) return null
        if (view is TextView && view.text.toString().equals(text, ignoreCase = true)) return view
        if (view is ViewGroup) {
            for (i in 0 until view.childCount) findText(view.getChildAt(i), text)?.let { return it }
        }
        return null
    }

    private fun await(condition: () -> Boolean) {
        val until = SystemClock.uptimeMillis() + 5_000
        while (!condition()) {
            assertTrue("Timed out waiting for the recording list", SystemClock.uptimeMillis() < until)
            SystemClock.sleep(25)
        }
    }
}
