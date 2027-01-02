package computer.themachine.app.wear

import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import kotlinx.coroutines.delay

/** Which pose belongs to what, as on the dashboard (moodWant in dashboard/todos-moods.js). */
internal object RobotPose {
    private const val YES_MS = 1_500L
    private const val DONE_MS = 2_000L
    const val CUT_MS = 1_100L
    const val LATE_MS = 8_000L

    /** What the voice is busy with, by the word the phone has for it. "make": a to-do it starts to work on, the one time he has his wrench. */
    fun doing(word: String): String = when (word) {
        "calendar", "todos" -> RobotActor.READ
        "messages" -> RobotActor.SEARCH
        "write" -> RobotActor.TYPE
        "make" -> RobotActor.ON
        else -> RobotActor.THINK // ask, look, and a word this app doesn't know yet
    }

    /** In Talk, most pressing first: whose turn it is, a question that waits for a yes, what just happened ([moment]), what runs. */
    fun talk(live: LiveTalkUiState.Live?, talking: Boolean, doing: String, moment: String = ""): String = when {
        live == null || live.reconnecting -> RobotActor.CALM
        talking -> RobotActor.SPEAK
        live.heard && !live.muted -> RobotActor.LISTEN
        live.askingConfirm -> RobotActor.NEEDS
        moment.isNotEmpty() -> moment
        doing.isNotEmpty() -> doing(doing)
        else -> RobotActor.CALM
    }

    /** What just happened, and how long he shows it; null: nothing he has a pose for. */
    fun moment(undo: TalkUndoKind?, did: String?): Pair<String, Long>? = when {
        undo == TalkUndoKind.UNDO -> RobotActor.YES to YES_MS
        undo == TalkUndoKind.SENT -> RobotActor.DONE to DONE_MS
        undo != null -> null
        did == "do_it" || did == "try_again" -> RobotActor.ON to DONE_MS
        did in setOf("added", "mark_done", "snooze", "dismiss", "rename", "reopen", "unsnooze", "sent") -> RobotActor.DONE to DONE_MS
        else -> null
    }

    /** On a to-do: the Machine's own word for the step; one this app doesn't know yet: he thinks. */
    fun work(look: String): String = if (look in WORK) look else RobotActor.THINK
    private val WORK = setOf(RobotActor.READ, RobotActor.TYPE, RobotActor.SEARCH, RobotActor.COMPARE)

    /** With a to-do that stopped or asks something; null with any other. */
    fun stopped(mood: String): String? = when (mood) {
        "" -> null
        "sorry" -> RobotActor.SORRY
        else -> RobotActor.NEEDS
    }
}

/** The pose for now, and what he looks at: the words above him while they wait for a yes, and the owner who talks over him. */
internal data class TalkRobotNow(val pose: String, val look: Pair<Float, Float>?)

private val UP = 0f to -1f

@Composable
internal fun talkRobotNow(live: LiveTalkUiState.Live?, talking: Boolean, words: TalkWords, doing: String): TalkRobotNow {
    val did = words.lines.lastOrNull { it is TalkLine.Did } as? TalkLine.Did
    var moment by remember { mutableStateOf<Pair<String, Long>?>(null) }
    var seen by remember { mutableStateOf(did?.key) } // what was there already didn't happen just now
    val undo = live?.undo?.kind
    LaunchedEffect(undo, did?.key) {
        val fresh = did?.takeIf { it.key != seen }
        seen = did?.key
        val now = RobotPose.moment(undo, fresh?.did)
        if (now != null || undo != null || moment?.first == RobotActor.YES) moment = now // a yes that is over, or a send that stopped
    }
    val pose = RobotPose.talk(live, talking, doing, moment?.first.orEmpty())
    // The voice mostly says it at the same time: its time counts from when he can show it, and after a while it is old
    val shows = moment != null && pose == moment?.first
    LaunchedEffect(moment, shows) { if (shows) { delay(moment?.second ?: 0L); moment = null } }
    LaunchedEffect(moment) { if (moment != null) { delay(RobotPose.LATE_MS); moment = null } }
    // They talk over him: he looks up at them for a moment before he puts his hand behind his ear
    val heard = live?.heard == true && !live.muted
    var spoke by remember { mutableStateOf(false) }
    var cut by remember { mutableStateOf(false) }
    LaunchedEffect(talking, heard) {
        cut = spoke && !talking && heard
        spoke = talking
        if (cut) { delay(RobotPose.CUT_MS); cut = false }
    }
    return when {
        cut && pose == RobotActor.LISTEN -> TalkRobotNow(RobotActor.CALM, UP)
        pose == RobotActor.NEEDS -> TalkRobotNow(pose, UP)
        else -> TalkRobotNow(pose, null)
    }
}
