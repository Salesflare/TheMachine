package computer.themachine.app.wear

import java.util.Locale

/**
 * Pure Kotlin state machine for full Talk live mode on the Wear OS watch:
 * - Sidebar Talk (30-minute limit, last-minute countdown) and per-to-do Talk (10-minute limit, last-minute countdown).
 * - Current to-do title, Mute, End, spoken confirmation prompt, and Undo countdown / outbox settlement states.
 * - Strict battery & privacy invariant: [LiveTalkLogic.shouldCaptureMic] is true ONLY while Live and unmuted.
 * - Zero Android dependencies so JVM unit tests exercise every state transition directly.
 */
enum class TalkUndoKind {
    UNDO,
    GOING,
    SENT,
    FAILED,
    UNDONE,
}

data class TalkUndoState(
    val kind: TalkUndoKind,
    val label: String,
    val secondsLeft: Int = 0,
    val recipient: String = "",
    val count: Int = 0,
)

sealed class LiveTalkUiState {
    data object Idle : LiveTalkUiState()

    data class PhoneNotConnected(
        val main: Boolean = true,
        val todoId: String = "",
        val todoTitle: String = "",
    ) : LiveTalkUiState()

    data class Connecting(
        val main: Boolean = true,
        val todoId: String = "",
        val todoTitle: String = "",
    ) : LiveTalkUiState()

    data class Live(
        val main: Boolean,
        val muted: Boolean = false,
        val todoId: String = "",
        val todoTitle: String = "",
        val elapsedSecs: Int = 0,
        val limitSecs: Int = WatchTalkProtocol.MAIN_LIMIT_SECONDS,
        val warnSecs: Int = WatchTalkProtocol.MAIN_WARN_SECONDS,
        val askingConfirm: Boolean = false,
        val perUse: Boolean = false,
        val undo: TalkUndoState? = null,
        val startedElapsedMs: Long = 0L,
        val audioOutputBluetooth: Boolean = false,
        /** The channel to the phone dropped, or the voice's service ended the call: the same Talk is on its way back. */
        val reconnecting: Boolean = false,
        /** The Machine takes typed words. */
        val typing: Boolean = false,
        /** The Machine has the robot's moods on (robot_moods), and the owner is speaking. */
        val moods: Boolean = false,
        val heard: Boolean = false,
    ) : LiveTalkUiState()

    data class Ended(
        val main: Boolean,
        val reason: String, // "goodbye", "limit", "user"
        val message: String = "",
        val todoId: String = "",
        val todoTitle: String = "",
    ) : LiveTalkUiState()

    data class Error(
        val message: String,
        val main: Boolean = true,
        val todoId: String = "",
        val todoTitle: String = "",
        val needsMicPermission: Boolean = false,
        /** Talk is open on another device (a computer): the owner may end it there and start here. */
        val openElsewhere: Boolean = false,
    ) : LiveTalkUiState()
}

data class PhoneTalkStateUpdate(
    val state: String, // "connecting", "live", "error", "ended"
    /** With "connecting": the same Talk goes on in a new session by itself. */
    val again: Boolean = false,
    val main: Boolean = true,
    val muted: Boolean = false,
    val todoId: String = "",
    val todoTitle: String = "",
    val elapsedSecs: Int = 0,
    val limitSecs: Int = WatchTalkProtocol.MAIN_LIMIT_SECONDS,
    val warnSecs: Int = WatchTalkProtocol.MAIN_WARN_SECONDS,
    val askingConfirm: Boolean = false,
    val perUse: Boolean = false,
    val undo: TalkUndoState? = null,
    val typing: Boolean = false,
    val moods: Boolean = false,
    val heard: Boolean = false,
    val error: String = "",
    val reason: String = "",
    val message: String = "",
)

object LiveTalkLogic {
    /** Battery & privacy invariant: hardware mic is captured ONLY while Talk is Live, connected and not muted. */
    fun shouldCaptureMic(state: LiveTalkUiState): Boolean =
        state is LiveTalkUiState.Live && !state.muted && !state.reconnecting

    fun isActive(state: LiveTalkUiState): Boolean =
        state is LiveTalkUiState.Connecting || state is LiveTalkUiState.Live

    fun remainingSecs(elapsedSecs: Int, limitSecs: Int): Int =
        (limitSecs - elapsedSecs).coerceAtLeast(0)

    fun isLastMinute(elapsedSecs: Int, limitSecs: Int, warnSecs: Int): Boolean =
        limitSecs > 0 && elapsedSecs >= warnSecs

    fun formatClock(totalSeconds: Int): String {
        val safe = totalSeconds.coerceAtLeast(0)
        val mins = safe / 60
        val secs = safe % 60
        return "%d:%02d".format(Locale.US, mins, secs)
    }

    fun parseUndoKind(raw: String): TalkUndoKind? = when (raw.lowercase(Locale.US)) {
        "undo" -> TalkUndoKind.UNDO
        "going" -> TalkUndoKind.GOING
        "sent" -> TalkUndoKind.SENT
        "failed" -> TalkUndoKind.FAILED
        "undone" -> TalkUndoKind.UNDONE
        else -> null
    }

    fun reducePhoneState(
        current: LiveTalkUiState,
        update: PhoneTalkStateUpdate,
        nowElapsedMs: Long,
        bluetoothOut: Boolean = (current as? LiveTalkUiState.Live)?.audioOutputBluetooth ?: false,
    ): LiveTalkUiState {
        val prevTodoId = todoIdOf(current)
        val prevTodoTitle = todoTitleOf(current)
        val todoId = update.todoId.ifBlank { prevTodoId }
        val todoTitle = update.todoTitle.ifBlank { if (todoId == prevTodoId) prevTodoTitle else "" }

        return when (update.state) {
            // The same Talk in a new session: what is on the screen stays, and a question asked in the old one is gone
            "connecting" -> if (update.again && current is LiveTalkUiState.Live) current.copy(
                todoId = todoId, todoTitle = todoTitle, askingConfirm = false, undo = update.undo, heard = false, reconnecting = true,
            ) else LiveTalkUiState.Connecting(
                main = update.main,
                todoId = todoId,
                todoTitle = todoTitle,
            )
            "live" -> {
                val limit = if (update.limitSecs > 0) update.limitSecs else {
                    if (update.main) WatchTalkProtocol.MAIN_LIMIT_SECONDS else WatchTalkProtocol.TODO_LIMIT_SECONDS
                }
                val warn = if (update.warnSecs > 0) update.warnSecs else (limit - 60).coerceAtLeast(0)
                val started = (current as? LiveTalkUiState.Live)?.startedElapsedMs?.takeIf { it > 0L }
                    ?: (nowElapsedMs - update.elapsedSecs * 1000L).coerceAtLeast(0L)
                LiveTalkUiState.Live(
                    main = update.main,
                    muted = update.muted,
                    todoId = todoId,
                    todoTitle = todoTitle,
                    elapsedSecs = update.elapsedSecs.coerceIn(0, limit),
                    limitSecs = limit,
                    warnSecs = warn,
                    askingConfirm = update.askingConfirm,
                    perUse = update.perUse,
                    undo = update.undo,
                    startedElapsedMs = started,
                    audioOutputBluetooth = bluetoothOut,
                    typing = update.typing,
                    moods = update.moods,
                    heard = update.heard,
                )
            }
            "ended" -> LiveTalkUiState.Ended(
                main = update.main,
                reason = update.reason.ifBlank { "user" },
                message = update.message,
                todoId = todoId,
                todoTitle = todoTitle,
            )
            "error" -> LiveTalkUiState.Error(
                message = update.error.ifBlank { update.message },
                main = update.main,
                todoId = todoId,
                todoTitle = todoTitle,
            )
            else -> current
        }
    }

    fun reduceLocalMute(current: LiveTalkUiState, muted: Boolean): LiveTalkUiState =
        if (current is LiveTalkUiState.Live) current.copy(muted = muted) else current

    fun reduceLocalAudioRoute(current: LiveTalkUiState, bluetoothOut: Boolean): LiveTalkUiState =
        if (current is LiveTalkUiState.Live) current.copy(audioOutputBluetooth = bluetoothOut) else current

    fun reduceLocalUndoTap(current: LiveTalkUiState, canceledLabel: String): LiveTalkUiState {
        if (current !is LiveTalkUiState.Live) return current
        val u = current.undo ?: return current
        if (u.kind != TalkUndoKind.UNDO) return current
        return current.copy(undo = u.copy(kind = TalkUndoKind.UNDONE, label = canceledLabel, secondsLeft = 0))
    }

    /** The channel dropped while Live: the screen says Reconnecting… and the mic waits (no state otherwise). */
    fun reduceReconnecting(current: LiveTalkUiState): LiveTalkUiState =
        if (current is LiveTalkUiState.Live) current.copy(reconnecting = true) else current

    /** The phone says Talk is open on another device: "End it and start here", or Done. */
    fun reduceOpenElsewhere(current: LiveTalkUiState, message: String): LiveTalkUiState = LiveTalkUiState.Error(
        message = message,
        main = mainOf(current),
        todoId = todoIdOf(current),
        todoTitle = todoTitleOf(current),
        openElsewhere = true,
    )

    fun reduceConnectionLost(current: LiveTalkUiState, lostMessage: String): LiveTalkUiState = when (current) {
        is LiveTalkUiState.Connecting -> LiveTalkUiState.PhoneNotConnected(
            main = current.main,
            todoId = current.todoId,
            todoTitle = current.todoTitle,
        )
        is LiveTalkUiState.Live -> LiveTalkUiState.Error(
            message = lostMessage,
            main = current.main,
            todoId = current.todoId,
            todoTitle = current.todoTitle,
        )
        else -> current
    }

    fun todoIdOf(state: LiveTalkUiState): String = when (state) {
        is LiveTalkUiState.PhoneNotConnected -> state.todoId
        is LiveTalkUiState.Connecting -> state.todoId
        is LiveTalkUiState.Live -> state.todoId
        is LiveTalkUiState.Ended -> state.todoId
        is LiveTalkUiState.Error -> state.todoId
        LiveTalkUiState.Idle -> ""
    }

    fun todoTitleOf(state: LiveTalkUiState): String = when (state) {
        is LiveTalkUiState.PhoneNotConnected -> state.todoTitle
        is LiveTalkUiState.Connecting -> state.todoTitle
        is LiveTalkUiState.Live -> state.todoTitle
        is LiveTalkUiState.Ended -> state.todoTitle
        is LiveTalkUiState.Error -> state.todoTitle
        LiveTalkUiState.Idle -> ""
    }

    fun mainOf(state: LiveTalkUiState): Boolean = when (state) {
        is LiveTalkUiState.PhoneNotConnected -> state.main
        is LiveTalkUiState.Connecting -> state.main
        is LiveTalkUiState.Live -> state.main
        is LiveTalkUiState.Ended -> state.main
        is LiveTalkUiState.Error -> state.main
        LiveTalkUiState.Idle -> true
    }
}
