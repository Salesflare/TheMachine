package computer.themachine.app.wear

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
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
 * Main screen: one-press Talk, To-dos summary with count, and Record meeting (or live recording banner).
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
) {
    WearListScreen {
        item {
            ListHeader {
                Text(
                    text = stringResource(R.string.app_name),
                    color = WearColors.OnSurfaceDim,
                    style = MaterialTheme.typography.titleSmall,
                )
            }
        }
        if (!phoneConnected || !todosState.signedIn || queuedCount > 0) {
            item {
                ConnectionBanner(phoneConnected, todosState.signedIn, queuedCount)
            }
        }
        if (recordingState is RecordingUiState.Recording) {
            item {
                ActiveRecordingBanner(
                    startedAtElapsedMs = recordingState.startedAtElapsedMs,
                    nowElapsedMsProvider = nowElapsedMsProvider,
                    onClick = onRecordClick,
                )
            }
        }
        item {
            // One press to talk (primary button)
            Button(
                onClick = onTalkClick,
                modifier = Modifier.fillMaxWidth(),
                colors = ButtonDefaults.buttonColors(
                    containerColor = WearColors.Primary,
                    contentColor = WearColors.OnPrimary,
                ),
                icon = {
                    Icon(
                        painter = painterResource(R.drawable.ic_mic),
                        contentDescription = null,
                        modifier = Modifier.size(22.dp),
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
                        text = stringResource(R.string.talk_prompt),
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                    )
                },
            )
        }
        item {
            val sub = when {
                !todosState.signedIn -> stringResource(R.string.sign_in_on_phone)
                todosState.todos.isNotEmpty() -> todosState.todos.first().title
                !phoneConnected -> stringResource(R.string.phone_not_connected)
                else -> stringResource(R.string.todos_empty)
            }
            val countBadge = if (todosState.signedIn) "${stringResource(R.string.todos_label)} · ${todosState.count}" else stringResource(R.string.todos_label)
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
                )
            }
        }
    }
}

@Composable
private fun ActiveRecordingBanner(
    startedAtElapsedMs: Long,
    nowElapsedMsProvider: () -> Long,
    onClick: () -> Unit,
) {
    var elapsed by remember(startedAtElapsedMs) {
        mutableLongStateOf((nowElapsedMsProvider() - startedAtElapsedMs).coerceAtLeast(0L))
    }
    LaunchedEffect(startedAtElapsedMs) {
        while (true) {
            elapsed = (nowElapsedMsProvider() - startedAtElapsedMs).coerceAtLeast(0L)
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
                text = "${stringResource(R.string.record_active)} · ${WatchProtocol.formatElapsed(elapsed)}",
                maxLines = 1,
                fontWeight = FontWeight.Bold,
            )
        },
    )
}

/**
 * Feature 1: Talk result screen showing the spoken query and the Machine's short Chat reply or Added to-do confirmation.
 */
@Composable
fun TalkScreen(
    talkState: TalkUiState,
    phoneConnected: Boolean,
    onTalkAgain: () -> Unit,
    onDone: () -> Unit,
) {
    WearListScreen {
        item {
            ListHeader {
                Text(
                    text = stringResource(R.string.talk_button),
                    color = WearColors.Primary,
                    style = MaterialTheme.typography.titleSmall,
                )
            }
        }
        when (talkState) {
            TalkUiState.Idle -> {
                item {
                    Button(
                        onClick = onTalkAgain,
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        icon = {
                            Icon(painter = painterResource(R.drawable.ic_mic), contentDescription = null, modifier = Modifier.size(20.dp))
                        },
                        label = { Text(stringResource(R.string.talk_button)) },
                    )
                }
            }
            is TalkUiState.Sending -> {
                if (talkState.spokenText.isNotEmpty()) {
                    item {
                        Text(
                            text = "“${talkState.spokenText}”",
                            color = WearColors.OnSurfaceDim,
                            style = MaterialTheme.typography.bodySmall,
                            textAlign = TextAlign.Center,
                            maxLines = 3,
                            overflow = TextOverflow.Ellipsis,
                            modifier = Modifier.padding(horizontal = 4.dp),
                        )
                    }
                }
                if (talkState.queuedOffline || !phoneConnected) {
                    item {
                        StatusChip(
                            text = stringResource(R.string.phone_not_connected),
                            tint = WearColors.OfflineAmber,
                            iconRes = R.drawable.ic_phone_off,
                        )
                    }
                    item {
                        Text(
                            text = stringResource(R.string.talk_queued),
                            color = WearColors.OnSurface,
                            style = MaterialTheme.typography.bodySmall,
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
                } else {
                    item {
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            modifier = Modifier.padding(vertical = 8.dp),
                        ) {
                            CircularProgressIndicator(modifier = Modifier.size(28.dp))
                            Spacer(Modifier.height(8.dp))
                            Text(
                                text = stringResource(R.string.talk_thinking),
                                color = WearColors.OnSurface,
                                style = MaterialTheme.typography.bodyMedium,
                            )
                        }
                    }
                }
            }
            is TalkUiState.Replied -> {
                item {
                    val badge = if (talkState.kind == "todo") {
                        stringResource(R.string.talk_kind_todo)
                    } else {
                        stringResource(R.string.talk_kind_chat)
                    }
                    Text(
                        text = badge,
                        color = WearColors.OnPrimary,
                        style = MaterialTheme.typography.labelSmall,
                        fontWeight = FontWeight.SemiBold,
                        modifier = Modifier
                            .clip(RoundedCornerShape(10.dp))
                            .background(WearColors.Primary)
                            .padding(horizontal = 8.dp, vertical = 2.dp),
                    )
                }
                item {
                    Card(
                        onClick = {},
                        enabled = false,
                        modifier = Modifier.fillMaxWidth(),
                    ) {
                        Text(
                            text = talkState.reply.ifBlank { talkState.title },
                            color = WearColors.OnSurface,
                            style = MaterialTheme.typography.bodyMedium,
                        )
                    }
                }
                item {
                    Button(
                        onClick = onTalkAgain,
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        icon = {
                            Icon(painter = painterResource(R.drawable.ic_mic), contentDescription = null, modifier = Modifier.size(18.dp))
                        },
                        label = { Text(stringResource(R.string.talk_again)) },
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
            is TalkUiState.Error -> {
                item {
                    Text(
                        text = talkState.message,
                        color = WearColors.OfflineAmber,
                        style = MaterialTheme.typography.bodyMedium,
                        textAlign = TextAlign.Center,
                    )
                }
                item {
                    Button(
                        onClick = onTalkAgain,
                        modifier = Modifier.fillMaxWidth(),
                        colors = ButtonDefaults.buttonColors(
                            containerColor = WearColors.Primary,
                            contentColor = WearColors.OnPrimary,
                        ),
                        label = { Text(stringResource(R.string.talk_again)) },
                    )
                }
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
                val title = if (todosState.signedIn) {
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
        if (todosState.signedIn && todosState.todos.isEmpty()) {
            item {
                Text(
                    text = stringResource(R.string.todos_empty),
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
                    if (!todo.due.isNullOrEmpty()) {
                        Spacer(Modifier.height(2.dp))
                        Text(
                            text = stringResource(R.string.todo_due, todo.due),
                            color = WearColors.Primary,
                            style = MaterialTheme.typography.labelSmall,
                            maxLines = 1,
                        )
                    }
                }
            }
        }
    }
}

/**
 * Feature 2: To-do detail screen showing title, one-line summary, and ONLY Mark done and Snooze.
 * Never exposes Send or Do it on the watch (those stay on phone/desktop where the draft can be read).
 */
@Composable
fun TodoDetailScreen(
    todo: WatchTodo,
    phoneConnected: Boolean,
    onMarkDone: (WatchTodo) -> Unit,
    onSnooze: (WatchTodo) -> Unit,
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
                if (!todo.due.isNullOrEmpty()) {
                    Spacer(Modifier.height(4.dp))
                    Text(
                        text = stringResource(R.string.todo_due, todo.due),
                        color = WearColors.Primary,
                        style = MaterialTheme.typography.labelSmall,
                    )
                }
            }
        }
        item {
            Button(
                onClick = { onMarkDone(todo) },
                modifier = Modifier.fillMaxWidth(),
                colors = ButtonDefaults.buttonColors(
                    containerColor = WearColors.Primary,
                    contentColor = WearColors.OnPrimary,
                ),
                icon = {
                    Icon(
                        painter = painterResource(R.drawable.ic_check),
                        contentDescription = null,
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
) {
    WearListScreen {
        when (recordingState) {
            RecordingUiState.Idle -> {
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
) {
    var elapsed by remember(recording.startedAtElapsedMs) {
        mutableLongStateOf((nowElapsedMsProvider() - recording.startedAtElapsedMs).coerceAtLeast(0L))
    }
    LaunchedEffect(recording.startedAtElapsedMs) {
        while (true) {
            elapsed = (nowElapsedMsProvider() - recording.startedAtElapsedMs).coerceAtLeast(0L)
            delay(1000L)
        }
    }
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
                    .background(WearColors.RecordRed),
            )
            Spacer(Modifier.width(6.dp))
            Text(
                text = stringResource(R.string.record_active),
                color = WearColors.RecordRed,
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
            text = if (phoneConnected) {
                stringResource(R.string.record_streaming)
            } else {
                stringResource(R.string.record_saved_on_watch)
            },
            color = if (phoneConnected) WearColors.Primary else WearColors.OfflineAmber,
            style = MaterialTheme.typography.labelSmall,
            textAlign = TextAlign.Center,
        )
        Spacer(Modifier.height(10.dp))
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
