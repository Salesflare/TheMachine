package computer.themachine.app.wear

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
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import androidx.wear.compose.material3.MaterialTheme
import androidx.wear.compose.material3.Text
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.withTimeoutOrNull

/** The robot at work, big ([small]: leaving room for a button), with the step under him. A still picture while the watch's animations are off. */
@Composable
internal fun RobotAtWork(look: String, step: String, small: Boolean = false) {
    val width = (LocalConfiguration.current.screenWidthDp * if (small) 0.3f else 0.48f).coerceAtMost(120f)
    Column(modifier = Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
        Robot(RobotPose.work(look), Modifier.size(width.dp, (width * 0.95f).dp), moves = !LocalDim.current)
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
