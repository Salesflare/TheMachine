package computer.themachine.app.wear

import androidx.compose.runtime.Composable
import androidx.compose.ui.tooling.preview.Preview
import androidx.wear.compose.material3.AppScaffold
import androidx.wear.compose.material3.TimeSource
import androidx.wear.compose.material3.TimeText

private val PreviewClock = object : TimeSource {
    @Composable
    override fun currentTime(): String = "10:09"
}

internal val SampleWatchTodos = WatchTodosState(
    signedIn = true,
    count = 3,
    todos = listOf(
        WatchTodo("todo_1", "Reply to Sam about Friday", "Confirm 14:00 at the studio", java.time.LocalDate.now().plusDays(1).toString()),
        WatchTodo("todo_2", "Review Q4 budget notes", "Alex shared updated figures", java.time.LocalDate.now().plusDays(3).toString()),
        WatchTodo("todo_3", "Pay studio electricity bill", "$142 due Monday"),
    ),
    updatedAt = "2026-12-07T10:00:00Z",
)

@Preview(device = "id:wearos_large_round", showSystemUi = true)
@Preview(device = "id:wearos_square", showSystemUi = true)
@Composable
fun HomeScreenPreview() {
    MachineWearTheme {
        AppScaffold(timeText = { TimeText(timeSource = PreviewClock) }) {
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

@Preview(device = "id:wearos_large_round", showSystemUi = true)
@Composable
fun LiveTalkPreview() {
    MachineWearTheme {
        AppScaffold(timeText = { TimeText(timeSource = PreviewClock) }) {
            LiveTalkScreen(
                state = LiveTalkUiState.Live(
                    main = true,
                    muted = false,
                    todoId = "a1b2c3d4e5f60708",
                    todoTitle = "Reply to Sam about Friday",
                    elapsedSecs = 252,
                    limitSecs = 1800,
                    warnSecs = 1740,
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

@Preview(device = "id:wearos_large_round", showSystemUi = true)
@Composable
fun TodoDetailPreview() {
    MachineWearTheme {
        AppScaffold(timeText = { TimeText(timeSource = PreviewClock) }) {
            TodoDetailScreen(
                todo = SampleWatchTodos.todos.first(),
                phoneConnected = true,
                onTalkClick = {},
                onMarkDone = {},
                onSnooze = {},
            )
        }
    }
}

@Preview(device = "id:wearos_large_round", showSystemUi = true)
@Composable
fun RecordConsentPreview() {
    MachineWearTheme {
        AppScaffold(timeText = { TimeText(timeSource = PreviewClock) }) {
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
    }
}
