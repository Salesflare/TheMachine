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
import androidx.compose.ui.test.hasClickAction
import androidx.compose.ui.test.hasScrollAction
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onRoot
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
    fun smallWatchNormalTextOpens() = checkOpenings(1f)

    @Test
    @Config(sdk = [34], qualifiers = "w192dp-h192dp-round-watch-night-xhdpi")
    fun smallWatchLargestText() = check(1.24f)

    @Test
    @Config(sdk = [34], qualifiers = "w192dp-h192dp-round-watch-night-xhdpi")
    fun smallWatchLargestTextOpens() = checkOpenings(1.24f)

    @Test
    @Config(sdk = [34], qualifiers = "w227dp-h227dp-round-watch-night-xhdpi")
    fun largeWatchNormalText() = check(1f)

    @Test
    @Config(sdk = [34], qualifiers = "w227dp-h227dp-round-watch-night-xhdpi")
    fun largeWatchNormalTextOpens() = checkOpenings(1f)

    @Test
    @Config(sdk = [34], qualifiers = "w227dp-h227dp-round-watch-night-xhdpi")
    fun largeWatchLargestText() = check(1.24f)

    @Test
    @Config(sdk = [34], qualifiers = "w227dp-h227dp-round-watch-night-xhdpi")
    fun largeWatchLargestTextOpens() = checkOpenings(1.24f)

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
    private fun Record(state: RecordingUiState, connected: Boolean = true, waiting: Boolean = true) = RecordScreen(
        recordingState = state,
        phoneConnected = connected,
        micGranted = true,
        nowElapsedMsProvider = { 868_000L },
        onStartRecording = {},
        onStopRecording = {},
        onDone = {},
        pending = if (waiting) listOf(PendingRecording("rec1", "2026-12-07T11:02:00Z")) else emptyList(),
    )

    private val talk = LiveTalkUiState.Live(main = true, todoId = "a1b2c3d4e5f60708", todoTitle = "Reply to Sam", elapsedSecs = 1752, typing = true, opensOnPhone = true)
    private val words = TalkWords(
        (1..4).flatMap {
            listOf(
                TalkLine.Said("a$it", true, "Can you move the budget review to Monday morning, and tell Sam that Friday works?"),
                TalkLine.Did("b$it", "added", "Ask Noor for the venue contract"),
                TalkLine.Said("c$it", false, "Moved. Your Monday is free until eleven, then you have the call with Alex about the new figures."),
            )
        },
    )

    private val screens: Map<String, @Composable () -> Unit> = mapOf(
        "home" to { Home() },
        "home, no phone" to { Home(connected = false) },
        "home, listening" to { Home(listen = ListenState.LISTENING, battery = "Battery 100% → 100%") },
        "home, recording" to { Home(recording = RecordingUiState.Recording("rec1", 0L, "2026-12-07T10:00:00Z")) },
        "to-dos" to { TodosListScreen(SampleWatchTodos.copy(count = 5), true, 0) {} },
        "to-dos, no phone" to { TodosListScreen(SampleWatchTodos, false, 0) {} },
        "to-do" to { TodoDetailScreen(SampleWatchTodos.todos.first(), true, {}, {}, {}) },
        "talk, words" to { Talk(talk) },
        "talk, everything at once" to { Talk(talk.copy(askingConfirm = true, muted = true), ListenState.LISTENING) },
        "record" to { Record(RecordingUiState.Idle) },
        "record, no phone" to { Record(RecordingUiState.Idle, connected = false) },
    )

    @Composable
    private fun Talk(state: LiveTalkUiState, listen: ListenState = ListenState.OFF) = LiveTalkScreen(
        state = state,
        words = if (state is LiveTalkUiState.Live) words else TalkWords(),
        listenState = listen,
        onMuteToggle = {},
        onEnd = {},
        onUndo = {},
        onStartAgain = { _, _, _ -> },
        onRequestMic = { _, _, _ -> },
        onDone = {},
        onTakeOver = { _, _, _ -> },
    )

    /** What the screens show when they open: the main button of each must be whole, or null when it has none. */
    private val openings: Map<String, Pair<String?, @Composable () -> Unit>> = mapOf(
        "home" to (null to { Home() }),
        "home, no phone" to (null to { Home(connected = false) }),
        "to-dos" to (null to { TodosListScreen(SampleWatchTodos, true, 0) {} }),
        "to-dos, no phone" to (null to { TodosListScreen(SampleWatchTodos, false, 0) {} }),
        "to-do" to ("Talk" to { TodoDetailScreen(SampleWatchTodos.todos.first(), true, {}, {}, {}) }),
        "to-do, no phone" to ("Talk" to { TodoDetailScreen(SampleWatchTodos.todos.first(), false, {}, {}, {}) }),
        "record" to ("Start recording" to { Record(RecordingUiState.Idle, waiting = false) }),
        "record, no phone" to ("Start recording" to { Record(RecordingUiState.Idle, connected = false, waiting = false) }),
        "recording" to ("Pause" to { Record(RecordingUiState.Recording("rec1", 0L, "2026-12-07T10:00:00Z")) }),
        "recording, no phone" to ("Pause" to { Record(RecordingUiState.Recording("rec1", 0L, "2026-12-07T10:00:00Z"), connected = false) }),
        "talk, before a call" to ("Talk" to { Talk(LiveTalkUiState.Idle) }),
        "talk, no phone" to ("Try again" to { Talk(LiveTalkUiState.PhoneNotConnected()) }),
        "talk, not ready" to ("Try again" to { Talk(LiveTalkUiState.Error("Talk live isn’t ready on your Machine. Check Settings, General, Voice input.", main = true)) }),
        "talk, microphone" to ("Allow mic" to { Talk(LiveTalkUiState.Error(rule.activity.getString(R.string.talk_mic_required), main = true, needsMicPermission = true)) }),
    )

    private fun checkOpenings(fontScale: Float) {
        RuntimeEnvironment.setFontScale(fontScale)
        var shown by mutableStateOf(openings.keys.first())
        rule.setContent { MachineWearTheme { AppScaffold(timeText = {}) { key(shown) { openings.getValue(shown).second() } } } }
        val cut = mutableListOf<String>()
        for ((name, opening) in openings) {
            rule.runOnIdle { shown = name }
            rule.waitForIdle()
            val lines = lines(1.5f)
            // a row that comes in at the bottom is drawn smaller and dimmer; what is at (nearly) full size must be whole
            // (the main screen without the phone: the first to-do comes in at the very bottom, a turn of the crown away)
            for (line in lines) if (!line.inside && line.scale > 0.9f && !(name == "home, no phone" && line.height > 85)) cut += "$name: ${line.text} (${line.height}%, ${line.scale})"
            val main = opening.first ?: continue
            val label = lines.filter { it.whole == main }
            if (label.isEmpty() || label.any { !it.inside }) cut += "$name: button $main ${label.map { "${it.height}%, ${it.scale}" }}"
            if (name == "talk, before a call") { // its only button sits in the middle, so its corners are whole too
                val button = rule.onNode(hasClickAction()).fetchSemanticsNode().boundsInRoot
                val middle = rule.onRoot().fetchSemanticsNode().boundsInRoot.center.y
                if (kotlin.math.abs(button.center.y - middle) > 2f) cut += "$name: button at ${button.center.y}, not $middle"
            }
        }
        assertEquals("cut when the screen opens at $fontScale", "", cut.joinToString("; "))
    }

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

    private class Line(val text: String, val whole: String, val top: Float, val height: Int, val scale: Float, val inside: Boolean)

    /** The lines of text that stand whole in the middle of the screen, and whether each lies inside the circle. */
    private fun lines(within: Float = 0.7f): List<Line> {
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
                    if (far > radius * within || abs(a.y - radius) > radius && abs(b.y - radius) > radius) return@mapNotNull null
                    val side = maxOf(abs(a.x - radius), abs(b.x - radius))
                    val text = layout.layoutInput.text.text.substring(layout.getLineStart(i), layout.getLineEnd(i))
                    Line(text.trim(), layout.layoutInput.text.text, a.y, (far / radius * 100).toInt(), (b.y - a.y) / (layout.getLineBottom(i) - layout.getLineTop(i)), hypot(side, far) <= radius)
                }
            }
        }
    }
}
