package computer.themachine.app.wear

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * JVM tests for Wear OS Talk state machine, confirmation & Undo UI states, 30-min / 10-min countdown rules,
 * offline refusal, and strict mic-only-while-Live privacy invariant.
 */
class LiveTalkStateTest {
    @Test
    fun micCaptureIsAllowedStrictlyWhileLiveAndUnmuted() {
        assertFalse(LiveTalkLogic.shouldCaptureMic(LiveTalkUiState.Idle))
        assertFalse(LiveTalkLogic.shouldCaptureMic(LiveTalkUiState.PhoneNotConnected()))
        assertFalse(LiveTalkLogic.shouldCaptureMic(LiveTalkUiState.Connecting()))
        assertFalse(LiveTalkLogic.shouldCaptureMic(LiveTalkUiState.Ended(main = true, reason = "goodbye")))
        assertFalse(LiveTalkLogic.shouldCaptureMic(LiveTalkUiState.Error("Offline")))

        val live = LiveTalkUiState.Live(main = true, muted = false)
        assertTrue(LiveTalkLogic.shouldCaptureMic(live))

        val muted = LiveTalkLogic.reduceLocalMute(live, true)
        assertFalse(LiveTalkLogic.shouldCaptureMic(muted))

        val unmuted = LiveTalkLogic.reduceLocalMute(muted, false)
        assertTrue(LiveTalkLogic.shouldCaptureMic(unmuted))
    }

    @Test
    fun lastMinuteCountdownTriggersForBothSidebar30MinAndPerTodo10MinLimits() {
        // Sidebar Talk: 30 min (1800 s), warns at 29:00 (1740 s)
        assertFalse(LiveTalkLogic.isLastMinute(1739, WatchTalkProtocol.MAIN_LIMIT_SECONDS, WatchTalkProtocol.MAIN_WARN_SECONDS))
        assertTrue(LiveTalkLogic.isLastMinute(1740, WatchTalkProtocol.MAIN_LIMIT_SECONDS, WatchTalkProtocol.MAIN_WARN_SECONDS))
        assertEquals(42, LiveTalkLogic.remainingSecs(1758, WatchTalkProtocol.MAIN_LIMIT_SECONDS))
        assertEquals("0:42", LiveTalkLogic.formatClock(42))
        assertEquals("4:12", LiveTalkLogic.formatClock(252))

        // Per-to-do Talk: 10 min (600 s), warns at 9:00 (540 s)
        assertFalse(LiveTalkLogic.isLastMinute(539, WatchTalkProtocol.TODO_LIMIT_SECONDS, WatchTalkProtocol.TODO_WARN_SECONDS))
        assertTrue(LiveTalkLogic.isLastMinute(540, WatchTalkProtocol.TODO_LIMIT_SECONDS, WatchTalkProtocol.TODO_WARN_SECONDS))
        assertEquals(60, LiveTalkLogic.remainingSecs(540, WatchTalkProtocol.TODO_LIMIT_SECONDS))
    }

    @Test
    fun confirmationPromptUndoCountdownTapAndOutboxSettlementTransitions() {
        var state: LiveTalkUiState = LiveTalkUiState.Connecting(main = true)

        // Transition to Live on first to-do
        state = LiveTalkLogic.reducePhoneState(
            state,
            PhoneTalkStateUpdate(
                state = "live",
                main = true,
                todoId = "a1b2c3d4e5f60708",
                todoTitle = "Reply to Sam about Friday",
                elapsedSecs = 10,
                limitSecs = 1800,
                warnSecs = 1740,
                askingConfirm = true,
            ),
            nowElapsedMs = 50_000L,
            bluetoothOut = true,
        )
        val asking = state as LiveTalkUiState.Live
        assertEquals("Reply to Sam about Friday", asking.todoTitle)
        assertTrue(asking.askingConfirm)
        assertTrue(asking.audioOutputBluetooth)

        // Spoken yes accepted by Machine -> Undo countdown appears
        state = LiveTalkLogic.reducePhoneState(
            state,
            PhoneTalkStateUpdate(
                state = "live",
                main = true,
                todoId = "a1b2c3d4e5f60708",
                todoTitle = "Reply to Sam about Friday",
                elapsedSecs = 15,
                limitSecs = 1800,
                warnSecs = 1740,
                askingConfirm = false,
                undo = TalkUndoState(
                    kind = TalkUndoKind.UNDO,
                    label = "Sending to Sam in 8 s",
                    secondsLeft = 8,
                    recipient = "Sam",
                    count = 1,
                ),
            ),
            nowElapsedMs = 55_000L,
        )
        val withUndo = state as LiveTalkUiState.Live
        assertFalse(withUndo.askingConfirm)
        assertNotNull(withUndo.undo)
        assertEquals(TalkUndoKind.UNDO, withUndo.undo!!.kind)
        assertEquals(8, withUndo.undo!!.secondsLeft)
        assertEquals("Sending to Sam in 8 s", withUndo.undo!!.label)

        // Tapping Undo on the watch immediately marks canceled locally
        val tapped = LiveTalkLogic.reduceLocalUndoTap(withUndo, "Canceled. It won't be sent.") as LiveTalkUiState.Live
        assertEquals(TalkUndoKind.UNDONE, tapped.undo!!.kind)
        assertEquals("Canceled. It won't be sent.", tapped.undo!!.label)

        // Outbox settlement path (when Undo was not pressed): GOING -> SENT
        val sentState = LiveTalkLogic.reducePhoneState(
            withUndo,
            PhoneTalkStateUpdate(
                state = "live",
                main = true,
                todoId = "a1b2c3d4e5f60708",
                todoTitle = "Reply to Sam about Friday",
                elapsedSecs = 26,
                limitSecs = 1800,
                warnSecs = 1740,
                undo = TalkUndoState(
                    kind = TalkUndoKind.SENT,
                    label = "Sent to Sam · 10:09",
                    recipient = "Sam",
                    count = 1,
                ),
            ),
            nowElapsedMs = 66_000L,
        ) as LiveTalkUiState.Live
        assertEquals(TalkUndoKind.SENT, sentState.undo!!.kind)
        assertEquals("Sent to Sam · 10:09", sentState.undo!!.label)

        // Moving to next to-do updates the displayed title
        val nextTodo = LiveTalkLogic.reducePhoneState(
            sentState,
            PhoneTalkStateUpdate(
                state = "live",
                main = true,
                todoId = "1122334455667788",
                todoTitle = "Review Q4 budget notes",
                elapsedSecs = 35,
                limitSecs = 1800,
                warnSecs = 1740,
            ),
            nowElapsedMs = 75_000L,
        ) as LiveTalkUiState.Live
        assertEquals("Review Q4 budget notes", nextTodo.todoTitle)

        // Goodbye ends cleanly
        val ended = LiveTalkLogic.reducePhoneState(
            nextTodo,
            PhoneTalkStateUpdate(state = "ended", main = true, reason = "goodbye"),
            nowElapsedMs = 90_000L,
        ) as LiveTalkUiState.Ended
        assertEquals("goodbye", ended.reason)
        assertFalse(LiveTalkLogic.shouldCaptureMic(ended))
    }

    @Test
    fun connectionLossBeforeLiveShowsPhoneNotConnectedAndDuringLiveShowsLostError() {
        val before = LiveTalkLogic.reduceConnectionLost(
            LiveTalkUiState.Connecting(main = true),
            "Talk live lost its connection.",
        )
        assertTrue(before is LiveTalkUiState.PhoneNotConnected)
        assertFalse(LiveTalkLogic.shouldCaptureMic(before))

        val during = LiveTalkLogic.reduceConnectionLost(
            LiveTalkUiState.Live(main = false, todoId = "a1b2c3d4e5f60708", todoTitle = "Reply to Sam"),
            "Talk live lost its connection. Start it again to go on.",
        ) as LiveTalkUiState.Error
        assertEquals("Talk live lost its connection. Start it again to go on.", during.message)
        assertEquals("a1b2c3d4e5f60708", during.todoId)
        assertFalse(LiveTalkLogic.shouldCaptureMic(during))
    }
}
