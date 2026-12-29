package computer.themachine.app.wear

import android.app.KeyguardManager
import android.content.Context
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.hardware.display.DisplayManager
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import android.view.Display
import androidx.activity.compose.LocalActivity
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.compositionLocalOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.drawWithContent
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Rect
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.ColorFilter
import androidx.compose.ui.graphics.ColorMatrix
import androidx.compose.ui.graphics.Paint
import androidx.compose.ui.graphics.withSaveLayer
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalView
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.wear.ambient.AmbientLifecycleObserver

/**
 * How the owner's words stand on the screen: in full, dim and still on an always-on screen (Wear OS 6 keeps our app there), or
 * not at all, because the watch is locked or off the wrist, or the app isn't on the screen.
 */
enum class WordsLook(val visible: Boolean) { FULL(true), DIM(true), LOCKED(false), OFF_WRIST(false), AWAY(false) }

/** Judges [WordsLook]. A watch whose wrist sensor is missing, silent or flickers counts as worn: off is [OFF_MS] of nothing but off. */
class WordsRule(private val clockMs: () -> Long) {
    private var offSince = -1L

    fun wrist(on: Boolean) {
        if (on) offSince = -1 else if (offSince < 0) offSince = clockMs()
    }

    fun look(onScreen: Boolean, displayOn: Boolean, locked: Boolean): WordsLook = when {
        !onScreen -> WordsLook.AWAY
        locked -> WordsLook.LOCKED
        offSince >= 0 && clockMs() - offSince >= OFF_MS -> WordsLook.OFF_WRIST
        displayOn -> WordsLook.FULL
        else -> WordsLook.DIM
    }

    companion object {
        const val OFF_MS = 4_000L
    }
}

/** How long a Talk's words stood in each [WordsLook], for its numbers: the seconds they weren't there in full, and why. */
class WordsTimes(private val clockMs: () -> Long) {
    private val ms = LongArray(WordsLook.entries.size)
    private var now = WordsLook.AWAY
    private var since = clockMs()

    @Synchronized
    fun now(look: WordsLook) {
        val at = clockMs()
        ms[now.ordinal] += at - since
        since = at
        now = look
    }

    @Synchronized
    fun startOver() {
        ms.fill(0)
        since = clockMs()
    }

    @Synchronized
    fun secs(look: WordsLook): Int {
        now(now)
        return Math.round(ms[look.ordinal] / 1000f)
    }
}

/** [WordsRule] with this watch's screen, lock and wrist sensor. [times]: counted there (Talk's own screen). */
@Composable
internal fun rememberWordsLook(times: WordsTimes? = null): WordsLook {
    val context = LocalContext.current
    val owner = LocalLifecycleOwner.current
    var shown by remember { mutableStateOf(WordsLook.AWAY) }
    DisposableEffect(owner) {
        val rule = WordsRule { SystemClock.elapsedRealtime() }
        val displays = context.getSystemService(DisplayManager::class.java)
        val keyguard = context.getSystemService(KeyguardManager::class.java)
        val sensors = context.getSystemService(Context.SENSOR_SERVICE) as? SensorManager
        val later = Handler(Looper.getMainLooper())
        fun look() {
            val display = displays?.getDisplay(Display.DEFAULT_DISPLAY)
            shown = rule.look(
                onScreen = owner.lifecycle.currentState.isAtLeast(Lifecycle.State.STARTED), // always-on may pause it
                displayOn = display == null || display.state == Display.STATE_ON,
                locked = keyguard?.isDeviceLocked == true,
            )
            times?.now(shown)
        }
        val life = LifecycleEventObserver { _, _ -> look() }
        val screen = object : DisplayManager.DisplayListener {
            override fun onDisplayAdded(id: Int) = Unit
            override fun onDisplayRemoved(id: Int) = Unit
            override fun onDisplayChanged(id: Int) = look()
        }
        val body = object : SensorEventListener {
            override fun onSensorChanged(event: SensorEvent) {
                val on = event.values.firstOrNull() != 0f
                rule.wrist(on)
                later.removeCallbacksAndMessages(null)
                look() // back on the wrist, or a lock that came with taking it off
                if (!on) later.postDelayed({ look() }, WordsRule.OFF_MS)
            }

            override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) = Unit
        }
        owner.lifecycle.addObserver(life)
        displays?.registerDisplayListener(screen, null)
        sensors?.getDefaultSensor(Sensor.TYPE_LOW_LATENCY_OFFBODY_DETECT)?.let { runCatching { sensors.registerListener(body, it, SensorManager.SENSOR_DELAY_NORMAL) } }
        look()
        onDispose {
            owner.lifecycle.removeObserver(life)
            displays?.unregisterDisplayListener(screen)
            sensors?.unregisterListener(body)
            later.removeCallbacksAndMessages(null)
            times?.now(WordsLook.AWAY)
        }
    }
    return shown
}

/** The screen stays on while [on]: a Talk is read as much as heard, and nobody touches the watch meanwhile. */
@Composable
internal fun KeepScreenOn(on: Boolean) {
    val view = LocalView.current
    DisposableEffect(view, on) {
        view.keepScreenOn = on
        onDispose { view.keepScreenOn = false }
    }
}

/**
 * A Talk stays there on an always-on screen before Wear OS 6 too: such a watch shows its face instead, unless the app asks. Only
 * [on]: the rest of the app goes away with the screen, as it always did.
 */
@Composable
internal fun StayOnAlwaysOn(on: Boolean) {
    val activity = LocalActivity.current
    if (!on || activity == null || Build.VERSION.SDK_INT >= 36) return
    val owner = LocalLifecycleOwner.current
    DisposableEffect(activity, owner) {
        val ambient = AmbientLifecycleObserver(activity, object : AmbientLifecycleObserver.AmbientLifecycleCallback {})
        owner.lifecycle.addObserver(ambient)
        onDispose {
            owner.lifecycle.removeObserver(ambient)
            if (owner.lifecycle.currentState != Lifecycle.State.DESTROYED) runCatching { // it takes no "no more" but its own end
                ambient.onPause(owner)
                ambient.onStop(owner)
                ambient.onDestroy(owner)
            }
        }
    }
}

/** The screen is always-on now: nothing moves, and nothing counts as read. */
internal val LocalDim = compositionLocalOf { false }

/** A page of a to-do's words, as [look] has it. */
@Composable
internal fun WordsPage(look: WordsLook, content: @Composable () -> Unit) {
    val dim = look == WordsLook.DIM
    CompositionLocalProvider(LocalDim provides dim) { Box(Modifier.fillMaxSize().alwaysOn(dim)) { content() } }
}

/** For an always-on screen: gray and dim. */
internal fun Modifier.alwaysOn(on: Boolean): Modifier = if (!on) this else drawWithContent {
    val paint = Paint().apply {
        alpha = 0.85f // Wear OS 6 dims an always-on app itself, a few seconds later
        colorFilter = ColorFilter.colorMatrix(ColorMatrix().apply { setToSaturation(0f) })
    }
    drawContext.canvas.withSaveLayer(Rect(Offset.Zero, Size(size.width, size.height)), paint) { drawContent() }
}
