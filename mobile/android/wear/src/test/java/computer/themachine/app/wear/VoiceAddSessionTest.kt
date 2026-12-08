package computer.themachine.app.wear

import android.os.Bundle
import android.speech.SpeechRecognizer
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

/**
 * Add a to-do by voice in our own screen: Listening with the words so far, the end of speech adds the to-do at once
 * (no confirm step), nothing heard fails with Try again and Keyboard, and a watch without a recognizer or its language
 * falls back to Wear's text input.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class VoiceAddSessionTest {
    private val context = RuntimeEnvironment.getApplication()
    private val states = mutableListOf<AddUiState>()
    private val added = mutableListOf<String>()
    private var fallbacks = 0
    private var addOk = true

    private fun session(available: Boolean = true) = VoiceAddSession(
        context = context,
        add = { added += it; addOk },
        setState = { states += it },
        fallback = { fallbacks++ },
        create = { if (available) SpeechRecognizer.createSpeechRecognizer(it) else null },
    )

    private fun words(vararg said: String) = Bundle().apply {
        putStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION, arrayListOf(*said))
    }

    @Test
    fun partialThenFinalAddsRightAway() {
        val s = session()
        assertTrue(s.start())
        assertEquals(AddUiState.Listening(), states.last())
        s.onRmsChanged(10f)
        assertEquals(AddUiState.Listening("", 1f), states.last())
        s.onPartialResults(words("Buy"))
        assertEquals(AddUiState.Listening("Buy", 1f), states.last())
        s.onPartialResults(words("Buy milk"))
        s.onResults(words("Buy milk tomorrow"))
        assertEquals(listOf("Buy milk tomorrow"), added)
        assertFalse(s.listening)
        assertEquals(0, fallbacks)
    }

    @Test
    fun finalWithoutWordsUsesTheLastPartial() {
        val s = session()
        s.start()
        s.onPartialResults(words("Call the plumber"))
        s.onResults(Bundle())
        assertEquals(listOf("Call the plumber"), added)
    }

    @Test
    fun nothingHeardFailsForTryAgainOrKeyboard() {
        val s = session()
        s.start()
        s.onError(SpeechRecognizer.ERROR_NO_MATCH)
        assertTrue(added.isEmpty())
        assertEquals(AddUiState.Failed(context.getString(R.string.add_not_heard)), states.last())
        assertFalse(s.listening)
        // Try again listens anew
        assertTrue(s.start())
        assertEquals(AddUiState.Listening(), states.last())
        s.onResults(words("Book the dentist"))
        assertEquals(listOf("Book the dentist"), added)
    }

    @Test
    fun aTimeoutAfterSomeWordsStillAddsThem() {
        val s = session()
        s.start()
        s.onPartialResults(words("Water the plants"))
        s.onError(SpeechRecognizer.ERROR_SPEECH_TIMEOUT)
        assertEquals(listOf("Water the plants"), added)
    }

    @Test
    fun anAddTheWatchRefusesFails() {
        addOk = false
        val s = session()
        s.start()
        s.onResults(words("Pay the bill"))
        assertEquals(AddUiState.Failed(context.getString(R.string.add_not_heard)), states.last())
    }

    @Test
    fun noRecognizerOrLanguageFallsBackToTextInput() {
        assertFalse(session(available = false).start())
        val s = session()
        s.start()
        s.onError(SpeechRecognizer.ERROR_LANGUAGE_UNAVAILABLE)
        assertEquals(1, fallbacks)
        assertFalse(s.listening)
        assertTrue(added.isEmpty())
    }

    @Test
    fun eventsAfterCancelAreIgnored() {
        val s = session()
        s.start()
        s.cancel()
        val before = states.size
        s.onPartialResults(words("Late"))
        s.onResults(words("Late"))
        s.onError(SpeechRecognizer.ERROR_NO_MATCH)
        assertEquals(before, states.size)
        assertTrue(added.isEmpty())
    }
}
