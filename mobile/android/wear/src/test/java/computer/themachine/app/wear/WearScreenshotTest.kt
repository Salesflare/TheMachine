package computer.themachine.app.wear

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Path
import androidx.activity.ComponentActivity
import androidx.compose.runtime.Composable
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithText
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

    private fun renderRound(filename: String, content: @Composable () -> Unit) {
        rule.setContent {
            MachineWearTheme {
                AppScaffold(timeText = { TimeText(timeSource = fixedClock) }) {
                    content()
                }
            }
        }
        rule.waitForIdle()
        if (System.getProperty("captureShots") != "true") return

        val shotsDir = File(System.getProperty("shotsDir") ?: "shots")
        shotsDir.mkdirs()

        val root = rule.activity.window.decorView.rootView
        val size = 454
        val raw = Bitmap.createBitmap(size, size, Bitmap.Config.ARGB_8888)
        rule.runOnIdle {
            val canvas = Canvas(raw)
            canvas.drawColor(0xFF131518.toInt())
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
        rule.onNodeWithText("Talk").assertIsDisplayed()
        rule.onNodeWithText("For you · 3").assertIsDisplayed()
        rule.onNodeWithText("Record meeting").assertIsDisplayed()
    }

    @Test
    fun talkReplyScreenRendersAndCaptures() {
        renderRound("wear-talk-reply.png") {
            TalkScreen(
                talkState = TalkUiState.Replied(
                    spokenText = "Did Sam confirm Friday?",
                    kind = "chat",
                    reply = "Sam confirmed Friday at 14:00 in the Milan room.",
                ),
                phoneConnected = true,
                onTalkAgain = {},
                onDone = {},
            )
        }
        rule.onNodeWithText("Chat").assertIsDisplayed()
        rule.onNodeWithText("Sam confirmed Friday at 14:00 in the Milan room.").assertIsDisplayed()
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
    fun todoDetailScreenShowsOnlyMarkDoneAndSnooze() {
        renderRound("wear-todo-detail.png") {
            TodoDetailScreen(
                todo = SampleWatchTodos.todos.first(),
                phoneConnected = true,
                onMarkDone = {},
                onSnooze = {},
            )
        }
        rule.onNodeWithText("Reply to Sam about Friday").assertIsDisplayed()
        rule.onNodeWithText("Mark done").assertIsDisplayed()
        rule.onNodeWithText("Snooze").assertIsDisplayed()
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
        rule.onNodeWithText("Stop").assertIsDisplayed()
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
        rule.onNodeWithText("Talk").assertIsDisplayed()
    }

    @Test
    @Config(sdk = [34], qualifiers = "w227dp-h227dp-notround-watch-night-xhdpi")
    fun squareWatchDisplayRendersCleanly() {
        rule.setContent {
            MachineWearTheme {
                AppScaffold(timeText = { TimeText(timeSource = fixedClock) }) {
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
            }
        }
        rule.waitForIdle()
        rule.onNodeWithText("Talk").assertIsDisplayed()
        rule.onNodeWithText("For you · 3").assertIsDisplayed()
    }
}
