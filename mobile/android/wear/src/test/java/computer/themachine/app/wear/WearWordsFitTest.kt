package computer.themachine.app.wear

import android.content.res.Configuration
import androidx.activity.ComponentActivity
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.semantics.getOrNull
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.hasScrollAction
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.text.TextLayoutResult
import androidx.wear.compose.material3.AppScaffold
import java.util.Locale
import kotlin.math.abs
import kotlin.math.hypot
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/** On a 41 mm watch, in every language and at the largest text size too: no word broken in two, and what runs in two short lines. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [34], qualifiers = "w204dp-h204dp-round-watch-night-xhdpi")
class WearWordsFitTest {
    @get:Rule
    val rule = createAndroidComposeRule<ComponentActivity>()

    private val recording = RecordingUiState.Recording("rec1", 0L, "2026-12-07T10:00:00Z")
    private val talk = LiveTalkUiState.Live(main = true, todoId = "a1b2c3d4e5f60708", todoTitle = "Sam", elapsedSecs = 72, limitSecs = 1800, warnSecs = 1740, typing = true, opensOnPhone = true)

    @Composable
    private fun Home(listen: ListenState = ListenState.OFF, recording: RecordingUiState = RecordingUiState.Idle, connected: Boolean = true, count: Int = 3) = HomeScreen(
        todosState = SampleWatchTodos.copy(listen = true, count = count, todos = SampleWatchTodos.todos.take(count)),
        phoneConnected = connected, queuedCount = 0, recordingState = recording, nowElapsedMsProvider = { 868_000L },
        onTalkClick = {}, onTodosClick = {}, onRecordClick = {}, listenState = listen, listenSince = "10:12 AM", showWatchFaceOffer = true,
    )

    @Composable
    private fun Talk(state: LiveTalkUiState, words: List<TalkLine> = emptyList(), doing: String = "", note: WatchStore.TypedNote? = null, listen: ListenState = ListenState.OFF, recording: RecordingUiState = RecordingUiState.Idle) =
        LiveTalkScreen(
            state, {}, {}, {}, { _, _, _ -> }, { _, _, _ -> }, {}, words = TalkWords(words, doing), typedNote = note, listenState = listen, recordingState = recording, nowElapsedMsProvider = { 868_000L },
        )

    private val todoDetail = TodoDetail(title = "Sam", about = "Sam asks if Friday still works and what to bring along", lead = TodoLead.DONE, done = true, reject = "OK", snooze = listOf("2h" to "17:40"))
    private val todoDraft = TodoDraft("r", "d", "Sam", to = listOf("Sam"), cc = listOf("Noor"), text = "Hi", files = listOf("a.pdf"))

    @Composable
    private fun Todo(detail: TodoDetail, why: String = "") = TodoDetailScreen(SampleWatchTodos.todos.first(), true, {}, {}, {}, open = TodoOpen("t1", detail, why = why), actions = TodoActions(onSnoozeTimes = {}))

    private fun did(vararg kinds: String) = kinds.mapIndexed { n, kind -> TalkLine.Did("d$n", kind, if (kind == "draft") "Sam" else "", if (kind == "snooze") "2027-01-04T08:00:00Z" else "") }

    @Composable
    private fun string(id: Int) = androidx.compose.ui.res.stringResource(id)

    /** The rows of what runs come first: their texts have one line each. */
    private val screens: Map<String, @Composable () -> Unit> = mapOf(
        "home, recording" to { Home(recording = recording) },
        "home, recording paused" to { Home(recording = recording.copy(pausedAtElapsedMs = 800_000L)) },
        "home, listening" to { Home(ListenState.LISTENING) },
        "home, listening paused" to { Home(ListenState.PAUSED) },
        "home, off the wrist" to { Home(ListenState.OFF_WRIST) },
        "home, bedtime" to { Home(ListenState.BEDTIME) },
        "home, no phone" to { Home(connected = false) },
        "home, empty" to { Home(count = 0) },
        "to-dos, no phone" to { TodosListScreen(SampleWatchTodos, false, 0) {} },
        "to-do" to { TodoDetailScreen(SampleWatchTodos.todos.first(), true, {}, {}, {}) },
        "to-do, whole" to { Todo(todoDetail) },
        "to-do, on phone" to { Todo(todoDetail.copy(lead = TodoLead.PHONE)) },
        "to-do, signs in on phone" to { Todo(todoDetail.copy(lead = TodoLead.PHONE, phoneFor = "signin", mood = "needs", question = "Sam")) },
        "to-do, connects on phone" to { Todo(todoDetail.copy(lead = TodoLead.PHONE, phoneFor = "connect")) },
        "to-do, page on phone" to { Todo(todoDetail.copy(lead = TodoLead.PHONE, phoneFor = "page")) },
        "to-do, file on phone" to { Todo(todoDetail.copy(lead = TodoLead.PHONE, phoneFor = "file")) },
        "to-do, skill on phone" to { Todo(todoDetail.copy(lead = TodoLead.PHONE, phoneFor = "skill")) },
        "to-do, unsure" to { Todo(todoDetail, TodoLink.SENT_UNSURE) },
        "to-do, no answer" to { Todo(todoDetail, TodoLink.WHY_REACH) },
        "to-do, older Machine" to { TodoDetailScreen(SampleWatchTodos.todos.first(), true, {}, {}, {}, open = TodoOpen("t1", old = true, sureOld = true)) },
        "to-do, draft" to { DraftScreen(todoDraft, TodoOpen("t1", todoDetail, read = setOf("r/d"), why = TodoLink.WHY_CHANGED), true, {}, {}, {}) },
        "to-do, long draft" to { DraftScreen(todoDraft.copy(long = true), TodoOpen("t1", todoDetail), true, {}, {}, {}) },
        "to-do, chat" to { TodoChatScreen("Sam", TodoOpen("t1", todoDetail, TodoChat(more = true, unavailable = true)), null, true, false, {}, {}, {}) },
        "to-do, chat stopped" to { TodoChatScreen("Sam", TodoOpen("t1", todoDetail.copy(lead = TodoLead.PHONE, phoneFor = "signin", mood = "needs"), TodoChat()), null, true, false, {}, {}, {}) },
        "to-do, chat works" to { TodoChatScreen("Sam", TodoOpen("t1", todoDetail, TodoChat(), pressed = "say"), null, true, false, {}, {}, {}) },
        "talk" to { Talk(talk) },
        "talk, calendar" to { Talk(talk, did("read", "read_step", "draft", "dismiss"), "calendar") },
        "talk, messages" to { Talk(talk, did("snooze", "rename", "reopen"), "messages") },
        "talk, to-dos" to { Talk(talk, did("do_it", "added", "mark_done"), "todos") },
        "talk, asks" to { Talk(talk, did("sent", "failed", "undone"), "ask") },
        "talk, aloud" to { Talk(talk.copy(askingConfirm = true), note = WatchStore.TypedNote.SAY_YES_ALOUD) },
        "talk, not passed on" to { Talk(talk, note = WatchStore.TypedNote.NOT_PASSED_ON) },
        "talk, listening" to { Talk(talk.copy(elapsedSecs = 1758), listen = ListenState.LISTENING) },
        "talk, recording" to { Talk(talk.copy(muted = true), recording = recording) },
        "talk, no phone" to { Talk(LiveTalkUiState.PhoneNotConnected()) },
        "talk, refused" to { Talk(LiveTalkUiState.Error(string(R.string.talk_recording_active))) },
        "talk, microphone" to { Talk(LiveTalkUiState.Error(string(R.string.talk_mic_required), needsMicPermission = true)) },
        "talk, ended" to { Talk(LiveTalkUiState.Ended(main = true, reason = "goodbye"), did("sent")) },
        "record" to { RecordScreen(recordingState = RecordingUiState.Idle, phoneConnected = false, micGranted = true, nowElapsedMsProvider = { 0L }, onStartRecording = {}, onStopRecording = {}, onDone = {}, pending = listOf(PendingRecording("rec1", "2026-12-07T11:02:00Z"))) },
        "recording" to { RecordScreen(recordingState = recording, phoneConnected = true, micGranted = true, nowElapsedMsProvider = { 868_000L }, onStartRecording = {}, onStopRecording = {}, onDone = {}) },
    )

    @Test
    fun normalText() = check(1f)

    @Test
    fun largestText() = check(1.24f)

    private fun check(font: Float) {
        RuntimeEnvironment.setFontScale(font)
        var language by mutableStateOf("en")
        var shown by mutableStateOf(screens.keys.first())
        rule.setContent {
            val config = Configuration(LocalConfiguration.current).apply { setLocale(Locale.forLanguageTag(language)) }
            val context = LocalContext.current.createConfigurationContext(config)
            CompositionLocalProvider(LocalConfiguration provides config, LocalContext provides context) {
                MachineWearTheme { AppScaffold(timeText = {}) { key(shown, language) { screens.getValue(shown)() } } }
            }
        }
        val wrong = sortedSetOf<String>()
        for (tag in LANGUAGES) for (name in screens.keys) {
            rule.runOnIdle {
                language = tag
                shown = name
            }
            var before = ""
            for (step in 0 until 12) {
                rule.waitForIdle()
                val texts = texts()
                for ((layout, _) in texts) brokenWord(layout)?.let { wrong += "$tag, $name: $it" }
                val now = texts.joinToString { (layout, at) -> "${layout.layoutInput.text.text}@$at" }
                if (step == 0 && name.startsWith("home, ") && ("recording" in name || "listening" in name || "wrist" in name || "bedtime" in name)) rows(texts).let { wrong += it.map { said -> "$tag, $name: $said" } }
                if (now == before) break
                before = now
                val scrolls = rule.onAllNodes(hasScrollAction())
                if (scrolls.fetchSemanticsNodes().isEmpty()) break
                scrolls[0].performTouchInput {
                    down(center)
                    repeat(4) { moveBy(Offset(0f, if (name.startsWith("talk")) 30f else -30f), 40) }
                    advanceEventTime(300)
                    up()
                }
            }
        }
        assertEquals("at $font", "", wrong.joinToString("\n"))
    }

    /** What runs: at most two texts above the robot's row, each one whole line; and the first to-do's title is inside the circle. */
    private fun rows(texts: List<Pair<TextLayoutResult, Offset>>): List<String> {
        val out = mutableListOf<String>()
        val title = SampleWatchTodos.todos.first().title
        val radius = rule.onRoot().fetchSemanticsNode().size.width / 2f
        val rows = texts.filter { (it, at) -> at.y < radius * 0.75f && it.layoutInput.text.text != "3" } // not the robot's count
        if (rows.isEmpty() || rows.size > 2) out += "${rows.size} texts: ${rows.map { it.first.layoutInput.text.text }}"
        for ((layout, _) in rows) if (layout.lineCount > 1 || layout.hasVisualOverflow || layout.isLineEllipsized(0)) out += "not one whole line: ${layout.layoutInput.text.text}"
        val first = texts.firstOrNull { it.first.layoutInput.text.text == title } ?: return out + "the first to-do isn't in view"
        val (layout, at) = first
        for (line in 0 until layout.lineCount) {
            val side = maxOf(abs(at.x + layout.getLineLeft(line) - radius), abs(at.x + layout.getLineRight(line) - radius))
            if (hypot(side, at.y + layout.getLineBottom(line) - radius) > radius) out += "the first to-do is cut: line ${line + 1}"
        }
        return out
    }

    private fun texts(): List<Pair<TextLayoutResult, Offset>> =
        rule.onAllNodes(SemanticsMatcher.keyIsDefined(SemanticsActions.GetTextLayoutResult), useUnmergedTree = true).fetchSemanticsNodes().flatMap { node ->
            val layouts = mutableListOf<TextLayoutResult>()
            rule.runOnIdle { node.config.getOrNull(SemanticsActions.GetTextLayoutResult)?.action?.invoke(layouts) }
            layouts.map { it to node.positionInRoot }
        }

    private companion object {
        val LANGUAGES = listOf("en", "de", "es", "fr", "it", "ja", "ko", "nl", "pt-BR", "ru", "zh-CN")
    }
}
