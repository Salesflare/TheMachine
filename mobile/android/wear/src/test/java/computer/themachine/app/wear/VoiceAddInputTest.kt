package computer.themachine.app.wear

import android.app.RemoteInput
import android.content.Intent
import android.os.Bundle
import android.speech.RecognizerIntent
import androidx.wear.input.RemoteInputIntentHelper
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

/**
 * Add a to-do opens Wear's text input with a Send action, not the speech recognizer whose confirm turns into Search;
 * the words come back from it, from the recognizer fallback, and nothing said stays empty.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class VoiceAddInputTest {
    private val context = RuntimeEnvironment.getApplication()

    @Test
    fun remoteInputCarriesSendActionTitleAndLabel() {
        val intent = VoiceAddInput.remoteInput(context)
        assertTrue(RemoteInputIntentHelper.isActionRemoteInput(intent))
        assertEquals(context.getString(R.string.add_todo), RemoteInputIntentHelper.getTitleExtra(intent))
        val inputs = RemoteInputIntentHelper.getRemoteInputsExtra(intent)!!
        assertEquals(1, inputs.size)
        val input = inputs[0]
        assertEquals(VoiceAddInput.RESULT_KEY, input.resultKey)
        assertEquals(context.getString(R.string.add_prompt), input.label)
        assertTrue(input.allowFreeFormInput)
        val extras = input.extras
        // Wear's input action types: 0 Send, 1 Search, 2 Done, 3 Go (androidx.wear.input.WearableRemoteInputExtender).
        assertTrue(extras.containsKey(INPUT_ACTION_TYPE))
        assertEquals(0, extras.getInt(INPUT_ACTION_TYPE, -1))
    }

    @Test
    fun saidReadsRemoteInputResult() {
        val data = Intent()
        val input = RemoteInput.Builder(VoiceAddInput.RESULT_KEY).build()
        RemoteInput.addResultsToIntent(arrayOf(input), data, Bundle().apply { putCharSequence(VoiceAddInput.RESULT_KEY, "  Buy milk ") })
        assertEquals("Buy milk", VoiceAddInput.said(data))
    }

    @Test
    fun saidReadsRecognizerFallbackAndEmpty() {
        val data = Intent().putStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS, arrayListOf("Call the plumber"))
        assertEquals("Call the plumber", VoiceAddInput.said(data))
        assertEquals("", VoiceAddInput.said(Intent()))
        assertEquals("", VoiceAddInput.said(null))
        assertFalse(VoiceAddInput.speechRecognizer(context).getStringExtra(RecognizerIntent.EXTRA_PROMPT).isNullOrEmpty())
    }

    private companion object {
        const val INPUT_ACTION_TYPE = "android.support.wearable.input.extra.INPUT_ACTION_TYPE"
    }
}
