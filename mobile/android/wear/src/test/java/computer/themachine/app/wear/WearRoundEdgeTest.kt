package computer.themachine.app.wear

import androidx.activity.ComponentActivity
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.semantics.getOrNull
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.hasScrollAction
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.text.TextLayoutResult
import androidx.wear.compose.material3.AppScaffold
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import kotlin.math.abs
import kotlin.math.hypot

/**
 * No letter is cut by a round watch's edge: every list screen is scrolled from top to bottom in small steps, and at
 * each step every line of text that stands whole in the middle 70% of the screen's height must lie inside the circle.
 * Above and below that, a line on its way out under the curved edge is normal.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class WearRoundEdgeTest {
    @get:Rule
    val rule = createAndroidComposeRule<ComponentActivity>()

    @Test
    @Config(sdk = [34], qualifiers = "w192dp-h192dp-round-watch-night-xhdpi")
    fun smallWatchNormalText() = check(1f)

    @Test
    @Config(sdk = [34], qualifiers = "w192dp-h192dp-round-watch-night-xhdpi")
    fun smallWatchLargestText() = check(1.24f)

    @Test
    @Config(sdk = [34], qualifiers = "w227dp-h227dp-round-watch-night-xhdpi")
    fun largeWatchNormalText() = check(1f)

    @Test
    @Config(sdk = [34], qualifiers = "w227dp-h227dp-round-watch-night-xhdpi")
    fun largeWatchLargestText() = check(1.24f)

    @Composable
    private fun Home(connected: Boolean = true, listen: ListenState = ListenState.OFF, battery: String? = null, recording: RecordingUiState = RecordingUiState.Idle) = HomeScreen(
        todosState = SampleWatchTodos.copy(listen = true),
        phoneConnected = connected,
        queuedCount = 0,
        recordingState = recording,
        nowElapsedMsProvider = { 0L },
        onTalkClick = {},
        onTodosClick = {},
        onRecordClick = {},
        listenState = listen,
        listenBattery = battery,
        pendingRecordings = 1,
        showWatchFaceOffer = true,
    )

    @Composable
    private fun Record(state: RecordingUiState, connected: Boolean = true) = RecordScreen(
        recordingState = state,
        phoneConnected = connected,
        micGranted = true,
        nowElapsedMsProvider = { 868_000L },
        onStartRecording = {},
        onStopRecording = {},
        onDone = {},
        pending = listOf(PendingRecording("rec1", "2026-12-07T11:02:00Z")),
    )

    private val screens: Map<String, @Composable () -> Unit> = mapOf(
        "home" to { Home() },
        "home, no phone" to { Home(connected = false) },
        "home, listening" to { Home(listen = ListenState.LISTENING, battery = "Battery 100% → 100%") },
        "home, recording" to { Home(recording = RecordingUiState.Recording("rec1", 0L, "2026-12-07T10:00:00Z")) },
        "to-dos" to { TodosListScreen(SampleWatchTodos.copy(count = 5), true, 0) {} },
        "to-dos, no phone" to { TodosListScreen(SampleWatchTodos, false, 0) {} },
        "to-do" to { TodoDetailScreen(SampleWatchTodos.todos.first(), true, {}, {}, {}) },
        "record" to { Record(RecordingUiState.Idle) },
        "record, no phone" to { Record(RecordingUiState.Idle, connected = false) },
    )

    private fun check(fontScale: Float) {
        RuntimeEnvironment.setFontScale(fontScale)
        var shown by mutableStateOf(screens.keys.first())
        rule.setContent { MachineWearTheme { AppScaffold(timeText = {}) { key(shown) { screens.getValue(shown)() } } } }
        val cut = sortedMapOf<String, Int>() // the line -> how near the middle it is already cut, in % of the radius
        for (name in screens.keys) {
            rule.runOnIdle { shown = name }
            var before = ""
            for (step in 0 until 60) {
                rule.waitForIdle()
                val lines = lines()
                for (line in lines.filter { !it.inside }) cut.merge("$name: ${line.text}", line.height, ::minOf)
                val now = lines.joinToString { "${it.text}@${it.top}" }
                if (now == before) break
                before = now
                rule.onNode(hasScrollAction()).performTouchInput {
                    down(center)
                    repeat(4) { moveBy(Offset(0f, -10f), 40) }
                    advanceEventTime(300)
                    up()
                }
            }
        }
        assertEquals("cut by the round edge at $fontScale", emptyMap<String, Int>(), cut)
    }

    private class Line(val text: String, val top: Float, val height: Int, val inside: Boolean)

    /** The lines of text that stand whole in the middle of the screen, and whether each lies inside the circle. */
    private fun lines(): List<Line> {
        val radius = rule.activity.window.decorView.rootView.width / 2f
        val texts = SemanticsMatcher.keyIsDefined(SemanticsActions.GetTextLayoutResult)
        return rule.onAllNodes(texts, useUnmergedTree = true).fetchSemanticsNodes().flatMap { node ->
            val layouts = mutableListOf<TextLayoutResult>()
            rule.runOnIdle { node.config.getOrNull(SemanticsActions.GetTextLayoutResult)?.action?.invoke(layouts) }
            val at = node.layoutInfo.coordinates
            layouts.flatMap { layout ->
                (0 until layout.lineCount).mapNotNull { i ->
                    val a = at.localToRoot(Offset(layout.getLineLeft(i), layout.getLineTop(i)))
                    val b = at.localToRoot(Offset(layout.getLineRight(i), layout.getLineBottom(i)))
                    val far = maxOf(abs(a.y - radius), abs(b.y - radius))
                    if (far > radius * 0.7f) return@mapNotNull null
                    val side = maxOf(abs(a.x - radius), abs(b.x - radius))
                    val text = layout.layoutInput.text.text.substring(layout.getLineStart(i), layout.getLineEnd(i))
                    Line(text.trim(), a.y, (far / radius * 100).toInt(), hypot(side, far) <= radius)
                }
            }
        }
    }
}
