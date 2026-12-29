package computer.themachine.app.wear

import android.provider.Settings
import androidx.compose.foundation.Canvas
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.FilterQuality
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.imageResource
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import kotlinx.coroutines.delay

/**
 * What the robot does in Talk while the Machine has his moods on (robot_moods): a strip of pictures, the three of the way
 * in first, then his own ([frameMs] each). Calm has none of that: his still, and a blink.
 */
internal enum class TalkMood(val strip: Int, val frameMs: Long) {
    CALM(R.drawable.robot_mood_calm, 100), LISTENS(R.drawable.robot_mood_listen, 200), SPEAKS(R.drawable.robot_mood_speak, 100), LOOKS(R.drawable.robot_mood_look, 200);

    companion object {
        /** Whose turn it is, from what Talk already knows: the voice sounds here, the phone hears the owner, or a tool runs. */
        fun of(live: LiveTalkUiState.Live?, talking: Boolean, doing: String): TalkMood = when {
            live == null || live.reconnecting -> CALM
            talking -> SPEAKS
            live.heard && !live.muted -> LISTENS
            doing.isNotEmpty() -> LOOKS
            else -> CALM
        }
    }
}

/** One picture: [frame] of [mood]'s strip. */
internal data class MoodPicture(val mood: TalkMood, val frame: Int)

/** From one mood to the next through the calm pose: seven pictures of 70 ms, one at a time. [deep]: 0 calm, 4 in his mood. */
internal data class MoodStep(val at: TalkMood = TalkMood.CALM, val deep: Int = 0, val frame: Int = 0) {
    val picture: MoodPicture
        get() = when {
            deep == 0 -> MoodPicture(TalkMood.CALM, when (frame) { BLINK, BLINK + 2 -> 1; BLINK + 1 -> 2; else -> 0 })
            deep < IN -> MoodPicture(at, deep - 1)
            else -> MoodPicture(at, WAY + frame)
        }
    val ms: Long get() = if (deep == IN || deep == 0 && at == TalkMood.CALM) at.frameMs else WAY_MS

    fun next(want: TalkMood): MoodStep = when {
        at != want && deep > 1 -> copy(deep = deep - 1, frame = 0)
        at != want && deep == 1 -> MoodStep(want)
        at != want -> MoodStep(want, if (want == TalkMood.CALM) 0 else 1)
        at == TalkMood.CALM -> copy(frame = (frame + 1) % (BLINK + 3))
        deep < IN -> copy(deep = deep + 1, frame = 0)
        else -> copy(frame = (frame + 1) % LOOP)
    }

    companion object {
        const val WAY = 3
        const val IN = 4
        const val LOOP = 12
        const val WAY_MS = 70L
        const val BLINK = 40

        /** Without motion: one still picture of the mood. */
        fun still(mood: TalkMood) = MoodStep(mood, if (mood == TalkMood.CALM) 0 else IN)
    }
}

/** The robot under Talk's words, in his mood. [moves] false (always-on, or Talk ended): he stands calm. */
@Composable
internal fun MoodRobot(mood: TalkMood, moves: Boolean, modifier: Modifier) {
    val strips = TalkMood.entries.associateWith { ImageBitmap.imageResource(it.strip) }
    val resolver = LocalContext.current.contentResolver
    val animated = remember { Settings.Global.getFloat(resolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) > 0f }
    val owner = LocalLifecycleOwner.current
    val want by rememberUpdatedState(mood)
    var step by remember { mutableStateOf(MoodStep()) }
    if (moves && animated) {
        LaunchedEffect(owner) {
            owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
                while (true) {
                    delay(step.ms)
                    step = step.next(want)
                }
            }
        }
    }
    val now = (if (moves && animated) step else MoodStep.still(if (moves) mood else TalkMood.CALM)).picture
    Canvas(modifier) {
        val strip = strips.getValue(now.mood)
        val one = strip.height * 240 / 228
        drawImage(
            strip,
            srcOffset = IntOffset(now.frame * one, 0),
            srcSize = IntSize(one, strip.height),
            dstSize = IntSize(size.width.toInt(), size.height.toInt()),
            filterQuality = FilterQuality.High,
        )
    }
}
