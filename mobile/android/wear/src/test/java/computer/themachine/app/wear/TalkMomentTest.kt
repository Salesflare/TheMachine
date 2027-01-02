package computer.themachine.app.wear

import androidx.activity.ComponentActivity
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.runtime.snapshots.Snapshot
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import org.junit.Assert.assertEquals
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

/** What just happened (the check, the thumb up) is seen, also when the voice says it at the same time. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class TalkMomentTest {
    @get:Rule
    val rule = createAndroidComposeRule<ComponentActivity>()

    private var live by mutableStateOf(LiveTalkUiState.Live(main = true))
    private var talking by mutableStateOf(false)
    private var words by mutableStateOf(TalkWords())
    private var pose = ""

    @Before
    fun start() {
        rule.mainClock.autoAdvance = false
        rule.setContent { pose = talkRobotNow(live, talking, words, "").pose }
        after(100)
    }

    /** In small steps, as frames come: a change is seen with the next one. */
    private fun after(ms: Long): String {
        repeat((ms / 50).toInt()) { Snapshot.sendApplyNotifications(); rule.mainClock.advanceTimeBy(50); rule.waitForIdle() }
        return pose
    }
    private fun did(what: String) { words = TalkWords(words.lines + TalkLine.Did("d${words.lines.size}", what, "", "")) }
    private fun undo(kind: TalkUndoKind?) { live = live.copy(undo = kind?.let { TalkUndoState(it, "") }) }

    @Test
    fun theCheckWaitsForTheVoice() {
        talking = true
        did("mark_done")
        assertEquals("speak", after(3_000))
        talking = false
        assertEquals("done", after(200))
        assertEquals("calm", after(2_500))
    }

    @Test
    fun theThumbIsThereAfterTheVoiceWhileItCanBeUndone() {
        talking = true
        undo(TalkUndoKind.UNDO)
        assertEquals("speak", after(2_500))
        talking = false
        assertEquals("yes", after(200))
        assertEquals("calm", after(2_000))
        undo(TalkUndoKind.SENT)
        assertEquals("done", after(200))
        undo(null)
        assertEquals("done", after(200))
        assertEquals("calm", after(2_500))
    }

    @Test
    fun notWhenItIsOldOrTakenBack() {
        talking = true
        did("added")
        after(9_000)
        talking = false
        assertEquals("calm", after(200))
        talking = true
        undo(TalkUndoKind.UNDO)
        after(200)
        undo(null)
        after(200)
        talking = false
        assertEquals("calm", after(200))
    }
}
