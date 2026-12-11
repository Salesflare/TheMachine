package computer.themachine.app

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.content.res.Configuration
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.provider.Settings
import android.text.format.DateFormat
import android.util.TypedValue
import android.view.Gravity
import android.view.View
import android.widget.Button
import android.widget.CompoundButton
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.appcompat.widget.SwitchCompat
import androidx.appcompat.widget.Toolbar
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import androidx.core.view.ViewCompat
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import androidx.lifecycle.Lifecycle
import java.util.Date

/**
 * The phone's Record meeting screen (the launcher shortcut, the recording notification): the line to tell the people
 * in the meeting, Start recording, then the time recorded with Pause or Resume and Stop, then what came of it. Below,
 * recordings waiting to send with Send now and Discard, as on the watch, and the switch for "Record <meeting>?"
 * (RecordOffer), whose offer opens this screen with the meeting named. Nothing records before Start recording.
 */
class RecordActivity : AppCompatActivity() {
    private val tick = Handler(Looper.getMainLooper())
    private lateinit var timer: TextView
    private lateinit var status: TextView
    private lateinit var note: TextView
    private lateinit var primary: Button
    private lateinit var pause: Button
    private lateinit var settings: Button
    private lateinit var waiting: LinearLayout
    private lateinit var meeting: TextView
    private var offerEvent = 0L
    private var offerTitle = ""
    private var offerEnd = 0L
    private var waitingShown = emptyList<Pair<String, String>>()
    private var micRefused = false
    private var askedNotifications = false

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        title = getString(R.string.record_meeting)
        val pad = dp(24)
        val column = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER_HORIZONTAL
            setPadding(pad, pad, pad, pad)
        }
        timer = text(40f).apply { gravity = Gravity.CENTER }
        meeting = text(20f).apply { gravity = Gravity.CENTER }
        status = text(16f).apply { gravity = Gravity.CENTER }
        val consent = text(18f).apply {
            gravity = Gravity.CENTER
            setText(R.string.record_consent)
        }
        note = text(14f).apply {
            gravity = Gravity.CENTER
            alpha = 0.7f
        }
        primary = Button(this).apply { setOnClickListener { primaryPressed() } }
        pause = Button(this).apply { setOnClickListener { PhoneRecorderService.pause(this@RecordActivity, !PhoneRecorder.paused) } }
        settings = Button(this).apply {
            setText(R.string.notes_battery_open)
            setOnClickListener { startActivity(Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.fromParts("package", packageName, null))) }
        }
        waiting = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        val offers = SwitchCompat(this).apply {
            setText(R.string.record_offer_switch)
            setPaddingRelative(dp(BUTTON_INSET), paddingTop, paddingEnd, paddingBottom)
            isChecked = RecordOffer.enabled(this@RecordActivity)
            setOnCheckedChangeListener { _: CompoundButton, on: Boolean -> RecordOffer.setEnabled(this@RecordActivity, on) }
        }
        for (view in listOf(meeting, timer, status, consent, note, primary, pause, settings, waiting, offers)) {
            column.addView(view, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT).apply { topMargin = dp(12) })
        }
        val toolbar = Toolbar(this).apply {
            val size = TypedValue()
            if (theme.resolveAttribute(androidx.appcompat.R.attr.actionBarSize, size, true)) {
                minimumHeight = TypedValue.complexToDimensionPixelSize(size.data, resources.displayMetrics)
            }
            setBackgroundResource(R.color.machine_bg)
            elevation = dp(4).toFloat()
        }
        // Keep the toolbar above the scrolling content even when the window draws edge to edge.
        WindowCompat.setDecorFitsSystemWindows(window, false)
        ViewCompat.setOnApplyWindowInsetsListener(window.decorView) { view, insets ->
            val bars = insets.getInsets(WindowInsetsCompat.Type.systemBars() or WindowInsetsCompat.Type.displayCutout())
            view.setPadding(bars.left, bars.top, bars.right, bars.bottom)
            WindowInsetsCompat.CONSUMED
        }
        val dark = resources.configuration.uiMode and Configuration.UI_MODE_NIGHT_MASK == Configuration.UI_MODE_NIGHT_YES
        WindowCompat.getInsetsController(window, window.decorView).isAppearanceLightStatusBars = !dark
        setContentView(LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            addView(toolbar, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT))
            addView(ScrollView(this@RecordActivity).apply { addView(column) },
                LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f))
        })
        setSupportActionBar(toolbar)
        supportActionBar?.setDisplayHomeAsUpEnabled(true)
        offered(intent)
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        offered(intent)
    }

    /** Opened from "Record <meeting>?": that meeting, while the phone is still on the Machine that named it. */
    private fun offered(intent: Intent?) {
        val event = intent?.getLongExtra(RecordOffer.EXTRA_EVENT, 0L) ?: 0L
        if (event <= 0 || intent?.getStringExtra(RecordOffer.EXTRA_PAIRING) != WearMachineClient(this).pairing()) return
        offerEvent = event
        offerTitle = intent.getStringExtra(RecordOffer.EXTRA_TITLE).orEmpty()
        offerEnd = intent.getLongExtra(RecordOffer.EXTRA_END, 0L)
    }

    override fun onSupportNavigateUp(): Boolean {
        finish()
        return true
    }

    override fun onResume() {
        super.onResume()
        PhoneRecorder.finishLeft(this)
        render()
    }

    override fun onPause() {
        tick.removeCallbacksAndMessages(null)
        super.onPause()
    }

    private fun primaryPressed() {
        if (PhoneRecorder.status == PhoneRecorder.Status.RECORDING) return PhoneRecorderService.stop(this)
        if (MachinePushService.machine(this) == null) return
        // The microphone, and once the notification that shows the recording with its Pause and Stop
        val wanted = listOfNotNull(Manifest.permission.RECORD_AUDIO,
            Manifest.permission.POST_NOTIFICATIONS.takeIf { Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU })
        val missing = wanted.filter { ContextCompat.checkSelfPermission(this, it) != PackageManager.PERMISSION_GRANTED }
        if (Manifest.permission.RECORD_AUDIO in missing || (missing.isNotEmpty() && !askedNotifications)) {
            askedNotifications = true
            ActivityCompat.requestPermissions(this, missing.toTypedArray(), ASK_MIC)
            return
        }
        // Started after its meeting ended (the screen kept open): not that meeting's, time alone names it
        PhoneRecorderService.start(this, if (System.currentTimeMillis() < offerEnd) offerEvent else 0L)
        offerEvent = 0L
        PhoneRecorder.status = PhoneRecorder.Status.RECORDING // until the service says otherwise
        render()
    }

    override fun onRequestPermissionsResult(requestCode: Int, permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        if (requestCode != ASK_MIC) return
        val granted = ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED
        micRefused = !granted
        if (granted) primaryPressed() else render()
    }

    private fun render() {
        val state = PhoneRecorder.status
        val recording = state == PhoneRecorder.Status.RECORDING
        val signedIn = MachinePushService.machine(this) != null
        if (offerEvent > 0 && System.currentTimeMillis() >= offerEnd) offerEvent = 0L // its meeting is over
        meeting.visibility = if (offerEvent > 0 && state == PhoneRecorder.Status.IDLE) View.VISIBLE else View.GONE
        meeting.text = if (offerTitle.isEmpty()) getString(R.string.record_offer_untitled) else getString(R.string.record_offer_title, offerTitle)
        timer.visibility = if (recording) View.VISIBLE else View.GONE
        timer.text = elapsed(PhoneRecorder.recordedMs)
        status.setText(when {
            state == PhoneRecorder.Status.SAVING -> R.string.record_finishing
            PhoneRecorder.pausedForCall -> R.string.record_paused_call
            PhoneRecorder.paused -> R.string.record_paused
            else -> R.string.record_active
        })
        val result = PhoneRecorder.result
        status.visibility = if (state != PhoneRecorder.Status.IDLE) View.VISIBLE else View.GONE
        note.text = when {
            !signedIn -> getString(R.string.record_sign_in)
            micRefused -> getString(R.string.record_mic_required)
            state == PhoneRecorder.Status.IDLE && result != null -> when {
                !result.saved -> getString(R.string.record_waiting)
                result.empty -> getString(R.string.record_done_empty)
                result.title.isNotEmpty() -> getString(R.string.record_done_matched, result.title)
                else -> getString(R.string.record_done_title)
            }
            else -> getString(R.string.record_privacy_note)
        }
        primary.setText(if (recording) R.string.record_stop else R.string.record_start)
        primary.isEnabled = state != PhoneRecorder.Status.SAVING && signedIn
        pause.visibility = if (recording && !PhoneRecorder.pausedForCall) View.VISIBLE else View.GONE
        pause.setText(if (PhoneRecorder.paused) R.string.record_resume else R.string.record_pause)
        settings.visibility = if (micRefused && !ActivityCompat.shouldShowRequestPermissionRationale(this, Manifest.permission.RECORD_AUDIO)) View.VISIBLE else View.GONE
        renderWaiting()
        tick.removeCallbacksAndMessages(null)
        tick.postDelayed({ render() }, if (state == PhoneRecorder.Status.IDLE) 2000L else 500L)
    }

    private fun renderWaiting() {
        val now = PhoneRecorder.waiting(this)
        if (now == waitingShown) return
        waitingShown = now
        waiting.removeAllViews()
        for ((sid, startedAt) in now) {
            val at = PhoneRecording.parseIso(startedAt)?.let { DateFormat.getTimeFormat(this).format(Date(it)) }.orEmpty()
            waiting.addView(text(16f).apply {
                text = if (at.isEmpty()) getString(R.string.record_pending_one) else getString(R.string.record_pending_at, at)
                setPaddingRelative(dp(BUTTON_INSET), 0, 0, 0)
            })
            val error = text(14f).apply {
                setText(R.string.record_discard_failed)
                setPaddingRelative(dp(BUTTON_INSET), 0, 0, 0)
                visibility = View.GONE
                accessibilityLiveRegion = View.ACCESSIBILITY_LIVE_REGION_POLITE
            }
            val row = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
            val sendNow = Button(this).apply {
                setText(R.string.record_send_now)
                setOnClickListener { PhoneRecorder.finishLeft(this@RecordActivity) }
            }
            row.addView(sendNow)
            row.addView(Button(this).apply {
                setText(R.string.record_discard)
                setOnClickListener {
                    isEnabled = false
                    sendNow.isEnabled = false
                    error.visibility = View.GONE
                    PhoneRecorder.discard(this@RecordActivity, sid) { discarded ->
                        if (discarded) {
                            if (lifecycle.currentState.isAtLeast(Lifecycle.State.RESUMED)) render()
                        } else {
                            isEnabled = true
                            sendNow.isEnabled = true
                            error.visibility = View.VISIBLE
                        }
                    }
                }
            })
            waiting.addView(row)
            waiting.addView(error)
        }
    }

    private fun text(sp: Float) = TextView(this).apply { setTextSize(TypedValue.COMPLEX_UNIT_SP, sp) }

    private fun dp(value: Int) = (value * resources.displayMetrics.density).toInt()

    private fun elapsed(ms: Long): String {
        val s = ms / 1000
        return if (s >= 3600) "%d:%02d:%02d".format(s / 3600, s / 60 % 60, s % 60) else "%d:%02d".format(s / 60, s % 60)
    }

    companion object {
        private const val ASK_MIC = 7405
        private const val BUTTON_INSET = 3 // Align the visible text with the inset button backgrounds.
    }
}
