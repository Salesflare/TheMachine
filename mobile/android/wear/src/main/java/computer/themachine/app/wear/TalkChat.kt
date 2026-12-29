package computer.themachine.app.wear

import android.app.KeyguardManager
import android.content.Context
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.hardware.display.DisplayManager
import android.provider.Settings
import android.view.Display
import androidx.compose.animation.core.withInfiniteAnimationFrameMillis
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.wear.compose.foundation.requestFocusOnHierarchyActive
import androidx.wear.compose.foundation.rotary.RotaryScrollableDefaults
import androidx.wear.compose.foundation.rotary.rotaryScrollable
import androidx.wear.compose.material3.FilledIconButton
import androidx.wear.compose.material3.Icon
import androidx.wear.compose.material3.IconButtonDefaults
import androidx.wear.compose.material3.MaterialTheme
import androidx.wear.compose.material3.ScreenScaffold
import androidx.wear.compose.material3.ScrollIndicator
import androidx.wear.compose.material3.Text

/** What the robot does under the words. */
internal enum class TalkPose(val picture: Int) {
    LISTENS(R.drawable.robot_calm), TALKS(R.drawable.robot_talks), LOOKS_UP(R.drawable.robot_laptop),
    /** With a to-do that stopped or asks something: still, as [LISTENS]. */
    NEEDS(R.drawable.robot_needs), SORRY(R.drawable.robot_sorry);

    val sways: Boolean get() = this == TALKS || this == LOOKS_UP
}

@Composable
internal fun RoundIcon(icon: Int, name: String, size: Int, onClick: () -> Unit, modifier: Modifier = Modifier, container: Color = WearColors.SurfaceRaised, tint: Color = WearColors.OnSurface) {
    FilledIconButton(
        onClick = onClick,
        modifier = modifier.size(size.dp),
        colors = IconButtonDefaults.filledIconButtonColors(containerColor = container, contentColor = tint),
    ) {
        Icon(painterResource(icon), contentDescription = name, tint = tint, modifier = Modifier.size((size * 0.46f).dp))
    }
}

/** The round buttons beside the robot: as big as a small watch has room for. */
@Composable
internal fun roundIconSize(): Int = if (LocalConfiguration.current.screenWidthDp < 215) 44 else 48

/** What the Talk screen can ask for. */
class TalkChatActions(
    val onMuteToggle: (Boolean) -> Unit = {},
    val onEnd: () -> Unit = {},
    val onUndo: () -> Unit = {},
    val onType: () -> Unit = {},
    val onOnPhone: () -> Unit = {},
    val onAgain: () -> Unit = {},
    val onTodos: () -> Unit = {},
    val onListenStop: () -> Unit = {},
    val onRecordStop: () -> Unit = {},
)

/**
 * Talk as a chat: the words of both sides scroll, the robot and one button on each side stay at the bottom, End at the
 * top. [live] is null once it ended: the words stay to read ([endedNote]: why it ended) until the screen is closed.
 * [wordsVisible] false (always-on, locked, off the wrist): no words, the rest stays.
 */
@Composable
internal fun TalkChatScreen(
    live: LiveTalkUiState.Live?,
    words: TalkWords,
    talking: Boolean,
    wordsVisible: Boolean,
    actions: TalkChatActions,
    note: WatchStore.TypedNote? = null,
    endedNote: String = "",
    listenState: ListenState = ListenState.OFF,
    recording: RecordingUiState.Recording? = null,
    nowElapsedMsProvider: () -> Long = { 0L },
) {
    val w = LocalConfiguration.current.screenWidthDp
    val button = roundIconSize()
    val near = live != null && LiveTalkLogic.isLastMinute(live.elapsedSecs, live.limitSecs, live.warnSecs)
    val undo = live?.undo
    val counting = undo?.kind == TalkUndoKind.UNDO
    val doing = if (live == null || talking || live.reconnecting) "" else words.doing
    val pose = when {
        doing.isNotEmpty() -> TalkPose.LOOKS_UP
        talking && live != null -> TalkPose.TALKS
        else -> TalkPose.LISTENS
    }
    val (status, statusColor) = when {
        live == null -> "" to WearColors.OnSurfaceDim
        live.reconnecting -> stringResource(R.string.talk_reconnecting) to WearColors.OfflineAmber
        note != null -> stringResource(if (note == WatchStore.TypedNote.SAY_YES_ALOUD) R.string.talk_say_aloud else R.string.talk_not_passed_on) to WearColors.OfflineAmber
        undo != null -> undoText(undo) to if (undo.kind == TalkUndoKind.FAILED) WearColors.RecordRed else if (counting) WearColors.OfflineAmber else WearColors.Primary
        live.askingConfirm -> stringResource(R.string.talk_say_yes) to WearColors.Primary
        live.muted -> stringResource(R.string.talk_muted) to WearColors.OfflineAmber
        doing.isNotEmpty() -> stepText(doing) to WearColors.Primary
        else -> "" to WearColors.OnSurfaceDim
    }
    // What stays at the bottom: the robot and the buttons, a line above them while there is something to say, and Undo
    // The robot in the middle, what he does above him, one button on each side
    val r = w / 2f
    val far = r - button / 2f - 4f
    val y = far * 0.66f
    val x = far * 0.75f
    val density = LocalDensity.current
    var statusHeight by remember { mutableIntStateOf(0) }
    val statusBottom = if (counting) r * 0.78f + 26f else r - y + button / 2f + 2f
    val foot = if (status.isEmpty()) (w * 0.35f).dp else statusBottom.dp + maxOf(with(density) { statusHeight.toDp() }, 16.dp) + 2.dp
    val running = recording != null || listenState != ListenState.OFF
    val top = if (running) maxOf(w * 0.3f, 67f) else maxOf(w * 0.15f, 36f)
    val list = rememberLazyListState()
    // Not while the voice speaks or a line says what goes on: a small watch needs the room for the words
    val onPhone = live != null && live.opensOnPhone && live.todoId.isNotEmpty() && !talking && status.isEmpty() && wordsVisible
    // What comes in at the bottom stays in view, unless the owner scrolled up to read
    LaunchedEffect(words.lines.size, onPhone, endedNote, wordsVisible) { if (list.firstVisibleItemIndex <= 2) list.scrollToItem(0) }
    val focus = remember { FocusRequester() }
    ScreenScaffold(
        scrollState = list,
        timeText = {},
        scrollIndicator = { if (list.canScrollForward || list.canScrollBackward) ScrollIndicator(list, modifier = Modifier.align(Alignment.CenterEnd), reverseDirection = true) },
        modifier = Modifier.fillMaxSize().background(WearColors.Background),
    ) {
        Box(Modifier.fillMaxSize()) {
            LazyColumn(
                state = list,
                reverseLayout = true, // the newest at the bottom, also while its text grows
                modifier = Modifier
                    .fillMaxSize()
                    .requestFocusOnHierarchyActive()
                    .rotaryScrollable(RotaryScrollableDefaults.behavior(list), focus, reverseDirection = true)
                    .padding(top = top.dp, bottom = foot),
                contentPadding = PaddingValues(top = (w * 0.07f).dp, bottom = 6.dp, start = (w * 0.1f).dp, end = (w * 0.1f).dp),
                verticalArrangement = Arrangement.spacedBy(5.dp, Alignment.Bottom),
            ) {
                if (live == null && endedNote.isNotEmpty()) item(key = "ended") { Note(endedNote) }
                if (wordsVisible) {
                    if (onPhone) item(key = "phone") { OnPhone(actions.onOnPhone) }
                    items(words.lines.size, key = { words.lines[words.lines.size - 1 - it].key }) { TalkRow(words.lines[words.lines.size - 1 - it], w) }
                    // Before the first words, and with an older phone app or Machine, which sends none: what it is about
                    if (words.lines.isEmpty() && live != null) item(key = "about") {
                        Note(live.todoTitle.ifBlank { stringResource(if (live.main) R.string.talk_for_you else R.string.talk_button) })
                    }
                }
            }
            // The words go away under the clock instead of being cut
            Box(Modifier.align(Alignment.TopCenter).padding(top = top.dp).fillMaxWidth().height((w * 0.05f).dp).background(Brush.verticalGradient(listOf(Color.Black, Color.Transparent))))
            Column(Modifier.align(Alignment.TopCenter), horizontalAlignment = Alignment.CenterHorizontally) {
                if (live != null) EndPill(live, near, actions.onEnd) else Text(
                    stringResource(R.string.talk_ended), color = WearColors.OnSurfaceDim, style = MaterialTheme.typography.labelMedium,
                    modifier = Modifier.padding(top = 11.dp).widthIn(max = (w * 0.6f).dp), maxLines = 1, overflow = TextOverflow.Ellipsis,
                )
                // One at a time: a small watch has no room for both, and a recording is what others in the room need to know of
                if (recording != null) RunningPill(
                    "${stringResource(if (recording.paused) R.string.record_paused else R.string.record_active)} \u00B7 ${recordedTime(recording, nowElapsedMsProvider)}",
                    if (recording.paused) R.drawable.ic_pause else R.drawable.ic_record, WearColors.RecordRed, WearColors.OnRecordRed, WearColors.OnRecordRed, stringResource(R.string.record_stop), actions.onRecordStop,
                ) else if (running) {
                    val on = listenState == ListenState.LISTENING
                    RunningPill(
                        stringResource(if (listenState == ListenState.PAUSED) R.string.listen_paused else R.string.listen_on),
                        if (on) R.drawable.ic_record else R.drawable.ic_pause, WearColors.SurfaceRaised, WearColors.OnSurface, if (on) WearColors.RecordRed else WearColors.OnSurfaceDim, stringResource(R.string.listen_stop), actions.onListenStop,
                    )
                }
            }
            if (status.isNotEmpty()) Text(
                status, color = statusColor, style = MaterialTheme.typography.labelSmall, textAlign = TextAlign.Center, maxLines = 2, overflow = TextOverflow.Ellipsis,
                onTextLayout = { statusHeight = it.size.height },
                modifier = Modifier.align(Alignment.BottomCenter).padding(bottom = statusBottom.dp).widthIn(max = (w * 0.76f).dp),
            )
            if (counting) {
                Row(
                    modifier = Modifier.align(Alignment.Center).offset(y = (r * 0.22f).dp).height(48.dp).clip(CircleShape).background(WearColors.OfflineAmber).clickable(onClick = actions.onUndo).padding(horizontal = 18.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Icon(painterResource(R.drawable.ic_undo), contentDescription = null, tint = WearColors.OnPrimary, modifier = Modifier.size(18.dp))
                    Spacer(Modifier.width(6.dp))
                    Text(stringResource(R.string.talk_undo), color = WearColors.OnPrimary, style = MaterialTheme.typography.labelLarge, fontWeight = FontWeight.Bold, maxLines = 1)
                }
            } else {
                val left = Modifier.align(Alignment.Center).offset((-x).dp, y.dp)
                val right = Modifier.align(Alignment.Center).offset(x.dp, y.dp)
                if (live == null) {
                    RoundIcon(R.drawable.ic_todos, stringResource(R.string.todos_count_label), button, actions.onTodos, left)
                    RoundIcon(R.drawable.ic_wave, stringResource(R.string.talk_start_again), button, actions.onAgain, right, WearColors.Primary, WearColors.OnPrimary)
                } else {
                    if (live.typing) RoundIcon(R.drawable.ic_keyboard, stringResource(R.string.talk_type), button, actions.onType, left)
                    RoundIcon(
                        if (live.muted) R.drawable.ic_mic_off else R.drawable.ic_mic, stringResource(if (live.muted) R.string.talk_unmute else R.string.talk_mute), button,
                        { actions.onMuteToggle(!live.muted) }, right, tint = if (live.muted) WearColors.OfflineAmber else WearColors.OnSurface,
                    )
                }
            }
            val place = Modifier.align(Alignment.BottomCenter).padding(bottom = (w * 0.02f).dp)
            var moods by remember { mutableStateOf(false) } // the same robot once Talk ended
            if (live != null && live.moods != moods) moods = live.moods
            if (moods) MoodRobot(TalkMood.of(live, talking, doing), moves = live != null && wordsVisible, place.size((w * 0.236f).dp, (w * 0.224f).dp))
            else TalkRobot(pose, moves = live != null && wordsVisible, place.size((w * 0.27f).dp, (w * 0.224f).dp))
        }
    }
}

/** The robot under the words: he sways a little while he talks or looks something up, and stands still while he listens. */
@Composable
internal fun TalkRobot(pose: TalkPose, moves: Boolean, modifier: Modifier) {
    val resolver = LocalContext.current.contentResolver
    val animated = remember { Settings.Global.getFloat(resolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) > 0f }
    var phase by remember { mutableFloatStateOf(0f) }
    if (moves && animated && pose.sways) {
        LaunchedEffect(pose) {
            val start = withInfiniteAnimationFrameMillis { it }
            var last = start
            while (true) withInfiniteAnimationFrameMillis { now -> // a frame clock: none comes while the screen is off
                if (now - last >= FRAME_MS) {
                    last = now
                    phase = ((now - start) % 1200L) / 1200f
                }
            }
        }
    }
    val swing = if (moves && animated && pose.sways) kotlin.math.sin(phase * 2f * Math.PI.toFloat()) else 0f
    Image(
        painterResource(pose.picture), contentDescription = null,
        modifier = modifier.graphicsLayer {
            transformOrigin = androidx.compose.ui.graphics.TransformOrigin(0.5f, 1f)
            rotationZ = if (pose == TalkPose.TALKS) swing * 2.5f else 0f
            scaleY = 1f + swing * 0.015f
        },
    )
}

private const val FRAME_MS = 66L // 15 a second is enough for a sway

/** End, with the clock: always there, away from the other two buttons, and at least 48 dp to touch. */
@Composable
private fun EndPill(live: LiveTalkUiState.Live, near: Boolean, onEnd: () -> Unit) {
    val end = stringResource(R.string.talk_end)
    val left = LiveTalkLogic.formatClock(LiveTalkLogic.remainingSecs(live.elapsedSecs, live.limitSecs))
    val words = stringResource(R.string.talk_time_left, left)
    val clock = when {
        !near -> LiveTalkLogic.formatClock(live.elapsedSecs)
        (end.length + words.length) * LocalDensity.current.fontScale > 20f -> left // long words don't fit up here: amber, and it counts down
        else -> words
    }
    Box(
        Modifier.clip(RoundedCornerShape(bottomStart = 24.dp, bottomEnd = 24.dp)).clickable(onClick = onEnd).height(48.dp).widthIn(min = 72.dp).semantics(mergeDescendants = true) { contentDescription = end },
        contentAlignment = Alignment.TopCenter,
    ) {
        Row(
            Modifier.padding(top = 7.dp, start = 4.dp, end = 4.dp).clip(CircleShape).background(if (near) Color(0xFF3A2B16) else Color(0xFF331A19)).padding(horizontal = 9.dp, vertical = 4.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Text(end, color = WearColors.RecordRed, style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.Bold, maxLines = 1)
            Spacer(Modifier.width(6.dp))
            Text(clock, color = if (near) WearColors.OfflineAmber else WearColors.OnSurface, style = MaterialTheme.typography.labelMedium, maxLines = 1)
        }
    }
}

/** A meeting recording or Listen all day goes on beside Talk: it is seen here too, and a tap stops it. */
@Composable
private fun RunningPill(text: String, icon: Int, container: Color, content: Color, iconTint: Color, stop: String, onStop: () -> Unit) {
    Row(
        Modifier.offset(y = (-14).dp).widthIn(max = (LocalConfiguration.current.screenWidthDp * 0.74f).dp).clip(CircleShape).background(container).clickable(onClick = onStop, onClickLabel = stop).height(30.dp).padding(horizontal = 9.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Icon(painterResource(icon), contentDescription = null, tint = iconTint, modifier = Modifier.size(12.dp))
        Spacer(Modifier.width(5.dp))
        FitText(text, color = content, style = MaterialTheme.typography.labelSmall.copy(fontSize = 13.sp), modifier = Modifier.weight(1f, fill = false))
        Spacer(Modifier.width(5.dp))
        Icon(painterResource(R.drawable.ic_stop), contentDescription = stop, tint = content, modifier = Modifier.size(14.dp))
    }
}

@Composable
private fun undoText(undo: TalkUndoState): String = undo.label.ifBlank {
    when (undo.kind) {
        TalkUndoKind.UNDO -> stringResource(R.string.talk_sending_in, undo.secondsLeft)
        TalkUndoKind.GOING -> stringResource(R.string.talk_sending)
        TalkUndoKind.SENT -> stringResource(R.string.talk_sent)
        TalkUndoKind.FAILED -> stringResource(R.string.talk_send_failed)
        TalkUndoKind.UNDONE -> stringResource(R.string.talk_undo_canceled)
    }
}

/** A fixed line for each kind of lookup: never what is looked for. */
@Composable
private fun stepText(doing: String): String = stringResource(
    when (doing) {
        "calendar" -> R.string.talk_step_calendar
        "messages" -> R.string.talk_step_messages
        "todos" -> R.string.talk_step_todos
        "ask" -> R.string.talk_step_ask
        else -> R.string.talk_step_look
    },
)

@Composable
internal fun Note(text: String) {
    Text(text, color = WearColors.OnSurfaceDim, style = MaterialTheme.typography.labelSmall, textAlign = TextAlign.Center, modifier = Modifier.fillMaxWidth().padding(vertical = 4.dp, horizontal = 8.dp))
}

@Composable
private fun OnPhone(onClick: () -> Unit) {
    Row(Modifier.clip(CircleShape).clickable(onClick = onClick).heightIn(min = 34.dp).padding(horizontal = 11.dp), verticalAlignment = Alignment.CenterVertically) {
        FitText(stringResource(R.string.talk_on_phone), color = WearColors.Primary, style = MaterialTheme.typography.labelMedium, modifier = Modifier.weight(1f, fill = false))
        Spacer(Modifier.width(5.dp))
        Text("\u203A", color = WearColors.Primary, style = MaterialTheme.typography.titleSmall)
    }
}

@Composable
private fun TalkRow(line: TalkLine, w: Int) {
    when (line) {
        is TalkLine.Said -> Row(Modifier.fillMaxWidth(), horizontalArrangement = if (line.mine) Arrangement.End else Arrangement.Start) {
            Row(
                Modifier.widthIn(max = (w * 0.74f).dp)
                    .clip(RoundedCornerShape(15.dp))
                    .background(if (line.mine) Color(0xFF3B4831) else WearColors.Surface)
                    .padding(horizontal = 11.dp, vertical = 7.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                if (line.typed) {
                    Icon(painterResource(R.drawable.ic_keyboard), contentDescription = stringResource(R.string.talk_typed), tint = WearColors.Primary, modifier = Modifier.size(13.dp))
                    Spacer(Modifier.width(5.dp))
                }
                Text(line.text, color = WearColors.OnSurface, fontSize = 14.sp, lineHeight = 18.sp)
            }
        }
        is TalkLine.Did -> didText(line)?.let { (icon, text) ->
            Row(Modifier.fillMaxWidth().padding(vertical = 1.dp), horizontalArrangement = Arrangement.Center, verticalAlignment = Alignment.CenterVertically) {
                Icon(painterResource(icon), contentDescription = null, tint = WearColors.Primary, modifier = Modifier.size(14.dp))
                Spacer(Modifier.width(5.dp))
                Text(text, color = WearColors.OnSurfaceDim, style = MaterialTheme.typography.labelSmall, maxLines = 2, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f, fill = false))
            }
        }
    }
}

/** What Talk did, in the watch's language; null for one this app doesn't know yet. */
@Composable
private fun didText(line: TalkLine.Did): Pair<Int, String>? = when (line.did) {
    "about" -> R.drawable.ic_todos to line.detail
    "read" -> R.drawable.ic_wave to stringResource(R.string.talk_did_read)
    "read_step" -> R.drawable.ic_wave to stringResource(R.string.talk_did_read_step)
    "draft" -> R.drawable.ic_check to (if (line.detail.isEmpty()) stringResource(R.string.talk_did_draft) else stringResource(R.string.talk_did_draft_to, line.detail))
    "mark_done" -> R.drawable.ic_check to stringResource(R.string.action_done)
    "dismiss" -> R.drawable.ic_check to stringResource(R.string.talk_did_dismiss)
    "snooze" -> R.drawable.ic_snooze to (backAt(line.until)?.let { stringResource(R.string.talk_did_snooze_until, it) } ?: stringResource(R.string.action_snoozed))
    "rename" -> R.drawable.ic_check to stringResource(R.string.talk_did_rename)
    "reopen", "unsnooze", "not_done" -> R.drawable.ic_undo to stringResource(R.string.talk_did_back)
    "do_it", "try_again" -> R.drawable.ic_check to stringResource(R.string.talk_did_started)
    "added" -> R.drawable.ic_add to (if (line.detail.isEmpty()) stringResource(R.string.add_added) else stringResource(R.string.talk_did_added, line.detail))
    "sent", "failed", "undone" -> R.drawable.ic_check to line.detail.ifEmpty { stringResource(if (line.did == "sent") R.string.talk_sent else if (line.did == "failed") R.string.talk_send_failed else R.string.talk_undo_canceled) }
    else -> null
}

/** "Thu 9:00 AM" in the watch's language and clock; null when the time can't be read. */
@Composable
private fun backAt(iso: String): String? {
    val context = LocalContext.current
    val locale = LocalConfiguration.current.locales[0]
    val at = remember(iso) { runCatching { java.time.OffsetDateTime.parse(iso).toInstant() }.getOrNull() } ?: return null
    val skeleton = if (android.text.format.DateFormat.is24HourFormat(context)) "EEEHm" else "EEEhma"
    return java.time.format.DateTimeFormatter.ofPattern(android.text.format.DateFormat.getBestDateTimePattern(locale, skeleton), locale)
        .format(at.atZone(java.time.ZoneId.systemDefault()))
}

/**
 * Whether someone looking at the watch may read the words: the screen is really on (not always-on), the app is in front,
 * the watch isn't locked, and it is on the wrist (a watch without that sensor: always).
 */
@Composable
internal fun rememberWordsVisible(): Boolean {
    val context = LocalContext.current
    val owner = LocalLifecycleOwner.current
    var visible by remember { mutableStateOf(false) }
    DisposableEffect(owner) {
        val displays = context.getSystemService(DisplayManager::class.java)
        val keyguard = context.getSystemService(KeyguardManager::class.java)
        val sensors = context.getSystemService(Context.SENSOR_SERVICE) as? SensorManager
        var worn = true
        fun look() {
            visible = owner.lifecycle.currentState.isAtLeast(Lifecycle.State.RESUMED) && worn &&
                displays?.getDisplay(Display.DEFAULT_DISPLAY)?.state == Display.STATE_ON && keyguard?.isKeyguardLocked != true
        }
        val life = LifecycleEventObserver { _, _ -> look() }
        val screen = object : DisplayManager.DisplayListener {
            override fun onDisplayAdded(id: Int) = Unit
            override fun onDisplayRemoved(id: Int) = Unit
            override fun onDisplayChanged(id: Int) = look()
        }
        val body = object : SensorEventListener {
            override fun onSensorChanged(event: SensorEvent) {
                worn = event.values.firstOrNull() != 0f
                look()
            }

            override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) = Unit
        }
        owner.lifecycle.addObserver(life)
        displays?.registerDisplayListener(screen, null)
        sensors?.getDefaultSensor(Sensor.TYPE_LOW_LATENCY_OFFBODY_DETECT)?.let { runCatching { sensors.registerListener(body, it, SensorManager.SENSOR_DELAY_NORMAL) } }
        look()
        onDispose {
            owner.lifecycle.removeObserver(life)
            displays?.unregisterDisplayListener(screen)
            sensors?.unregisterListener(body)
        }
    }
    return visible
}
