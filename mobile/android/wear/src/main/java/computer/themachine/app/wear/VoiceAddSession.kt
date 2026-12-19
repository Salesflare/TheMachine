package computer.themachine.app.wear

import android.content.Context
import android.os.Bundle
import android.speech.RecognitionListener
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer

/**
 * Add a to-do by voice in our own screen: one press listens at once (Listening with the words so far and the voice
 * level), and the end of speech adds the to-do right away; the Added screen with Undo is the confirmation. Nothing
 * heard or a recognizer error shows Failed (Try again, Keyboard). Without a recognizer on the watch, or without its
 * language, [fallback] opens Wear's text input instead.
 */
class VoiceAddSession(
    private val context: Context,
    private val add: (String) -> Boolean,
    private val setState: (AddUiState) -> Unit,
    private val fallback: () -> Unit,
    private val create: (Context) -> SpeechRecognizer? = ::systemRecognizer,
) : RecognitionListener {
    private var recognizer: SpeechRecognizer? = null
    private var partial = ""
    private var level = 0f
    private var asking = false

    val listening: Boolean get() = recognizer != null

    /**
     * Starts listening; false when the watch has no speech recognizer (the caller falls back). [asking]: as the watch's
     * assistant, where what is said is an ask first (the Listening screen says so).
     */
    fun start(asking: Boolean = false): Boolean {
        cancel()
        this.asking = asking
        val r = create(context) ?: return false
        recognizer = r
        partial = ""
        level = 0f
        r.setRecognitionListener(this)
        setState(AddUiState.Listening(asking = asking))
        r.startListening(
            VoiceAddInput.speechRecognizer(context)
                .putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true)
                .putExtra(RecognizerIntent.EXTRA_CALLING_PACKAGE, context.packageName),
        )
        return true
    }

    /** Stops without adding (back, leaving the app, Keyboard). */
    fun cancel() {
        val r = recognizer ?: return
        recognizer = null
        r.cancel()
        r.destroy()
    }

    override fun onPartialResults(partialResults: Bundle?) {
        if (!listening) return
        val words = first(partialResults)
        if (words.isEmpty()) return
        partial = words
        setState(AddUiState.Listening(partial, level, asking))
    }

    override fun onRmsChanged(rmsdB: Float) {
        if (!listening) return
        val next = ((rmsdB + 2f) / 12f).coerceIn(0f, 1f) // the recognizer's dB runs about -2 (quiet) to 10 (loud)
        if (kotlin.math.abs(next - level) < 0.05f) return
        level = next
        setState(AddUiState.Listening(partial, level, asking))
    }

    override fun onResults(results: Bundle?) {
        if (!listening) return
        finish(first(results).ifEmpty { partial })
    }

    override fun onError(error: Int) {
        if (!listening) return
        val noLanguage = error == SpeechRecognizer.ERROR_LANGUAGE_NOT_SUPPORTED || error == SpeechRecognizer.ERROR_LANGUAGE_UNAVAILABLE
        if (noLanguage || error == SpeechRecognizer.ERROR_INSUFFICIENT_PERMISSIONS) {
            cancel()
            fallback()
            return
        }
        finish(partial) // a timeout after some words still adds them
    }

    private fun finish(said: String) {
        cancel()
        val text = said.trim()
        if (text.isEmpty() || !add(text)) setState(AddUiState.Failed(context.getString(R.string.add_not_heard)))
    }

    private fun first(bundle: Bundle?): String =
        bundle?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)?.firstOrNull()?.trim().orEmpty()

    override fun onReadyForSpeech(params: Bundle?) = Unit
    override fun onBeginningOfSpeech() = Unit
    override fun onBufferReceived(buffer: ByteArray?) = Unit
    override fun onEndOfSpeech() = Unit
    override fun onEvent(eventType: Int, params: Bundle?) = Unit

    companion object {
        fun systemRecognizer(context: Context): SpeechRecognizer? =
            if (SpeechRecognizer.isRecognitionAvailable(context)) SpeechRecognizer.createSpeechRecognizer(context) else null
    }
}
