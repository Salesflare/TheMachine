package computer.themachine.app.wear

import android.graphics.Bitmap
import android.graphics.Canvas
import androidx.activity.ComponentActivity
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.test.assertCountEquals
import androidx.compose.ui.test.click
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasScrollAction
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithContentDescription
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollToNode
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipeUp
import androidx.wear.compose.material3.AppScaffold
import androidx.wear.compose.material3.TimeSource
import androidx.wear.compose.material3.TimeText
import java.io.File
import java.io.FileOutputStream
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/** The main screen (the to-dos) and Talk as a chat, on a large and a small round watch; -PcaptureShots=true keeps pictures. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
abstract class WatchMainAndTalkTest(private val size: String) {
    @get:Rule
    val rule = createAndroidComposeRule<ComponentActivity>()

    private fun show(name: String?, clock: Boolean = true, content: @Composable () -> Unit) {
        val time = object : TimeSource {
            @Composable
            override fun currentTime(): String = "10:09"
        }
        rule.setContent { MachineWearTheme { AppScaffold(timeText = { if (clock) TimeText(timeSource = time) }) { content() } } }
        rule.waitForIdle()
        if (name != null) shot(name)
    }

    private fun shot(name: String) {
        rule.waitForIdle()
        if (System.getProperty("captureShots") != "true") return
        val root = rule.activity.window.decorView.rootView
        val out = Bitmap.createBitmap(root.width, root.height, Bitmap.Config.ARGB_8888)
        rule.runOnIdle { Canvas(out).also { it.drawColor(0xFF000000.toInt()) }.let { root.draw(it) } }
        val dir = File(System.getProperty("shotsDir") ?: "shots").also { it.mkdirs() }
        FileOutputStream(File(dir, "watch-$size-$name.png")).use { out.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    private val day = java.time.LocalDate.now()
    private val todos = WatchTodosState(
        signedIn = true, count = 7, listen = true,
        todos = listOf(
            WatchTodo("t1", "Reply to Sam about Friday", "Confirm 14:00 at the studio", day.plusDays(1).toString()),
            WatchTodo("t2", "Review the Q4 budget notes", "Alex shared updated figures", day.plusDays(3).toString()),
            WatchTodo("t3", "Pay the studio electricity bill", "Due Monday"),
            WatchTodo("t4", "Pick a date with Noor", "She can do Tuesday or Thursday"),
            WatchTodo("t5", "Renew the passport", "It expires in March"),
            WatchTodo("t6", "Book the dentist", "Twice a year"),
        ),
        updatedAt = "2026-12-07T10:00:00Z",
    )

    @Composable
    private fun Main(
        state: WatchTodosState = todos,
        connected: Boolean = true,
        listen: ListenState = ListenState.OFF,
        recording: RecordingUiState = RecordingUiState.Idle,
        did: (String) -> Unit = {},
    ) = HomeScreen(
        todosState = state,
        phoneConnected = connected,
        queuedCount = 0,
        recordingState = recording,
        nowElapsedMsProvider = { 868_000L },
        onTalkClick = { did("talk") },
        onTodosClick = { did("all") },
        onRecordClick = { did("record") },
        onTodoClick = { did(it.id) },
        onAddClick = { did("add") },
        showWatchFaceOffer = true,
        onUseWatchFace = { did("face") },
        listenState = listen,
        onListenToggle = { did("pause") },
        onListenStart = { did("listen") },
        onListenStop = { did("stop listening") },
        onRecordStop = { did("stop recording") },
        listenBattery = if (listen == ListenState.OFF) null else "2.0% an hour\nBattery 92% → 84%",
        listenSince = if (listen == ListenState.OFF) null else "09:12",
    )

    private val pressed = mutableListOf<String>()

    private fun reach(text: String) = rule.onNode(hasScrollAction()).performScrollToNode(hasText(text))

    @Test
    fun theToDosAreTheMainScreenWithAddAndTalkBesideTheRobot() {
        show("main") { Main(did = { pressed += it }) }
        rule.onNodeWithText("Reply to Sam about Friday").assertIsDisplayed().performClick()
        rule.onNodeWithContentDescription("Add a to-do").performClick()
        rule.onNodeWithContentDescription("Talk").performClick()
        rule.onNodeWithText("7").assertIsDisplayed()
        reach("All to-dos · 7")
        rule.onAllNodesWithText("Book the dentist").assertCountEquals(0) // the sixth is on the whole list
        rule.onNodeWithText("All to-dos · 7").performClick()
        reach("Record meeting")
        rule.onNodeWithText("Record meeting").performClick()
        shot("main-end")
        reach("Listen all day")
        rule.onNodeWithText("Listen all day").performClick()
        reach("Use The Machine watch face")
        rule.onNode(hasScrollAction()).performTouchInput { swipeUp() }
        rule.onNodeWithText("Use The Machine watch face").performClick()
        shot("main-face")
        assertEquals(listOf("t1", "add", "talk", "all", "record", "listen", "face"), pressed)
    }

    @Test
    fun aRunningRecordingIsOnTopWithStop() {
        show("main-recording") { Main(recording = RecordingUiState.Recording("rec1", 0L, "2026-12-07T10:00:00Z"), did = { pressed += it }) }
        rule.onNodeWithText("14:28", useUnmergedTree = true).assertIsDisplayed()
        rule.onNodeWithText("Recording").assertIsDisplayed().performClick()
        rule.onNodeWithContentDescription("Stop").performClick()
        assertEquals(listOf("record", "stop recording"), pressed)
    }

    @Test
    fun listeningIsOnTopWithStopAndSaysSinceWhen() {
        show("main-listening") { Main(listen = ListenState.LISTENING, did = { pressed += it }) }
        rule.onNodeWithText("since 09:12", useUnmergedTree = true).assertIsDisplayed()
        rule.onNodeWithText("Listening").assertIsDisplayed().performClick()
        rule.onNodeWithContentDescription("Stop listening").performClick()
        assertEquals(listOf("pause", "stop listening"), pressed)
        reach("Stop listening")
        rule.onNode(hasScrollAction()).performTouchInput { swipeUp() }
        rule.onNodeWithText("On since 09:12").assertExists()
        shot("main-listening-end")
    }

    @Test
    fun withoutThePhoneItSaysSoAndKeepsTheToDos() {
        show("main-no-phone") { Main(connected = false) }
        rule.onNodeWithText("Phone not connected").assertIsDisplayed()
    }

    @Test
    fun nothingToDoSaysSo() {
        show("main-empty") { Main(state = todos.copy(count = 0, todos = emptyList())) }
        rule.onNodeWithText("All clear").assertIsDisplayed()
        rule.onAllNodesWithText("All to-dos", substring = true).assertCountEquals(0)
    }

    private fun live(
        secs: Int, muted: Boolean = false, asking: Boolean = false, undo: TalkUndoState? = null, todo: String = "", typing: Boolean = true, limit: Int = 1800,
    ) = LiveTalkUiState.Live(
        main = true, muted = muted, elapsedSecs = secs, limitSecs = limit, warnSecs = limit - 60, askingConfirm = asking, undo = undo,
        todoId = if (todo.isEmpty()) "" else "a1b2c3d4e5f60708", todoTitle = todo, typing = typing,
    )

    private var said = 0
    private fun mine(text: String, typed: Boolean = false) = TalkLine.Said("k${said++}", true, text, typed)
    private fun its(text: String) = TalkLine.Said("k${said++}", false, text)
    private fun did(what: String, detail: String = "", until: String = "") = TalkLine.Did("k${said++}", what, detail, until)

    @Composable
    private fun Talk(
        state: LiveTalkUiState, vararg lines: TalkLine, doing: String = "", talking: Boolean = false, look: WordsLook = WordsLook.FULL,
        note: WatchStore.TypedNote? = null, listen: ListenState = ListenState.OFF, recording: RecordingUiState = RecordingUiState.Idle,
    ) = LiveTalkScreen(
        state = state,
        onMuteToggle = { pressed += "mute $it" },
        onEnd = { pressed += "end" },
        onUndo = { pressed += "undo" },
        onStartAgain = { _, _, _ -> pressed += "again" },
        onRequestMic = { _, _, _ -> },
        onDone = { pressed += "todos" },
        words = TalkWords(lines.toList(), doing),
        talking = talking,
        look = look,
        typedNote = note,
        listenState = listen,
        onType = { pressed += "type" },
        onListenStop = { pressed += "stop listening" },
        recordingState = recording,
        nowElapsedMsProvider = { 868_000L },
        onRecordStop = { pressed += "stop recording" },
    )

    @Test
    fun talkShowsBothSidesWithEndMuteAndTheKeyboard() {
        val lines = arrayOf(mine("Am I free then?"), its("Yes, until 15:30. Then you have the budget call with Alex."))
        var talking by mutableStateOf(true)
        show("talk-answers", clock = false) { Talk(live(29, todo = "Reply to Sam about Friday"), *lines, talking = talking) }
        val density = rule.activity.resources.displayMetrics.density
        val top = rule.onNodeWithContentDescription("End").fetchSemanticsNode().boundsInRoot.bottom - 18 * density
        // at rest, no words stand under End
        for (text in listOf("Am I free then?", "Yes, until 15:30. Then you have the budget call with Alex.")) {
            for (node in rule.onAllNodesWithText(text).fetchSemanticsNodes()) assertTrue(node.boundsInRoot.top >= top) // a small watch has scrolled the first away
        }
        talking = false
        rule.onNodeWithContentDescription("Type").performClick()
        rule.onNodeWithContentDescription("Mute").performClick()
        val end = rule.onNodeWithContentDescription("End")
        end.performClick()
        assertEquals(listOf("type", "mute true", "end"), pressed)
        val box = end.fetchSemanticsNode().boundsInRoot
        assertTrue("$box", box.height >= 48 * density - 1 && box.width >= 48 * density - 1)
    }

    @Test
    fun withHisMoodsTheRobotShowsWhoseTurnItIs() {
        val lines = arrayOf(mine("Am I free then?"), its("Yes, until 15:30. Then you have the budget call with Alex."))
        val on = live(29, todo = "Reply to Sam about Friday").copy(moods = true)
        var now by mutableStateOf<LiveTalkUiState>(on)
        var talking by mutableStateOf(false)
        var doing by mutableStateOf("")
        rule.mainClock.autoAdvance = false
        show("talk-mood-calm", clock = false) { Talk(now, *lines, talking = talking, doing = doing) }
        fun then(name: String) { repeat(20) { rule.mainClock.advanceTimeBy(100L); Thread.sleep(25) }; shot(name) } // his pictures come in on a thread of their own
        now = on.copy(heard = true)
        then("talk-mood-listens")
        talking = true
        then("talk-mood-speaks")
        now = on
        talking = false
        doing = "calendar"
        then("talk-mood-looks")
        rule.onNodeWithText("Checking the calendar").assertIsDisplayed()
    }

    @Test
    fun theEndOfChatStandsAboveInAQuieterLook() {
        val before = arrayOf(TalkLine.Said("e1", true, "Is the hall booked for Friday?"), TalkLine.Said("e2", false, "Yes, until 22:00. Robin asked for the key by noon."), TalkLine.Said("e3", true, "Remind me on Friday morning"), TalkLine.Said("e4", false, "I will, at 9:00."))
        var now by mutableStateOf<LiveTalkUiState>(live(3))
        var said by mutableStateOf(emptyList<TalkLine>())
        var look by mutableStateOf(WordsLook.FULL)
        show("talk-earlier", clock = false) { Talk(now, *before, *said.toTypedArray(), look = look) }
        rule.onNodeWithText("I will, at 9:00.").assertIsDisplayed() // it starts at the newest
        said = listOf(mine("What is next?"), its("The budget call with Alex, at 15:30."))
        rule.waitForIdle()
        shot("talk-earlier-and-now")
        rule.onNodeWithText("The budget call with Alex, at 15:30.").assertIsDisplayed()
        look = WordsLook.LOCKED // locked, or off the wrist
        rule.waitForIdle()
        assertEquals(0, rule.onAllNodesWithText("I will, at 9:00.").fetchSemanticsNodes().size)
        look = WordsLook.FULL
        now = LiveTalkUiState.Ended(main = true, reason = "goodbye")
        rule.waitForIdle()
        shot("talk-earlier-ended")
        rule.onNodeWithText("The budget call with Alex, at 15:30.").assertIsDisplayed()
    }

    @Test
    fun lookingUpShowsAFixedLine() {
        val lines = arrayOf(its("Sam asks if Friday at 14:00 still works."), mine("Am I free then?"))
        show("talk-looks-up", clock = false) { Talk(live(21), *lines, doing = "calendar") }
        rule.onNodeWithText("Checking the calendar").assertIsDisplayed()
    }

    @Test
    fun whatTalkDidIsALine() {
        val lines = arrayOf(mine("Move the budget one to Monday"), did("snooze", until = "2027-01-04T08:00:00Z"), mine("And tell Sam yes"), did("draft", "Sam"), did("read"), did("from a later app"))
        show("talk-did", clock = false) { Talk(live(72, asking = true), *lines) }
        rule.onNodeWithText("Draft to Sam is waiting").assertIsDisplayed()
        rule.onNodeWithText("Read you the draft").assertIsDisplayed()
        rule.onNodeWithText("Say yes to send it.").assertIsDisplayed()
    }

    @Test
    fun undoIsTheOneActionWhileItCounts() {
        val undo = TalkUndoState(TalkUndoKind.UNDO, "Sending to Sam in 8 s", 8, "Sam", 1)
        show("talk-undo", clock = false) { Talk(live(84, undo = undo), did("draft", "Sam"), mine("Yes, send it")) }
        rule.onNodeWithText("Sending to Sam in 8 s").assertIsDisplayed()
        rule.onNodeWithText("Undo").performClick()
        rule.onAllNodesWithContentDescription("Mute").assertCountEquals(0)
        assertEquals(listOf("undo"), pressed)
    }

    @Test
    fun aTypedYesIsKeptAwayAndSaysWhy() {
        val lines = arrayOf(mine("A0042-7", typed = true), its("Got it, A0042-7. Shall I send it to Sam?"))
        show("talk-say-aloud", clock = false) { Talk(live(123, asking = true), *lines, note = WatchStore.TypedNote.SAY_YES_ALOUD) }
        rule.onNodeWithText("Say yes aloud to send it.").assertIsDisplayed()
        rule.onNode(hasScrollAction()).performScrollToNode(hasContentDescription("Typed")) // on a small watch a scroll up
        rule.onNodeWithContentDescription("Typed").assertIsDisplayed()
    }

    @Test
    fun listeningAllDayIsSeenInTalkWithStop() {
        show("talk-listening", clock = false) { Talk(live(40, muted = true), its("Hi. Seven to-dos wait for you."), listen = ListenState.LISTENING) }
        rule.onNodeWithText("Listening all day").assertIsDisplayed()
        rule.onNodeWithContentDescription("Stop listening").performClick()
        assertEquals(listOf("stop listening"), pressed)
    }

    @Test
    fun aRecordingStartedDuringTalkIsSeenThereWithStop() {
        show("talk-recording", clock = false) {
            Talk(live(40), its("Hi. Seven to-dos wait for you."), listen = ListenState.LISTENING, recording = RecordingUiState.Recording("rec1", 0L, "2026-12-07T10:00:00Z"))
        }
        rule.onNodeWithText("Recording · 14:28").assertIsDisplayed()
        rule.onNodeWithContentDescription("Stop").performClick()
        assertEquals(listOf("stop recording"), pressed)
    }

    /** Real taps 23 dp above and below the row's middle still reach Pause and Stop; + and Talk keep every tap on themselves. */
    @Test
    fun whatRunsHasRoomForAFinger() {
        show(null) { Main(listen = ListenState.LISTENING, did = { pressed += it }) }
        val dp = rule.activity.resources.displayMetrics.density
        fun box(name: String) = rule.onNodeWithContentDescription(name).fetchSemanticsNode().boundsInRoot
        fun tap(x: Float, y: Float): String {
            pressed.clear()
            rule.onRoot().performTouchInput { click(Offset(x, y)) }
            rule.waitForIdle()
            return pressed.joinToString()
        }
        val pause = rule.onNodeWithText("Listening").fetchSemanticsNode().boundsInRoot
        val stop = box("Stop listening")
        for (y in listOf(stop.center.y - 23 * dp, stop.center.y, stop.center.y + 23 * dp)) {
            assertEquals("pause", tap(pause.center.x, y))
            assertEquals("stop listening", tap(stop.center.x, y))
        }
        assertEquals("stop listening", tap(stop.left + 1, stop.center.y))
        assertTrue(stop.width >= 48 * dp - 1 && stop.height >= 48 * dp - 1 && pause.height >= 48 * dp - 1)
        assertEquals("add", box("Add a to-do").let { tap(it.center.x, it.top + 1) })
        assertEquals("talk", box("Talk").let { tap(it.center.x, it.top + 1) })
    }

    @Test
    fun listeningPausedSaysOnlyThat() {
        show("main-listening-paused") { Main(listen = ListenState.PAUSED) }
        rule.onNodeWithText("Paused").assertIsDisplayed()
        rule.onAllNodesWithText("since 09:12", useUnmergedTree = true).assertCountEquals(0)
    }

    @Test
    fun theLastMinuteCountsDown() {
        show("talk-last-minute", clock = false) { Talk(live(1758), its("Next is the budget. Alex shared new figures.")) }
        rule.onNodeWithText("0:42 left").assertIsDisplayed()
    }

    @Test
    fun alwaysOnKeepsTheWordsDimWithTheTime() {
        val lines = arrayOf(mine("Am I free then?"), its("Yes, until 15:30. Then you have the budget call with Alex."))
        var look by mutableStateOf(WordsLook.FULL)
        show(null, clock = false) { Talk(live(41, todo = "Reply to Sam about Friday").copy(moods = true), *lines, look = look) }
        look = WordsLook.DIM
        shot("talk-always-on")
        rule.onNodeWithText("Yes, until 15:30. Then you have the budget call with Alex.").assertIsDisplayed()
        rule.onAllNodesWithContentDescription("End").assertCountEquals(0) // nothing to press on a screen that doesn't take a tap
        rule.onAllNodesWithContentDescription("Mute").assertCountEquals(0)
        look = WordsLook.OFF_WRIST
        shot("talk-off-wrist")
        rule.onAllNodesWithText("Am I free then?").assertCountEquals(0)
        look = WordsLook.FULL
        rule.onNodeWithText("Yes, until 15:30. Then you have the budget call with Alex.").assertIsDisplayed()
        rule.onNodeWithContentDescription("End").assertIsDisplayed()
    }

    @Test
    fun nothingMovesWhenSomebodySpeaks() {
        val question = mine("Am I free then?")
        val answer = its("Yes, until 15:30. Then you have the budget call with Alex.")
        val on = live(29, todo = "Reply to Sam about Friday").copy(moods = true)
        var now by mutableStateOf<LiveTalkUiState>(on)
        var talking by mutableStateOf(false)
        var doing by mutableStateOf("")
        var lines by mutableStateOf(arrayOf(question, answer))
        show(null, clock = false) { Talk(now, *lines, talking = talking, doing = doing) }
        fun around() = listOf(
            rule.onNodeWithContentDescription("End"), rule.onNodeWithContentDescription("Type"),
            rule.onNodeWithContentDescription(if ((now as LiveTalkUiState.Live).muted) "Unmute" else "Mute"), rule.onNodeWithTag("robot"),
        ).map { it.fetchSemanticsNode().boundsInRoot }
        fun words(line: TalkLine.Said = answer) = rule.onNodeWithText(line.text).fetchSemanticsNode().boundsInRoot
        val stays = around()
        val stand = words()
        fun step(name: String, change: () -> Unit) {
            change()
            shot("talk-still-$name")
            assertEquals(name, stays, around())
            assertEquals(name, stand, words())
        }
        step("heard") { now = on.copy(heard = true) }
        step("looks-up") { now = on; doing = "calendar" }
        step("speaks") { doing = ""; talking = true }
        step("quiet") { talking = false }
        step("thinks") { doing = "look" }
        step("asks-yes") { doing = ""; now = on.copy(askingConfirm = true) }
        step("muted") { now = on.copy(muted = true) }
        step("reconnects") { now = on.copy(reconnecting = true) }
        // A new line stands where the last one stood; the rest of the screen stays
        now = on
        val next = mine("Then tell him yes.")
        lines = arrayOf(question, answer, next)
        rule.waitForIdle()
        assertEquals(stays, around())
        assertEquals(stand.bottom, words(next).bottom, 0.5f)
        // And while the voice speaks that line's end stays put as it grows
        val said = its("I will tell him.")
        talking = true
        lines = arrayOf(question, answer, next, said)
        rule.waitForIdle()
        val more = said.copy(text = said.text + " Anything else you want to go over today, or was that all?")
        lines = arrayOf(question, answer, next, more)
        rule.waitForIdle()
        assertEquals(stays, around())
        assertEquals(stand.bottom, words(more).bottom, 0.5f)
        rule.onAllNodesWithText("Continue on phone").assertCountEquals(0)
    }

    @Test
    fun offTheWristNoWordsShow() {
        show(null, clock = false) { Talk(live(29, todo = "Reply to Sam about Friday"), mine("Am I free then?"), look = WordsLook.OFF_WRIST) }
        rule.onAllNodesWithText("Am I free then?").assertCountEquals(0)
        rule.onAllNodesWithText("Reply to Sam about Friday").assertCountEquals(0)
        rule.onNodeWithContentDescription("End").assertIsDisplayed()
    }

    @Test
    fun anOlderPhoneAppHasNoKeyboardAndShowsTheToDo() {
        show("talk-older-phone", clock = false) { Talk(live(29, todo = "Reply to Sam about Friday", typing = false)) }
        rule.onNodeWithText("Reply to Sam about Friday").assertIsDisplayed()
        rule.onAllNodesWithContentDescription("Type").assertCountEquals(0)
        rule.onNodeWithContentDescription("Mute").assertIsDisplayed()
    }

    @Test
    fun theWordsStayToReadAfterTheEnd() {
        val lines = arrayOf(did("sent", "Sent to Sam"), its("That's all for now. Talk to you later."))
        show("talk-ended", clock = false) { Talk(LiveTalkUiState.Ended(main = true, reason = "goodbye"), *lines) }
        rule.onNodeWithText("Talk ended.").assertIsDisplayed()
        rule.onNodeWithContentDescription("Start again").performClick()
        rule.onNodeWithContentDescription("To-dos").performClick()
        assertEquals(listOf("again", "todos"), pressed)
    }

    @Test
    fun refusedSaysWhy() {
        show("talk-refused") { Talk(LiveTalkUiState.Error("Talk’s minutes for this month are used up. There are new ones on the 1st.")) }
        rule.onNodeWithText("Try again").assertExists()
    }
}

@Config(sdk = [34], qualifiers = "w228dp-h228dp-round-watch-night-xhdpi")
class WatchMainAndTalk45Test : WatchMainAndTalkTest("45")

@Config(sdk = [34], qualifiers = "w204dp-h204dp-round-watch-night-xhdpi")
class WatchMainAndTalk41Test : WatchMainAndTalkTest("41")
