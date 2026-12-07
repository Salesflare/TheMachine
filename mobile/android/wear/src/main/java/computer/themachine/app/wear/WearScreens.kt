package computer.themachine.app.wear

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
    liveTalkState: LiveTalkUiState = LiveTalkUiState.Idle,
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
        if (liveTalkState is LiveTalkUiState.Live) {
            item {
                ActiveLiveTalkBanner(
                    live = liveTalkState,
                    onClick = onTalkClick,
                )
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
        if (liveTalkState !is LiveTalkUiState.Live) {
            item {
                // Talk live (primary button: starts sidebar Talk through For you)
                Button(
                    onClick = onTalkClick,
                    modifier = Modifier.fillMaxWidth(),
                    colors = ButtonDefaults.buttonColors(
                        containerColor = WearColors.Primary,
                        contentColor = WearColors.OnPrimary,
                    ),
                    icon = {
                        Icon(
                            painter = painterResource(R.drawable.ic_wave),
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
                            if (state.needsMicPermission) {
                                onRequestMic(state.main, state.todoId, state.todoTitle)
                            } else {
                                onStartAgain(state.main, state.todoId, state.todoTitle)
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
                                    if (state.needsMicPermission) R.string.record_allow_mic else R.string.talk_try_again,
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
        near -> WearColors.OfflineAmber
        live.muted -> WearColors.OnSurfaceDim
        else -> WearColors.Primary
    }
    val statusWord = if (live.muted) stringResource(R.string.talk_muted) else stringResource(R.string.talk_live_label)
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
 * Legacy quick-ask result screen kept for backwards compatibility.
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
