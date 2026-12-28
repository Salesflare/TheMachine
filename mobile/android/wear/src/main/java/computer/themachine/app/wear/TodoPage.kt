package computer.themachine.app.wear

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.scrollBy
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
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
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import androidx.wear.compose.foundation.requestFocusOnHierarchyActive
import androidx.wear.compose.foundation.rotary.RotaryScrollableDefaults
import androidx.wear.compose.foundation.rotary.rotaryScrollable
import androidx.wear.compose.material3.Button
import androidx.wear.compose.material3.ButtonDefaults
import androidx.wear.compose.material3.FilledTonalButton
import androidx.wear.compose.material3.MaterialTheme
import androidx.wear.compose.material3.ScreenScaffold
import androidx.wear.compose.material3.ScrollIndicator
import androidx.wear.compose.material3.Text
import computer.themachine.app.wear.TodoLink.key
import kotlinx.coroutines.delay

/** What a to-do's page can ask for. */
class TodoActions(
    val onDo: (String) -> Unit = {},
    val onDraft: (TodoDraft) -> Unit = {},
    val onRead: () -> Unit = {},
    val onChat: () -> Unit = {},
    val onSnoozeTimes: (() -> Unit)? = null,
    val onReject: () -> Unit = {},
    val onOnPhone: () -> Unit = {},
    val onUndo: () -> Unit = {},
)

/**
 * A to-do: what it is about, the first button the phone has too (Do it, Write reply, Review and send, Answer: the
 * Machine's own words), Talk, its chat, and the rest small. [open] fills it in; until it came, and with an older
 * Machine or phone app, it shows what the list knows: its next step, Talk, Mark done and Snooze.
 */
@Composable
fun TodoDetailScreen(
    todo: WatchTodo,
    phoneConnected: Boolean,
    onMarkDone: (WatchTodo) -> Unit,
    onSnooze: (WatchTodo) -> Unit,
    onTalkClick: ((WatchTodo) -> Unit)? = null,
    open: TodoOpen = TodoOpen(old = true),
    actions: TodoActions = TodoActions(),
    wordsVisible: Boolean = true,
    nowMs: () -> Long = { android.os.SystemClock.elapsedRealtime() },
) {
    val detail = open.detail
    val busy = open.pressed.isNotEmpty()
    val starting = open.pressed == "do" || open.pressed == "retry"
    val working = starting || detail?.lead == TodoLead.WORKING || detail == null && todo.look != null
    // without the phone nobody knows whether he still works on it
    val look = if (!phoneConnected || !working) null else (detail?.look.orEmpty().ifEmpty { if (detail == null) todo.look.orEmpty() else "think" })
    val step = detail?.step.orEmpty().ifEmpty { if (detail == null) todo.step else "" }
    val sending = sendingState(open, nowMs)
    val why = whyText(open.why)
    val adds = look != null && detail?.add.orEmpty().isNotEmpty() // goes into the work that is going on
    val waiting = detail == null && !open.old && open.why.isEmpty() && phoneConnected && todo.lead.isEmpty() && look == null
    WearListScreen {
        if (look != null) item { RobotAtWork(look, step.ifEmpty { stringResource(R.string.robot_preparing) }, small = adds) }
        item {
            Column(Modifier.fillMaxWidth().roundSafeText().padding(vertical = 4.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                Text(detail?.title?.ifEmpty { null } ?: todo.title, color = WearColors.OnSurface, style = MaterialTheme.typography.titleMedium, textAlign = TextAlign.Center)
                val said = detail?.question.orEmpty().ifEmpty { detail?.about.orEmpty() }.ifEmpty { todo.summary }.takeIf { it != todo.title }.orEmpty()
                if (look == null && said.isNotEmpty() && wordsVisible) {
                    Spacer(Modifier.height(4.dp))
                    // The start of it; a tap opens all of it with the chat. Without that page, all there is stands here.
                    val opens = !open.old && open.id.isNotEmpty()
                    if (opens) TextWithMore(said.replace(Regex("\\s+"), " "), actions.onRead)
                    else Text(said, color = WearColors.OnSurfaceDim, style = MaterialTheme.typography.bodySmall, textAlign = TextAlign.Center)
                }
                dueText(detail?.due.orEmpty().ifEmpty { todo.due.orEmpty() })?.let {
                    Spacer(Modifier.height(4.dp))
                    Text(it, color = WearColors.Primary, style = MaterialTheme.typography.labelSmall)
                }
            }
        }
        if (sending != null) item { SendingRow(sending, actions.onUndo) }
        why?.let { item { StatusChip(it, WearColors.OfflineAmber, R.drawable.ic_phone_off) } }
        val lead = detail?.lead
        var led = true
        when {
            adds -> item { LeadButton(detail?.add.orEmpty(), R.drawable.ic_mic, !busy, actions.onChat) }
            look != null || sending?.over == false -> led = false
            waiting -> item { LeadButton("\u2026", null, false) {} }
            detail == null && todo.lead.isNotEmpty() && phoneConnected && !open.old -> item { LeadButton(todo.lead, if (todo.writes) R.drawable.ic_pencil else R.drawable.ic_start, !busy) { actions.onDo("do") } }
            lead == TodoLead.DO -> item { LeadButton(detail.leadLabel, if (detail.writes) R.drawable.ic_pencil else R.drawable.ic_start, !busy) { actions.onDo("do") } }
            lead == TodoLead.RETRY -> item { LeadButton(detail.leadLabel, R.drawable.ic_undo, !busy) { actions.onDo("retry") } }
            lead == TodoLead.ANSWER -> item { LeadButton(detail.leadLabel, R.drawable.ic_mic, !busy, actions.onChat) }
            lead == TodoLead.DRAFT -> for (draft in detail.drafts) item {
                LeadButton(if (detail.drafts.size == 1) detail.leadLabel else draft.label, R.drawable.ic_send, !busy) { actions.onDraft(draft) }
            }
            lead == TodoLead.PHONE -> item { LeadButton(stringResource(R.string.todo_open_phone), null, true, actions.onOnPhone) }
            lead == TodoLead.DONE -> item { LeadButton(stringResource(R.string.action_mark_done), R.drawable.ic_check, !busy) { onMarkDone(todo) } }
            else -> led = false
        }
        if (onTalkClick != null && lead != TodoLead.CLOSED) item {
            if (led) SideButton(stringResource(R.string.talk_button), R.drawable.ic_wave, true) { onTalkClick(todo) }
            else LeadButton(stringResource(R.string.talk_button), R.drawable.ic_wave, true) { onTalkClick(todo) }
        }
        if (!phoneConnected) item { StatusChip(stringResource(R.string.phone_not_connected), WearColors.OfflineAmber, R.drawable.ic_phone_off) }
        if (!open.old && open.id.isNotEmpty() && phoneConnected && !adds) item { SideButton(stringResource(R.string.todo_chat), R.drawable.ic_keyboard, true, actions.onChat) }
        if (lead != TodoLead.DONE && (detail == null || detail.done)) item { SideButton(stringResource(R.string.action_mark_done), R.drawable.ic_check, !busy) { onMarkDone(todo) } }
        if (detail == null || detail.snooze.isNotEmpty()) item {
            SideButton(stringResource(R.string.action_snooze), R.drawable.ic_snooze, !busy) { if (detail != null && phoneConnected && actions.onSnoozeTimes != null) actions.onSnoozeTimes.invoke() else onSnooze(todo) }
        }
        if (detail != null && detail.reject.isNotEmpty() && phoneConnected) item { SideButton(stringResource(R.string.action_not_needed), null, !busy, actions.onReject) }
        if (detail != null && lead != TodoLead.PHONE && phoneConnected) item { SideButton(stringResource(R.string.todo_open_phone), null, true, actions.onOnPhone) }
        if (open.old && phoneConnected && open.id.isNotEmpty()) item { Note(stringResource(R.string.todo_old_machine)) }
    }
}

/** The first two lines and a green More where they stop: a tap on any of it opens the whole text with the chat. */
@Composable
private fun TextWithMore(text: String, onRead: () -> Unit) {
    val more = "\u2026 " + stringResource(R.string.todo_more)
    val config = LocalConfiguration.current
    var cut by remember(text, more, config.screenWidthDp, config.fontScale) { mutableStateOf(text.length) }
    Text(
        buildAnnotatedString {
            val shown = text.take(cut)
            append((if (cut < text.length && !text[cut].isWhitespace()) shown.substringBeforeLast(' ') else shown).trimEnd()) // whole words
            if (cut < text.length) withStyle(SpanStyle(color = WearColors.Primary, fontWeight = FontWeight.SemiBold)) { append(more) }
        },
        color = WearColors.OnSurfaceDim, style = MaterialTheme.typography.bodySmall, textAlign = TextAlign.Center, maxLines = 2, overflow = TextOverflow.Clip,
        onTextLayout = { if (it.hasVisualOverflow && cut > 0) cut = (minOf(cut, it.getLineEnd(it.lineCount - 1, true)) - if (cut == text.length) more.length else 2).coerceAtLeast(0) },
        modifier = Modifier.clickable(onClick = onRead, onClickLabel = stringResource(R.string.todo_read_all)),
    )
}

@Composable
private fun LeadButton(text: String, icon: Int?, enabled: Boolean, onClick: () -> Unit) = Button(
    onClick = onClick, enabled = enabled, modifier = Modifier.fillMaxWidth(),
    colors = ButtonDefaults.buttonColors(containerColor = WearColors.Primary, contentColor = WearColors.OnPrimary),
    label = { ActionLabel(text, fontWeight = FontWeight.SemiBold, icon = icon) },
)

@Composable
private fun SideButton(text: String, icon: Int?, enabled: Boolean, onClick: () -> Unit) = FilledTonalButton(
    onClick = onClick, enabled = enabled, modifier = Modifier.fillMaxWidth(),
    label = { ActionLabel(text, icon = icon, tint = WearColors.Primary) },
)

/** Why the last press or look got nowhere, in the watch's language; what the Machine said itself is already in its owner's. */
@Composable
internal fun whyText(why: String): String? = when (why) {
    "" -> null
    TodoLink.WHY_REACH -> stringResource(R.string.todo_no_reach)
    TodoLink.WHY_AWAY -> stringResource(R.string.phone_not_connected)
    TodoLink.WHY_SIGN_IN, "dropped" -> stringResource(R.string.sign_in_on_phone)
    TodoLink.WHY_CHANGED -> stringResource(R.string.draft_changed)
    TodoLink.SENT_UNSURE -> stringResource(R.string.draft_unsure)
    else -> why
}

/** [over]: it settled, so the page's buttons are back. */
internal data class Sending(val text: Int, val secondsLeft: Int, val color: Color, val over: Boolean, val why: String = "")

@Composable
internal fun sendingState(open: TodoOpen, nowMs: () -> Long): Sending? {
    val send = open.send
    var now by remember { mutableLongStateOf(nowMs()) }
    val until = send?.undoUntilMs ?: 0L
    if (until > now) LaunchedEffect(until) {
        while (now < until) {
            delay(250L)
            now = nowMs()
        }
    }
    return when {
        open.pressed == "send" -> Sending(R.string.talk_sending, 0, WearColors.Primary, false)
        send?.undone == true -> Sending(R.string.talk_undo_canceled, 0, WearColors.OnSurfaceDim, true)
        until > now -> Sending(R.string.talk_sending_in, ((until - now + 999) / 1000).toInt(), WearColors.OfflineAmber, false)
        open.detail?.sending == "waiting" || open.detail?.sending == "sending" -> Sending(R.string.talk_sending, 0, WearColors.Primary, false)
        open.detail?.sending == "sent" -> Sending(R.string.talk_sent, 0, WearColors.Primary, true)
        open.detail?.sending in setOf("failed", "blocked") -> Sending(R.string.talk_send_failed, 0, WearColors.RecordRed, true, open.detail?.sendingWhy.orEmpty())
        open.detail?.sending == "unsure" -> Sending(R.string.draft_unsure, 0, WearColors.OfflineAmber, true)
        until > 0L -> Sending(R.string.talk_sending, 0, WearColors.Primary, false)
        else -> null
    }
}

@Composable
private fun SendingRow(sending: Sending, onUndo: () -> Unit) {
    Column(Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
        Text(
            if (sending.secondsLeft > 0) stringResource(sending.text, sending.secondsLeft) else stringResource(sending.text),
            color = sending.color, style = MaterialTheme.typography.labelLarge, textAlign = TextAlign.Center, modifier = Modifier.padding(vertical = 6.dp),
        )
        if (sending.why.isNotEmpty()) Text(sending.why, color = WearColors.OnSurfaceDim, style = MaterialTheme.typography.bodySmall, textAlign = TextAlign.Center, modifier = Modifier.padding(bottom = 4.dp))
        if (sending.secondsLeft > 0) Button(
            onClick = onUndo, modifier = Modifier.fillMaxWidth(),
            colors = ButtonDefaults.buttonColors(containerColor = WearColors.OfflineAmber, contentColor = WearColors.OnPrimary),
            label = { ActionLabel(stringResource(R.string.talk_undo), fontWeight = FontWeight.Bold, icon = R.drawable.ic_undo) },
        )
    }
}

/** The usual times, with the words the Machine gives them. */
@Composable
fun SnoozeScreen(times: List<Pair<String, String>>, onPick: (String) -> Unit) {
    WearListScreen {
        item { Text(stringResource(R.string.action_snooze), color = WearColors.OnSurface, style = MaterialTheme.typography.titleMedium) }
        for ((option, label) in times) item { SideButton(label, R.drawable.ic_snooze, true) { onPick(option) } }
    }
}

/**
 * A draft whole, then Send under it. Send works only once the first and the last line were on the screen for a moment
 * and the Machine noted that ([TodoOpen.read]); a draft too long to read here opens on the phone.
 */
@Composable
fun DraftScreen(draft: TodoDraft, open: TodoOpen, wordsVisible: Boolean, onSeen: () -> Unit, onSend: () -> Unit, onOnPhone: () -> Unit) {
    val list = rememberLazyListState()
    val w = LocalConfiguration.current.screenWidthDp
    val gate = remember(draft.key) { ReadGate() }
    val read = draft.key in open.read
    val why = whyText(open.why)
    val seen by rememberUpdatedState(onSeen)
    if (!draft.long && !read && wordsVisible) LaunchedEffect(draft.key) {
        while (true) {
            delay(250L)
            val shown = list.layoutInfo
            val inView = shown.visibleItemsInfo.filter { it.offset + it.size > shown.viewportStartOffset && it.offset < shown.viewportEndOffset }.map { it.key }
            if (gate.look("top" in inView, "end" in inView, 250L)) {
                seen()
                delay(3_000L) // asked again when that got no answer
            }
        }
    }
    val focus = remember { FocusRequester() }
    ScreenScaffold(
        scrollState = list,
        scrollIndicator = { if (list.canScrollForward || list.canScrollBackward) ScrollIndicator(list, modifier = Modifier.align(Alignment.CenterEnd)) },
        modifier = Modifier.fillMaxSize().background(WearColors.Background),
    ) {
        LazyColumn(
            state = list,
            modifier = Modifier.fillMaxSize().padding(top = (w * 0.13f).dp).requestFocusOnHierarchyActive().rotaryScrollable(RotaryScrollableDefaults.behavior(list), focus),
            contentPadding = PaddingValues(top = (w * 0.07f).dp, bottom = (w * 0.24f).dp, start = (w * 0.1f).dp, end = (w * 0.1f).dp),
            verticalArrangement = Arrangement.spacedBy(3.dp),
        ) {
            if (!wordsVisible) return@LazyColumn
            item(key = "top") {
                if (draft.to.isNotEmpty()) Who(stringResource(R.string.draft_to), draft.to.joinToString(", ") + if (draft.via.isEmpty()) "" else " \u00B7 " + draft.via) else Who("", draft.via.ifEmpty { draft.label })
            }
            if (draft.cc.isNotEmpty()) item(key = "cc") { Who("Cc", draft.cc.joinToString(", ")) }
            if (draft.bcc.isNotEmpty()) item(key = "bcc") { Who("Bcc", draft.bcc.joinToString(", ")) }
            if (draft.subject.isNotEmpty()) item(key = "subject") { Text(draft.subject, color = WearColors.OnSurface, fontSize = 15.sp, lineHeight = 19.sp, fontWeight = FontWeight.SemiBold, modifier = Modifier.padding(top = 4.dp)) }
            if (draft.long) item(key = "long") { Note(stringResource(R.string.draft_too_long)) } else {
                // A paragraph each, so only what is on the screen is drawn
                val parts = draft.text.split("\n")
                items(parts.size, key = { "p$it" }) { if (parts[it].isBlank()) Spacer(Modifier.height(6.dp)) else Text(parts[it], color = WearColors.OnSurface, fontSize = 15.sp, lineHeight = 20.sp) }
            }
            for (x in draft.files) item(key = "f$x") { Who(stringResource(R.string.draft_file), x) }
            for (x in draft.also) item(key = "a$x") { Text(x, color = WearColors.OnSurfaceDim, style = MaterialTheme.typography.bodySmall) }
            item(key = "end") { Spacer(Modifier.fillMaxWidth().height(4.dp)) }
            why?.let { item(key = "why") { Text(it, color = WearColors.OfflineAmber, style = MaterialTheme.typography.labelSmall, textAlign = TextAlign.Center, modifier = Modifier.fillMaxWidth().padding(bottom = 4.dp)) } }
            item(key = "send") {
                if (draft.long) LeadButton(stringResource(R.string.todo_open_phone), null, true, onOnPhone)
                else LeadButton(stringResource(R.string.draft_send), R.drawable.ic_send, read && open.pressed.isEmpty(), onSend)
            }
        }
        UnderClock(w)
    }
}

/** The words go away under the clock instead of being cut. */
@Composable
private fun BoxScope.UnderClock(w: Int) = Box(
    Modifier.align(Alignment.TopCenter).padding(top = (w * 0.13f).dp).fillMaxWidth().height((w * 0.05f).dp).background(Brush.verticalGradient(listOf(Color.Black, Color.Transparent))),
)

@Composable
private fun Who(label: String, names: String) {
    Text(if (label.isEmpty()) names else "$label: $names", color = WearColors.OnSurfaceDim, style = MaterialTheme.typography.bodySmall)
}

/** The words being said now: null when nobody listens. */
data class Hearing(val words: String = "", val level: Float = 0f)

/**
 * Everything about a to-do, in the look of Talk: what it is about, the messages it came from, what was said and done,
 * and its answers. The microphone and the keyboard say something in that same chat; the answer comes back as text.
 */
@Composable
fun TodoChatScreen(
    title: String, open: TodoOpen, hearing: Hearing?, wordsVisible: Boolean, fromTop: Boolean,
    onVoice: () -> Unit, onType: () -> Unit, onDraft: (TodoDraft) -> Unit,
) {
    val w = LocalConfiguration.current.screenWidthDp
    val button = roundIconSize()
    val chat = open.chat
    val detail = open.detail
    val working = open.pressed == "say" || chat?.active == true
    val why = whyText(open.why)
    val status = when {
        why != null -> why
        hearing != null -> stringResource(R.string.add_listening)
        working -> chat?.step.orEmpty().ifEmpty { stringResource(R.string.robot_preparing) }
        else -> ""
    }
    val r = w / 2f
    val far = r - button / 2f - 4f
    val y = far * 0.66f
    val x = far * 0.75f
    val foot = if (status.isEmpty()) (w * 0.35f).dp else (r - y + button / 2f + 20f).dp
    val list = rememberLazyListState()
    val lines = chat?.lines.orEmpty()
    val drafts = detail?.drafts.orEmpty().takeIf { !working }.orEmpty()
    val about = detail?.about.orEmpty()
    // Newest at the bottom; opened by a tap on its text, it starts there instead
    var placed by remember { mutableStateOf(!fromTop) }
    LaunchedEffect(lines.size, chat?.live, open.said, hearing?.words, drafts.size, detail == null) {
        if (!placed) {
            if (detail != null) {
                list.scrollToItem(lines.size + 9) // past the last: it stops at its first line
                list.scrollBy(100_000f)
                placed = true
            }
        } else if (list.firstVisibleItemIndex <= 2 && !fromTop || hearing != null || open.said.isNotEmpty()) list.scrollToItem(0)
    }
    val focus = remember { FocusRequester() }
    ScreenScaffold(
        scrollState = list,
        scrollIndicator = { if (list.canScrollForward || list.canScrollBackward) ScrollIndicator(list, modifier = Modifier.align(Alignment.CenterEnd), reverseDirection = true) },
        modifier = Modifier.fillMaxSize().background(WearColors.Background),
    ) {
        Box(Modifier.fillMaxSize()) {
            LazyColumn(
                state = list, reverseLayout = true,
                modifier = Modifier.fillMaxSize().requestFocusOnHierarchyActive().rotaryScrollable(RotaryScrollableDefaults.behavior(list), focus, reverseDirection = true)
                    .padding(top = (w * 0.13f).dp, bottom = foot),
                contentPadding = PaddingValues(top = (w * 0.06f).dp, bottom = 6.dp, start = (w * 0.1f).dp, end = (w * 0.1f).dp),
                verticalArrangement = Arrangement.spacedBy(5.dp, Alignment.Bottom),
            ) {
                if (!wordsVisible) return@LazyColumn
                if (hearing != null) item(key = "hearing") { Bubble(hearing.words.ifEmpty { "\u2026" }, true, w) }
                else for (d in drafts.asReversed()) item(key = "d" + d.key) {
                    LeadButton(if (drafts.size == 1) detail?.leadLabel.orEmpty().ifEmpty { d.label } else d.label, R.drawable.ic_send, open.pressed.isEmpty()) { onDraft(d) }
                }
                if (open.said.isNotEmpty()) item(key = "said") { Bubble(open.said, true, w) }
                if (!chat?.live.isNullOrEmpty()) item(key = "live") { Bubble(chat?.live.orEmpty(), false, w) }
                items(lines.size, key = { lines.size - 1 - it }) { ChatRow(lines[lines.size - 1 - it], w) }
                if (chat?.unavailable == true) item(key = "none") { Note(stringResource(R.string.todo_no_reach)) }
                item(key = "about") {
                    Column(Modifier.fillMaxWidth().padding(bottom = 6.dp)) {
                        Text(title, color = WearColors.OnSurface, style = MaterialTheme.typography.titleSmall, textAlign = TextAlign.Center, modifier = Modifier.fillMaxWidth().padding(horizontal = (w * 0.06f).dp))
                        if (about.isNotEmpty()) Text(about, color = WearColors.OnSurface, fontSize = 14.sp, lineHeight = 19.sp, modifier = Modifier.padding(top = 6.dp))
                        if (chat?.more == true) Note(stringResource(R.string.todo_more_phone))
                    }
                }
            }
            UnderClock(w)
            if (status.isNotEmpty()) FitText(
                status, color = if (why != null) WearColors.OfflineAmber else WearColors.Primary, style = MaterialTheme.typography.labelSmall, textAlign = TextAlign.Center,
                modifier = Modifier.align(Alignment.BottomCenter).padding(bottom = (r - y + button / 2f + 2f).dp).widthIn(max = (w * 0.76f).dp),
            )
            RoundIcon(R.drawable.ic_keyboard, stringResource(R.string.talk_type), button, onType, Modifier.align(Alignment.Center).offset((-x).dp, y.dp))
            RoundIcon(
                if (hearing != null) R.drawable.ic_stop else R.drawable.ic_mic, stringResource(if (hearing != null) R.string.todo_voice_stop else R.string.todo_voice), button, onVoice,
                Modifier.align(Alignment.Center).offset(x.dp, y.dp), WearColors.Primary, WearColors.OnPrimary,
            )
            TalkRobot(if (working) TalkPose.LOOKS_UP else TalkPose.LISTENS, wordsVisible, Modifier.align(Alignment.BottomCenter).padding(bottom = (w * 0.02f).dp).size((w * 0.27f).dp, (w * 0.224f).dp))
        }
    }
}

@Composable
private fun Bubble(text: String, mine: Boolean, w: Int, from: String = "") {
    Row(Modifier.fillMaxWidth(), horizontalArrangement = if (mine) Arrangement.End else Arrangement.Start) {
        Column(Modifier.widthIn(max = (w * 0.76f).dp).clip(RoundedCornerShape(15.dp)).background(if (mine) Color(0xFF3B4831) else WearColors.Surface).padding(horizontal = 11.dp, vertical = 7.dp)) {
            if (from.isNotEmpty()) Text(from, color = WearColors.Primary, style = MaterialTheme.typography.labelSmall, maxLines = 1, overflow = TextOverflow.Ellipsis)
            Text(text, color = WearColors.OnSurface, fontSize = 14.sp, lineHeight = 18.sp)
        }
    }
}

@Composable
private fun ChatRow(line: TodoLine, w: Int) {
    if (line.kind == "event" || line.kind == "steps") {
        Text(line.text, color = WearColors.OnSurfaceDim, style = MaterialTheme.typography.labelSmall, textAlign = TextAlign.Center, modifier = Modifier.fillMaxWidth().heightIn(min = 16.dp).padding(horizontal = 6.dp))
    } else Bubble(line.text, line.mine, w, if (line.mine) "" else line.from)
}

/**
 * Asks for the to-do while its page is on the screen: at once, then every few seconds while The Machine works on it or a
 * send is going out, else now and then. Nothing is asked while the screen is off or another app is in front.
 */
@Composable
internal fun FollowTodo(todoId: String, withChat: Boolean) {
    val context = LocalContext.current
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(todoId, withChat, owner) {
        TodoLink.open(todoId)
        owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            var since = Long.MAX_VALUE / 2
            while (true) {
                TodoLink.expire()
                val now = TodoLink.open.value
                if (now.old) return@repeatOnLifecycle
                val moving = now.detail == null || now.detail.lead == TodoLead.WORKING || now.chat?.active == true || now.pressed.isNotEmpty() ||
                    now.send?.let { !it.undone && now.detail.sending != "sent" } == true || withChat && now.chat == null
                if (since >= if (moving) MOVING_MS else STILL_MS) {
                    since = 0L
                    TodoLink.look(context)
                    if (withChat) TodoLink.lookChat(context)
                }
                delay(TICK_MS)
                since += TICK_MS
            }
        }
    }
}

private const val TICK_MS = 500L
private const val MOVING_MS = 3_000L
private const val STILL_MS = 30_000L
