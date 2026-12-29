package computer.themachine.app.wear

import android.Manifest
import android.app.Activity
import android.content.ActivityNotFoundException
import android.content.Context
import android.content.Intent
import android.content.pm.ApplicationInfo
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Bundle
import android.os.SystemClock
import android.speech.SpeechRecognizer
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.core.content.ContextCompat
import androidx.core.splashscreen.SplashScreen.Companion.installSplashScreen
import androidx.lifecycle.lifecycleScope
import androidx.concurrent.futures.await
import androidx.wear.compose.material3.AppScaffold
import androidx.wear.remote.interactions.RemoteActivityHelper
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.launch
import java.security.MessageDigest
import kotlinx.coroutines.delay
import java.security.SecureRandom

/**
 * Wear OS entry point for The Machine:
 * - Add a to-do by voice, beside the robot on the main screen (and its own tile): our own Listening screen, then the
 *   words go to the Machine through the phone (queued on the watch while the phone is away), and Added shows the
 *   to-do's title with Undo.
 * - Instant answers (QuickAsk): the long-press assistant listens first, and a few fixed asks ("What's next?") are
 *   answered from the to-dos and meetings already on the watch, without a model; anything else starts Talk. Said into
 *   Add a to-do, those asks are answered too instead of becoming a to-do.
 * - Full Talk live (sidebar Talk from Tile, main screen, or long-press side button; per-to-do Talk from detail screen).
 *   The activity is exported (launcher, assistant), so a launch only starts Talk at once when it is our own: the Talk
 *   tile (it carries this app's private launch key) or the system's long-press assistant. Any other app's launch opens
 *   the Talk screen, where the owner taps Talk.
 * - "For you" to-dos list and a to-do's own pages (TodoPage.kt): its first button as on the phone, its text and chat, a
 *   draft read to its end before Send, snooze times. Live through the phone (TodoLink); Mark done and Snooze also offline.
 * - Meeting notes recording (explicit consent line + explicit Start press -> MeetingRecorderService).
 */
class MainActivity : ComponentActivity() {
    private sealed class Route {
        data object Home : Route()
        data object Add : Route()
        data object Talk : Route()
        data object Todos : Route()
        data class TodoDetail(val id: String, val fromMain: Boolean = false, val fromTalk: Boolean = false) : Route()
        data class TodoChat(val todo: TodoDetail, val fromTop: Boolean = false) : Route()
        data class Draft(val todo: TodoDetail, val draft: TodoDraft, val back: Route = todo) : Route()
        data class Snooze(val todo: TodoDetail) : Route()
        data object Record : Route()
    }

    private data class PendingTalkStart(
        val main: Boolean,
        val todoId: String = "",
        val todoTitle: String = "",
    )

    private var route by mutableStateOf<Route>(Route.Home)
    private var micGranted by mutableStateOf(false)
    private var startRecordingAfterPermission = false
    private var pendingTalkAfterPermission: PendingTalkStart? = null
    private var voiceAddAfterPermission = false
    private var watchFaceOffer by mutableStateOf<MachineWatchFace.Offer>(MachineWatchFace.Offer.Hidden)

    /** Wear OS asks once whether we may switch the face; no (or asked before) leaves the face picker hint. */
    private val watchFacePermissionLauncher = registerForActivityResult(ActivityResultContracts.RequestPermission()) { granted ->
        if (granted) setMachineWatchFace() else WatchStore.showNotice(getString(R.string.watch_face_pick_hint))
    }

    /**
     * Add a to-do by voice in our own Listening screen; the end of speech adds it (VoiceAddSession), unless it was one
     * of the instant asks ([onSaid]).
     */
    private val voiceAdd by lazy {
        VoiceAddSession(
            context = applicationContext,
            add = { onSaid(it) },
            setState = WatchStore::setAddState,
            fallback = { startTextAdd() },
        )
    }

    /** Listening as the watch's assistant (long-press): what isn't an instant ask goes to Talk, not to a new to-do. */
    private var asking = false

    /** Wear's text input for Add a to-do: what the owner said or typed becomes the to-do; nothing goes back home. */
    private val speechLauncher = registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
        val said = VoiceAddInput.said(result.data)
        when {
            said.isNotEmpty() && onSaid(said) -> if (route != Route.Talk) route = Route.Add
            result.resultCode == Activity.RESULT_OK -> {
                WatchStore.setAddState(AddUiState.Failed(getString(R.string.add_not_heard)))
                route = Route.Add
            }
            route == Route.Add && WatchStore.addState.value is AddUiState.Failed -> Unit // Try again, then back: stays
            else -> leaveAdd()
        }
    }

    /** Typed while Talk goes on: the voice answers it aloud. */
    private val typeLauncher = registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
        val said = VoiceAddInput.said(result.data)
        if (said.isNotEmpty()) WearTalkService.type(applicationContext, said)
    }

    /** What is being said into a to-do's chat; null when nobody listens. */
    private val hearing = MutableStateFlow<Hearing?>(null)

    /** Said into a to-do's chat: the words show as they come, and the end of speech sends them there. */
    private val voiceChat by lazy {
        VoiceAddSession(
            context = applicationContext,
            add = {
                hearing.value = null
                TodoLink.say(applicationContext, it)
                true
            },
            setState = { hearing.value = (it as? AddUiState.Listening)?.let { l -> Hearing(l.partial, l.level) } },
            fallback = {
                hearing.value = null
                typeInChat()
            },
        )
    }

    /** Wear's own text input for a to-do's chat: the keyboard, or its own microphone. */
    private val chatLauncher = registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
        val said = VoiceAddInput.said(result.data)
        if (said.isNotEmpty()) TodoLink.say(applicationContext, said)
    }

    private fun sayInChat() {
        if (hearing.value != null) return stopHearing()
        if (!hasMicPermission() || !voiceChat.start()) typeInChat() // Wear's input has a microphone of its own
    }

    private fun typeInChat() {
        stopHearing()
        runCatching { chatLauncher.launch(VoiceAddInput.remoteInput(this, talk = true)) }
    }

    private fun stopHearing() {
        voiceChat.cancel()
        hearing.value = null
    }

    /** The to-do as the list has it; one that left the list while it is open (just sent, done elsewhere) stays to see. */
    @Composable
    private fun rememberOpenTodo(id: String, state: WatchTodosState): WatchTodo? {
        val listed = state.todos.firstOrNull { it.id == id }
        var last by remember(id) { mutableStateOf(listed) }
        if (listed != null) last = listed
        val open by TodoLink.open.collectAsState()
        val here = open.takeIf { it.id == id }?.detail ?: return listed
        return listed ?: last ?: WatchTodo(id, here.title, here.about) // opened from Talk, and not among the listed ones
    }

    /** Listen all day waits for the microphone permission the owner is asked for. */
    private var listenAfterPermission = false

    private val permissionsLauncher = registerForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { grants ->
        val mic = grants[Manifest.permission.RECORD_AUDIO] == true || hasMicPermission()
        micGranted = mic
        if (mic && listenAfterPermission) ListenService.send(applicationContext, ListenService.ACTION_START)
        listenAfterPermission = false
        if (mic && startRecordingAfterPermission) {
            startRecordingAfterPermission = false
            MeetingRecorderService.start(applicationContext)
        } else {
            startRecordingAfterPermission = false
        }
        val talkReq = pendingTalkAfterPermission
        pendingTalkAfterPermission = null
        if (talkReq != null) {
            if (mic) {
                WearTalkService.requestStart(applicationContext, talkReq.main, talkReq.todoId, talkReq.todoTitle)
            } else {
                WatchStore.setLiveTalkState(
                    LiveTalkUiState.Error(
                        message = getString(R.string.talk_mic_required),
                        main = talkReq.main,
                        todoId = talkReq.todoId,
                        todoTitle = talkReq.todoTitle,
                        needsMicPermission = true,
                    ),
                )
            }
        }
        if (voiceAddAfterPermission) {
            voiceAddAfterPermission = false
            if (!mic || !voiceAdd.start(asking)) startTextAdd() // no mic for us: Wear's text input still listens
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        installSplashScreen() // the Machine on black until the first frame is drawn; WearListScreen goes on from there
        super.onCreate(savedInstanceState)
        WatchStore.init(applicationContext)
        micGranted = hasMicPermission()
        applyIntent(intent)
        PhoneBridge.checkConnectionAndSync(applicationContext)

        setContent {
            MachineWearTheme {
                val todosState by WatchStore.todos.collectAsState()
                val phoneConnected by WatchStore.phoneConnected.collectAsState()
                val liveTalkState by WatchStore.liveTalkState.collectAsState()
                val recordingState by WatchStore.recordingState.collectAsState()
                val queuedCount by WatchStore.queuedCount.collectAsState()
                val notice by WatchStore.notice.collectAsState()
                val pendingRecordings by WatchStore.pendingRecordings.collectAsState()
                val listenState by WatchStore.listenState.collectAsState()
                val addState by WatchStore.addState.collectAsState()
                // Listen all day's battery readout: read again each minute while Home shows the experiment
                var listenBattery by remember { mutableStateOf<String?>(null) }
                var listenSince by remember { mutableStateOf<String?>(null) }
                LaunchedEffect(todosState.listen, listenState) {
                    while (todosState.listen || listenState != ListenState.OFF) {
                        listenSince = ListenResume.since(applicationContext).takeIf { it > 0L }?.let { sinceText(it) }
                        listenBattery = ListenBattery.reading(applicationContext)?.let { ListenBattery.text(applicationContext, it) }
                        delay(60_000L)
                    }
                }

                BackHandler(enabled = route !is Route.Home) {
                    if (route == Route.Add) leaveAdd()
                    route = when (route) {
                        is Route.TodoDetail -> from(route)
                        is Route.TodoChat -> (route as Route.TodoChat).todo
                        is Route.Draft -> (route as Route.Draft).back
                        is Route.Snooze -> (route as Route.Snooze).todo
                        else -> Route.Home
                    }
                }

                // Its words are gone once Talk is closed
                LaunchedEffect(route) {
                    WatchStore.setTalkOpen(route == Route.Talk)
                    if (route !is Route.TodoChat) stopHearing()
                    // So are a to-do's text, chat and drafts once its pages are
                    if (route !is Route.TodoDetail && route !is Route.TodoChat && route !is Route.Draft && route !is Route.Snooze) TodoLink.close()
                }

                val talkDraft by WatchStore.talkDraft.collectAsState()
                LaunchedEffect(talkDraft) {
                    when {
                        talkDraft.isEmpty() -> Unit
                        (route as? Route.Draft)?.todo?.id == talkDraft -> WatchStore.setTalkDraft("") // it is open already
                        else -> route = Route.Talk
                    }
                }

                AppScaffold {
                    when (val r = route) {
                        Route.Home -> HomeScreen(
                            todosState = todosState,
                            phoneConnected = phoneConnected,
                            queuedCount = queuedCount,
                            liveTalkState = liveTalkState,
                            recordingState = recordingState,
                            nowElapsedMsProvider = { SystemClock.elapsedRealtime() },
                            onTalkClick = { openOrStartSidebarTalk() },
                            onTodosClick = { route = Route.Todos },
                            onTodoClick = { todo -> route = Route.TodoDetail(todo.id, fromMain = true) },
                            onRecordClick = { openRecord() },
                            notice = notice,
                            onNoticeClick = { WatchStore.clearNotice() },
                            pendingRecordings = pendingRecordings.size,
                            onAddClick = { startVoiceAdd() },
                            showWatchFaceOffer = watchFaceOffer is MachineWatchFace.Offer.Available,
                            onUseWatchFace = { useMachineWatchFace() },
                            listenState = listenState,
                            onListenToggle = {
                                ListenService.send(
                                    applicationContext,
                                    if (listenState == ListenState.PAUSED) ListenService.ACTION_RESUME else ListenService.ACTION_PAUSE,
                                )
                            },
                            onListenStart = { startListen() },
                            onListenStop = { ListenService.send(applicationContext, ListenService.ACTION_STOP) },
                            onRecordStop = {
                                MeetingRecorderService.stop(applicationContext)
                                openRecord() // its last word: saving, then saved
                            },
                            listenBattery = listenBattery,
                            listenSince = listenSince,
                        )

                        Route.Add -> AddScreen(
                            state = addState,
                            onUndo = { PhoneBridge.undoAdd(applicationContext) },
                            onDone = {
                                WatchStore.setAddState(AddUiState.Idle)
                                route = Route.Home
                            },
                            onTryAgain = { if (asking) startAsk() else startVoiceAdd() },
                            onKeyboard = { startTextAdd() },
                            onTodoClick = { todo ->
                                WatchStore.setAddState(AddUiState.Idle)
                                route = Route.TodoDetail(todo.id)
                            },
                            onTalk = {
                                WatchStore.setAddState(AddUiState.Idle)
                                openOrStartSidebarTalk()
                            },
                        )

                        Route.Talk -> {
                            val words by WatchStore.talkWords.collectAsState()
                            val talking by WatchStore.talking.collectAsState()
                            val typedNote by WatchStore.typedNote.collectAsState()
                            val look = rememberWordsLook(WatchStore.wordsTimes)
                            KeepScreenOn(LiveTalkLogic.isActive(liveTalkState) && look.visible)
                            StayOnAlwaysOn(LiveTalkLogic.isActive(liveTalkState))
                            if (talkDraft.isNotEmpty()) OpenTalkDraft(talkDraft)
                            LaunchedEffect(typedNote) {
                                if (typedNote != null) {
                                    delay(6_000L)
                                    WatchStore.setTypedNote(null)
                                }
                            }
                            LiveTalkScreen(
                                words = words,
                                talking = talking,
                                look = look,
                                typedNote = typedNote,
                                recordingState = recordingState,
                                nowElapsedMsProvider = { SystemClock.elapsedRealtime() },
                                onRecordStop = { MeetingRecorderService.stop(applicationContext) },
                                listenState = listenState,
                                onListenStop = { ListenService.send(applicationContext, ListenService.ACTION_STOP) },
                                onType = { typeToTalk() },
                                state = liveTalkState,
                                onMuteToggle = { muted -> WearTalkService.setMuted(applicationContext, muted) },
                                onEnd = { WearTalkService.end(applicationContext) },
                                onUndo = { WearTalkService.undoSend(applicationContext) },
                                onStartAgain = { main, todoId, todoTitle ->
                                    startLiveTalk(main, todoId, todoTitle)
                                },
                                onRequestMic = { main, todoId, todoTitle ->
                                    requestMicForTalk(main, todoId, todoTitle)
                                },
                                onDone = {
                                    if (!LiveTalkLogic.isActive(WatchStore.liveTalkState.value)) {
                                        WatchStore.setLiveTalkState(LiveTalkUiState.Idle)
                                    }
                                    route = Route.Home
                                },
                                onTakeOver = { main, todoId, todoTitle ->
                                    startLiveTalk(main, todoId, todoTitle, replace = true)
                                },
                            )
                        }

                        Route.Todos -> TodosListScreen(
                            todosState = todosState,
                            phoneConnected = phoneConnected,
                            queuedCount = queuedCount,
                            onTodoClick = { todo -> route = Route.TodoDetail(todo.id) },
                        )

                        is Route.TodoDetail -> {
                            val todo = rememberOpenTodo(r.id, todosState)
                            if (todo == null) {
                                route = from(r)
                            } else {
                                val open by TodoLink.open.collectAsState()
                                FollowTodo(r.id, withChat = false)
                                if (open.old) AskWhileWorking(todosState, phoneConnected)
                                LaunchedEffect(open.gone) { if (open.gone) route = from(r) }
                                val look = rememberWordsLook()
                                WordsPage(look) {
                                    TodoDetailScreen(
                                        todo = todo,
                                        phoneConnected = phoneConnected,
                                        open = open.takeIf { it.id == r.id } ?: TodoOpen(r.id, old = true),
                                        wordsVisible = look.visible,
                                        actions = TodoActions(
                                            onDo = { TodoLink.press(applicationContext, it) },
                                            onDraft = { route = Route.Draft(r, it) },
                                            onRead = { route = Route.TodoChat(r, fromTop = true) },
                                            onChat = { route = Route.TodoChat(r) },
                                            onSnoozeTimes = { route = Route.Snooze(r) },
                                            onReject = { TodoLink.press(applicationContext, "reject") },
                                            onOnPhone = { openOnPhone(r.id, open.detail?.phoneFor.orEmpty()) },
                                            onUndo = { TodoLink.undo(applicationContext) },
                                        ),
                                        onTalkClick = { item ->
                                            startLiveTalk(main = false, todoId = item.id, todoTitle = item.title)
                                        },
                                        onMarkDone = { item ->
                                            PhoneBridge.sendDecide(applicationContext, item.id, WatchProtocol.ACTION_DONE)
                                            route = from(r)
                                        },
                                        onSnooze = { item ->
                                            PhoneBridge.sendDecide(applicationContext, item.id, WatchProtocol.ACTION_SNOOZE)
                                            route = from(r)
                                        },
                                    )
                                }
                            }
                        }

                        is Route.TodoChat -> {
                            val open by TodoLink.open.collectAsState()
                            val heard by hearing.collectAsState()
                            FollowTodo(r.todo.id, withChat = true)
                            val look = rememberWordsLook()
                            WordsPage(look) {
                                TodoChatScreen(
                                    title = open.detail?.title ?: todosState.todos.firstOrNull { it.id == r.todo.id }?.title.orEmpty(),
                                    open = open, hearing = heard, wordsVisible = look.visible, fromTop = r.fromTop,
                                    onVoice = { sayInChat() },
                                    onType = { typeInChat() },
                                    onDraft = { route = Route.Draft(r.todo, it, r) },
                                    onOnPhone = { openOnPhone(r.todo.id, open.detail?.phoneFor.orEmpty()) },
                                )
                            }
                        }

                        is Route.Draft -> {
                            val open by TodoLink.open.collectAsState()
                            FollowTodo(r.todo.id, withChat = false)
                            val look = rememberWordsLook()
                            // Talk may be reading it out, for a yes
                            KeepScreenOn(LiveTalkLogic.isActive(liveTalkState) && look.visible)
                            WordsPage(look) {
                                DraftScreen(
                                    draft = r.draft, open = open, wordsVisible = look.visible,
                                    onSeen = { TodoLink.seen(applicationContext, r.draft) },
                                    onSend = {
                                        TodoLink.send(applicationContext, r.draft)
                                        route = r.todo // where the send is followed, with its Undo
                                    },
                                    onOnPhone = { openOnPhone(r.todo.id) },
                                )
                            }
                        }

                        is Route.Snooze -> {
                            val open by TodoLink.open.collectAsState()
                            SnoozeScreen(open.detail?.snooze.orEmpty()) { option ->
                                TodoLink.press(applicationContext, "snooze", option)
                                route = r.todo
                            }
                        }

                        Route.Record -> RecordScreen(
                            recordingState = recordingState,
                            phoneConnected = phoneConnected,
                            micGranted = micGranted,
                            nowElapsedMsProvider = { SystemClock.elapsedRealtime() },
                            onStartRecording = { requestAndStartRecording() },
                            onStopRecording = { MeetingRecorderService.stop(applicationContext) },
                            onPauseRecording = { paused -> MeetingRecorderService.pause(applicationContext, paused) },
                            onDone = {
                                WatchStore.recordingTracker.reset()
                                WatchStore.publishRecordingState()
                                route = Route.Home
                            },
                            pending = pendingRecordings,
                            onSendPending = { PhoneBridge.retryPending(applicationContext) },
                            onDiscardPending = { sid -> PhoneBridge.discardRecording(applicationContext, sid) },
                        )
                    }
                }
            }
        }
    }

    /** Where a to-do was opened from: the main screen, Talk, or the whole list. */
    private fun from(detail: Route): Route = when {
        (detail as? Route.TodoDetail)?.fromTalk == true -> Route.Talk
        (detail as? Route.TodoDetail)?.fromMain == true -> Route.Home
        else -> Route.Todos
    }

    /**
     * Talk wants a draft on the screen (its call was cut off while the draft waited for an OK): it opens as soon as it is here,
     * over the Talk screen, which stays until then and is where back leads. It sends only by its own Send, read first as always.
     */
    @Composable
    private fun OpenTalkDraft(todoId: String) {
        val open by TodoLink.open.collectAsState()
        FollowTodo(todoId, withChat = false)
        LaunchedEffect(open) {
            val detail = open.takeIf { it.id == todoId }?.detail ?: return@LaunchedEffect
            val todo = Route.TodoDetail(todoId, fromTalk = true)
            route = detail.drafts.singleOrNull()?.let { Route.Draft(todo, it, Route.Talk) } ?: todo
            WatchStore.setTalkDraft("")
        }
    }

    /** "09:12"; another day's with its day: "Sun 09:12". */
    private fun sinceText(ms: Long): String = android.text.format.DateUtils.formatDateTime(
        this, ms,
        android.text.format.DateUtils.FORMAT_SHOW_TIME or
            if (android.text.format.DateUtils.isToday(ms)) 0 else android.text.format.DateUtils.FORMAT_SHOW_WEEKDAY or android.text.format.DateUtils.FORMAT_ABBREV_WEEKDAY,
    )

    /** Typed words are for the voice; while a question waits for a spoken yes there is nothing to type. */
    private fun typeToTalk() {
        val live = WatchStore.liveTalkState.value as? LiveTalkUiState.Live ?: return
        if (live.askingConfirm) return WatchStore.setTypedNote(WatchStore.TypedNote.SAY_YES_ALOUD)
        runCatching { typeLauncher.launch(VoiceAddInput.remoteInput(this, talk = true)) }
            .onFailure { WatchStore.setTypedNote(WatchStore.TypedNote.NOT_PASSED_ON) }
    }

    /** The to-do's chat in the phone app, or the sign-in it waits on; Wear OS opens it there (the owner unlocks the phone). */
    private fun openOnPhone(todoId: String, what: String = "") {
        val link = Intent(Intent.ACTION_VIEW, Uri.parse("computer.themachine.app://chat").buildUpon().appendQueryParameter("id", todoId)
            .apply { if (what == "signin") appendQueryParameter("signin", "1") }.build())
            .addCategory(Intent.CATEGORY_BROWSABLE)
        lifecycleScope.launch {
            val opened = runCatching { RemoteActivityHelper(applicationContext).startRemoteActivity(link).await() }.isSuccess
            Toast.makeText(applicationContext, if (opened) R.string.talk_on_phone_done else R.string.phone_not_connected, Toast.LENGTH_SHORT).show()
        }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        setIntent(intent)
        applyIntent(intent)
        PhoneBridge.checkConnectionAndSync(applicationContext)
    }

    override fun onStart() {
        super.onStart()
        WatchStore.setTalkOpen(route == Route.Talk)
    }

    override fun onResume() {
        super.onResume()
        micGranted = hasMicPermission()
        PhoneBridge.refreshIfStale(applicationContext) // back from the background: onCreate and onNewIntent ask already
        lifecycleScope.launch { watchFaceOffer = MachineWatchFace.offer(applicationContext) }
    }

    private fun useMachineWatchFace() {
        if (ContextCompat.checkSelfPermission(this, MachineWatchFace.SET_ACTIVE_PERMISSION) == PackageManager.PERMISSION_GRANTED) {
            setMachineWatchFace()
        } else {
            watchFacePermissionLauncher.launch(MachineWatchFace.SET_ACTIVE_PERMISSION)
        }
    }

    private fun setMachineWatchFace() {
        lifecycleScope.launch {
            if (MachineWatchFace.setActive(applicationContext)) {
                watchFaceOffer = MachineWatchFace.Offer.Hidden
                // a brief toast, never a card on home: the face itself shows it worked
                Toast.makeText(applicationContext, R.string.watch_face_set, Toast.LENGTH_SHORT).show()
            } else {
                WatchStore.showNotice(getString(R.string.watch_face_pick_hint))
            }
        }
    }

    private fun applyIntent(intent: Intent?) {
        if (intent == null) return
        val openExisting = intent.getBooleanExtra(EXTRA_OPEN_EXISTING, false)
        val target = intent.getStringExtra(EXTRA_ROUTE) ?: when (intent.action) {
            ACTION_TALK, Intent.ACTION_ASSIST, Intent.ACTION_VOICE_COMMAND -> ROUTE_TALK
            ACTION_RECORD -> ROUTE_RECORD
            else -> null
        }
        when (target) {
            ROUTE_TALK -> {
                if (LiveTalkLogic.isActive(WatchStore.liveTalkState.value)) {
                    route = Route.Talk
                } else if (!openExisting && trustedStart(intent) && assistLaunch(intent)) {
                    startAsk() // the long-press: an instant answer when it is one of those asks, else Talk
                } else if (!openExisting && trustedStart(intent)) {
                    openOrStartSidebarTalk()
                } else { // the Talk screen with its Talk button: started by the owner's tap
                    WatchStore.setLiveTalkState(LiveTalkUiState.Idle)
                    route = Route.Talk
                }
            }
            ROUTE_HOME -> route = Route.Home
            ROUTE_ADD -> if (!openExisting && trustedStart(intent)) startVoiceAdd() else route = Route.Home
            ROUTE_TODOS -> route = Route.Todos
            ROUTE_TODO_DETAIL -> {
                val id = intent.getStringExtra(EXTRA_TODO_ID)
                route = if (!id.isNullOrEmpty()) Route.TodoDetail(id) else Route.Todos
            }
            ROUTE_RECORD -> openRecord()
            ROUTE_LISTEN_RESUME -> { // "Listening stopped. Tap to resume": the app in front may turn the mic on again
                route = Route.Home
                ListenResume.clear(this)
                if (!openExisting && trustedStart(intent) && ListenResume.choice(this) == ListenResume.Choice.ON) startListen()
            }
        }
    }

    private fun startListen() {
        if (hasMicPermission()) {
            ListenService.send(applicationContext, ListenService.ACTION_START)
        } else {
            listenAfterPermission = true
            permissionsLauncher.launch(arrayOf(Manifest.permission.RECORD_AUDIO))
        }
    }

    /**
     * Add a to-do: one press listens at once in our own screen and the end of speech adds it. The first time it asks
     * for the mic; without a recognizer or the mic, Wear's text input takes over.
     */
    private fun startVoiceAdd() {
        asking = false
        route = Route.Add
        if (!SpeechRecognizer.isRecognitionAvailable(this)) return startTextAdd()
        if (!hasMicPermission()) {
            voiceAddAfterPermission = true
            permissionsLauncher.launch(arrayOf(Manifest.permission.RECORD_AUDIO))
            return
        }
        if (!voiceAdd.start()) startTextAdd()
    }

    /**
     * The watch's assistant (long-press): listens at once in the Add screen's Listening, and what was said goes through
     * [onSaid]: an instant answer, an add, or else Talk. Without a recognizer of its own, Wear's text input hears it.
     */
    private fun startAsk() {
        asking = true
        route = Route.Add
        if (!SpeechRecognizer.isRecognitionAvailable(this)) return startTextAdd() // Wear's own input; still an ask
        if (!hasMicPermission()) {
            voiceAddAfterPermission = true
            permissionsLauncher.launch(arrayOf(Manifest.permission.RECORD_AUDIO))
            return
        }
        if (!voiceAdd.start(asking = true)) startTextAdd()
    }

    /**
     * What the owner said or typed, from Add a to-do or the assistant: one of the instant asks is answered from the
     * watch's own to-dos and meetings at once (no model, no phone); "Add … to my list" adds that; anything else is a
     * new to-do from Add a to-do, and Talk from the assistant. An ask the watch can't answer yet (no to-dos from the
     * phone, signed out, or no meetings from an older Machine) goes to Talk too, or from Add says why. True when handled.
     */
    private fun onSaid(said: String): Boolean {
        val locale = resources.configuration.locales[0]
        val phrases = QuickAsk.Phrases(
            asks = mapOf(
                QuickAsk.Ask.LIST to resources.getStringArray(R.array.ask_list_phrases).toList(),
                QuickAsk.Ask.NEXT to resources.getStringArray(R.array.ask_next_phrases).toList(),
                QuickAsk.Ask.URGENT to resources.getStringArray(R.array.ask_urgent_phrases).toList(),
                QuickAsk.Ask.MEETING to resources.getStringArray(R.array.ask_meeting_phrases).toList(),
            ),
            add = resources.getStringArray(R.array.ask_add_phrases).toList(),
        )
        return when (val heard = QuickAsk.heard(said, phrases, locale)) {
            is QuickAsk.Heard.Asked -> {
                val answer = QuickAsk.answer(heard.ask, WatchStore.todos.value, java.time.Instant.now(), java.time.LocalDate.now())
                when {
                    answer != null -> WatchStore.setAddState(AddUiState.Answered(answer))
                    asking -> {
                        WatchStore.setAddState(AddUiState.Idle)
                        openOrStartSidebarTalk()
                    }
                    else -> WatchStore.setAddState(
                        AddUiState.Failed(getString(if (WatchStore.todos.value.signedIn) R.string.todos_updating else R.string.sign_in_on_phone)),
                    )
                }
                if (answer == null) PhoneBridge.refreshIfStale(applicationContext)
                true
            }
            is QuickAsk.Heard.Add -> PhoneBridge.addTodo(applicationContext, heard.text)
            QuickAsk.Heard.Other -> if (asking) {
                WatchStore.setAddState(AddUiState.Idle)
                openOrStartSidebarTalk()
                true
            } else {
                PhoneBridge.addTodo(applicationContext, said)
            }
        }
    }

    /** The system's assistant launch (long-press), not our own Talk tile or the Talk button. */
    private fun assistLaunch(intent: Intent): Boolean =
        intent.getStringExtra(EXTRA_ROUTE) == null && (intent.action == Intent.ACTION_ASSIST || intent.action == Intent.ACTION_VOICE_COMMAND)

    override fun onStop() {
        super.onStop()
        WatchStore.setTalkOpen(false)
        stopHearing()
        if (voiceAdd.listening) leaveAdd() // the watch went dark or another app came up: stop listening
    }

    private fun leaveAdd() {
        voiceAdd.cancel()
        asking = false
        if (WatchStore.addState.value is AddUiState.Listening) WatchStore.setAddState(AddUiState.Idle)
        route = Route.Home
    }

    /**
     * Add a to-do by Wear's text input (voice, keyboard, a Send button), or the plain speech recognizer on a watch
     * without it; the words go in speechLauncher.
     */
    private fun startTextAdd() {
        voiceAdd.cancel()
        for (ask in listOf(VoiceAddInput.remoteInput(this, asking), VoiceAddInput.speechRecognizer(this, asking))) {
            try {
                speechLauncher.launch(ask)
                return
            } catch (_: ActivityNotFoundException) {
            }
        }
        WatchStore.setAddState(AddUiState.Failed(getString(R.string.add_no_voice)))
        route = Route.Add
    }

    private fun openRecord() {
        WatchStore.refreshPendingRecordings(applicationContext)
        route = Route.Record
    }

    /**
     * Whether this launch may start Talk without a tap: our own Talk tile (its extras carry this app's private launch
     * key, which other apps can't read), or the system's assistant (long-press) launched by the system or a
     * preinstalled system app. Another app's launch, or one naming its own referrer, needs the owner's tap.
     */
    private fun trustedStart(intent: Intent): Boolean {
        val key = intent.getStringExtra(EXTRA_LAUNCH_KEY)
        if (key != null && MessageDigest.isEqual(key.toByteArray(), launchKey(this).toByteArray())) return true
        if (intent.action != Intent.ACTION_ASSIST && intent.action != Intent.ACTION_VOICE_COMMAND) return false
        if (intent.hasExtra(Intent.EXTRA_REFERRER) || intent.hasExtra(Intent.EXTRA_REFERRER_NAME)) return false
        val from = referrer?.takeIf { it.scheme == "android-app" }?.host ?: return false
        if (from == packageName || from == "android") return true
        val info = runCatching { packageManager.getApplicationInfo(from, 0) }.getOrNull() ?: return false
        return info.flags and ApplicationInfo.FLAG_SYSTEM != 0
    }

    private fun openOrStartSidebarTalk() {
        if (LiveTalkLogic.isActive(WatchStore.liveTalkState.value)) {
            route = Route.Talk
            return
        }
        startLiveTalk(main = true)
    }

    private fun startLiveTalk(main: Boolean, todoId: String = "", todoTitle: String = "", replace: Boolean = false) {
        route = Route.Talk
        if (!hasMicPermission()) {
            requestMicForTalk(main, todoId, todoTitle)
            return
        }
        WearTalkService.requestStart(applicationContext, main, todoId, todoTitle, replace)
    }

    private fun requestMicForTalk(main: Boolean, todoId: String, todoTitle: String) {
        if (hasMicPermission()) {
            WearTalkService.requestStart(applicationContext, main, todoId, todoTitle)
            return
        }
        pendingTalkAfterPermission = PendingTalkStart(main, todoId, todoTitle)
        val perms = mutableListOf(Manifest.permission.RECORD_AUDIO)
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            perms.add(Manifest.permission.POST_NOTIFICATIONS)
        }
        permissionsLauncher.launch(perms.toTypedArray())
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
        const val EXTRA_OPEN_EXISTING = "open_existing"
        const val EXTRA_LAUNCH_KEY = "launch_key"

        /** This install's private launch key (random, kept in the app's own storage), put in our Talk tile's extras. */
        @Synchronized
        fun launchKey(context: Context): String {
            val prefs = context.applicationContext.getSharedPreferences("watch_launch", Context.MODE_PRIVATE)
            prefs.getString("key", null)?.let { return it }
            val bytes = ByteArray(16).also { SecureRandom().nextBytes(it) }
            val key = bytes.joinToString("") { "%02x".format(it) }
            prefs.edit().putString("key", key).apply()
            return key
        }

        const val ROUTE_HOME = "home"
        const val ROUTE_ADD = "add"
        const val ROUTE_TALK = "talk"
        const val ROUTE_TODOS = "todos"
        const val ROUTE_TODO_DETAIL = "todo_detail"
        const val ROUTE_RECORD = "record"
        const val ROUTE_LISTEN_RESUME = "listen_resume"
    }
}
