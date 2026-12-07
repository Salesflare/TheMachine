package computer.themachine.app.wear

import android.Manifest
import android.content.ActivityNotFoundException
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Bundle
import android.os.SystemClock
import android.speech.RecognizerIntent
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.core.content.ContextCompat
import androidx.wear.compose.material3.AppScaffold

/**
 * Wear OS entry point for The Machine:
 * - One press to talk (from main screen or Talk Tile) via on-watch RecognizerIntent.
 * - "For you" to-dos list and detail screen (Mark done / Snooze only; never Send or Do it).
 * - Meeting notes recording (explicit consent line + explicit Start press -> MeetingRecorderService).
 */
class MainActivity : ComponentActivity() {
    private sealed class Route {
        data object Home : Route()
        data object Talk : Route()
        data object Todos : Route()
        data class TodoDetail(val id: String) : Route()
        data object Record : Route()
    }

    private var route by mutableStateOf<Route>(Route.Home)
    private var micGranted by mutableStateOf(false)
    private var startRecordingAfterPermission = false

    private val speechLauncher = registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
        if (result.resultCode == RESULT_OK) {
            val spoken = result.data
                ?.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)
                ?.firstOrNull()
                ?.trim()
                .orEmpty()
            if (spoken.isNotEmpty()) {
                route = Route.Talk
                PhoneBridge.sendTalk(applicationContext, spoken)
                return@registerForActivityResult
            }
        }
        if (WatchStore.talkState.value is TalkUiState.Idle) {
            route = Route.Home
        }
    }

    private val permissionsLauncher = registerForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { grants ->
        val mic = grants[Manifest.permission.RECORD_AUDIO] == true || hasMicPermission()
        micGranted = mic
        if (mic && startRecordingAfterPermission) {
            startRecordingAfterPermission = false
            MeetingRecorderService.start(applicationContext)
        } else {
            startRecordingAfterPermission = false
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        WatchStore.init(applicationContext)
        micGranted = hasMicPermission()
        applyIntent(intent)
        PhoneBridge.checkConnectionAndSync(applicationContext)

        setContent {
            MachineWearTheme {
                val todosState by WatchStore.todos.collectAsState()
                val phoneConnected by WatchStore.phoneConnected.collectAsState()
                val talkState by WatchStore.talkState.collectAsState()
                val recordingState by WatchStore.recordingState.collectAsState()
                val queuedCount by WatchStore.queuedCount.collectAsState()

                BackHandler(enabled = route !is Route.Home) {
                    route = when (route) {
                        is Route.TodoDetail -> Route.Todos
                        else -> Route.Home
                    }
                }

                AppScaffold {
                    when (val r = route) {
                        Route.Home -> HomeScreen(
                            todosState = todosState,
                            phoneConnected = phoneConnected,
                            queuedCount = queuedCount,
                            recordingState = recordingState,
                            nowElapsedMsProvider = { SystemClock.elapsedRealtime() },
                            onTalkClick = { launchSpeech() },
                            onTodosClick = { route = Route.Todos },
                            onRecordClick = { route = Route.Record },
                        )

                        Route.Talk -> TalkScreen(
                            talkState = talkState,
                            phoneConnected = phoneConnected,
                            onTalkAgain = { launchSpeech() },
                            onDone = {
                                WatchStore.setTalkState(TalkUiState.Idle)
                                route = Route.Home
                            },
                        )

                        Route.Todos -> TodosListScreen(
                            todosState = todosState,
                            phoneConnected = phoneConnected,
                            queuedCount = queuedCount,
                            onTodoClick = { todo -> route = Route.TodoDetail(todo.id) },
                        )

                        is Route.TodoDetail -> {
                            val todo = todosState.todos.firstOrNull { it.id == r.id }
                            if (todo == null) {
                                route = Route.Todos
                            } else {
                                TodoDetailScreen(
                                    todo = todo,
                                    phoneConnected = phoneConnected,
                                    onMarkDone = { item ->
                                        PhoneBridge.sendDecide(applicationContext, item.id, WatchProtocol.ACTION_DONE)
                                        route = Route.Todos
                                    },
                                    onSnooze = { item ->
                                        PhoneBridge.sendDecide(applicationContext, item.id, WatchProtocol.ACTION_SNOOZE)
                                        route = Route.Todos
                                    },
                                )
                            }
                        }

                        Route.Record -> RecordScreen(
                            recordingState = recordingState,
                            phoneConnected = phoneConnected,
                            micGranted = micGranted,
                            nowElapsedMsProvider = { SystemClock.elapsedRealtime() },
                            onStartRecording = { requestAndStartRecording() },
                            onStopRecording = { MeetingRecorderService.stop(applicationContext) },
                            onDone = {
                                WatchStore.recordingTracker.reset()
                                WatchStore.publishRecordingState()
                                route = Route.Home
                            },
                        )
                    }
                }
            }
        }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        setIntent(intent)
        applyIntent(intent)
        PhoneBridge.checkConnectionAndSync(applicationContext)
    }

    override fun onResume() {
        super.onResume()
        micGranted = hasMicPermission()
    }

    private fun applyIntent(intent: Intent?) {
        if (intent == null) return
        val target = intent.getStringExtra(EXTRA_ROUTE) ?: when (intent.action) {
            ACTION_TALK -> ROUTE_TALK
            ACTION_RECORD -> ROUTE_RECORD
            else -> null
        }
        when (target) {
            ROUTE_TALK -> launchSpeech()
            ROUTE_TODOS -> route = Route.Todos
            ROUTE_TODO_DETAIL -> {
                val id = intent.getStringExtra(EXTRA_TODO_ID)
                route = if (!id.isNullOrEmpty()) Route.TodoDetail(id) else Route.Todos
            }
            ROUTE_RECORD -> route = Route.Record
        }
    }

    private fun launchSpeech() {
        val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
            putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            putExtra(RecognizerIntent.EXTRA_PROMPT, getString(R.string.talk_prompt))
        }
        try {
            speechLauncher.launch(intent)
        } catch (e: ActivityNotFoundException) {
            WatchStore.setTalkState(TalkUiState.Error("", getString(R.string.talk_no_speech)))
            route = Route.Talk
        }
    }

    private fun requestAndStartRecording() {
        if (hasMicPermission()) {
            MeetingRecorderService.start(applicationContext)
            return
        }
        startRecordingAfterPermission = true
        val perms = mutableListOf(Manifest.permission.RECORD_AUDIO)
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            perms.add(Manifest.permission.POST_NOTIFICATIONS)
        }
        permissionsLauncher.launch(perms.toTypedArray())
    }

    private fun hasMicPermission(): Boolean =
        ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED

    companion object {
        const val ACTION_TALK = "computer.themachine.app.wear.ACTION_TALK"
        const val ACTION_RECORD = "computer.themachine.app.wear.ACTION_RECORD"

        const val EXTRA_ROUTE = "route"
        const val EXTRA_TODO_ID = "todo_id"

        const val ROUTE_TALK = "talk"
        const val ROUTE_TODOS = "todos"
        const val ROUTE_TODO_DETAIL = "todo_detail"
        const val ROUTE_RECORD = "record"
    }
}
