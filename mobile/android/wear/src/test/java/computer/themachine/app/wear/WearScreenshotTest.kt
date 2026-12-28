package computer.themachine.app.wear

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Path
import androidx.activity.ComponentActivity
import androidx.compose.runtime.Composable
import androidx.compose.ui.test.assertCountEquals
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.hasScrollAction
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollToNode
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipeUp
import androidx.wear.compose.material3.AppScaffold
import androidx.wear.compose.material3.TimeSource
import androidx.wear.compose.material3.TimeText
import java.io.File
import java.io.FileOutputStream
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import kotlin.math.hypot

/**
 * Robolectric + Compose UI tests for the Wear OS screens on round and square watch displays.
 * When run with -PcaptureShots=true, saves round light-on-dark PNG screenshots under shots/.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [34], qualifiers = "w227dp-h227dp-round-watch-night-xhdpi")
class WearScreenshotTest {
    @get:Rule
    val rule = createAndroidComposeRule<ComponentActivity>()

    private val fixedClock = object : TimeSource {
        @Composable
        override fun currentTime(): String = "10:09"
    }

    /** Renders [content]; with -PcaptureShots=true also saves it as shots/[filename] (null: render only). */
    private fun renderRound(filename: String?, content: @Composable () -> Unit) {
        rule.setContent {
            MachineWearTheme {
                AppScaffold(timeText = { TimeText(timeSource = fixedClock) }) {
                    content()
                }
            }
        }
        rule.waitForIdle()
        if (filename != null) capture(filename)
    }

    /** With -PcaptureShots=true, saves what is on screen now as shots/[filename]. */
    private fun capture(filename: String) {
        rule.waitForIdle()
        if (System.getProperty("captureShots") != "true") return

        val shotsDir = File(System.getProperty("shotsDir") ?: "shots")
        shotsDir.mkdirs()

        val root = rule.activity.window.decorView.rootView
        val size = 454
        val raw = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
        rule.runOnIdle {
            val canvas = Canvas(raw)
            canvas.drawColor(0xFF000000.toInt())
            val sx = size.toFloat() / root.width.coerceAtLeast(1)
            val sy = size.toFloat() / root.height.coerceAtLeast(1)
            canvas.save()
            canvas.scale(sx, sy)
            root.draw(canvas)
            canvas.restore()
        }

        // Clip cleanly to a round Wear OS screen with a subtle dark bezel ring
        val masked = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
        val out = Canvas(masked)
        val radius = size / 2f - 2f
        val clip = Path().apply { addCircle(size / 2f, size / 2f, radius, Path.Direction.CW) }
        out.save()
        out.clipPath(clip)
        out.drawBitmap(raw, 0f, 0f, Paint(Paint.ANTI_ALIAS_FLAG or Paint.FILTER_BITMAP_FLAG))
        out.restore()

        val bezel = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
            strokeWidth = 3f
            color = Color.argb(255, 45, 51, 57)
        }
        out.drawCircle(size / 2f, size / 2f, radius, bezel)

        val file = File(shotsDir, filename)
        FileOutputStream(file).use { masked.compress(Bitmap.CompressFormat.PNG, 100, it) }
        assertTrue(file.isFile && file.length() > 1024)
    }

    @Test
    fun homeScreenRendersAndCaptures() {
        renderRound("wear-home.png") {
            HomeScreen(
                todosState = SampleWatchTodos,
                phoneConnected = true,
                queuedCount = 0,
                recordingState = RecordingUiState.Idle,
                nowElapsedMsProvider = { 0L },
                onTalkClick = {},
                onTodosClick = {},
                onRecordClick = {},
            )
        }
        // The first to-do is in view, with Add and Talk above it; Record meeting is a scroll away
        val add = rule.onNodeWithContentDescription("Add a to-do").assertIsDisplayed().fetchSemanticsNode().boundsInRoot
        val todo = rule.onNodeWithText("Reply to Sam about Friday").assertIsDisplayed().fetchSemanticsNode().boundsInRoot
        rule.onNodeWithContentDescription("Talk").assertIsDisplayed()
        assertTrue(add.bottom <= todo.top)
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Record meeting"))
        rule.onNodeWithText("All to-dos · 3").assertIsDisplayed()
        rule.onNodeWithText("Record meeting").assertIsDisplayed()
    }

    @Test
    fun listeningAllDayHasItsRowOnHomeWithOneTapPause() {
        var toggled = 0
        renderRound("wear-listen-on.png") {
            HomeScreen(
                todosState = SampleWatchTodos.copy(listen = true),
                phoneConnected = true,
                queuedCount = 0,
                recordingState = RecordingUiState.Idle,
                nowElapsedMsProvider = { 0L },
                onTalkClick = {},
                onTodosClick = {},
                onRecordClick = {},
                listenState = ListenState.LISTENING,
                onListenToggle = { toggled++ },
            )
        }
        val row = rule.onNodeWithText("Listening").assertIsDisplayed()
        assertTrue(row.fetchSemanticsNode().config[androidx.compose.ui.semantics.SemanticsActions.OnClick].label == "Tap to pause") // said, not shown
        row.performClick()
        assertTrue(toggled == 1)
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Stop listening"))
        rule.onNodeWithText("Stop listening").assertIsDisplayed()
    }

    @Test
    fun listeningShowsWhatItCostsTheBattery() {
        renderRound(null) {
            HomeScreen(
                todosState = SampleWatchTodos.copy(listen = true),
                phoneConnected = true,
                queuedCount = 0,
                recordingState = RecordingUiState.Idle,
                nowElapsedMsProvider = { 0L },
                onTalkClick = {},
                onTodosClick = {},
                onRecordClick = {},
                listenState = ListenState.LISTENING,
                listenBattery = "2.0% an hour\nBattery 92% → 84%",
            )
        }
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Stop listening"))
        // on to the end of the list, so the chip sits whole inside the round as the owner sees it after a scroll
        rule.onNode(hasScrollAction()).performTouchInput { swipeUp() }
        rule.onNodeWithText("2.0% an hour\nBattery 92%\u00A0→\u00A084%").assertIsDisplayed()
        capture("wear-listen-battery.png")
    }

    @Test
    fun listenAllDayIsOfferedOnlyWhenTheMachineSaysSo() {
        renderRound(null) {
            HomeScreen(
                todosState = SampleWatchTodos.copy(listen = true),
                phoneConnected = true,
                queuedCount = 0,
                recordingState = RecordingUiState.Idle,
                nowElapsedMsProvider = { 0L },
                onTalkClick = {},
                onTodosClick = {},
                onRecordClick = {},
            )
        }
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Listen all day"))
        rule.onNodeWithText("Experiment").assertIsDisplayed()
        capture("wear-listen-offer.png")
    }

    @Test
    fun homeWithoutTheExperimentHasNoListenButton() {
        renderRound(null) {
            HomeScreen(
                todosState = SampleWatchTodos,
                phoneConnected = true,
                queuedCount = 0,
                recordingState = RecordingUiState.Idle,
                nowElapsedMsProvider = { 0L },
                onTalkClick = {},
                onTodosClick = {},
                onRecordClick = {},
            )
        }
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Record meeting"))
        rule.onNodeWithText("Listen all day").assertDoesNotExist()
    }

    @Test
    fun addedSaysTheToDosTitleWithUndo() {
        renderRound("wear-add-added.png") {
            AddScreen(state = AddUiState.Added("wear-add-12345678", "Call the plumber about the leak"), onUndo = {}, onDone = {}, onTryAgain = {})
        }
        rule.onNodeWithText("Added").assertIsDisplayed()
        rule.onNodeWithText("Call the plumber about the leak").assertIsDisplayed()
        rule.onNodeWithText("Undo").assertIsDisplayed()
    }

    @Test
    fun anAddWaitingForThePhoneSaysSoWithUndo() {
        renderRound("wear-add-waiting.png") {
            AddScreen(state = AddUiState.Adding("wear-add-12345678", "Book the dentist", queued = true), onUndo = {}, onDone = {}, onTryAgain = {})
        }
        rule.onNodeWithText("Adding…").assertIsDisplayed()
        rule.onNodeWithText("Goes to your Machine when your phone is back.").assertIsDisplayed()
        rule.onNodeWithText("Undo").assertIsDisplayed()
    }

    @Test
    fun listeningShowsTheWordsSoFarWithKeyboard() {
        renderRound("wear-add-listening.png") {
            AddScreen(state = AddUiState.Listening("Call the plumber about", 0.6f), onUndo = {}, onDone = {}, onTryAgain = {})
        }
        rule.onNodeWithText("Listening…").assertIsDisplayed()
        rule.onNodeWithText("Call the plumber about").assertIsDisplayed()
        rule.onNodeWithText("Keyboard").assertIsDisplayed()
    }

    @Test
    fun listeningBeforeWordsShowsThePrompt() {
        renderRound("wear-add-listening-empty.png") {
            AddScreen(state = AddUiState.Listening(), onUndo = {}, onDone = {}, onTryAgain = {})
        }
        rule.onNodeWithText("What needs doing?").assertIsDisplayed()
    }

    @Test
    fun theAssistantAsksAboutToDosWhileListening() {
        renderRound("wear-ask-listening.png") {
            AddScreen(state = AddUiState.Listening(asking = true), onUndo = {}, onDone = {}, onTryAgain = {})
        }
        rule.onNodeWithText("Ask about your to-dos").assertIsDisplayed()
    }

    @Test
    fun anInstantAnswerListsTheUrgentToDosWithTalkForMore() {
        val urgent = SampleWatchTodos.todos.take(2).map { it.copy(due = java.time.LocalDate.now().toString()) }
        renderRound("wear-ask-urgent.png") {
            AddScreen(state = AddUiState.Answered(QuickAsk.Answer.Urgent(urgent)), onUndo = {}, onDone = {}, onTryAgain = {})
        }
        rule.onNodeWithText("Due today or overdue").assertIsDisplayed()
        rule.onNodeWithText(urgent[0].title).assertIsDisplayed()
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Done"))
        rule.onNodeWithText("Talk").assertIsDisplayed()
    }

    @Test
    fun anInstantAnswerSaysTheNextMeetingAndWhen() {
        val start = java.time.OffsetDateTime.now().plusMinutes(20).plusSeconds(30)
        renderRound("wear-ask-meeting.png") {
            AddScreen(
                state = AddUiState.Answered(QuickAsk.Answer.Meeting("Client call", start, start.plusMinutes(30))),
                onUndo = {}, onDone = {}, onTryAgain = {},
            )
        }
        rule.onNodeWithText("Next meeting").assertIsDisplayed()
        rule.onNodeWithText("Client call").assertIsDisplayed()
        rule.onNodeWithText("In 20 min").assertIsDisplayed()
    }

    @Test
    fun anInstantAnswerWithNothingUrgentSaysSo() {
        renderRound("wear-ask-none.png") {
            AddScreen(state = AddUiState.Answered(QuickAsk.Answer.Urgent(emptyList())), onUndo = {}, onDone = {}, onTryAgain = {})
        }
        rule.onNodeWithText("Nothing urgent").assertIsDisplayed()
    }

    @Test
    fun notHeardOffersTryAgainAndKeyboard() {
        renderRound("wear-add-not-heard.png") {
            AddScreen(state = AddUiState.Failed("Didn't catch that."), onUndo = {}, onDone = {}, onTryAgain = {})
        }
        rule.onNodeWithText("Try again").assertIsDisplayed()
        rule.onNodeWithText("Keyboard").assertExists()
    }

    @Test
    fun talkLiveScreenRendersAndCaptures() {
        renderRound("wear-talk-live.png") {
            LiveTalkScreen(
                state = LiveTalkUiState.Live(
                    main = true,
                    muted = false,
                    todoId = "a1b2c3d4e5f60708",
                    todoTitle = "Reply to Sam about Friday",
                    elapsedSecs = 252,
                    limitSecs = WatchTalkProtocol.MAIN_LIMIT_SECONDS,
                    warnSecs = WatchTalkProtocol.MAIN_WARN_SECONDS,
                ),
                onMuteToggle = {},
                onEnd = {},
                onUndo = {},
                onStartAgain = { _, _, _ -> },
                onRequestMic = { _, _, _ -> },
                onDone = {},
            )
        }
        rule.onNodeWithText("4:12", useUnmergedTree = true).assertIsDisplayed()
        rule.onNodeWithText("Reply to Sam about Friday").assertIsDisplayed()
        rule.onNodeWithContentDescription("Mute").assertIsDisplayed()
        rule.onNodeWithContentDescription("End").assertIsDisplayed()
    }

    @Test
    fun talkLastMinuteCountdownRendersAndCaptures() {
        renderRound("wear-talk-countdown.png") {
            LiveTalkScreen(
                state = LiveTalkUiState.Live(
                    main = true,
                    muted = false,
                    todoId = "a1b2c3d4e5f60708",
                    todoTitle = "Review Q4 budget notes",
                    elapsedSecs = 1758,
                    limitSecs = WatchTalkProtocol.MAIN_LIMIT_SECONDS,
                    warnSecs = WatchTalkProtocol.MAIN_WARN_SECONDS,
                ),
                onMuteToggle = {},
                onEnd = {},
                onUndo = {},
                onStartAgain = { _, _, _ -> },
                onRequestMic = { _, _, _ -> },
                onDone = {},
            )
        }
        rule.onNodeWithText("0:42 left", useUnmergedTree = true).assertIsDisplayed()
        rule.onNodeWithText("Review Q4 budget notes").assertIsDisplayed()
        rule.onNodeWithContentDescription("Mute").assertIsDisplayed()
        rule.onNodeWithContentDescription("End").assertIsDisplayed()
    }

    @Test
    fun talkUndoConfirmationRendersAndCaptures() {
        renderRound("wear-talk-undo.png") {
            LiveTalkScreen(
                state = LiveTalkUiState.Live(
                    main = true,
                    muted = false,
                    todoId = "a1b2c3d4e5f60708",
                    todoTitle = "Reply to Sam about Friday",
                    elapsedSecs = 94,
                    limitSecs = WatchTalkProtocol.MAIN_LIMIT_SECONDS,
                    warnSecs = WatchTalkProtocol.MAIN_WARN_SECONDS,
                    undo = TalkUndoState(
                        kind = TalkUndoKind.UNDO,
                        label = "Sending to Sam in 8 s",
                        secondsLeft = 8,
                        recipient = "Sam",
                        count = 1,
                    ),
                ),
                onMuteToggle = {},
                onEnd = {},
                onUndo = {},
                onStartAgain = { _, _, _ -> },
                onRequestMic = { _, _, _ -> },
                onDone = {},
            )
        }
        rule.onNodeWithText("Sending to Sam in 8 s").assertIsDisplayed()
        rule.onNodeWithText("Undo").assertIsDisplayed()
        // Undo is the one action at the bottom while it counts down; Mute comes back after
        rule.onNodeWithContentDescription("Mute").assertDoesNotExist()
    }

    @Test
    fun talkPhoneNotConnectedRefusesPlainlyAndCaptures() {
        renderRound("wear-talk-offline.png") {
            LiveTalkScreen(
                state = LiveTalkUiState.PhoneNotConnected(main = true),
                onMuteToggle = {},
                onEnd = {},
                onUndo = {},
                onStartAgain = { _, _, _ -> },
                onRequestMic = { _, _, _ -> },
                onDone = {},
            )
        }
        rule.onNodeWithText("Phone not connected").assertIsDisplayed()
        rule.onNodeWithText("Connect your phone to start Talk.").assertIsDisplayed()
    }

    @Test
    fun talkReconnectingSaysSoAndCaptures() {
        renderRound("wear-talk-reconnecting.png") {
            LiveTalkScreen(
                state = LiveTalkUiState.Live(
                    main = true,
                    muted = false,
                    todoId = "",
                    todoTitle = "",
                    elapsedSecs = 252,
                    limitSecs = WatchTalkProtocol.MAIN_LIMIT_SECONDS,
                    warnSecs = WatchTalkProtocol.MAIN_WARN_SECONDS,
                    reconnecting = true,
                ),
                onMuteToggle = {},
                onEnd = {},
                onUndo = {},
                onStartAgain = { _, _, _ -> },
                onRequestMic = { _, _, _ -> },
                onDone = {},
            )
        }
        rule.onNodeWithText("Reconnecting…").assertIsDisplayed()
        rule.onNodeWithContentDescription("End").assertIsDisplayed()
    }

    /** A Talk screen without a call going on: its message and its action buttons. */
    private fun renderTalk(file: String, state: LiveTalkUiState) = renderRound(file) {
        LiveTalkScreen(
            state = state,
            onMuteToggle = {},
            onEnd = {},
            onUndo = {},
            onStartAgain = { _, _, _ -> },
            onRequestMic = { _, _, _ -> },
            onDone = {},
        )
    }

    /** The text's box, corners and all, is inside the round screen: Play's Wear review rejected one that wasn't. */
    private fun assertInsideTheRound(text: String) {
        val screen = rule.onRoot().fetchSemanticsNode().size
        val radius = screen.width / 2f
        val box = rule.onNodeWithText(text, useUnmergedTree = true).fetchSemanticsNode().boundsInRoot
        for (x in listOf(box.left, box.right)) for (y in listOf(box.top, box.bottom)) {
            assertTrue("$text at $box", hypot(x - radius, y - radius) <= radius)
        }
    }

    @Test
    fun talkNotReadyErrorStaysInsideTheRoundAndCaptures() {
        val message = "Talk live isn’t ready on your Machine. Check Settings, General, Voice input."
        renderTalk("wear-talk-not-ready.png", LiveTalkUiState.Error(message))
        for (text in listOf(message, "Try again", "Done")) assertInsideTheRound(text)
    }

    @Test
    fun talkNeedsTheMicrophoneAndCaptures() {
        renderTalk("wear-talk-mic.png", LiveTalkUiState.Error("Talk needs the microphone.", needsMicPermission = true))
        rule.onNodeWithText("Allow mic").assertIsDisplayed()
        assertInsideTheRound("Allow mic")
    }

    @Test
    fun talkEndedOffersToStartAgainAndCaptures() {
        renderTalk("wear-talk-ended.png", LiveTalkUiState.Ended(main = true, reason = "limit", message = "Talk ended after 10 minutes."))
        rule.onNodeWithText("Done").assertIsDisplayed()
        assertInsideTheRound("Done")
    }

    @Test
    fun talkIdleAndCaptures() {
        renderTalk("wear-talk-idle.png", LiveTalkUiState.Idle)
        assertInsideTheRound("Talk")
    }

    private fun renderRecord(file: String, state: RecordingUiState) = renderRound(file) {
        RecordScreen(
            recordingState = state,
            phoneConnected = true,
            micGranted = true,
            nowElapsedMsProvider = { 0L },
            onStartRecording = {},
            onStopRecording = {},
            onDone = {},
        )
    }

    @Test
    fun recordingSavedAndCaptures() {
        renderRecord(
            "wear-record-saved.png",
            RecordingUiState.Completed("wear_demo1234", matched = true, title = "Budget review", writingNotes = true, empty = false),
        )
        assertInsideTheRound("Done")
    }

    @Test
    fun recordingWaitsForThePhoneAndCaptures() {
        renderRecord("wear-record-waiting.png", RecordingUiState.Finalizing("wear_demo1234", totalChunks = 9, chunksAcked = 4, waitingForPhone = true))
        rule.onNodeWithText("Done").assertIsDisplayed()
    }

    @Test
    fun recordingFailedAndCaptures() {
        renderRecord("wear-record-error.png", RecordingUiState.Error("The microphone is in use by another app."))
        assertInsideTheRound("Done")
    }

    @Test
    fun talkOpenElsewhereOffersToEndItThereAndCaptures() {
        renderRound("wear-talk-open-elsewhere.png") {
            LiveTalkScreen(
                state = LiveTalkUiState.Error(message = "Talk is open on another device.", main = true, openElsewhere = true),
                onMuteToggle = {},
                onEnd = {},
                onUndo = {},
                onStartAgain = { _, _, _ -> },
                onRequestMic = { _, _, _ -> },
                onDone = {},
                onTakeOver = { _, _, _ -> },
            )
        }
        rule.onNodeWithText("Talk is open on another device.").assertIsDisplayed()
        rule.onNodeWithText("End it and start here").assertIsDisplayed()
        rule.onNodeWithText("Done").assertIsDisplayed()
    }

    @Test
    fun todosListScreenRendersAndCaptures() {
        renderRound("wear-todos.png") {
            TodosListScreen(
                todosState = SampleWatchTodos,
                phoneConnected = true,
                queuedCount = 0,
                onTodoClick = {},
            )
        }
        rule.onNodeWithText("For you · 3").assertIsDisplayed()
        rule.onNodeWithText("Reply to Sam about Friday").assertIsDisplayed()
    }

    @Test
    fun aLongForYouListScrollsToItsLastToDo() {
        val todos = (1..31).map { WatchTodo("todo_$it", "Follow up $it", "Why it matters") }
        renderRound(null) {
            TodosListScreen(
                todosState = SampleWatchTodos.copy(count = 31, todos = todos),
                phoneConnected = true,
                queuedCount = 0,
                onTodoClick = {},
            )
        }
        rule.onNodeWithText("For you · 31").assertIsDisplayed()
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Follow up 31"))
        rule.onNodeWithText("Follow up 31").assertIsDisplayed()
        capture("wear-todos-long.png")
        rule.onAllNodesWithText("more on your phone", substring = true).assertCountEquals(0)
    }

    @Test
    fun forYouItemsNotOnTheWatchSayWhereTheyAre() {
        renderRound(null) {
            TodosListScreen(
                todosState = SampleWatchTodos.copy(count = 5),
                phoneConnected = true,
                queuedCount = 0,
                onTodoClick = {},
            )
        }
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("2 more on your phone"))
        rule.onNodeWithText("2 more on your phone").assertIsDisplayed()
        capture("wear-todos-more.png")
    }

    @Test
    fun todoDetailScreenShowsTalkMarkDoneAndSnooze() {
        renderRound("wear-todo-detail.png") {
            TodoDetailScreen(
                todo = SampleWatchTodos.todos.first(),
                phoneConnected = true,
                onTalkClick = {},
                onMarkDone = {},
                onSnooze = {},
            )
        }
        rule.onNodeWithText("Reply to Sam about Friday").assertIsDisplayed()
        rule.onNodeWithText("Due tomorrow").assertIsDisplayed()
        rule.onNodeWithText("Talk").assertIsDisplayed()
        rule.onNodeWithText("Mark done").assertIsDisplayed()
    }

    private fun atWork(filename: String, look: String, step: String) {
        rule.mainClock.autoAdvance = false // he never stops moving
        renderRound(null) {
            TodoDetailScreen(
                todo = SampleWatchTodos.todos.first().copy(look = look, step = step),
                phoneConnected = true,
                onTalkClick = {},
                onMarkDone = {},
                onSnooze = {},
            )
        }
        rule.mainClock.advanceTimeBy(2_000) // the list has faded in
        rule.onNodeWithText(step).assertIsDisplayed()
        capture(filename)
    }

    @Test
    fun aRunningTodoShowsTheRobotReading() = atWork("wear-todo-working-read.png", "read", "Reading the messages")

    @Test
    fun aRunningTodoShowsTheRobotTyping() = atWork("wear-todo-working-type.png", "type", "Writing the draft")

    @Test
    fun aRunningTodoShowsTheRobotThinking() = atWork("wear-todo-working-think.png", "think", "Thinking")

    @Test
    @Config(qualifiers = "w192dp-h192dp-round-watch-night-xhdpi")
    fun aRunningTodoFitsASmallWatch() = atWork("wear-todo-working-small.png", "read", "Reading earlier work on this to-do")

    @Test
    fun aRunningTodoWithoutThePhoneShowsNoRobot() {
        renderRound(null) {
            TodoDetailScreen(
                todo = SampleWatchTodos.todos.first().copy(look = "read", step = "Reading the messages"),
                phoneConnected = false,
                onMarkDone = {},
                onSnooze = {},
            )
        }
        rule.onAllNodesWithText("Reading the messages").assertCountEquals(0)
    }

    @Test
    fun waitingRecordingsShowWithSendNowAndDiscard() {
        renderRound("wear-record-pending.png") {
            RecordScreen(
                recordingState = RecordingUiState.Idle,
                phoneConnected = true,
                micGranted = true,
                nowElapsedMsProvider = { 0L },
                onStartRecording = {},
                onStopRecording = {},
                onDone = {},
                pending = listOf(PendingRecording("wear_demo1234", "2026-12-07T10:02:00Z")),
            )
        }
        rule.onNodeWithText("1 recording waiting").assertIsDisplayed()
        rule.onNodeWithText("Send now").assertIsDisplayed()
    }

    @Test
    fun beforeTheFirstToDosHomeSaysUpdatingNotZero() {
        renderRound(null) {
            HomeScreen(
                todosState = WatchTodosState(),
                phoneConnected = true,
                queuedCount = 0,
                recordingState = RecordingUiState.Idle,
                nowElapsedMsProvider = { 0L },
                onTalkClick = {},
                onTodosClick = {},
                onRecordClick = {},
            )
        }
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Updating…"))
        rule.onNodeWithText("Updating…").assertIsDisplayed()
        rule.onAllNodesWithText("For you · 0").assertCountEquals(0)
    }

    @Test
    fun beforeTheFirstToDosTheListSaysUpdatingNotZero() {
        renderRound("wear-todos-updating.png") {
            TodosListScreen(todosState = WatchTodosState(), phoneConnected = true, queuedCount = 0, onTodoClick = {})
        }
        rule.onNodeWithText("For you").assertIsDisplayed()
        rule.onNodeWithText("Updating…").assertIsDisplayed()
        rule.onAllNodesWithText("For you · 0").assertCountEquals(0)
    }

    @Test
    fun aNoteSaysWhatWasNotSentAndWhy() {
        renderRound("wear-notice.png") {
            HomeScreen(
                todosState = SampleWatchTodos,
                phoneConnected = true,
                queuedCount = 0,
                recordingState = RecordingUiState.Idle,
                nowElapsedMsProvider = { 0L },
                onTalkClick = {},
                onTodosClick = {},
                onRecordClick = {},
                notice = "Recording not sent: it was made for another Machine.",
                pendingRecordings = 1,
            )
        }
        rule.onNodeWithText("Recording not sent: it was made for another Machine.").assertIsDisplayed()
    }

    @Test
    fun recordConsentScreenShowsExplicitConsentLine() {
        renderRound("wear-record-consent.png") {
            RecordScreen(
                recordingState = RecordingUiState.Idle,
                phoneConnected = true,
                micGranted = true,
                nowElapsedMsProvider = { 0L },
                onStartRecording = {},
                onStopRecording = {},
                onDone = {},
            )
        }
        rule.onNodeWithText("Tell the people in the meeting you're recording.").assertIsDisplayed()
        rule.onNodeWithText("Start recording").assertIsDisplayed()
    }

    @Test
    fun recordWithoutThePhoneOpensWithItsButtonWhole() {
        renderRound("wear-record-no-phone.png") {
            RecordScreen(
                recordingState = RecordingUiState.Idle,
                phoneConnected = false,
                micGranted = true,
                nowElapsedMsProvider = { 0L },
                onStartRecording = {},
                onStopRecording = {},
                onDone = {},
            )
        }
        assertInsideTheRound("Start recording")
    }

    /** The Play listing's to-do list. */
    @Test
    fun todosListForTheStoreCaptures() {
        val tomorrow = java.time.LocalDate.now().plusDays(1).toString()
        renderRound("wear-todos-store.png") {
            TodosListScreen(
                todosState = SampleWatchTodos.copy(
                    todos = listOf(
                        WatchTodo("todo_1", "Reply to Sam about Friday", "Draft ready", tomorrow),
                        WatchTodo("todo_2", "Book the dentist", ""),
                        WatchTodo("todo_3", "Review Q4 budget notes", ""),
                    ),
                ),
                phoneConnected = true,
                queuedCount = 0,
                onTodoClick = {},
            )
        }
        rule.onNodeWithText("Book the dentist").assertIsDisplayed()
    }

    @Test
    fun activeRecordingScreenShowsLiveTimerAndStopButton() {
        val fakeStart = 10_000L
        val fakeNow = fakeStart + (14 * 60 + 28) * 1000L
        renderRound("wear-recording.png") {
            RecordScreen(
                recordingState = RecordingUiState.Recording(
                    sessionId = "wear_demo1234",
                    startedAtElapsedMs = fakeStart,
                    startedAtIso = "2026-12-07T10:00:00Z",
                    chunksSaved = 28,
                    chunksAcked = 28,
                ),
                phoneConnected = true,
                micGranted = true,
                nowElapsedMsProvider = { fakeNow },
                onStartRecording = {},
                onStopRecording = {},
                onDone = {},
            )
        }
        rule.onNodeWithText("Recording").assertIsDisplayed()
        rule.onNodeWithText("14:28").assertIsDisplayed()
        rule.onNodeWithText("Pause").assertIsDisplayed()
        rule.onNodeWithText("Stop").assertExists()
    }

    @Test
    fun pausedRecordingStopsItsTimerAndOffersResume() {
        val fakeStart = 10_000L
        val pausedAt = fakeStart + (14 * 60 + 28) * 1000L
        renderRound("wear-recording-paused.png") {
            RecordScreen(
                recordingState = RecordingUiState.Recording(
                    sessionId = "wear_demo1234",
                    startedAtElapsedMs = fakeStart,
                    startedAtIso = "2026-12-07T10:00:00Z",
                    chunksSaved = 28,
                    chunksAcked = 28,
                    pausedAtElapsedMs = pausedAt,
                ),
                phoneConnected = true,
                micGranted = true,
                nowElapsedMsProvider = { pausedAt + 5 * 60_000L },
                onStartRecording = {},
                onStopRecording = {},
                onDone = {},
            )
        }
        rule.onNodeWithText("Paused").assertIsDisplayed()
        rule.onNodeWithText("14:28").assertIsDisplayed()
        rule.onNodeWithText("Resume").assertIsDisplayed()
    }

    @Test
    fun offlineScreenShowsPhoneNotConnectedPlainly() {
        renderRound("wear-offline.png") {
            HomeScreen(
                todosState = SampleWatchTodos,
                phoneConnected = false,
                queuedCount = 1,
                recordingState = RecordingUiState.Idle,
                nowElapsedMsProvider = { 0L },
                onTalkClick = {},
                onTodosClick = {},
                onRecordClick = {},
            )
        }
        rule.onNodeWithText("Phone not connected").assertIsDisplayed()
        rule.onNodeWithContentDescription("Add a to-do").assertIsDisplayed()
    }

    @Test
    @Config(sdk = [34], qualifiers = "w227dp-h227dp-notround-watch-night-xhdpi")
    fun squareWatchDisplayRendersCleanly() {
        rule.setContent {
            MachineWearTheme {
                AppScaffold(timeText = { TimeText(timeSource = fixedClock) }) {
                    LiveTalkScreen(
                        state = LiveTalkUiState.Live(
                            main = true,
                            muted = false,
                            todoId = "a1b2c3d4e5f60708",
                            todoTitle = "Reply to Sam about Friday",
                            elapsedSecs = 252,
                            limitSecs = WatchTalkProtocol.MAIN_LIMIT_SECONDS,
                            warnSecs = WatchTalkProtocol.MAIN_WARN_SECONDS,
                        ),
                        onMuteToggle = {},
                        onEnd = {},
                        onUndo = {},
                        onStartAgain = { _, _, _ -> },
                        onRequestMic = { _, _, _ -> },
                        onDone = {},
                    )
                }
            }
        }
        rule.waitForIdle()
        rule.onNodeWithText("Reply to Sam about Friday").assertIsDisplayed()
        rule.onNodeWithContentDescription("Mute").assertIsDisplayed()
        rule.onNodeWithContentDescription("End").assertIsDisplayed()
    }
}
