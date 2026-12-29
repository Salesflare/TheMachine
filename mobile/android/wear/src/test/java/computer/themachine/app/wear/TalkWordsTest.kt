package computer.themachine.app.wear

import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class TalkWordsTest {
    private fun words(json: String) = TalkWords.parse(JSONObject(json))

    @Test
    fun aSentenceGrowsInItsPlaceAndADroppedOneGoes() {
        val first = TalkWords().with(words("""{"items":[{"k":"t1","mine":true,"text":"What is"},{"k":"t2","mine":false,"text":"Two"}]}"""), "calendar")
        assertEquals("calendar", first.doing)
        val next = first.with(words("""{"items":[{"k":"t1","mine":true,"text":"What is next?"},{"k":"t2","text":""},{"k":"d1","did":"snooze","until":"2027-01-04T08:00:00Z"},{"text":"no key"}]}"""), "")
        assertEquals(
            listOf(TalkLine.Said("t1", true, "What is next?"), TalkLine.Did("d1", "snooze", "", "2027-01-04T08:00:00Z")),
            next.lines,
        )
        assertTrue((1..200).fold(TalkWords()) { w, n -> w.with(listOf(TalkLine.Said("k$n", true, "x")), "") }.lines.size <= 60)
    }

    @Test
    fun aLineGrowsByWhatIsNewInIt() {
        val had = TalkWords().with(words("""{"items":[{"k":"m1","mine":true,"text":"Move the green mug"}]}"""), "")
        val more = had.with(words("""{"items":[{"k":"m1","at":14,"text":" cup to Friday"},{"k":"m9","at":5,"text":"of a line it never had"}]}"""), "")
        assertEquals(listOf(TalkLine.Said("m1", true, "Move the green cup to Friday")), more.lines)
    }

    @Test
    fun theWordsGoWhenTalkIsClosed() {
        val line = listOf(TalkLine.Said("t1", true, "What is next?"))
        WatchStore.setTalkOpen(true)
        WatchStore.setLiveTalkState(LiveTalkUiState.Live(main = true))
        WatchStore.addTalkWords(line, "")
        WatchStore.setTalkOpen(false) // back to the main screen: Talk goes on, its words with it
        assertEquals(line, WatchStore.talkWords.value.lines)
        WatchStore.setTalkOpen(true)
        WatchStore.setLiveTalkState(LiveTalkUiState.Ended(main = true, reason = "goodbye"))
        assertEquals(line, WatchStore.talkWords.value.lines) // still open: to read
        WatchStore.setTalkOpen(false)
        assertTrue(WatchStore.talkWords.value.lines.isEmpty())
        // ended while the screen was elsewhere: gone at once; a new Talk starts empty
        WatchStore.setLiveTalkState(LiveTalkUiState.Live(main = true))
        WatchStore.addTalkWords(line, "")
        WatchStore.setLiveTalkState(LiveTalkUiState.Ended(main = true, reason = "goodbye"))
        assertTrue(WatchStore.talkWords.value.lines.isEmpty())
        WatchStore.setLiveTalkState(LiveTalkUiState.Idle)
    }
}
