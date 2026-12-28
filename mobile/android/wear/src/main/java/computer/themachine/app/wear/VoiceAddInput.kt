package computer.themachine.app.wear

import android.app.RemoteInput
import android.content.Context
import android.content.Intent
import android.speech.RecognizerIntent
import android.view.inputmethod.EditorInfo
import androidx.wear.input.RemoteInputIntentHelper
import androidx.wear.input.wearableExtender

/**
 * The input for Add a to-do. Wear's own text input (RemoteInput: voice with the keyboard as fallback) with a Send
 * action, so its confirm button adds the to-do. The plain speech recognizer is only the fallback for a watch without
 * it: its confirm button turns into Search after a few seconds, which reads wrong for adding a to-do.
 */
object VoiceAddInput {
    const val RESULT_KEY = "todo_text"

    /** [talk]: words for the voice while Talk goes on; [asking]: the long-press assistant's ask (an instant answer, else Talk), not a new to-do. */
    fun remoteInput(context: Context, asking: Boolean = false, talk: Boolean = false): Intent {
        val input = RemoteInput.Builder(RESULT_KEY)
            .setLabel(context.getString(if (talk) R.string.talk_type_prompt else if (asking) R.string.ask_prompt else R.string.add_prompt))
            .wearableExtender {
                setInputActionType(EditorInfo.IME_ACTION_SEND)
                setEmojisAllowed(false)
            }
            .build()
        return RemoteInputIntentHelper.createActionRemoteInputIntent().also {
            RemoteInputIntentHelper.putRemoteInputsExtra(it, listOf(input))
            if (!asking && !talk) RemoteInputIntentHelper.putTitleExtra(it, context.getString(R.string.add_todo))
        }
    }

    fun speechRecognizer(context: Context, asking: Boolean = false): Intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
        .putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
        .putExtra(RecognizerIntent.EXTRA_PROMPT, context.getString(if (asking) R.string.ask_prompt else R.string.add_prompt))

    /** What the owner said or typed, from either input's result; empty when nothing came back. */
    fun said(data: Intent?): String {
        if (data == null) return ""
        val typed = RemoteInput.getResultsFromIntent(data)?.getCharSequence(RESULT_KEY)?.toString()
        return (typed ?: data.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)?.firstOrNull()).orEmpty().trim()
    }
}
