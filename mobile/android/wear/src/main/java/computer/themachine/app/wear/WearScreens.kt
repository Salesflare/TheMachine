package computer.themachine.app.wear

import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.LocalIndication
import androidx.compose.foundation.clickable
import androidx.compose.foundation.indication
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.layout.layout
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.pluralStringResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.wear.compose.foundation.lazy.ScalingLazyListScope
import androidx.wear.compose.foundation.lazy.items
import androidx.wear.compose.material3.Button
import androidx.wear.compose.material3.ButtonDefaults
import androidx.wear.compose.material3.Card
import androidx.wear.compose.material3.CircularProgressIndicator
import androidx.wear.compose.material3.FilledIconButton
import androidx.wear.compose.material3.FilledTonalButton
import androidx.wear.compose.material3.Icon
import androidx.wear.compose.material3.IconButtonDefaults
import androidx.wear.compose.material3.ListHeader
import androidx.wear.compose.material3.LocalContentColor
import androidx.wear.compose.material3.LocalTextStyle
import androidx.wear.compose.material3.LocalTextStyle
import androidx.wear.compose.material3.MaterialTheme
import androidx.wear.compose.material3.OutlinedButton
import androidx.wear.compose.material3.ScreenScaffold
import androidx.wear.compose.material3.Text
import com.google.android.horologist.annotations.ExperimentalHorologistApi
import com.google.android.horologist.compose.layout.ScalingLazyColumn
import com.google.android.horologist.compose.layout.ScalingLazyColumnDefaults
import com.google.android.horologist.compose.layout.rememberResponsiveColumnState
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.first

/**
 * An action button's icon and label, centered together: a button at the bottom of a round screen loses its corners to
 * the edge, and a label that starts at the left loses its first letter there.
 */
@Composable
private fun ActionLabel(text: String, fontWeight: FontWeight? = null, icon: Int? = null, tint: Color? = null, style: TextStyle = LocalTextStyle.current) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.Center,
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (icon != null) {
            Icon(
                painter = painterResource(icon),
                contentDescription = null,
                tint = tint ?: LocalContentColor.current,
                modifier = Modifier.size(20.dp),
            )
            Spacer(Modifier.width(8.dp))
        }
        FitText(
            text = text,
            style = style,
            fontWeight = fontWeight,
            textAlign = TextAlign.Center,
            maxLines = 2,
            modifier = Modifier.weight(1f, fill = false),
        )
    }
}

/** The smaller line under an [ActionLabel], centered like it. */
@Composable
private fun ActionNote(text: String, color: Color = Color.Unspecified, maxLines: Int = 1) {
    Text(
        text = text,
        color = color,
        textAlign = TextAlign.Center,
        maxLines = maxLines,
        overflow = TextOverflow.Ellipsis,
        modifier = Modifier.fillMaxWidth().roundSafeText(),
    )
}

/** Whether a list has shown its first rows since the app started. */
private object FirstList {
    var shown by mutableStateOf(false)
}

/**
 * Shared responsive Wear OS screen container using Horologist's responsive ScalingLazyColumn and Wear Material 3's
 * ScreenScaffold: automatically adapts margins for round and square watch displays and handles rotary crown scrolling.
 */
@OptIn(ExperimentalHorologistApi::class)
@Composable
fun WearListScreen(
    modifier: Modifier = Modifier,
    topShare: Float? = null,
    content: ScalingLazyListScope.() -> Unit,
) {
    val responsive = ScalingLazyColumnDefaults.padding(
            first = ScalingLazyColumnDefaults.ItemType.Text,
            last = ScalingLazyColumnDefaults.ItemType.Chip,
        )
    val width = androidx.compose.ui.platform.LocalConfiguration.current.screenWidthDp
    val columnState = rememberResponsiveColumnState(
        contentPadding = {
            val room = responsive()
            if (topShare == null) room else PaddingValues(
                start = room.calculateLeftPadding(LayoutDirection.Ltr), end = room.calculateRightPadding(LayoutDirection.Ltr),
                top = (width * topShare).dp, bottom = room.calculateBottomPadding(),
            )
        },
    )
    LaunchedEffect(columnState) {
        snapshotFlow { columnState.state.layoutInfo.visibleItemsInfo.isNotEmpty() }.first { it }
        FirstList.shown = true
    }
    ScreenScaffold(
        scrollState = columnState.state,
        modifier = modifier
            .fillMaxSize()
            .background(WearColors.Background),
    ) {
        ScalingLazyColumn(
            columnState = columnState,
            modifier = Modifier.fillMaxSize(),
            content = content,
        )
        // A slow watch takes seconds to lay out the first rows after the splash: the Machine stays instead of black
        if (!FirstList.shown) {
            Image(
                painter = painterResource(R.drawable.robot_wave),
                contentDescription = null,
                modifier = Modifier.align(Alignment.Center).size(48.dp),
            )
        }
    }
}

/**
 * Side room for text on a watch screen. A round screen narrows above and below its middle, so lines of text keep a
 * share of the screen's width from the edge (more than buttons get), the same on small and large watches.
 */
@Composable
fun Modifier.roundSafeText(): Modifier {
    val config = androidx.compose.ui.platform.LocalConfiguration.current
    return padding(horizontal = if (config.isScreenRound) (config.screenWidthDp * 0.1f).dp else 4.dp)
}

/** A small watch at the largest text sizes: a screen leaves out what can wait, so its main button is whole on opening. */
@Composable
private fun isCrowded(): Boolean {
    val config = androidx.compose.ui.platform.LocalConfiguration.current
    return config.screenWidthDp < 210 && config.fontScale > 1.1f
}

@Composable
private fun ConnectionBanner(
    phoneConnected: Boolean,
    signedIn: Boolean,
    queuedCount: Int,
) {
    when {
        !phoneConnected -> StatusChip(
            text = stringResource(R.string.phone_not_connected),
            tint = WearColors.OfflineAmber,
            iconRes = R.drawable.ic_phone_off,
        )
        !signedIn -> StatusChip(
            text = stringResource(R.string.sign_in_on_phone),
            tint = WearColors.OfflineAmber,
            iconRes = R.drawable.ic_phone_off,
        )
        queuedCount > 0 -> StatusChip(
            text = stringResource(R.string.queued_count, queuedCount),
            tint = WearColors.Primary,
            iconRes = R.drawable.ic_snooze,
        )
    }
}

/** A short note for the owner (what wasn't sent and why); a tap clears it. */
@Composable
private fun NoticeChip(text: String, onClick: () -> Unit) {
    Card(onClick = onClick, modifier = Modifier.fillMaxWidth()) {
        Text(
            text = text,
            color = WearColors.OfflineAmber,
            style = MaterialTheme.typography.labelSmall,
            textAlign = TextAlign.Center,
            modifier = Modifier.fillMaxWidth(),
        )
    }
}

/** Due date in words, in the watch's language: "Due tomorrow", "Due Thu", "Due Dec 18", "Overdue". */
@Composable
fun dueText(due: String): String? {
    val locale = androidx.compose.ui.platform.LocalConfiguration.current.locales[0]
    return when (val words = WatchProtocol.dueWords(due, java.time.LocalDate.now(), locale)) {
        null -> null
        DueWords.Overdue -> stringResource(R.string.todo_overdue)
        DueWords.Today -> stringResource(R.string.todo_due_today)
        DueWords.Tomorrow -> stringResource(R.string.todo_due_tomorrow)
        is DueWords.On -> stringResource(R.string.todo_due, words.day)
        is DueWords.Date -> stringResource(
            R.string.todo_due,
            java.time.format.DateTimeFormatter.ofPattern(
                android.text.format.DateFormat.getBestDateTimePattern(locale, "MMMd"),
                locale,
            ).format(words.day),
        )
    }
}

@Composable
private fun StatusChip(text: String, tint: Color, iconRes: Int) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(14.dp))
            .background(WearColors.Surface)
            .roundSafeText()
            .padding(vertical = 6.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.Center,
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = tint,
            modifier = Modifier.size(14.dp),
        )
        Spacer(Modifier.width(6.dp))
        FitText(
            text = text,
            color = tint,
            style = MaterialTheme.typography.labelSmall,
            maxLines = 1,
            textAlign = TextAlign.Center,
            modifier = Modifier.weight(1f, fill = false),
        )
    }
}

/**
 * Main screen: the to-dos. On top the robot with how many there are, Add a to-do and Talk beside him; under the first
 * to-dos the whole list, Record meeting, Listen all day and the watch face. What runs (Talk, a recording, listening) has a
 * row of its own above it all, with Stop.
 */
@Composable
fun HomeScreen(
    todosState: WatchTodosState,
    phoneConnected: Boolean,
    queuedCount: Int,
    recordingState: RecordingUiState,
    nowElapsedMsProvider: () -> Long,
    onTalkClick: () -> Unit,
    onTodosClick: () -> Unit,
    onRecordClick: () -> Unit,
    onTodoClick: (WatchTodo) -> Unit = {},
    liveTalkState: LiveTalkUiState = LiveTalkUiState.Idle,
    notice: String? = null,
    onNoticeClick: () -> Unit = {},
    pendingRecordings: Int = 0,
    onAddClick: () -> Unit = {},
    showWatchFaceOffer: Boolean = false,
    onUseWatchFace: () -> Unit = {},
    listenState: ListenState = ListenState.OFF,
    onListenToggle: () -> Unit = {},
    onListenStart: () -> Unit = {},
    onListenStop: () -> Unit = {},
    onRecordStop: () -> Unit = {},
    listenBattery: String? = null,
    listenSince: String? = null,
) {
    WearListScreen(topShare = 0.13f) {
        if (notice != null) {
            item { NoticeChip(notice, onNoticeClick) }
        }
        if (recordingState is RecordingUiState.Recording) {
            item { ActiveRecordingRow(recordingState, nowElapsedMsProvider, onRecordClick, onRecordStop) }
        }
        if (listenState != ListenState.OFF) {
            item { ListeningRow(listenState, listenSince, onListenToggle, onListenStop) }
        }
        if (liveTalkState is LiveTalkUiState.Live) {
            item { ActiveLiveTalkBanner(live = liveTalkState, onClick = onTalkClick) }
        }
        item { MainHeader(todosState, onAddClick, onTalkClick) }
        if (!phoneConnected || !todosState.signedIn || queuedCount > 0) {
            item { ConnectionBanner(phoneConnected, todosState.signedIn, queuedCount) }
        }
        val todos = if (todosState.signedIn) todosState.todos.take(MAIN_TODOS) else emptyList()
        items(todos, key = { it.id }) { todo ->
            Card(onClick = { onTodoClick(todo) }, modifier = Modifier.fillMaxWidth()) {
                TodoRowText(todo, summary = false, lines = 2)
            }
        }
        if (todosState.signedIn && todos.isEmpty() && todosState.count == 0) {
            item {
                Text(
                    text = stringResource(if (todosState.updating) R.string.todos_updating else R.string.todos_empty),
                    color = WearColors.OnSurfaceDim,
                    style = MaterialTheme.typography.bodyMedium,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.padding(vertical = 10.dp).roundSafeText(),
                )
            }
        }
        if (todosState.signedIn && todosState.count > 0) {
            item {
                FilledTonalButton(
                    onClick = onTodosClick,
                    modifier = Modifier.fillMaxWidth(),
                    label = { ActionLabel(stringResource(R.string.todos_all, todosState.count), icon = R.drawable.ic_todos, tint = WearColors.Primary) },
                )
            }
        }
        if (recordingState !is RecordingUiState.Recording) {
            item {
                FilledTonalButton(
                    onClick = onRecordClick,
                    modifier = Modifier.fillMaxWidth(),
                    label = { ActionLabel(stringResource(R.string.record_meeting), icon = R.drawable.ic_record, tint = WearColors.RecordRed) },
                    secondaryLabel = if (pendingRecordings > 0) {
                        { ActionNote(pluralStringResource(R.plurals.record_pending_count, pendingRecordings, pendingRecordings), color = WearColors.OfflineAmber) }
                    } else {
                        null
                    },
                )
            }
        }
        if (todosState.listen || listenState != ListenState.OFF) {
            item {
                val on = listenState != ListenState.OFF
                FilledTonalButton(
                    onClick = if (on) onListenStop else onListenStart,
                    modifier = Modifier.fillMaxWidth(),
                    label = { ActionLabel(stringResource(if (on) R.string.listen_stop else R.string.listen_button), icon = if (on) R.drawable.ic_stop else R.drawable.ic_mic, tint = WearColors.Primary) },
                    // Since when, and what listening costs: battery then and now, and per hour (ListenBattery), also after it stopped
                    secondaryLabel = {
                        Column {
                            if (on && listenSince != null) ActionNote(stringResource(R.string.listen_since, listenSince), color = WearColors.Primary)
                            ActionNote(
                                // "92% → 84%" stays on one line
                                listenBattery?.replace(" → ", "\u00A0→\u00A0") ?: stringResource(R.string.listen_experiment),
                                color = WearColors.OnSurfaceDim,
                                maxLines = 3,
                            )
                        }
                    },
                )
            }
        }
        if (showWatchFaceOffer) {
            item {
                // Optional: the Machine face is in the face picker already; this makes it the face in one press.
                FilledTonalButton(
                    onClick = onUseWatchFace,
                    modifier = Modifier.fillMaxWidth(),
                    label = { ActionLabel(stringResource(R.string.watch_face_use), icon = R.drawable.robot_wave, tint = Color.Unspecified) },
                )
            }
        }
    }
}

private const val MAIN_TODOS = 5

/** The robot with how many to-dos there are, Add a to-do on his left and Talk on his right. */
@Composable
private fun MainHeader(state: WatchTodosState, onAdd: () -> Unit, onTalk: () -> Unit) {
    val w = androidx.compose.ui.platform.LocalConfiguration.current.screenWidthDp
    val button = roundIconSize()
    Row(Modifier.fillMaxWidth().padding(bottom = 2.dp), horizontalArrangement = Arrangement.spacedBy(6.dp, Alignment.CenterHorizontally), verticalAlignment = Alignment.CenterVertically) {
        RoundIcon(R.drawable.ic_add, stringResource(R.string.add_todo), button, onAdd, container = WearColors.Primary, tint = WearColors.OnPrimary)
        Box(Modifier.size((w * 0.29f).dp, (w * 0.215f).dp)) {
            Image(painterResource(R.drawable.robot_calm), contentDescription = stringResource(R.string.app_name), modifier = Modifier.align(Alignment.Center).size((w * 0.265f).dp, (w * 0.215f).dp))
            if (state.signedIn && !state.updating && state.count > 0) {
                val count = if (state.count > 99) "99+" else "${state.count}"
                Box(Modifier.align(Alignment.TopEnd).height(21.dp).widthIn(min = 21.dp).clip(CircleShape).background(WearColors.RecordRed).padding(horizontal = 5.dp), contentAlignment = Alignment.Center) {
                    Text(count, color = WearColors.OnRecordRed, fontSize = 12.sp, lineHeight = 14.sp, fontWeight = FontWeight.Bold)
                }
            }
        }
        RoundIcon(R.drawable.ic_wave, stringResource(R.string.talk_button), button, onTalk, tint = WearColors.Primary)
    }
}

/**
 * Something that runs, in two short lines (what, and since when or how long), and Stop at its right. Low and never more
 * lines, so the first to-do stays in view on a small watch.
 */
@Composable
private fun RunningRow(title: String, note: String, icon: Int, container: Color, content: Color, iconTint: Color, noteColor: Color, tap: String?, stop: String, onClick: () -> Unit, onStop: () -> Unit) {
    val w = androidx.compose.ui.platform.LocalConfiguration.current.screenWidthDp
    val small = w < 215
    val height = if (small) 40.dp else 48.dp
    val press = remember { MutableInteractionSource() }
    val pressStop = remember { MutableInteractionSource() }
    // Low to look at on a small watch, but a finger has 48 dp on both: their touch areas reach into the empty space above and
    // below the row, up to where + and Talk begin
    Row(Modifier.fillMaxWidth().padding(horizontal = (w * 0.05f).dp), verticalAlignment = Alignment.CenterVertically) {
        Box(Modifier.weight(1f).fingerTall(height).clickable(press, indication = null, onClickLabel = tap, onClick = onClick), contentAlignment = Alignment.Center) { Row(
            Modifier.fillMaxWidth().height(height).clip(CircleShape).background(container).indication(press, LocalIndication.current).padding(horizontal = 11.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Icon(painterResource(icon), contentDescription = null, tint = iconTint, modifier = Modifier.size(14.dp))
            Spacer(Modifier.width(6.dp))
            Column {
                // The row doesn't grow, so its text doesn't grow past it either
                val scale = androidx.compose.ui.platform.LocalDensity.current.fontScale.let { if (it > 1.1f) 1.1f / it else 1f }
                val line = LocalTextStyle.current.copy(letterSpacing = 0.sp, fontSize = (if (small) 13 else 15).sp * scale, lineHeight = (if (small) 16 else 18).sp * scale)
                FitText(title, color = content, style = line, fontWeight = FontWeight.SemiBold)
                if (note.isNotEmpty()) FitText(note, color = noteColor, style = line.copy(fontSize = (if (small) 12 else 13).sp * scale))
            }
        } }
        Box(Modifier.width(if (small) 48.dp else 52.dp).fingerTall(height).clickable(pressStop, indication = null, role = Role.Button, onClick = onStop), contentAlignment = Alignment.CenterEnd) {
            Box(Modifier.size(if (small) 44.dp else 48.dp, height).clip(CircleShape).background(container).indication(pressStop, LocalIndication.current), contentAlignment = Alignment.Center) {
                Icon(painterResource(R.drawable.ic_stop), contentDescription = stop, tint = content, modifier = Modifier.size(20.dp))
            }
        }
    }
}

/** Takes [height] in the layout and at least 48 dp for a finger, as much more above as below. */
private fun Modifier.fingerTall(height: androidx.compose.ui.unit.Dp) = layout { measurable, constraints ->
    val tall = maxOf(48.dp, height + 4.dp).roundToPx() // the list draws its top row a little smaller
    val placed = measurable.measure(constraints.copy(minHeight = tall, maxHeight = tall))
    layout(placed.width, height.roundToPx()) { placed.place(0, (height.roundToPx() - tall) / 2) }
}

/**
 * Listen all day is on: a red dot while the microphone is on, and since when; one tap pauses it (the microphone goes off at
 * once), another tap goes on. Off the wrist or at bedtime it says so, without the red dot: the microphone is off until the
 * watch is back on the wrist (a tap still pauses it for good).
 */
@Composable
private fun ListeningRow(state: ListenState, since: String?, onClick: () -> Unit, onStop: () -> Unit) {
    val on = state == ListenState.LISTENING
    val away = when (state) {
        ListenState.OFF_WRIST -> stringResource(R.string.listen_row_off_wrist)
        ListenState.BEDTIME -> stringResource(R.string.listen_row_bedtime)
        else -> null
    }
    RunningRow(
        title = away ?: stringResource(if (state == ListenState.PAUSED) R.string.record_paused else R.string.listen_short),
        note = if (away != null) stringResource(R.string.listen_row_mic_off) else if (on && since != null) stringResource(R.string.listen_from, since) else "",
        icon = if (on) R.drawable.ic_record else R.drawable.ic_pause,
        container = WearColors.SurfaceRaised,
        content = WearColors.OnSurface,
        iconTint = if (on) WearColors.RecordRed else WearColors.OnSurfaceDim,
        noteColor = WearColors.OnSurfaceDim,
        tap = stringResource(if (state == ListenState.PAUSED) R.string.listen_tap_resume else R.string.listen_tap_pause),
        stop = stringResource(R.string.listen_stop),
        onClick = onClick,
        onStop = onStop,
    )
}

/** How long it has recorded, second by second; it stands still in a pause. */
@Composable
internal fun recordedTime(recording: RecordingUiState.Recording, nowElapsedMsProvider: () -> Long): String {
    var elapsed by remember(recording) { mutableLongStateOf(recording.recordedMs(nowElapsedMsProvider())) }
    LaunchedEffect(recording) {
        while (true) {
            elapsed = recording.recordedMs(nowElapsedMsProvider())
            delay(1000L)
        }
    }
    return WatchProtocol.formatElapsed(elapsed)
}

@Composable
private fun ActiveRecordingRow(recording: RecordingUiState.Recording, nowElapsedMsProvider: () -> Long, onClick: () -> Unit, onStop: () -> Unit) = RunningRow(
    title = stringResource(if (recording.paused) R.string.record_paused else R.string.record_active),
    note = recordedTime(recording, nowElapsedMsProvider),
    icon = if (recording.paused) R.drawable.ic_pause else R.drawable.ic_record,
    container = WearColors.RecordRed,
    content = WearColors.OnRecordRed,
    iconTint = WearColors.OnRecordRed,
    noteColor = WearColors.OnRecordRed,
    tap = null,
    stop = stringResource(R.string.record_stop),
    onClick = onClick,
    onStop = onStop,
)

@Composable
private fun ActiveLiveTalkBanner(
    live: LiveTalkUiState.Live,
    onClick: () -> Unit,
) {
    val near = LiveTalkLogic.isLastMinute(live.elapsedSecs, live.limitSecs, live.warnSecs)
    val clock = if (near) {
        stringResource(R.string.talk_time_left, LiveTalkLogic.formatClock(LiveTalkLogic.remainingSecs(live.elapsedSecs, live.limitSecs)))
    } else {
        LiveTalkLogic.formatClock(live.elapsedSecs)
    }
    val status = if (live.muted) stringResource(R.string.talk_muted) else stringResource(R.string.talk_live_label)
    Button(
        onClick = onClick,
        modifier = Modifier.fillMaxWidth(),
        colors = ButtonDefaults.buttonColors(
            containerColor = if (near) WearColors.OfflineAmber else WearColors.Primary,
            contentColor = WearColors.OnPrimary,
        ),
        label = {
            ActionLabel("$status · $clock", fontWeight = FontWeight.Bold, icon = R.drawable.ic_wave)
        },
        secondaryLabel = if (live.todoTitle.isNotEmpty()) {
            {
                ActionNote(live.todoTitle)
            }
        } else {
            null
        },
    )
}

/**
 * Talk live: a chat while it goes on (TalkChat.kt), and plain screens around it: connecting, no phone (never starts the
 * mic or the foreground service), refused with the reason, ended.
 */
@Composable
fun LiveTalkScreen(
    state: LiveTalkUiState,
    onMuteToggle: (Boolean) -> Unit,
    onEnd: () -> Unit,
    onUndo: () -> Unit,
    onStartAgain: (main: Boolean, todoId: String, todoTitle: String) -> Unit,
    onRequestMic: (main: Boolean, todoId: String, todoTitle: String) -> Unit,
    onDone: () -> Unit,
    onTakeOver: (main: Boolean, todoId: String, todoTitle: String) -> Unit = { _, _, _ -> },
    words: TalkWords = TalkWords(),
    talking: Boolean = false,
    wordsVisible: Boolean = true,
    typedNote: WatchStore.TypedNote? = null,
    listenState: ListenState = ListenState.OFF,
    onType: () -> Unit = {},
    onOnPhone: () -> Unit = {},
    onListenStop: () -> Unit = {},
    recordingState: RecordingUiState = RecordingUiState.Idle,
    nowElapsedMsProvider: () -> Long = { 0L },
    onRecordStop: () -> Unit = {},
) {
    val live = state as? LiveTalkUiState.Live
    val ended = (state as? LiveTalkUiState.Ended)?.takeIf { words.lines.isNotEmpty() } // with nothing to read: the plain screen below
    if (live != null || ended != null) {
        TalkChatScreen(
            live = live,
            words = words,
            talking = talking,
            wordsVisible = wordsVisible,
            note = typedNote,
            endedNote = ended?.message.orEmpty(),
            listenState = listenState,
            recording = recordingState as? RecordingUiState.Recording,
            nowElapsedMsProvider = nowElapsedMsProvider,
            actions = TalkChatActions(
                onRecordStop = onRecordStop,
                onMuteToggle = onMuteToggle,
                onEnd = onEnd,
                onUndo = onUndo,
                onType = onType,
                onOnPhone = onOnPhone,
                onAgain = { ended?.let { onStartAgain(it.main, it.todoId, it.todoTitle) } },
                onTodos = onDone,
                onListenStop = onListenStop,
            ),
        )
        return
    }
    when (state) {
        is LiveTalkUiState.Live -> Unit
        is LiveTalkUiState.PhoneNotConnected -> {
            WearListScreen {
                item {
                    StatusChip(
                        text = stringResource(R.string.phone_not_connected),
                        tint = WearColors.OfflineAmber,
                        iconRes = R.drawable.ic_phone_off,
                    )
                }
                item {
                    Text(
                        text = stringResource(R.string.talk_connect_phone),
                        color = WearColors.OnSurface,
                        style = MaterialTheme.typography.bodySmall,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.roundSafeText(),
                    )
                }
                item {
                    Button(
                        onClick = { onStartAgain(state.main, state.todoId, state.todoTitle) },
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        label = {
                            ActionLabel(
                                stringResource(R.string.talk_try_again),
                                fontWeight = FontWeight.SemiBold,
                            )
                        },
                    )
                }
                item {
                    OutlinedButton(
                        onClick = onDone,
                        modifier = Modifier.fillMaxWidth(),
                        label = { ActionLabel(stringResource(R.string.done_button)) },
                    )
                }
            }
        }
        is LiveTalkUiState.Connecting -> {
            WearListScreen {
                item {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.Center,
                    ) {
                        Box(
                            modifier = Modifier
                                .size(9.dp)
                                .clip(CircleShape)
                                .background(WearColors.OfflineAmber),
                        )
                        Spacer(Modifier.width(6.dp))
                        Text(
                            text = stringResource(R.string.talk_connecting),
                            color = WearColors.OnSurface,
                            style = MaterialTheme.typography.titleSmall,
                            fontWeight = FontWeight.SemiBold,
                        )
                    }
                }
                if (state.todoTitle.isNotEmpty()) {
                    item {
                        Text(
                            text = state.todoTitle,
                            color = WearColors.OnSurfaceDim,
                            style = MaterialTheme.typography.bodySmall,
                            textAlign = TextAlign.Center,
                            maxLines = 2,
                            overflow = TextOverflow.Ellipsis,
                            modifier = Modifier.roundSafeText(),
                        )
                    }
                }
                item {
                    Box(
                        modifier = Modifier.padding(vertical = 8.dp).roundSafeText(),
                        contentAlignment = Alignment.Center,
                    ) {
                        CircularProgressIndicator(modifier = Modifier.size(28.dp))
                    }
                }
                item {
                    Button(
                        onClick = onEnd,
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(horizontal = 20.dp),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.RecordRed,
                            contentColor = WearColors.OnRecordRed,
                        ),
                        label = { ActionLabel(stringResource(R.string.talk_end), fontWeight = FontWeight.Bold) },
                    )
                }
            }
        }
        is LiveTalkUiState.Ended -> {
            WearListScreen {
                item {
                    ListHeader {
                        Text(
                            text = stringResource(R.string.talk_ended),
                            color = WearColors.OnSurface,
                            style = MaterialTheme.typography.titleSmall,
                        )
                    }
                }
                if (state.message.isNotEmpty()) {
                    item {
                        Text(
                            text = state.message,
                            color = WearColors.OnSurfaceDim,
                            style = MaterialTheme.typography.bodySmall,
                            textAlign = TextAlign.Center,
                            modifier = Modifier.roundSafeText(),
                        )
                    }
                }
                item {
                    Button(
                        onClick = { onStartAgain(state.main, state.todoId, state.todoTitle) },
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        label = { ActionLabel(stringResource(R.string.talk_start_again), icon = R.drawable.ic_wave) },
                    )
                }
                item {
                    OutlinedButton(
                        onClick = onDone,
                        modifier = Modifier.fillMaxWidth(),
                        label = { ActionLabel(stringResource(R.string.done_button)) },
                    )
                }
            }
        }
        is LiveTalkUiState.Error -> {
            WearListScreen {
                item {
                    Text(
                        text = state.message,
                        color = WearColors.OfflineAmber,
                        style = if (isCrowded()) MaterialTheme.typography.bodySmall else MaterialTheme.typography.bodyMedium,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.roundSafeText(),
                    )
                }
                item {
                    Button(
                        onClick = {
                            when {
                                state.needsMicPermission -> onRequestMic(state.main, state.todoId, state.todoTitle)
                                state.openElsewhere -> onTakeOver(state.main, state.todoId, state.todoTitle)
                                else -> onStartAgain(state.main, state.todoId, state.todoTitle)
                            }
                        },
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        label = {
                            ActionLabel(
                                stringResource(
                                    when {
                                        state.needsMicPermission -> R.string.record_allow_mic
                                        state.openElsewhere -> R.string.talk_take_over
                                        else -> R.string.talk_try_again
                                    },
                                ),
                            )
                        },
                    )
                }
                item {
                    OutlinedButton(
                        onClick = onDone,
                        modifier = Modifier.fillMaxWidth(),
                        label = { ActionLabel(stringResource(R.string.done_button)) },
                    )
                }
            }
        }
        LiveTalkUiState.Idle -> {
            // One button and nothing to scroll: in the middle, where the round edge leaves it whole
            ScreenScaffold(modifier = Modifier.fillMaxSize().background(WearColors.Background)) {
                Box(
                    modifier = Modifier.fillMaxSize().padding(horizontal = 10.dp),
                    contentAlignment = Alignment.Center,
                ) {
                    Button(
                        onClick = { onStartAgain(true, "", "") },
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        label = { ActionLabel(stringResource(R.string.talk_button), icon = R.drawable.ic_wave) },
                    )
                }
            }
        }
    }
}

/** A to-do's title, summary and due day on its row: centered with side room, so a round edge never cuts a letter. */
@Composable
private fun TodoRowText(todo: WatchTodo, summary: Boolean, lines: Int = 3) {
    Column(
        // as high as a card is at least, so one short line stands in its middle
        modifier = Modifier.fillMaxWidth().heightIn(min = 40.dp).roundSafeText(),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(2.dp, Alignment.CenterVertically),
    ) {
        Text(
            text = todo.title,
            color = WearColors.OnSurface,
            style = MaterialTheme.typography.titleSmall,
            textAlign = TextAlign.Center,
            maxLines = lines,
            overflow = TextOverflow.Ellipsis,
        )
        if (summary && !isCrowded() && todo.summary.isNotEmpty() && todo.summary != todo.title) {
            Text(
                text = todo.summary,
                color = WearColors.OnSurfaceDim,
                style = MaterialTheme.typography.bodySmall,
                textAlign = TextAlign.Center,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
            )
        }
        dueText(todo.due.orEmpty())?.let { due ->
            Text(
                text = due,
                color = WearColors.Primary,
                style = MaterialTheme.typography.labelSmall,
                maxLines = 1,
            )
        }
    }
}

/**
 * Feature 2: "For you" to-dos list. Tapping any item opens TodoDetailScreen (Mark done / Snooze only).
 */
@Composable
fun TodosListScreen(
    todosState: WatchTodosState,
    phoneConnected: Boolean,
    queuedCount: Int,
    onTodoClick: (WatchTodo) -> Unit,
) {
    val crowded = isCrowded()
    val banner = !phoneConnected || !todosState.signedIn || queuedCount > 0
    WearListScreen {
        // Without the phone its line takes the title's place, so the first to-do is whole when the list opens (crowded: it comes last)
        if (banner && !crowded) {
            item {
                ConnectionBanner(phoneConnected, todosState.signedIn, queuedCount)
            }
        } else {
            item {
                val title = if (todosState.signedIn && !todosState.updating) {
                    "${stringResource(R.string.todos_label)} · ${todosState.count}"
                } else {
                    stringResource(R.string.todos_label)
                }
                val text = @Composable {
                    Text(text = title, color = WearColors.Primary, style = MaterialTheme.typography.titleSmall)
                }
                if (crowded) text() else ListHeader { text() }
            }
        }
        // In For you but not on this list: the Fleet's asks, and past the phone's limit (WearBridgeLogic.TODOS_MAX)
        val more = if (todosState.signedIn && !todosState.updating) todosState.count - todosState.todos.size else 0
        if (todosState.signedIn && todosState.todos.isEmpty() && more <= 0) {
            item {
                Text(
                    text = stringResource(if (todosState.updating) R.string.todos_updating else R.string.todos_empty),
                    color = WearColors.OnSurfaceDim,
                    style = MaterialTheme.typography.bodyMedium,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.padding(vertical = 16.dp).roundSafeText(),
                )
            }
        } else if (todosState.signedIn) {
            items(todosState.todos, key = { it.id }) { todo ->
                Card(
                    onClick = { onTodoClick(todo) },
                    modifier = Modifier.fillMaxWidth(),
                ) {
                    TodoRowText(todo, summary = true)
                }
            }
        }
        if (more > 0) {
            item {
                Text(
                    text = pluralStringResource(R.plurals.todos_more_on_phone, more, more),
                    color = WearColors.OnSurfaceDim,
                    style = MaterialTheme.typography.bodySmall,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.padding(vertical = 8.dp).roundSafeText(),
                )
            }
        }
        if (banner && crowded) {
            item { ConnectionBanner(phoneConnected, todosState.signedIn, queuedCount) }
        }
    }
}

/**
 * Feature 2: To-do detail screen showing title, one-line summary, per-to-do Talk, Mark done, and Snooze.
 * Never exposes a direct Send or Do it button on the watch (sending in Talk follows full readback + spoken yes + Undo).
 */
@Composable
fun TodoDetailScreen(
    todo: WatchTodo,
    phoneConnected: Boolean,
    onMarkDone: (WatchTodo) -> Unit,
    onSnooze: (WatchTodo) -> Unit,
    onTalkClick: ((WatchTodo) -> Unit)? = null,
) {
    val look = todo.look?.takeIf { phoneConnected } // without the phone nobody knows whether he still works on it
    WearListScreen {
        if (look != null) {
            item { RobotAtWork(look, todo.step.ifEmpty { stringResource(R.string.robot_preparing) }) }
        }
        item {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .roundSafeText()
                    .padding(vertical = 4.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Text(
                    text = todo.title,
                    color = WearColors.OnSurface,
                    style = MaterialTheme.typography.titleMedium,
                    textAlign = TextAlign.Center,
                )
                if (look == null && todo.summary.isNotEmpty() && todo.summary != todo.title) {
                    Spacer(Modifier.height(4.dp))
                    Text(
                        text = todo.summary,
                        color = WearColors.OnSurfaceDim,
                        style = MaterialTheme.typography.bodySmall,
                        textAlign = TextAlign.Center,
                        maxLines = 2,
                        overflow = TextOverflow.Ellipsis,
                    )
                }
                dueText(todo.due.orEmpty())?.let { due ->
                    Spacer(Modifier.height(4.dp))
                    Text(
                        text = due,
                        color = WearColors.Primary,
                        style = MaterialTheme.typography.labelSmall,
                    )
                }
            }
        }
        if (onTalkClick != null) {
            item {
                Button(
                    onClick = { onTalkClick(todo) },
                    modifier = Modifier.fillMaxWidth(),
                    colors = ButtonDefaults.buttonColors(
                        containerColor = WearColors.Primary,
                        contentColor = WearColors.OnPrimary,
                    ),
                    label = {
                        ActionLabel(
                            stringResource(R.string.talk_button),
                            fontWeight = FontWeight.SemiBold,
                            icon = R.drawable.ic_wave,
                        )
                    },
                )
            }
        }
        if (!phoneConnected) {
            item {
                StatusChip(
                    text = stringResource(R.string.phone_not_connected),
                    tint = WearColors.OfflineAmber,
                    iconRes = R.drawable.ic_phone_off,
                )
            }
        }
        item {
            FilledTonalButton(
                onClick = { onMarkDone(todo) },
                modifier = Modifier.fillMaxWidth(),
                label = {
                    ActionLabel(
                        stringResource(R.string.action_mark_done),
                        fontWeight = FontWeight.SemiBold,
                        icon = R.drawable.ic_check,
                        tint = WearColors.Primary,
                    )
                },
            )
        }
        item {
            FilledTonalButton(
                onClick = { onSnooze(todo) },
                modifier = Modifier.fillMaxWidth(),
                label = {
                    ActionLabel(
                        stringResource(R.string.action_snooze),
                        icon = R.drawable.ic_snooze,
                        tint = WearColors.Primary,
                    )
                },
            )
        }
    }
}

/**
 * Feature 3: Meeting recording consent, active recording indicator + Stop button, finalizing, and confirmation.
 * Recording NEVER starts without an explicit press of Start recording.
 */
@Composable
fun RecordScreen(
    recordingState: RecordingUiState,
    phoneConnected: Boolean,
    micGranted: Boolean,
    nowElapsedMsProvider: () -> Long,
    onStartRecording: () -> Unit,
    onStopRecording: () -> Unit,
    onDone: () -> Unit,
    onPauseRecording: (Boolean) -> Unit = {},
    pending: List<PendingRecording> = emptyList(),
    onSendPending: () -> Unit = {},
    onDiscardPending: (String) -> Unit = {},
) {
    val crowded = isCrowded()
    WearListScreen {
        when (recordingState) {
            RecordingUiState.Idle -> {
                if (pending.isNotEmpty()) {
                    pendingRecordingItems(pending, phoneConnected, onSendPending, onDiscardPending)
                }
                // The button comes right after the consent line, so it is whole and readable when the screen opens
                if (phoneConnected && !crowded) {
                    item {
                        Text(
                            text = stringResource(R.string.record_meeting),
                            color = WearColors.OnSurfaceDim,
                            style = MaterialTheme.typography.labelMedium,
                            textAlign = TextAlign.Center,
                            modifier = Modifier.padding(top = 2.dp),
                        )
                    }
                }
                item {
                    Text(
                        text = stringResource(R.string.record_consent),
                        color = WearColors.OnSurface,
                        style = if (crowded) MaterialTheme.typography.labelMedium else MaterialTheme.typography.titleSmall,
                        fontWeight = FontWeight.Medium,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.roundSafeText(),
                    )
                }
                item {
                    Button(
                        onClick = onStartRecording,
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.RecordRed,
                            contentColor = WearColors.OnRecordRed,
                        ),
                        label = {
                            ActionLabel(
                                if (micGranted) stringResource(R.string.record_start) else stringResource(R.string.record_allow_mic),
                                fontWeight = FontWeight.SemiBold,
                                icon = if (crowded) null else R.drawable.ic_record,
                            )
                        },
                    )
                }
                if (!phoneConnected) {
                    item {
                        StatusChip(
                            text = stringResource(R.string.phone_not_connected),
                            tint = WearColors.OfflineAmber,
                            iconRes = R.drawable.ic_phone_off,
                        )
                    }
                }
                item {
                    Text(
                        text = stringResource(R.string.record_privacy_note),
                        color = WearColors.OnSurfaceDim,
                        style = MaterialTheme.typography.labelSmall,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.padding(top = 8.dp).roundSafeText().padding(horizontal = 8.dp),
                    )
                }
            }

            is RecordingUiState.Recording -> {
                item {
                    ActiveRecordingContent(
                        recording = recordingState,
                        phoneConnected = phoneConnected,
                        nowElapsedMsProvider = nowElapsedMsProvider,
                        onStopRecording = onStopRecording,
                        onPauseRecording = onPauseRecording,
                    )
                }
                item { RecordingPauseButton(recordingState, onPauseRecording) }
                item { RecordingStopButton(onStopRecording) }
            }

            is RecordingUiState.Finalizing -> {
                item {
                    Column(
                        horizontalAlignment = Alignment.CenterHorizontally,
                        modifier = Modifier.padding(vertical = 12.dp),
                    ) {
                        CircularProgressIndicator(modifier = Modifier.size(28.dp))
                        Spacer(Modifier.height(10.dp))
                        Text(
                            text = if (recordingState.waitingForPhone || !phoneConnected) {
                                stringResource(R.string.record_waiting_phone)
                            } else {
                                stringResource(R.string.record_finishing)
                            },
                            color = WearColors.OnSurface,
                            style = MaterialTheme.typography.bodyMedium,
                            textAlign = TextAlign.Center,
                            modifier = Modifier.roundSafeText(),
                        )
                    }
                }
                if (recordingState.waitingForPhone || !phoneConnected) {
                    item {
                        StatusChip(
                            text = stringResource(R.string.phone_not_connected),
                            tint = WearColors.OfflineAmber,
                            iconRes = R.drawable.ic_phone_off,
                        )
                    }
                    item {
                        OutlinedButton(
                            onClick = onDone,
                            modifier = Modifier.fillMaxWidth(),
                            label = { ActionLabel(stringResource(R.string.done_button)) },
                        )
                    }
                }
            }

            is RecordingUiState.Completed -> {
                item {
                    Icon(
                        painter = painterResource(R.drawable.ic_check),
                        contentDescription = null,
                        tint = WearColors.Primary,
                        modifier = Modifier.size(28.dp),
                    )
                }
                item {
                    Text(
                        text = if (recordingState.empty) {
                            stringResource(R.string.record_done_empty)
                        } else {
                            stringResource(R.string.record_done_title)
                        },
                        color = WearColors.OnSurface,
                        style = MaterialTheme.typography.titleMedium,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.roundSafeText(),
                    )
                }
                if (recordingState.matched && recordingState.title.isNotEmpty()) {
                    item {
                        Text(
                            text = stringResource(R.string.record_done_matched, recordingState.title),
                            color = WearColors.Primary,
                            style = MaterialTheme.typography.bodySmall,
                            textAlign = TextAlign.Center,
                            modifier = Modifier.roundSafeText(),
                        )
                    }
                }
                item {
                    Button(
                        onClick = onDone,
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        label = { ActionLabel(stringResource(R.string.done_button)) },
                    )
                }
            }

            is RecordingUiState.Error -> {
                item {
                    Text(
                        text = recordingState.message,
                        color = WearColors.OfflineAmber,
                        style = MaterialTheme.typography.bodyMedium,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.roundSafeText(),
                    )
                }
                item {
                    FilledTonalButton(
                        onClick = onDone,
                        modifier = Modifier.fillMaxWidth(),
                        label = { ActionLabel(stringResource(R.string.done_button)) },
                    )
                }
            }
        }
    }
}

@Composable
private fun ActiveRecordingContent(
    recording: RecordingUiState.Recording,
    phoneConnected: Boolean,
    nowElapsedMsProvider: () -> Long,
    onStopRecording: () -> Unit,
    onPauseRecording: (Boolean) -> Unit,
) {
    // The time recorded: it stops while paused and goes on from there after Resume
    var elapsed by remember(recording) { mutableLongStateOf(recording.recordedMs(nowElapsedMsProvider())) }
    LaunchedEffect(recording) {
        while (true) {
            elapsed = recording.recordedMs(nowElapsedMsProvider())
            delay(1000L)
        }
    }
    val tint = if (recording.paused) WearColors.OnSurfaceDim else WearColors.RecordRed
    val crowded = isCrowded()
    Column(
        modifier = Modifier.fillMaxWidth(),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center,
        ) {
            Box(
                modifier = Modifier
                    .size(10.dp)
                    .clip(CircleShape)
                    .background(tint),
            )
            Spacer(Modifier.width(6.dp))
            Text(
                text = stringResource(if (recording.paused) R.string.record_paused else R.string.record_active),
                color = tint,
                style = MaterialTheme.typography.labelLarge,
                fontWeight = FontWeight.Bold,
            )
        }
        Spacer(Modifier.height(6.dp))
        Text(
            text = WatchProtocol.formatElapsed(elapsed),
            color = WearColors.OnSurface,
            style = if (crowded) MaterialTheme.typography.titleLarge else MaterialTheme.typography.displaySmall,
            fontWeight = FontWeight.Bold,
        )
        if (!crowded) {
            Text(
                text = stringResource(R.string.record_max_label),
                color = WearColors.OnSurfaceDim,
                style = MaterialTheme.typography.labelSmall,
            )
            Spacer(Modifier.height(6.dp))
        }
        Text(
            text = if (recording.resumeFailed) {
                stringResource(R.string.record_resume_failed)
            } else if (phoneConnected) {
                stringResource(R.string.record_streaming)
            } else {
                stringResource(R.string.record_saved_on_watch)
            },
            color = if (phoneConnected && !recording.resumeFailed) WearColors.Primary else WearColors.OfflineAmber,
            style = MaterialTheme.typography.labelSmall,
            textAlign = TextAlign.Center,
        )
    }
}

/** Pause or Resume the recording: its own list item, so the list keeps it inside the round edge. */
@Composable
private fun RecordingPauseButton(recording: RecordingUiState.Recording, onPauseRecording: (Boolean) -> Unit) {
    FilledTonalButton(
        onClick = { onPauseRecording(!recording.paused) },
        modifier = Modifier.fillMaxWidth(),
        label = {
            ActionLabel(
                stringResource(if (recording.paused) R.string.record_resume else R.string.record_pause),
                fontWeight = FontWeight.Bold,
                icon = if (recording.paused) R.drawable.ic_record else R.drawable.ic_pause,
                tint = WearColors.Primary,
            )
        },
    )
}

/** Stop the recording: its own list item, like Pause. */
@Composable
private fun RecordingStopButton(onStopRecording: () -> Unit) {
    Button(
        onClick = onStopRecording,
        modifier = Modifier.fillMaxWidth(),
        colors = ButtonDefaults.buttonColors(
            containerColor = WearColors.RecordRed,
            contentColor = WearColors.OnRecordRed,
        ),
        label = {
            ActionLabel(
                stringResource(R.string.record_stop),
                fontWeight = FontWeight.Bold,
                icon = R.drawable.ic_stop,
            )
        },
    )
}

/**
 * Recordings waiting on the watch to reach the Machine: never deleted by age. Send now tries again; Discard deletes
 * one for good (here and on the phone).
 */
private fun ScalingLazyListScope.pendingRecordingItems(
    pending: List<PendingRecording>,
    phoneConnected: Boolean,
    onSend: () -> Unit,
    onDiscard: (String) -> Unit,
) {
    item {
        Text(
            text = pluralStringResource(R.plurals.record_pending_count, pending.size, pending.size),
            color = WearColors.OfflineAmber,
            style = MaterialTheme.typography.labelMedium,
            textAlign = TextAlign.Center,
            modifier = Modifier.padding(top = 2.dp).roundSafeText(),
        )
    }
    item {
        FilledTonalButton(
            onClick = onSend,
            enabled = phoneConnected,
            modifier = Modifier.fillMaxWidth(),
            label = {
                ActionLabel(
                    if (phoneConnected) stringResource(R.string.record_send_now) else stringResource(R.string.phone_not_connected),
                )
            },
        )
    }
    items(pending, key = { it.sessionId }) { rec ->
        Column(horizontalAlignment = Alignment.CenterHorizontally, modifier = Modifier.fillMaxWidth()) {
            Text(
                text = recordingLabel(rec.startedAt),
                color = WearColors.OnSurface,
                style = MaterialTheme.typography.bodySmall,
                textAlign = TextAlign.Center,
                maxLines = 2,
                modifier = Modifier.padding(top = 4.dp, bottom = 2.dp).roundSafeText(),
            )
            OutlinedButton(
                onClick = { onDiscard(rec.sessionId) },
                modifier = Modifier.fillMaxWidth(),
                label = { ActionLabel(stringResource(R.string.record_discard)) },
            )
        }
    }
}

/** "Recording, Dec 4, 10:02" in the watch's language, from the recording's start time. */
@Composable
private fun recordingLabel(startedAt: String): String {
    val locale = androidx.compose.ui.platform.LocalConfiguration.current.locales[0]
    val at = runCatching {
        java.time.OffsetDateTime.parse(startedAt).atZoneSameInstant(java.time.ZoneId.systemDefault())
    }.getOrNull() ?: return stringResource(R.string.record_pending_one)
    val text = java.time.format.DateTimeFormatter.ofPattern(
        android.text.format.DateFormat.getBestDateTimePattern(locale, "MMMd jmm"),
        locale,
    ).format(at)
    return stringResource(R.string.record_pending_at, text)
}

/**
 * Add a to-do: Listening (the words so far, a ring that grows with the voice, Keyboard), then the short confirmation:
 * Adding (with a line when it waits on the watch for the phone), Added with the to-do's title, Undone, or why it
 * wasn't added (Try again, Keyboard). Undo while it's new; Done goes home.
 */
@Composable
fun AddScreen(
    state: AddUiState,
    onUndo: () -> Unit,
    onDone: () -> Unit,
    onTryAgain: () -> Unit,
    onKeyboard: () -> Unit = {},
    onTodoClick: (WatchTodo) -> Unit = {},
    onTalk: () -> Unit = {},
) {
    if (state is AddUiState.Listening) {
        ListeningScreen(state, onKeyboard)
        return
    }
    if (state is AddUiState.Answered) {
        AnswerScreen(state.answer, onTodoClick, onTalk, onDone)
        return
    }
    val heading = when (state) {
        is AddUiState.Listening, is AddUiState.Answered -> stringResource(R.string.add_listening)
        is AddUiState.Adding, AddUiState.Idle -> stringResource(R.string.add_adding)
        is AddUiState.Added, is AddUiState.Undoing -> stringResource(R.string.add_added)
        AddUiState.Undone -> stringResource(R.string.add_undone)
        is AddUiState.Failed -> stringResource(R.string.add_failed)
    }
    val words = when (state) {
        is AddUiState.Adding -> state.text
        is AddUiState.Added -> state.title
        is AddUiState.Undoing -> state.title
        is AddUiState.Failed -> state.message
        else -> ""
    }
    WearListScreen {
        item {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .roundSafeText()
                    .padding(vertical = 4.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                if (state is AddUiState.Added || state is AddUiState.Undoing) {
                    Icon(
                        painter = painterResource(R.drawable.ic_check),
                        contentDescription = null,
                        tint = WearColors.Primary,
                        modifier = Modifier.size(28.dp),
                    )
                    Spacer(Modifier.height(4.dp))
                }
                Text(
                    text = heading,
                    color = if (state is AddUiState.Failed) WearColors.OfflineAmber else WearColors.Primary,
                    style = MaterialTheme.typography.titleSmall,
                    textAlign = TextAlign.Center,
                )
                if (words.isNotEmpty()) {
                    Spacer(Modifier.height(4.dp))
                    Text(
                        text = words,
                        color = WearColors.OnSurface,
                        style = if (state is AddUiState.Failed) MaterialTheme.typography.bodySmall else MaterialTheme.typography.titleMedium,
                        textAlign = TextAlign.Center,
                        maxLines = 4,
                        overflow = TextOverflow.Ellipsis,
                    )
                }
                if (state is AddUiState.Adding && state.queued) {
                    Spacer(Modifier.height(4.dp))
                    Text(
                        text = stringResource(R.string.add_waiting_phone),
                        color = WearColors.OnSurfaceDim,
                        style = MaterialTheme.typography.labelSmall,
                        textAlign = TextAlign.Center,
                    )
                }
            }
        }
        if (state is AddUiState.Adding || state is AddUiState.Added || state is AddUiState.Undoing) {
            item {
                FilledTonalButton(
                    onClick = onUndo,
                    enabled = state !is AddUiState.Undoing,
                    modifier = Modifier.fillMaxWidth(),
                    label = {
                        ActionLabel(
                            stringResource(R.string.talk_undo),
                            icon = R.drawable.ic_undo,
                            tint = WearColors.Primary,
                        )
                    },
                )
            }
        }
        if (state is AddUiState.Failed) {
            item {
                Button(
                    onClick = onTryAgain,
                    modifier = Modifier.fillMaxWidth(),
                    colors = ButtonDefaults.buttonColors(
                        containerColor = WearColors.Primary,
                        contentColor = WearColors.OnPrimary,
                    ),
                    label = {
                        ActionLabel(
                            stringResource(R.string.talk_try_again),
                            fontWeight = FontWeight.SemiBold,
                            icon = R.drawable.ic_add,
                        )
                    },
                )
            }
            item { KeyboardButton(onKeyboard) }
        }
        item {
            OutlinedButton(
                onClick = onDone,
                modifier = Modifier.fillMaxWidth(),
                label = { ActionLabel(stringResource(R.string.done_button)) },
            )
        }
    }
}

/**
 * An instant answer ([QuickAsk]), from the to-dos and meetings already on the watch: a heading, the to-dos it is about
 * (each opens its detail) or the meeting and when, then Talk for anything more, and Done.
 */
@Composable
private fun AnswerScreen(answer: QuickAsk.Answer, onTodoClick: (WatchTodo) -> Unit, onTalk: () -> Unit, onDone: () -> Unit) {
    val todos: List<WatchTodo>
    val heading: String
    var line: String? = null
    var detail: String? = null
    when (answer) {
        is QuickAsk.Answer.Todos -> {
            heading = "${stringResource(R.string.todos_label)} · ${answer.count}"
            todos = answer.todos
            if (answer.count == 0) line = stringResource(R.string.todos_empty)
        }
        is QuickAsk.Answer.Next -> {
            heading = stringResource(R.string.ask_next_title)
            todos = listOfNotNull(answer.todo)
            if (answer.todo == null) line = stringResource(R.string.todos_empty)
        }
        is QuickAsk.Answer.Urgent -> {
            heading = stringResource(R.string.ask_urgent_title)
            todos = answer.todos
            if (answer.todos.isEmpty()) line = stringResource(R.string.ask_urgent_none)
        }
        is QuickAsk.Answer.Meeting -> {
            heading = stringResource(R.string.ask_meeting_title)
            todos = emptyList()
            if (answer.start == null) {
                line = stringResource(R.string.ask_meeting_none)
            } else {
                line = answer.title?.takeIf { it.isNotBlank() } ?: stringResource(R.string.ask_meeting_untitled)
                detail = meetingWhen(answer)
            }
        }
    }
    WearListScreen {
        item {
            ListHeader {
                Text(
                    text = heading,
                    color = WearColors.Primary,
                    style = MaterialTheme.typography.titleSmall,
                    textAlign = TextAlign.Center,
                )
            }
        }
        if (line != null) {
            item {
                Column(modifier = Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text(
                        text = line,
                        color = WearColors.OnSurface,
                        style = MaterialTheme.typography.titleMedium,
                        textAlign = TextAlign.Center,
                        maxLines = 3,
                        overflow = TextOverflow.Ellipsis,
                    )
                    if (detail != null) {
                        Spacer(Modifier.height(4.dp))
                        Text(
                            text = detail,
                            color = WearColors.Primary,
                            style = MaterialTheme.typography.bodyMedium,
                            textAlign = TextAlign.Center,
                        )
                    }
                }
            }
        }
        items(todos, key = { it.id }) { todo ->
            Card(onClick = { onTodoClick(todo) }, modifier = Modifier.fillMaxWidth()) {
                TodoRowText(todo, summary = false)
            }
        }
        item {
            FilledTonalButton(
                onClick = onTalk,
                modifier = Modifier.fillMaxWidth(),
                label = {
                    ActionLabel(
                        stringResource(R.string.talk_button),
                        icon = R.drawable.ic_wave,
                        tint = WearColors.Primary,
                    )
                },
            )
        }
        item {
            OutlinedButton(
                onClick = onDone,
                modifier = Modifier.fillMaxWidth(),
                label = { ActionLabel(stringResource(R.string.done_button)) },
            )
        }
    }
}

/** When the next meeting is, in the watch's own time and language: now until its end, in minutes, at a time, tomorrow. */
@Composable
private fun meetingWhen(answer: QuickAsk.Answer.Meeting): String {
    val start = answer.start ?: return ""
    val zone = java.time.ZoneId.systemDefault()
    val now = java.time.ZonedDateTime.now(zone)
    val begins = start.atZoneSameInstant(zone)
    val clock = java.time.format.DateTimeFormatter.ofLocalizedTime(java.time.format.FormatStyle.SHORT)
    val minutes = java.time.Duration.between(now, begins).toMinutes()
    return when {
        minutes <= 0 -> stringResource(R.string.ask_meeting_now, (answer.end ?: start.plusHours(1)).atZoneSameInstant(zone).format(clock))
        minutes < 60 -> stringResource(R.string.ask_meeting_in, minutes.toInt().coerceAtLeast(1))
        begins.toLocalDate() == now.toLocalDate() -> stringResource(R.string.ask_meeting_at, begins.format(clock))
        else -> stringResource(R.string.ask_meeting_tomorrow, begins.format(clock))
    }
}

/** Listening for a to-do: a mic in a ring that grows with the voice, the words so far, and Keyboard. */
@Composable
private fun ListeningScreen(state: AddUiState.Listening, onKeyboard: () -> Unit) {
    val ring by animateFloatAsState(state.level, label = "voice level")
    WearListScreen {
        item {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .roundSafeText()
                    .padding(vertical = 4.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Box(modifier = Modifier.size(52.dp), contentAlignment = Alignment.Center) {
                    Box(
                        modifier = Modifier
                            .size(36.dp + 16.dp * ring)
                            .clip(CircleShape)
                            .background(WearColors.Primary.copy(alpha = 0.2f + 0.4f * ring)),
                    )
                    Icon(
                        painter = painterResource(R.drawable.ic_mic),
                        contentDescription = null,
                        tint = WearColors.Primary,
                        modifier = Modifier.size(24.dp),
                    )
                }
                Spacer(Modifier.height(4.dp))
                Text(
                    text = stringResource(R.string.add_listening),
                    color = WearColors.Primary,
                    style = MaterialTheme.typography.titleSmall,
                    textAlign = TextAlign.Center,
                )
                Spacer(Modifier.height(4.dp))
                Text(
                    text = state.partial.ifEmpty { stringResource(if (state.asking) R.string.ask_prompt else R.string.add_prompt) },
                    color = if (state.partial.isEmpty()) WearColors.OnSurfaceDim else WearColors.OnSurface,
                    style = MaterialTheme.typography.titleMedium,
                    textAlign = TextAlign.Center,
                    maxLines = 4,
                    overflow = TextOverflow.Ellipsis,
                )
            }
        }
        item { KeyboardButton(onKeyboard) }
    }
}

@Composable
private fun KeyboardButton(onKeyboard: () -> Unit) {
    OutlinedButton(
        onClick = onKeyboard,
        modifier = Modifier.fillMaxWidth(),
        label = { ActionLabel(stringResource(R.string.add_keyboard)) },
    )
}
