package computer.themachine.app.wear

import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.pluralStringResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.wear.compose.foundation.lazy.ScalingLazyListScope
import androidx.wear.compose.foundation.lazy.items
import androidx.wear.compose.material3.Button
import androidx.wear.compose.material3.ButtonDefaults
import androidx.wear.compose.material3.Card
import androidx.wear.compose.material3.CircularProgressIndicator
import androidx.wear.compose.material3.FilledTonalButton
import androidx.wear.compose.material3.Icon
import androidx.wear.compose.material3.ListHeader
import androidx.wear.compose.material3.MaterialTheme
import androidx.wear.compose.material3.OutlinedButton
import androidx.wear.compose.material3.ScreenScaffold
import androidx.wear.compose.material3.Text
import com.google.android.horologist.annotations.ExperimentalHorologistApi
import com.google.android.horologist.compose.layout.ScalingLazyColumn
import com.google.android.horologist.compose.layout.ScalingLazyColumnDefaults
import com.google.android.horologist.compose.layout.rememberResponsiveColumnState
import kotlinx.coroutines.delay

/**
 * Shared responsive Wear OS screen container using Horologist's responsive ScalingLazyColumn and Wear Material 3's
 * ScreenScaffold: automatically adapts margins for round and square watch displays and handles rotary crown scrolling.
 */
@OptIn(ExperimentalHorologistApi::class)
@Composable
fun WearListScreen(
    modifier: Modifier = Modifier,
    content: ScalingLazyListScope.() -> Unit,
) {
    val columnState = rememberResponsiveColumnState(
        contentPadding = ScalingLazyColumnDefaults.padding(
            first = ScalingLazyColumnDefaults.ItemType.Text,
            last = ScalingLazyColumnDefaults.ItemType.Chip,
        ),
    )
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
    }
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
            .padding(horizontal = 10.dp, vertical = 6.dp),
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
        Text(
            text = text,
            color = tint,
            style = MaterialTheme.typography.labelSmall,
            maxLines = 2,
            textAlign = TextAlign.Center,
            overflow = TextOverflow.Ellipsis,
        )
    }
}

/**
 * Main screen: Add a to-do by voice first and biggest, then Talk, the To-dos summary with its count, and Record meeting
 * (or the live recording banner).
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
    listenBattery: String? = null,
) {
    WearListScreen {
        item {
            ListHeader {
                // The little Machine instead of the app's name; screen readers still say "The Machine"
                Image(
                    painter = painterResource(R.drawable.robot_wave),
                    contentDescription = stringResource(R.string.app_name),
                    modifier = Modifier.size(34.dp),
                )
            }
        }
        if (notice != null) {
            item { NoticeChip(notice, onNoticeClick) }
        }
        if (!phoneConnected || !todosState.signedIn || queuedCount > 0) {
            item {
                ConnectionBanner(phoneConnected, todosState.signedIn, queuedCount)
            }
        }
        if (liveTalkState is LiveTalkUiState.Live) {
            item {
                ActiveLiveTalkBanner(
                    live = liveTalkState,
                    onClick = onTalkClick,
                )
            }
        }
        if (listenState != ListenState.OFF) {
            item { ListeningBanner(state = listenState, onClick = onListenToggle) }
        }
        if (recordingState is RecordingUiState.Recording) {
            item {
                ActiveRecordingBanner(
                    recording = recordingState,
                    nowElapsedMsProvider = nowElapsedMsProvider,
                    onClick = onRecordClick,
                )
            }
        }
        item {
            // Add a to-do (the main action: one press, say it, added)
            Button(
                onClick = onAddClick,
                modifier = Modifier
                    .fillMaxWidth()
                    .height(64.dp),
                colors = ButtonDefaults.buttonColors(
                    containerColor = WearColors.Primary,
                    contentColor = WearColors.OnPrimary,
                ),
                icon = {
                    Icon(
                        painter = painterResource(R.drawable.ic_add),
                        contentDescription = null,
                        modifier = Modifier.size(26.dp),
                    )
                },
                label = {
                    Text(
                        text = stringResource(R.string.add_todo),
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                        fontWeight = FontWeight.SemiBold,
                        style = MaterialTheme.typography.titleMedium,
                    )
                },
            )
        }
        if (liveTalkState !is LiveTalkUiState.Live) {
            item {
                // Talk live: starts sidebar Talk through For you
                FilledTonalButton(
                    onClick = onTalkClick,
                    modifier = Modifier.fillMaxWidth(),
                    icon = {
                        Icon(
                            painter = painterResource(R.drawable.ic_wave),
                            contentDescription = null,
                            tint = WearColors.Primary,
                            modifier = Modifier.size(20.dp),
                        )
                    },
                    label = {
                        Text(
                            text = stringResource(R.string.talk_button),
                            maxLines = 1,
                            fontWeight = FontWeight.SemiBold,
                        )
                    },
                    secondaryLabel = {
                        Text(
                            text = stringResource(R.string.talk_live_subtitle),
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                        )
                    },
                )
            }
        }
        item {
            val sub = when {
                !todosState.signedIn -> stringResource(R.string.sign_in_on_phone)
                todosState.todos.isNotEmpty() -> todosState.todos.first().title
                !phoneConnected -> stringResource(R.string.phone_not_connected)
                todosState.updating -> stringResource(R.string.todos_updating)
                else -> stringResource(R.string.todos_empty)
            }
            val countBadge = if (todosState.signedIn && !todosState.updating) "${stringResource(R.string.todos_label)} · ${todosState.count}" else stringResource(R.string.todos_label)
            FilledTonalButton(
                onClick = onTodosClick,
                modifier = Modifier.fillMaxWidth(),
                icon = {
                    Icon(
                        painter = painterResource(R.drawable.ic_todos),
                        contentDescription = null,
                        tint = WearColors.Primary,
                        modifier = Modifier.size(20.dp),
                    )
                },
                label = {
                    Text(
                        text = countBadge,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                    )
                },
                secondaryLabel = {
                    Text(
                        text = sub,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                    )
                },
            )
        }
        if (recordingState !is RecordingUiState.Recording) {
            item {
                FilledTonalButton(
                    onClick = onRecordClick,
                    modifier = Modifier.fillMaxWidth(),
                    icon = {
                        Icon(
                            painter = painterResource(R.drawable.ic_record),
                            contentDescription = null,
                            tint = WearColors.RecordRed,
                            modifier = Modifier.size(20.dp),
                        )
                    },
                    label = {
                        Text(
                            text = stringResource(R.string.record_meeting),
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                        )
                    },
                    secondaryLabel = if (pendingRecordings > 0) {
                        {
                            Text(
                                text = pluralStringResource(R.plurals.record_pending_count, pendingRecordings, pendingRecordings),
                                color = WearColors.OfflineAmber,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis,
                            )
                        }
                    } else {
                        null
                    },
                )
            }
        }
        if (todosState.listen || listenState != ListenState.OFF) {
            item {
                val on = listenState != ListenState.OFF
                OutlinedButton(
                    onClick = if (on) onListenStop else onListenStart,
                    modifier = Modifier.fillMaxWidth(),
                    icon = {
                        Icon(
                            painter = painterResource(if (on) R.drawable.ic_stop else R.drawable.ic_mic),
                            contentDescription = null,
                            tint = WearColors.Primary,
                            modifier = Modifier.size(20.dp),
                        )
                    },
                    label = { Text(text = stringResource(if (on) R.string.listen_stop else R.string.listen_button), maxLines = 1) },
                    // What listening costs: battery then and now, and per hour (ListenBattery), also after it stopped
                    secondaryLabel = {
                        Text(text = listenBattery ?: stringResource(R.string.listen_experiment), color = WearColors.OnSurfaceDim, maxLines = 2)
                    },
                )
            }
        }
        if (showWatchFaceOffer) {
            item {
                // Optional: the Machine face is in the face picker already; this makes it the face in one press.
                OutlinedButton(
                    onClick = onUseWatchFace,
                    modifier = Modifier.fillMaxWidth(),
                    icon = {
                        Image(
                            painter = painterResource(R.drawable.robot_wave),
                            contentDescription = null,
                            modifier = Modifier.size(24.dp),
                        )
                    },
                    label = {
                        Text(
                            text = stringResource(R.string.watch_face_use),
                            maxLines = 2,
                            overflow = TextOverflow.Ellipsis,
                        )
                    },
                )
            }
        }
    }
}

/**
 * Listen all day is on: always first on Home while it is, a red dot while the microphone is on; one tap pauses it (the
 * microphone goes off at once), another tap goes on. Off the wrist or at bedtime it says so, without the red dot: the
 * microphone is off until the watch is back on the wrist (a tap still pauses it for good).
 */
@Composable
private fun ListeningBanner(state: ListenState, onClick: () -> Unit) {
    val paused = state == ListenState.PAUSED
    val idle = paused || state == ListenState.OFF_WRIST || state == ListenState.BEDTIME
    Button(
        onClick = onClick,
        modifier = Modifier.fillMaxWidth(),
        colors = ButtonDefaults.filledTonalButtonColors(),
        icon = {
            Icon(
                painter = painterResource(if (idle) R.drawable.ic_pause else R.drawable.ic_record),
                contentDescription = null,
                tint = if (idle) WearColors.OnSurfaceDim else WearColors.RecordRed,
                modifier = Modifier.size(20.dp),
            )
        },
        label = { Text(text = stringResource(if (paused) R.string.listen_paused else R.string.listen_on), maxLines = 1) },
        secondaryLabel = {
            Text(
                text = stringResource(
                    when (state) {
                        ListenState.PAUSED -> R.string.listen_tap_resume
                        ListenState.OFF_WRIST -> R.string.listen_off_wrist
                        ListenState.BEDTIME -> R.string.listen_bedtime
                        else -> R.string.listen_tap_pause
                    },
                ),
                color = WearColors.OnSurfaceDim,
                maxLines = 1,
            )
        },
    )
}

@Composable
private fun ActiveRecordingBanner(
    recording: RecordingUiState.Recording,
    nowElapsedMsProvider: () -> Long,
    onClick: () -> Unit,
) {
    var elapsed by remember(recording) { mutableLongStateOf(recording.recordedMs(nowElapsedMsProvider())) }
    LaunchedEffect(recording) {
        while (true) {
            elapsed = recording.recordedMs(nowElapsedMsProvider())
            delay(1000L)
        }
    }
    Button(
        onClick = onClick,
        modifier = Modifier.fillMaxWidth(),
        colors = ButtonDefaults.buttonColors(
            containerColor = WearColors.RecordRed,
            contentColor = WearColors.OnRecordRed,
        ),
        icon = {
            Box(
                modifier = Modifier
                    .size(10.dp)
                    .clip(CircleShape)
                    .background(WearColors.OnRecordRed),
            )
        },
        label = {
            Text(
                text = "${stringResource(if (recording.paused) R.string.record_paused else R.string.record_active)} · ${WatchProtocol.formatElapsed(elapsed)}",
                maxLines = 1,
                fontWeight = FontWeight.Bold,
            )
        },
    )
}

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
        icon = {
            Box(
                modifier = Modifier
                    .size(10.dp)
                    .clip(CircleShape)
                    .background(WearColors.OnPrimary),
            )
        },
        label = {
            Text(
                text = "$status · $clock",
                maxLines = 1,
                fontWeight = FontWeight.Bold,
            )
        },
        secondaryLabel = if (live.todoTitle.isNotEmpty()) {
            {
                Text(
                    text = live.todoTitle,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
            }
        } else {
            null
        },
    )
}

/**
 * Full Talk live screen on Wear OS:
 * - Live state badge + elapsed clock (with last-minute countdown before 30-min / 10-min limit).
 * - Current to-do title, spoken-yes prompt, prominent Undo button with countdown after a spoken yes, Mute, and End.
 * - Plain "Phone not connected" refusal when the phone is away (never starts mic or foreground service).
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
) {
    when (state) {
        is LiveTalkUiState.Live -> {
            LiveTalkActiveContent(
                live = state,
                onMuteToggle = onMuteToggle,
                onEnd = onEnd,
                onUndo = onUndo,
            )
        }
        is LiveTalkUiState.PhoneNotConnected -> {
            ScreenScaffold(
                modifier = Modifier
                    .fillMaxSize()
                    .background(WearColors.Background),
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxSize()
                        .verticalScroll(rememberScrollState())
                        .padding(top = 28.dp, bottom = 24.dp, start = 20.dp, end = 20.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center,
                ) {
                    Row(
                        modifier = Modifier
                            .clip(RoundedCornerShape(14.dp))
                            .background(WearColors.Surface)
                            .padding(horizontal = 10.dp, vertical = 5.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.Center,
                    ) {
                        Icon(
                            painter = painterResource(R.drawable.ic_phone_off),
                            contentDescription = null,
                            tint = WearColors.OfflineAmber,
                            modifier = Modifier.size(14.dp),
                        )
                        Spacer(Modifier.width(5.dp))
                        Text(
                            text = stringResource(R.string.phone_not_connected),
                            color = WearColors.OfflineAmber,
                            style = MaterialTheme.typography.labelSmall,
                            fontWeight = FontWeight.SemiBold,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                        )
                    }
                    Spacer(Modifier.height(8.dp))
                    Text(
                        text = stringResource(R.string.talk_connect_phone),
                        color = WearColors.OnSurface,
                        style = MaterialTheme.typography.bodySmall,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.padding(horizontal = 4.dp),
                    )
                    Spacer(Modifier.height(10.dp))
                    Button(
                        onClick = { onStartAgain(state.main, state.todoId, state.todoTitle) },
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(horizontal = 8.dp)
                            .height(40.dp),
                        contentPadding = PaddingValues(horizontal = 12.dp, vertical = 4.dp),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        label = {
                            Text(
                                text = stringResource(R.string.talk_try_again),
                                modifier = Modifier.fillMaxWidth(),
                                textAlign = TextAlign.Center,
                                fontWeight = FontWeight.SemiBold,
                                maxLines = 1,
                            )
                        },
                    )
                    Spacer(Modifier.height(6.dp))
                    OutlinedButton(
                        onClick = onDone,
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(horizontal = 24.dp)
                            .height(36.dp),
                        contentPadding = PaddingValues(horizontal = 12.dp, vertical = 4.dp),
                        label = {
                            Text(
                                text = stringResource(R.string.done_button),
                                modifier = Modifier.fillMaxWidth(),
                                textAlign = TextAlign.Center,
                                maxLines = 1,
                            )
                        },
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
                            modifier = Modifier.padding(horizontal = 8.dp),
                        )
                    }
                }
                item {
                    Box(
                        modifier = Modifier.padding(vertical = 8.dp),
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
                        label = {
                            Text(
                                text = stringResource(R.string.talk_end),
                                fontWeight = FontWeight.Bold,
                            )
                        },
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
                            modifier = Modifier.padding(horizontal = 8.dp),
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
                        icon = {
                            Icon(painter = painterResource(R.drawable.ic_wave), contentDescription = null, modifier = Modifier.size(18.dp))
                        },
                        label = { Text(stringResource(R.string.talk_start_again)) },
                    )
                }
                item {
                    OutlinedButton(
                        onClick = onDone,
                        modifier = Modifier.fillMaxWidth(),
                        label = { Text(stringResource(R.string.done_button)) },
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
                        style = MaterialTheme.typography.bodyMedium,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.padding(horizontal = 8.dp),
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
                            Text(
                                text = stringResource(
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
                        label = { Text(stringResource(R.string.done_button)) },
                    )
                }
            }
        }
        LiveTalkUiState.Idle -> {
            WearListScreen {
                item {
                    Button(
                        onClick = { onStartAgain(true, "", "") },
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        icon = {
                            Icon(painter = painterResource(R.drawable.ic_wave), contentDescription = null, modifier = Modifier.size(20.dp))
                        },
                        label = { Text(stringResource(R.string.talk_button)) },
                    )
                }
            }
        }
    }
}

@Composable
private fun LiveTalkActiveContent(
    live: LiveTalkUiState.Live,
    onMuteToggle: (Boolean) -> Unit,
    onEnd: () -> Unit,
    onUndo: () -> Unit,
) {
    val near = LiveTalkLogic.isLastMinute(live.elapsedSecs, live.limitSecs, live.warnSecs)
    val remaining = LiveTalkLogic.remainingSecs(live.elapsedSecs, live.limitSecs)
    val timeLabel = if (near) {
        stringResource(R.string.talk_time_left, LiveTalkLogic.formatClock(remaining))
    } else {
        LiveTalkLogic.formatClock(live.elapsedSecs)
    }
    val statusColor = when {
        live.reconnecting || near -> WearColors.OfflineAmber
        live.muted -> WearColors.OnSurfaceDim
        else -> WearColors.Primary
    }
    val statusWord = when {
        live.reconnecting -> stringResource(R.string.talk_reconnecting)
        live.muted -> stringResource(R.string.talk_muted)
        else -> stringResource(R.string.talk_live_label)
    }
    val titleText = live.todoTitle.ifBlank {
        stringResource(if (live.main) R.string.talk_for_you else R.string.talk_button)
    }
    val undo = live.undo

    ScreenScaffold(
        modifier = Modifier
            .fillMaxSize()
            .background(WearColors.Background),
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(top = 26.dp, bottom = 26.dp, start = 16.dp, end = 16.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.SpaceBetween,
        ) {
            // Top: Live status dot + timer / last-minute countdown
            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                Row(
                    modifier = Modifier
                        .clip(RoundedCornerShape(14.dp))
                        .background(if (near) Color(0xFF3A2B16) else WearColors.Surface)
                        .padding(horizontal = 10.dp, vertical = 4.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.Center,
                ) {
                    Box(
                        modifier = Modifier
                            .size(8.dp)
                            .clip(CircleShape)
                            .background(statusColor),
                    )
                    Spacer(Modifier.width(5.dp))
                    Text(
                        text = statusWord,
                        color = statusColor,
                        style = MaterialTheme.typography.labelMedium,
                        fontWeight = FontWeight.Bold,
                        maxLines = 1,
                    )
                    if (!live.reconnecting) {
                        Spacer(Modifier.width(6.dp))
                        Text(
                            text = timeLabel,
                            color = if (near) WearColors.OfflineAmber else WearColors.OnSurface,
                            style = MaterialTheme.typography.labelMedium,
                            fontWeight = if (near) FontWeight.Bold else FontWeight.Medium,
                            maxLines = 1,
                        )
                    }
                }
            }

            // Middle: current to-do title + confirmation hint or Undo countdown
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 4.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Text(
                    text = titleText,
                    color = WearColors.OnSurface,
                    style = MaterialTheme.typography.titleSmall,
                    fontWeight = FontWeight.SemiBold,
                    textAlign = TextAlign.Center,
                    maxLines = if (undo?.kind == TalkUndoKind.UNDO) 1 else 2,
                    overflow = TextOverflow.Ellipsis,
                )
                if (undo != null) {
                    Spacer(Modifier.height(5.dp))
                    if (undo.kind == TalkUndoKind.UNDO) {
                        val undoDesc = undo.label.ifBlank {
                            stringResource(R.string.talk_sending_in, undo.secondsLeft)
                        }
                        Text(
                            text = undoDesc,
                            color = WearColors.OfflineAmber,
                            style = MaterialTheme.typography.labelSmall,
                            textAlign = TextAlign.Center,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                        )
                        Spacer(Modifier.height(5.dp))
                        Button(
                            onClick = onUndo,
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(horizontal = 20.dp)
                                .height(36.dp),
                            contentPadding = PaddingValues(horizontal = 12.dp, vertical = 4.dp),
                            colors = ButtonDefaults.buttonColors(
                                containerColor = WearColors.OfflineAmber,
                                contentColor = WearColors.OnPrimary,
                                iconColor = WearColors.OnPrimary,
                            ),
                            icon = {
                                Icon(
                                    painter = painterResource(R.drawable.ic_undo),
                                    contentDescription = null,
                                    tint = WearColors.OnPrimary,
                                    modifier = Modifier.size(16.dp),
                                )
                            },
                            label = {
                                Text(
                                    text = stringResource(R.string.talk_undo),
                                    fontWeight = FontWeight.Bold,
                                    maxLines = 1,
                                )
                            },
                        )
                    } else {
                        val statusTint = when (undo.kind) {
                            TalkUndoKind.SENT, TalkUndoKind.UNDONE -> WearColors.Primary
                            TalkUndoKind.FAILED -> WearColors.RecordRed
                            else -> WearColors.OnSurfaceDim
                        }
                        val statusText = undo.label.ifBlank {
                            when (undo.kind) {
                                TalkUndoKind.GOING -> stringResource(R.string.talk_sending)
                                TalkUndoKind.SENT -> stringResource(R.string.talk_sent)
                                TalkUndoKind.FAILED -> stringResource(R.string.talk_send_failed)
                                TalkUndoKind.UNDONE -> stringResource(R.string.talk_undo_canceled)
                                TalkUndoKind.UNDO -> ""
                            }
                        }
                        Text(
                            text = statusText,
                            color = statusTint,
                            style = MaterialTheme.typography.labelSmall,
                            textAlign = TextAlign.Center,
                            maxLines = 2,
                            overflow = TextOverflow.Ellipsis,
                        )
                    }
                } else if (live.askingConfirm) {
                    Spacer(Modifier.height(4.dp))
                    Text(
                        text = stringResource(R.string.talk_say_yes),
                        color = WearColors.Primary,
                        style = MaterialTheme.typography.labelSmall,
                        fontWeight = FontWeight.Medium,
                        textAlign = TextAlign.Center,
                        maxLines = 1,
                    )
                }
            }

            // Bottom: Mute + End side by side (inset inside round watch bezel curve)
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp),
                horizontalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterHorizontally),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                val muteContent = if (live.muted) WearColors.OfflineAmber else WearColors.OnSurface
                Button(
                    onClick = { onMuteToggle(!live.muted) },
                    modifier = Modifier
                        .weight(1f)
                        .height(40.dp),
                    contentPadding = PaddingValues(horizontal = 6.dp, vertical = 4.dp),
                    colors = ButtonDefaults.buttonColors(
                        containerColor = if (live.muted) WearColors.SurfaceRaised else WearColors.Surface,
                        contentColor = muteContent,
                        iconColor = muteContent,
                    ),
                    icon = {
                        Icon(
                            painter = painterResource(if (live.muted) R.drawable.ic_mic_off else R.drawable.ic_mic),
                            contentDescription = null,
                            tint = muteContent,
                            modifier = Modifier.size(15.dp),
                        )
                    },
                    label = {
                        Text(
                            text = stringResource(if (live.muted) R.string.talk_unmute else R.string.talk_mute),
                            style = MaterialTheme.typography.labelSmall,
                            fontWeight = FontWeight.SemiBold,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                        )
                    },
                )
                Button(
                    onClick = onEnd,
                    modifier = Modifier
                        .weight(1f)
                        .height(40.dp),
                    contentPadding = PaddingValues(horizontal = 6.dp, vertical = 4.dp),
                    colors = ButtonDefaults.buttonColors(
                        containerColor = WearColors.RecordRed,
                        contentColor = WearColors.OnRecordRed,
                        iconColor = WearColors.OnRecordRed,
                    ),
                    icon = {
                        Icon(
                            painter = painterResource(R.drawable.ic_stop),
                            contentDescription = null,
                            tint = WearColors.OnRecordRed,
                            modifier = Modifier.size(15.dp),
                        )
                    },
                    label = {
                        Text(
                            text = stringResource(R.string.talk_end),
                            style = MaterialTheme.typography.labelSmall,
                            fontWeight = FontWeight.Bold,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                        )
                    },
                )
            }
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
    WearListScreen {
        item {
            ListHeader {
                val title = if (todosState.signedIn && !todosState.updating) {
                    "${stringResource(R.string.todos_label)} · ${todosState.count}"
                } else {
                    stringResource(R.string.todos_label)
                }
                Text(
                    text = title,
                    color = WearColors.Primary,
                    style = MaterialTheme.typography.titleSmall,
                )
            }
        }
        if (!phoneConnected || !todosState.signedIn || queuedCount > 0) {
            item {
                ConnectionBanner(phoneConnected, todosState.signedIn, queuedCount)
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
                    modifier = Modifier.padding(vertical = 16.dp),
                )
            }
        } else if (todosState.signedIn) {
            items(todosState.todos, key = { it.id }) { todo ->
                Card(
                    onClick = { onTodoClick(todo) },
                    modifier = Modifier.fillMaxWidth(),
                ) {
                    Text(
                        text = todo.title,
                        color = WearColors.OnSurface,
                        style = MaterialTheme.typography.titleSmall,
                        maxLines = 2,
                        overflow = TextOverflow.Ellipsis,
                    )
                    if (todo.summary.isNotEmpty() && todo.summary != todo.title) {
                        Spacer(Modifier.height(2.dp))
                        Text(
                            text = todo.summary,
                            color = WearColors.OnSurfaceDim,
                            style = MaterialTheme.typography.bodySmall,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                        )
                    }
                    dueText(todo.due.orEmpty())?.let { due ->
                        Spacer(Modifier.height(2.dp))
                        Text(
                            text = due,
                            color = WearColors.Primary,
                            style = MaterialTheme.typography.labelSmall,
                            maxLines = 1,
                        )
                    }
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
                    modifier = Modifier.padding(vertical = 8.dp),
                )
            }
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
    WearListScreen {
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
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 4.dp, vertical = 4.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Text(
                    text = todo.title,
                    color = WearColors.OnSurface,
                    style = MaterialTheme.typography.titleMedium,
                    textAlign = TextAlign.Center,
                )
                if (todo.summary.isNotEmpty() && todo.summary != todo.title) {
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
                    icon = {
                        Icon(
                            painter = painterResource(R.drawable.ic_wave),
                            contentDescription = null,
                            modifier = Modifier.size(20.dp),
                        )
                    },
                    label = {
                        Text(
                            text = stringResource(R.string.talk_button),
                            fontWeight = FontWeight.SemiBold,
                        )
                    },
                )
            }
        }
        item {
            FilledTonalButton(
                onClick = { onMarkDone(todo) },
                modifier = Modifier.fillMaxWidth(),
                icon = {
                    Icon(
                        painter = painterResource(R.drawable.ic_check),
                        contentDescription = null,
                        tint = WearColors.Primary,
                        modifier = Modifier.size(20.dp),
                    )
                },
                label = {
                    Text(
                        text = stringResource(R.string.action_mark_done),
                        fontWeight = FontWeight.SemiBold,
                    )
                },
            )
        }
        item {
            FilledTonalButton(
                onClick = { onSnooze(todo) },
                modifier = Modifier.fillMaxWidth(),
                icon = {
                    Icon(
                        painter = painterResource(R.drawable.ic_snooze),
                        contentDescription = null,
                        tint = WearColors.Primary,
                        modifier = Modifier.size(20.dp),
                    )
                },
                label = {
                    Text(text = stringResource(R.string.action_snooze))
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
    WearListScreen {
        when (recordingState) {
            RecordingUiState.Idle -> {
                if (pending.isNotEmpty()) {
                    pendingRecordingItems(pending, phoneConnected, onSendPending, onDiscardPending)
                }
                item {
                    Text(
                        text = stringResource(R.string.record_meeting),
                        color = WearColors.OnSurfaceDim,
                        style = MaterialTheme.typography.labelMedium,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.padding(top = 2.dp),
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
                        text = stringResource(R.string.record_consent),
                        color = WearColors.OnSurface,
                        style = MaterialTheme.typography.titleSmall,
                        fontWeight = FontWeight.Medium,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.padding(horizontal = 6.dp),
                    )
                }
                item {
                    Text(
                        text = stringResource(R.string.record_privacy_note),
                        color = WearColors.OnSurfaceDim,
                        style = MaterialTheme.typography.labelSmall,
                        textAlign = TextAlign.Center,
                        modifier = Modifier.padding(horizontal = 8.dp),
                    )
                }
                item {
                    Button(
                        onClick = onStartRecording,
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(horizontal = 10.dp),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.RecordRed,
                            contentColor = WearColors.OnRecordRed,
                        ),
                        icon = {
                            Icon(
                                painter = painterResource(R.drawable.ic_record),
                                contentDescription = null,
                                modifier = Modifier.size(18.dp),
                            )
                        },
                        label = {
                            Text(
                                text = if (micGranted) stringResource(R.string.record_start) else stringResource(R.string.record_allow_mic),
                                fontWeight = FontWeight.SemiBold,
                                maxLines = 1,
                            )
                        },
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
                            label = { Text(stringResource(R.string.done_button)) },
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
                    )
                }
                if (recordingState.matched && recordingState.title.isNotEmpty()) {
                    item {
                        Text(
                            text = stringResource(R.string.record_done_matched, recordingState.title),
                            color = WearColors.Primary,
                            style = MaterialTheme.typography.bodySmall,
                            textAlign = TextAlign.Center,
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
                        label = { Text(stringResource(R.string.done_button)) },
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
                    )
                }
                item {
                    FilledTonalButton(
                        onClick = onDone,
                        modifier = Modifier.fillMaxWidth(),
                        label = { Text(stringResource(R.string.done_button)) },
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
            style = MaterialTheme.typography.displaySmall,
            fontWeight = FontWeight.Bold,
        )
        Text(
            text = stringResource(R.string.record_max_label),
            color = WearColors.OnSurfaceDim,
            style = MaterialTheme.typography.labelSmall,
        )
        Spacer(Modifier.height(6.dp))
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
        Spacer(Modifier.height(10.dp))
        FilledTonalButton(
            onClick = { onPauseRecording(!recording.paused) },
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 24.dp),
            icon = {
                Icon(
                    painter = painterResource(if (recording.paused) R.drawable.ic_record else R.drawable.ic_pause),
                    contentDescription = null,
                    modifier = Modifier.size(20.dp),
                )
            },
            label = {
                Text(
                    text = stringResource(if (recording.paused) R.string.record_resume else R.string.record_pause),
                    fontWeight = FontWeight.Bold,
                )
            },
        )
        Spacer(Modifier.height(6.dp))
        Button(
            onClick = onStopRecording,
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 24.dp),
            colors = ButtonDefaults.buttonColors(
                containerColor = WearColors.RecordRed,
                contentColor = WearColors.OnRecordRed,
            ),
            icon = {
                Icon(
                    painter = painterResource(R.drawable.ic_stop),
                    contentDescription = null,
                    modifier = Modifier.size(20.dp),
                )
            },
            label = {
                Text(
                    text = stringResource(R.string.record_stop),
                    fontWeight = FontWeight.Bold,
                )
            },
        )
    }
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
            modifier = Modifier.padding(top = 2.dp),
        )
    }
    item {
        FilledTonalButton(
            onClick = onSend,
            enabled = phoneConnected,
            modifier = Modifier.fillMaxWidth(),
            label = {
                Text(
                    text = if (phoneConnected) stringResource(R.string.record_send_now) else stringResource(R.string.phone_not_connected),
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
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
                maxLines = 1,
                modifier = Modifier.padding(top = 4.dp, bottom = 2.dp),
            )
            OutlinedButton(
                onClick = { onDiscard(rec.sessionId) },
                modifier = Modifier.fillMaxWidth(),
                label = { Text(stringResource(R.string.record_discard)) },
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
                    .padding(horizontal = 4.dp, vertical = 4.dp),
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
                    icon = {
                        Icon(
                            painter = painterResource(R.drawable.ic_undo),
                            contentDescription = null,
                            tint = WearColors.Primary,
                            modifier = Modifier.size(20.dp),
                        )
                    },
                    label = { Text(text = stringResource(R.string.talk_undo)) },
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
                    icon = {
                        Icon(
                            painter = painterResource(R.drawable.ic_add),
                            contentDescription = null,
                            modifier = Modifier.size(20.dp),
                        )
                    },
                    label = { Text(text = stringResource(R.string.talk_try_again), fontWeight = FontWeight.SemiBold) },
                )
            }
            item { KeyboardButton(onKeyboard) }
        }
        item {
            OutlinedButton(
                onClick = onDone,
                modifier = Modifier.fillMaxWidth(),
                label = { Text(text = stringResource(R.string.done_button)) },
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
                Text(
                    text = todo.title,
                    color = WearColors.OnSurface,
                    style = MaterialTheme.typography.titleSmall,
                    maxLines = 2,
                    overflow = TextOverflow.Ellipsis,
                )
                dueText(todo.due.orEmpty())?.let { due ->
                    Spacer(Modifier.height(2.dp))
                    Text(text = due, color = WearColors.Primary, style = MaterialTheme.typography.labelSmall, maxLines = 1)
                }
            }
        }
        item {
            FilledTonalButton(
                onClick = onTalk,
                modifier = Modifier.fillMaxWidth(),
                icon = {
                    Icon(
                        painter = painterResource(R.drawable.ic_wave),
                        contentDescription = null,
                        tint = WearColors.Primary,
                        modifier = Modifier.size(20.dp),
                    )
                },
                label = { Text(text = stringResource(R.string.talk_button)) },
            )
        }
        item {
            OutlinedButton(
                onClick = onDone,
                modifier = Modifier.fillMaxWidth(),
                label = { Text(text = stringResource(R.string.done_button)) },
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
                    .padding(horizontal = 4.dp, vertical = 4.dp),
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
        label = { Text(text = stringResource(R.string.add_keyboard)) },
    )
}
