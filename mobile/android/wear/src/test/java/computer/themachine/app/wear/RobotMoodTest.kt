package computer.themachine.app.wear

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class RobotMoodTest {
    private fun live(muted: Boolean = false, heard: Boolean = false, reconnecting: Boolean = false) =
        LiveTalkUiState.Live(main = true, muted = muted, heard = heard, reconnecting = reconnecting, moods = true)

    @Test
    fun theMoodIsWhoseTurnItIs() {
        assertEquals(TalkMood.CALM, TalkMood.of(live(), talking = false, doing = ""))
        assertEquals(TalkMood.LISTENS, TalkMood.of(live(heard = true), talking = false, doing = "calendar"))
        assertEquals(TalkMood.SPEAKS, TalkMood.of(live(heard = true), talking = true, doing = ""))
        assertEquals(TalkMood.LOOKS, TalkMood.of(live(), talking = false, doing = "calendar"))
        assertEquals(TalkMood.CALM, TalkMood.of(live(muted = true, heard = true), talking = false, doing = ""))
        assertEquals(TalkMood.CALM, TalkMood.of(live(heard = true, reconnecting = true), talking = true, doing = ""))
        assertEquals(TalkMood.CALM, TalkMood.of(null, talking = true, doing = ""))
    }

    @Test
    fun aChangeGoesThroughCalmInHalfASecond() {
        var step = MoodStep.still(TalkMood.LISTENS)
        val seen = mutableListOf<MoodPicture>()
        var ms = 0L
        while (true) {
            step = step.next(TalkMood.SPEAKS)
            if (step.at == TalkMood.SPEAKS && step.deep == MoodStep.IN) break
            seen += step.picture
            ms += step.ms
        }
        assertEquals(listOf(2, 1, 0).map { MoodPicture(TalkMood.LISTENS, it) } + MoodPicture(TalkMood.CALM, 0) + listOf(0, 1, 2).map { MoodPicture(TalkMood.SPEAKS, it) }, seen)
        assertEquals(490L, ms)
        assertEquals(MoodPicture(TalkMood.SPEAKS, 3), step.picture)
    }

    @Test
    fun aTurnThatFlipsHalfwayNeverJumps() {
        var step = MoodStep()
        repeat(2) { step = step.next(TalkMood.SPEAKS) }
        assertEquals(MoodPicture(TalkMood.SPEAKS, 1), step.picture)
        step = step.next(TalkMood.LISTENS)
        assertEquals(MoodPicture(TalkMood.SPEAKS, 0), step.picture)
        step = step.next(TalkMood.LISTENS)
        assertEquals(MoodPicture(TalkMood.CALM, 0), step.picture)
    }

    @Test
    fun calmOnlyBlinks() {
        var step = MoodStep()
        val frames = (1..86).map { step = step.next(TalkMood.CALM); assertEquals(0, step.deep); step.picture.frame }
        assertEquals(6, frames.count { it > 0 })
        assertTrue(step.ms >= 100L)
    }

    @Test
    fun anOlderPhoneOrAMachineWithoutMoodsChangesNothing() {
        val old = LiveTalkLogic.reducePhoneState(LiveTalkUiState.Idle, PhoneTalkStateUpdate(state = "live"), 1_000L) as LiveTalkUiState.Live
        assertFalse(old.moods || old.heard)
        val on = LiveTalkLogic.reducePhoneState(LiveTalkUiState.Idle, PhoneTalkStateUpdate(state = "live", moods = true, heard = true), 1_000L) as LiveTalkUiState.Live
        assertTrue(on.moods && on.heard)
    }
}
