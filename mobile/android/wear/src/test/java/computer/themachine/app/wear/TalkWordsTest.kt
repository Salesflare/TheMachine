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
    fun theEndOfChatStandsAboveAndOnlyOnce() {
        val before = """{"items":[{"k":"e7","mine":true,"text":"Is the hall booked?"},{"k":"e8","mine":false,"text":"Yes, until ten."}]}"""
        fun keys(w: TalkWords) = w.lines.map { it.key }
        val said = TalkWords().with(words("""{"items":[{"k":"t1","mine":true,"text":"Hi"}]}"""), "")
        // Late, or sent again on a new channel: in their own place, above what is said now
        val first = TalkWords().with(words(before), "").with(words("""{"items":[{"k":"t1","mine":true,"text":"Hi"}]}"""), "")
        assertEquals(listOf("e7", "e8", "t1"), keys(first))
        assertEquals(listOf("e7", "e8", "t1"), keys(first.with(words(before), "")))
        assertEquals(listOf(true, true, false), first.lines.map { it.earlier })
        // The next Talk on the same screen: what was said in the last one is in Chat by now
        assertEquals(listOf("e8", "e9"), keys(first.with(words("""{"items":[{"k":"e8","mine":false,"text":"Yes, until ten."},{"k":"e9","mine":true,"text":"Hi"}]}"""), "")))
        assertEquals(listOf("t1"), keys(said))
    }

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
        // The voice's service ended the call and a new session goes on: the same screen and words. An older phone doesn't say so
        val asked = WatchStore.liveTalkState.value.let { (it as LiveTalkUiState.Live).copy(askingConfirm = true, todoId = "t1", todoTitle = "Order the green mug", elapsedSecs = 252) }
        val again = LiveTalkLogic.reducePhoneState(asked, PhoneTalkStateUpdate("connecting", again = true), 9_000L) as LiveTalkUiState.Live
        assertEquals(asked.copy(askingConfirm = false, reconnecting = true), again)
        assertTrue(LiveTalkLogic.reducePhoneState(asked, PhoneTalkStateUpdate("connecting"), 9_000L) is LiveTalkUiState.Connecting)
        WatchStore.setLiveTalkState(again)
        assertEquals(line, WatchStore.talkWords.value.lines)
        val back = LiveTalkLogic.reducePhoneState(again, PhoneTalkStateUpdate("live", elapsedSecs = 253), 9_500L)
        assertEquals("the time goes on where it was", listOf(252, 253), listOf(again.elapsedSecs, (back as LiveTalkUiState.Live).elapsedSecs))
        assertEquals(false, back.reconnecting)
        WatchStore.setTalkDraft("t1")
        WatchStore.setLiveTalkState(back)
        assertEquals("t1", WatchStore.talkDraft.value)
        WatchStore.setLiveTalkState(LiveTalkUiState.Ended(main = true, reason = "goodbye"))
        assertEquals(line, WatchStore.talkWords.value.lines) // still open: to read
        assertEquals("no page opens after the end", "", WatchStore.talkDraft.value)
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
