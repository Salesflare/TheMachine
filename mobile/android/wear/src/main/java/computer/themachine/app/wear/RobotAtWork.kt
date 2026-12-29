package computer.themachine.app.wear

import android.provider.Settings
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.FilterQuality
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.imageResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import androidx.wear.compose.material3.MaterialTheme
import androidx.wear.compose.material3.Text
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.withTimeoutOrNull

/** What the robot does while The Machine works on a to-do: a strip of frames side by side (brand/work-*.webp). */
internal enum class WorkLook(val strip: Int, val frames: Int, val frameMs: Long) {
    READ(R.drawable.robot_work_read, 12, 200),
    THINK(R.drawable.robot_work_think, 12, 200),
    TYPE(R.drawable.robot_work_type, 8, 100);

    companion object {
        /** The Machine's own word for it; one this app doesn't know yet: he thinks. */
        fun of(look: String): WorkLook = when (look) {
            "read" -> READ
            "type" -> TYPE
            else -> THINK
        }
    }
}

/** The robot at work, big ([small]: leaving room for a button), with the step under him. A still picture while the watch's animations are off. */
@Composable
internal fun RobotAtWork(look: String, step: String, small: Boolean = false) {
    val work = WorkLook.of(look)
    val strip = ImageBitmap.imageResource(work.strip)
    val resolver = LocalContext.current.contentResolver
    val moves = remember { Settings.Global.getFloat(resolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) > 0f }
    val owner = LocalLifecycleOwner.current
    var frame by remember(work) { mutableIntStateOf(0) }
    if (moves && !LocalDim.current) {
        LaunchedEffect(work, owner) {
            owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
                while (true) {
                    delay(work.frameMs)
                    frame = (frame + 1) % work.frames
                }
            }
        }
    }
    val width = (LocalConfiguration.current.screenWidthDp * if (small) 0.3f else 0.48f).coerceAtMost(120f)
    Column(modifier = Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
        Canvas(Modifier.size(width.dp, (width * 0.95f).dp)) {
            val one = strip.width / work.frames
            drawImage(
                strip,
                srcOffset = IntOffset(frame * one, 0),
                srcSize = IntSize(one, strip.height),
                dstSize = IntSize(size.width.toInt(), size.height.toInt()),
                filterQuality = FilterQuality.High,
            )
        }
        Spacer(Modifier.height(4.dp))
        // Always the room of two lines, the step in its middle: a longer one never moves the buttons under a finger
        val style = MaterialTheme.typography.labelMedium
        val room = with(LocalDensity.current) { (style.lineHeight * 2).toDp() }
        Box(Modifier.heightIn(min = if (small) room / 2 else room).padding(horizontal = 8.dp), contentAlignment = Alignment.Center) {
            Text(
                text = step,
                color = WearColors.Primary,
                style = style,
                textAlign = TextAlign.Center,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
            )
        }
    }
}

/**
 * A to-do is open while The Machine works on something: ask the phone for the step again and again, so the robot follows
 * along. Only on screen, one ask at a time (the next one after its answer), and it ends with the last run.
 */
@Composable
internal fun AskWhileWorking(state: WatchTodosState, phoneConnected: Boolean) {
    val context = LocalContext.current
    val owner = LocalLifecycleOwner.current
    val updatedAt by rememberUpdatedState(state.updatedAt)
    if (state.preparing == 0 || !phoneConnected) return
    LaunchedEffect(owner) {
        owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            while (true) {
                val before = updatedAt
                PhoneBridge.askNow(context)
                withTimeoutOrNull(WatchProtocol.STEP_WAIT_MS) {
                    snapshotFlow { updatedAt }.first { it != before }
                }
                delay(WatchProtocol.STEP_ASK_MS)
            }
        }
    }
}
