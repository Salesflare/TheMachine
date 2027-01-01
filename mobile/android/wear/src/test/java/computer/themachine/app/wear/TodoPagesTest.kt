package computer.themachine.app.wear

import android.app.NotificationManager
import android.content.res.Configuration
import android.graphics.Bitmap
import android.graphics.Canvas
import androidx.activity.ComponentActivity
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.assertIsEnabled
import androidx.compose.ui.test.assertIsNotEnabled
import androidx.compose.ui.test.hasScrollAction
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performScrollToNode
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipeDown
import androidx.compose.ui.unit.Density
import androidx.test.core.app.ApplicationProvider
import androidx.wear.compose.material3.AppScaffold
import androidx.wear.compose.material3.TimeSource
import androidx.wear.compose.material3.TimeText
import computer.themachine.app.wear.TodoLink.key
import java.io.File
import java.io.FileOutputStream
import java.util.Locale
import org.json.JSONArray
import org.json.JSONObject
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

private val DRAFT = TodoDraft(
    revision = "r1", digest = "d1", label = "Reply to Sam", via = "email", to = listOf("Sam Okafor"), cc = listOf("Noor Haddad"), subject = "Re: Friday at the studio",
    text = "Hi Sam,\n\nFriday at 14:00 works for me. I'll bring the samples and the two frames we talked about, so you can pick one on the spot.\n\nIs there parking near the studio, or should I take the tram?\n\nSee you then!",
    files = listOf("frames.pdf"), also = listOf("+ your signature"),
)
private val TODO = WatchTodo("a".repeat(16), "Reply to Sam about Friday", "Sam asks if Friday at 14:00 still works", lead = "Write reply", writes = true)
private val WAITING = TodoDetail(
    title = TODO.title, about = "Sam asks if Friday at 14:00 still works, and whether you can bring the samples.\n\nHe needs to book the studio today.",
    lead = TodoLead.DO, leadLabel = "Write reply", writes = true, snooze = listOf("2h" to "In 2 hours, 17:40", "tomorrow" to "Tomorrow, 09:00", "3d" to "Thursday, 09:00", "1w" to "Next week, 09:00"),
    done = true, reject = "Not needed",
)
private val STOPPED = TodoDetail(
    title = "Order the green mug", about = "The Toyshop has the mug in green. You wanted to ask the seller about the size.",
    question = "Toyshop wants you to sign in first.", mood = "needs",
    lead = TodoLead.PHONE, phoneFor = "signin", snooze = WAITING.snooze, done = true, reject = "Not needed",
)
private val CLOCK = object : TimeSource {
    @Composable
    override fun currentTime(): String = "10:09"
}

/** Why it stopped, in the longest languages. */
private val REASONS = mapOf(
    "de" to mapOf(
        "signin" to "Spielzeugladen m\u00F6chte, dass du dich zuerst anmeldest.",
        "connect" to "Die Verbindung zu deinem Kalender ist abgelaufen. Verbinde ihn neu, dann geht es weiter.",
        "page" to "Das Formular ist vorbereitet. Pr\u00FCfe deine Angaben und schick es selbst ab.",
        "file" to "Ich konnte die Datei nicht verschicken. Schau sie dir zuerst an.",
        "retry" to "Ich konnte das nicht abschlie\u00DFen. Du kannst es erneut versuchen oder die Aufgabe \u00E4ndern.",
    ),
    "nl" to mapOf(
        "signin" to "Speelgoedwinkel wil dat je eerst inlogt.",
        "connect" to "De koppeling met je agenda is verlopen. Koppel hem opnieuw, dan ga ik verder.",
        "page" to "Het formulier staat klaar. Controleer je gegevens en verstuur het zelf.",
        "file" to "Ik kon het bestand niet versturen. Bekijk het eerst even.",
        "retry" to "Ik kon dit niet afmaken. Je kunt het opnieuw proberen of het verzoek aanpassen.",
    ),
)
private val CHAT = TodoChat(
    lines = listOf(
        TodoLine("source", "Hi! Does Friday 14:00 still work for you? And could you bring the samples? I have to book the studio today.", "Sam Okafor"),
        TodoLine("steps", "Read the conversation, Checked the calendar"),
        TodoLine("reply", "Friday afternoon is free. I wrote a reply that says yes and asks about parking."),
        TodoLine("you", "Also say I'm bringing the two frames", mine = true),
        TodoLine("reply", "Added. The draft is ready."),
    ),
    cursor = "c1",
)

/** A to-do's pages: its first button, all of its text and chat, and a draft that goes only once it was read. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
abstract class TodoPagesTest(private val size: String) {
    @get:Rule
    val rule = createAndroidComposeRule<ComponentActivity>()

    private fun show(name: String?, content: @Composable () -> Unit) {
        rule.setContent { MachineWearTheme { AppScaffold(timeText = { TimeText(timeSource = CLOCK) }) { content() } } }
        rule.waitForIdle()
        if (name != null) shot(name)
    }

    private fun shot(name: String) {
        rule.waitForIdle()
        if (System.getProperty("captureShots") != "true") return
        val root = rule.activity.window.decorView.rootView
        val out = Bitmap.createBitmap(root.width, root.height, Bitmap.Config.ARGB_8888)
        rule.runOnIdle { Canvas(out).also { it.drawColor(0xFF000000.toInt()) }.let { root.draw(it) } }
        val dir = File(System.getProperty("shotsDir") ?: "shots").also { it.mkdirs() }
        FileOutputStream(File(dir, "todo-$size-$name.png")).use { out.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    @Composable
    private fun Page(open: TodoOpen, actions: TodoActions = TodoActions(onSnoozeTimes = {})) =
        TodoDetailScreen(TODO, true, {}, {}, {}, open = open, actions = actions, nowMs = { 1_000L })

    private fun open(detail: TodoDetail?, chat: TodoChat? = null) = TodoOpen(TODO.id, detail, chat)

    @Test
    fun doItLeadsWithThePhonesWordsAndTalkIsSecond() {
        val pressed = mutableListOf<String>()
        show("1-page") { Page(open(WAITING), TodoActions(onDo = { pressed += it }, onSnoozeTimes = {})) }
        val lead = rule.onNodeWithText("Write reply").assertIsDisplayed().fetchSemanticsNode().boundsInRoot
        assertTrue("Talk is under it", rule.onNodeWithText("Talk").fetchSemanticsNode().boundsInRoot.top > lead.top)
        rule.onNodeWithText("Write reply").performClick()
        assertEquals(listOf("do"), pressed)
        for ((i, label) in listOf("Snooze", "Not needed", "Open on phone").withIndex()) {
            rule.onNode(hasScrollAction()).performScrollToNode(hasText(label))
            rule.onNodeWithText(label).assertExists()
            if (i == 0) shot("2-page-down")
        }
        shot("3-page-end")
    }

    @Test
    fun theFirstButtonIsThereBeforeThePageIs() {
        show(null) { Page(open(null)) }
        rule.onNodeWithText("Write reply").assertIsDisplayed().assertIsEnabled()
    }

    @Test
    fun anOlderMachineKeepsTodaysPageWithItsWholeText() {
        show("9-old") { Page(TodoOpen(TODO.id, old = true, sureOld = true)) }
        rule.onAllNodesWithText("Write reply").fetchSemanticsNodes().let { assertTrue(it.isEmpty()) }
        rule.onNodeWithText(TODO.summary).assertExists()
        rule.onNodeWithText("Talk").assertExists()
    }

    @Test
    fun workingShowsHimAndNoButtonToPressAgain() {
        show("4-working") { Page(open(WAITING.copy(lead = TodoLead.WORKING, look = "type", step = "Writing the reply"))) }
        rule.onNodeWithText("Writing the reply").assertExists()
        rule.onAllNodesWithText("Write reply").fetchSemanticsNodes().let { assertTrue(it.isEmpty()) }
    }

    @Test
    fun whileHeWorksSomethingCanBeAdded() {
        var chat = 0
        show("4b-working-add") { Page(open(WAITING.copy(lead = TodoLead.WORKING, look = "type", step = "Writing the reply", add = "Add something")), TodoActions(onChat = { chat++ })) }
        rule.onNodeWithText("Add something").assertIsDisplayed().performClick()
        assertEquals(1, chat)
    }

    @Test
    fun aDoItStartsAndOnlyMarkDoneHasTheCheck() {
        show("1b-do-it") { Page(open(WAITING.copy(leadLabel = "Do it", writes = false))) }
        rule.onNodeWithText("Do it").assertIsDisplayed()
    }

    @Test
    fun aReadyDraftLeadsAndASendCanBeUndone() {
        val ready = WAITING.copy(lead = TodoLead.DRAFT, leadLabel = "Review and send reply", drafts = listOf(DRAFT))
        val state = mutableStateOf(open(ready))
        show("5-ready") { Page(state.value) }
        rule.onNodeWithText("Review and send reply").assertIsDisplayed()
        rule.runOnIdle { state.value = open(ready).copy(pressed = "send", send = TodoSend(DRAFT, "wear-1234")) }
        rule.waitForIdle()
        rule.onNodeWithText("Sending\u2026").assertExists()
        rule.runOnIdle { state.value = open(ready).copy(send = TodoSend(DRAFT, "wear-1234", undoUntilMs = 9_500L)) }
        rule.waitForIdle()
        rule.onNodeWithText("Sending in 9 s").assertExists()
        rule.onNodeWithText("Undo").assertIsDisplayed()
        rule.onAllNodesWithText("Review and send reply").fetchSemanticsNodes().let { assertTrue(it.isEmpty()) }
        shot("8-undo")
    }

    @Test
    fun sendWaitsUntilTheDraftWasReadToItsEnd() {
        var seen = 0
        var sent = 0
        val state = mutableStateOf(open(WAITING))
        rule.mainClock.autoAdvance = false
        rule.setContent { MachineWearTheme { AppScaffold { DraftScreen(DRAFT, state.value, true, { seen++ }, { sent++ }, {}) } } }
        rule.mainClock.advanceTimeBy(6_000L)
        shot("6-draft")
        assertEquals("only its beginning was on the screen", 0, seen)
        rule.mainClock.autoAdvance = true
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Send"))
        rule.onNodeWithText("Send").assertIsNotEnabled().performClick()
        rule.mainClock.advanceTimeBy(2_000L)
        assertTrue(seen > 0)
        assertEquals(0, sent)
        state.value = state.value.copy(read = setOf(DRAFT.key))
        rule.waitForIdle()
        shot("7-draft-end")
        rule.onNodeWithText("Send").assertIsEnabled().performClick()
        assertEquals(1, sent)
    }

    @Test
    fun aDraftNobodyCanSeeIsNotRead() {
        var seen = 0
        rule.mainClock.autoAdvance = false
        var look by mutableStateOf(WordsLook.OFF_WRIST)
        rule.setContent { MachineWearTheme { AppScaffold { WordsPage(look) { DraftScreen(DRAFT.copy(text = "Yes"), open(WAITING), look.visible, { seen++ }, {}, {}) } } } }
        rule.mainClock.advanceTimeBy(6_000L)
        assertEquals(0, seen)
        rule.onAllNodesWithText("Yes").fetchSemanticsNodes().let { assertTrue(it.isEmpty()) }
        look = WordsLook.DIM // there on an always-on screen, but nobody may be looking
        androidx.compose.runtime.snapshots.Snapshot.sendApplyNotifications() // the clock stands still here
        rule.mainClock.advanceTimeBy(6_000L)
        rule.onNodeWithText("Yes").assertIsDisplayed()
        assertEquals(0, seen)
        look = WordsLook.FULL
        androidx.compose.runtime.snapshots.Snapshot.sendApplyNotifications() // the clock stands still here
        rule.mainClock.advanceTimeBy(6_000L)
        assertTrue("read once it is looked at", seen > 0)
    }

    @Test
    fun theChatShowsEverythingAndHearsAnAnswer() {
        val state = mutableStateOf(open(WAITING, CHAT))
        val hearing = mutableStateOf<Hearing?>(null)
        var heard = 0
        show("10-chat") { TodoChatScreen(TODO.title, state.value, hearing.value, true, false, { heard++ }, {}, {}) }
        rule.onNodeWithText("Added. The draft is ready.").assertIsDisplayed()
        rule.onNodeWithContentDescription("Say something").performClick()
        assertEquals(1, heard)
        hearing.value = Hearing("Make it a bit shorter")
        shot("11-chat-hearing")
        hearing.value = null
        state.value = state.value.copy(pressed = "say", said = "Make it a bit shorter", chat = CHAT.copy(step = "Writing the reply", active = true))
        shot("12-chat-working")
        rule.onNodeWithText("Writing the reply").assertIsDisplayed()
    }

    @Test
    fun aTapOnTheTextStartsAtTheTopOfIt() {
        show("13-read") { TodoChatScreen(TODO.title, open(WAITING, CHAT), null, true, true, {}, {}, {}) }
        rule.onNodeWithText(WAITING.about).assertIsDisplayed()
    }

    @Test
    fun aStopSaysWhyAndItsButtonWhatThePhoneIsFor() {
        var phone = 0
        show("15-signin") { Page(open(STOPPED), TodoActions(onSnoozeTimes = {}, onOnPhone = { phone++ })) }
        rule.onNodeWithText(STOPPED.question).assertIsDisplayed() // whole, not cut
        wholeButton("Sign in on phone")
        rule.onNodeWithText("Sign in on phone").performClick()
        assertEquals(1, phone)
        rule.onAllNodesWithText("Open on phone").fetchSemanticsNodes().let { assertTrue(it.isEmpty()) }
    }

    @Test
    fun aFailedRunLooksSorry() {
        show("16-sorry") { Page(open(STOPPED.copy(question = "I couldn\u2019t finish this. You can try again or change the request.", mood = "sorry", lead = TodoLead.RETRY, leadLabel = "Try again", phoneFor = ""))) }
        wholeButton("Try again")
        assertEquals("sorry", RobotPose.stopped("sorry"))
        assertEquals("needs", RobotPose.stopped("needs"))
        assertNull(RobotPose.stopped(""))
    }

    @Test
    fun theChatEndsWithWhyItStoppedAndTheButton() {
        var phone = 0
        val chat = TodoChat(listOf(TodoLine("you", "Ask if it holds a pint", mine = true), TodoLine("reply", STOPPED.question)))
        show("17-chat-signin") { TodoChatScreen(STOPPED.title, open(STOPPED, chat), null, true, false, {}, {}, {}) { phone++ } }
        rule.onNodeWithText(STOPPED.question).assertIsDisplayed()
        val clock = rule.onAllNodesWithText("10:09").fetchSemanticsNodes().maxOfOrNull { it.boundsInRoot.bottom } ?: 0f
        assertTrue("its first line is on the screen", rule.onNodeWithText(STOPPED.question).fetchSemanticsNode().boundsInRoot.top >= clock)
        wholeButton("Sign in on phone")
        rule.onNodeWithText("Sign in on phone").performClick()
        assertEquals(1, phone)
        rule.onNodeWithContentDescription("Say something").assertDoesNotExist() // the button has their place
        rule.onNode(hasScrollAction()).performTouchInput { swipeDown() }
        rule.onNodeWithContentDescription("Say something").assertIsDisplayed()
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Sign in on phone"))
        shot("17b-chat-scrolled")
        val low = rule.onNodeWithText("Sign in on phone").fetchSemanticsNode().boundsInRoot.bottom
        assertTrue("above the microphone", low <= rule.onNodeWithContentDescription("Say something").fetchSemanticsNode().boundsInRoot.top)
        rule.onNodeWithText("Sign in on phone").performClick()
        assertEquals(2, phone)
    }

    /** The button with these words, whole inside the round screen without scrolling. */
    private fun wholeButton(words: String) {
        val box = rule.onNodeWithText(words).fetchSemanticsNode().boundsInRoot
        val r = rule.onRoot().fetchSemanticsNode().size.width / 2f
        val end = box.height / 2 // round ends
        val far = kotlin.math.hypot(box.width / 2 - end, kotlin.math.abs(box.center.y - r)) + end
        assertTrue("$words: $box in a circle of $r", far <= r)
        assertTrue("$words is ${box.height} high", box.height >= 48 * rule.density.density - 1)
    }

    @Test
    fun everyStopHasItsWholeButtonInTheLongestWordsToo() {
        var shown by mutableStateOf(Triple("de", "signin", 1f))
        var chat by mutableStateOf(false)
        rule.setContent {
            val (language, what, font) = shown
            val config = Configuration(LocalConfiguration.current).apply { setLocale(Locale.forLanguageTag(language)); fontScale = font }
            val context = LocalContext.current.createConfigurationContext(config)
            val said = REASONS.getValue(language).getValue(what)
            val detail = STOPPED.copy(title = if (language == "de") "Die gr\u00FCne Tasse beim Spielzeugladen bestellen" else "De groene mok bestellen bij de speelgoedwinkel", question = said,
                phoneFor = if (what == "retry") "" else what, lead = if (what == "retry") TodoLead.RETRY else TodoLead.PHONE, leadLabel = if (language == "de") "Erneut versuchen" else "Opnieuw proberen")
            CompositionLocalProvider(LocalConfiguration provides config, LocalContext provides context, LocalDensity provides Density(LocalDensity.current.density, font)) {
                MachineWearTheme { AppScaffold(timeText = { TimeText(timeSource = CLOCK) }) { key(shown, chat) {
                    if (chat) TodoChatScreen(detail.title, open(detail, TodoChat(listOf(TodoLine("you", "Frag nach", mine = true), TodoLine("reply", said)))), null, true, false, {}, {}, {})
                    else TodoDetailScreen(TODO, true, {}, {}, {}, open = open(detail), actions = TodoActions(onSnoozeTimes = {}), nowMs = { 1_000L })
                } } }
            }
        }
        for (language in REASONS.keys) for (what in REASONS.getValue(language).keys) for (font in listOf(1f, 1.24f)) for (inChat in listOf(false, true)) {
            if (inChat && what == "retry") continue // said again with the microphone there
            rule.runOnIdle { shown = Triple(language, what, font); chat = inChat }
            shot("18-$language-$what-${if (inChat) "chat" else "page"}-${if (font > 1f) "large" else "normal"}")
            val words = rule.activity.createConfigurationContext(Configuration(rule.activity.resources.configuration).apply { setLocale(Locale.forLanguageTag(language)) })
            wholeButton(if (what == "retry") (if (language == "de") "Erneut versuchen" else "Opnieuw proberen") else words.getString(phoneWords(what)))
        }
    }

    @Test
    fun theSnoozeTimes() {
        var picked = ""
        show("14-snooze") { SnoozeScreen(WAITING.snooze) { picked = it } }
        rule.onNodeWithText("Tomorrow, 09:00").performClick()
        assertEquals("tomorrow", picked)
    }
}

@Config(sdk = [34], qualifiers = "w204dp-h204dp-round-watch-night-xhdpi")
class TodoPages41Test : TodoPagesTest("41")

@Config(sdk = [34], qualifiers = "w228dp-h228dp-round-watch-night-xhdpi")
class TodoPages45Test : TodoPagesTest("45")

/** What the watch asks for a to-do, and what it does with the answers. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
class TodoLinkTest {
    private val context = ApplicationProvider.getApplicationContext<android.content.Context>()
    private val asked = mutableListOf<JSONObject>()
    private var away = false
    private var now = 1_000_000L
    private val carry = TodoLink.carry
    private val clock = TodoLink.clock

    private var buzzes = 0
    private val buzz = RunEnd.buzz

    @Before
    fun setUp() {
        buzzes = 0
        RunEnd.buzz = { buzzes++ }
        RunEnd.clock = { now }
        TodoLink.close()
        TodoLink.carry = { _, body, lost -> asked += body; if (away) lost() }
        TodoLink.clock = { now }
        TodoLink.open(context, TODO.id)
    }

    @After
    fun tearDown() {
        RunEnd.buzz = buzz
        RunEnd.onScreen(context, "")
        TodoLink.close()
        TodoLink.carry = carry
        TodoLink.clock = clock
    }

    private fun answer(ask: JSONObject = asked.last(), ok: Boolean = true, why: String = "", body: JSONObject = JSONObject()) =
        TodoLink.onAnswer(JSONObject().put("rid", ask.getString("rid")).put("kind", ask.getString("kind")).put("ok", ok).put("why", why).put("body", body))

    private val state get() = TodoLink.open.value

    private fun readyDraft(): TodoDraft {
        TodoLink.look(context)
        answer(body = JSONObject().put("title", "x").put("lead", JSONObject().put("kind", "draft").put("label", "Review and send"))
            .put("drafts", JSONArray().put(JSONObject().put("revision", "r1").put("digest", "d1").put("to", JSONArray().put("Sam")).put("text", "Hi"))))
        return state.detail!!.drafts.single()
    }

    @Test
    fun aDraftGoesOnlyAfterTheMachineNotedItWasRead() {
        val draft = readyDraft()
        assertEquals(TodoLead.DRAFT, state.detail!!.lead)
        TodoLink.send(context, draft)
        assertEquals("open", asked.last().getString("kind"))
        TodoLink.seen(context, draft)
        answer(body = JSONObject().put("ok", true))
        TodoLink.send(context, draft)
        assertEquals(listOf("send", "r1", "d1"), listOf("kind", "revision", "digest").map { asked.last().getString(it) })
        val approval = asked.last().getString("approval")
        now += TodoLink.WAIT_MS + 1
        TodoLink.expire()
        assertEquals(TodoLink.SENT_UNSURE, state.why)
        TodoLink.send(context, draft) // pressed again: the same send
        assertEquals(approval, asked.last().getString("approval"))
        answer(body = JSONObject().put("status", "queued").put("seconds", 10))
        assertEquals(now + 10_000L, state.send!!.undoUntilMs)
        val count = asked.size
        TodoLink.send(context, draft)
        assertEquals("not twice", count, asked.size)
        TodoLink.undo(context)
        assertEquals(approval, asked.last().getString("approval"))
        answer(body = JSONObject().put("status", "cancelled"))
        assertTrue(state.send!!.undone)
    }

    @Test
    fun aDraftThatChangedIsReadAgain() {
        val draft = readyDraft()
        TodoLink.seen(context, draft)
        answer(body = JSONObject().put("ok", true))
        TodoLink.send(context, draft)
        answer(body = JSONObject().put("status", "changed"))
        assertEquals(TodoLink.WHY_CHANGED, state.why)
        assertTrue(state.read.isEmpty())
        assertNull(state.send)
    }

    @Test
    fun aLookFromBeforeAPressDoesNotTakeItBack() {
        readyDraft()
        TodoLink.look(context)
        val early = asked.last()
        TodoLink.press(context, "do")
        TodoLink.press(context, "do")
        assertEquals("one press at a time", 1, asked.count { it.optString("do") == "do" })
        answer(asked.last())
        assertEquals(TodoLead.WORKING, state.detail!!.lead)
        answer(early, body = JSONObject().put("title", "x").put("lead", JSONObject().put("kind", "do")))
        assertEquals(TodoLead.WORKING, state.detail!!.lead)
    }

    @Test
    fun aPressWithoutAnAnswerIsTheSamePressAgain() {
        away = true
        TodoLink.press(context, "do")
        assertEquals(TodoLink.WHY_AWAY, state.why)
        val id = asked.last().getString("decision_id")
        away = false
        TodoLink.press(context, "do")
        assertEquals(id, asked.last().getString("decision_id"))
        assertEquals("do", state.pressed)
        answer()
        TodoLink.press(context, "do")
        assertFalse(id == asked.last().getString("decision_id"))
    }

    @Test
    fun anOlderMachineShowsTodaysPageFromTheFirstMoment() {
        assertTrue("before any answer", state.old)
        TodoLink.look(context)
        answer(ok = false, why = "reach")
        assertEquals("nothing said about a page it may not have", "", state.why)
        TodoLink.look(context)
        answer(ok = false, why = "old")
        assertTrue(state.old && state.sureOld)
        TodoLink.close()
        TodoLink.open(context, TODO.id)
        assertTrue(state.old)
        TodoLink.look(context)
        now += TodoLink.WAIT_MS + 1
        TodoLink.expire() // an older phone app: no answer at all
        assertTrue(state.sureOld)
    }

    @Test
    fun aMachineWithThePagesIsRememberedUntilItSaysOtherwise() {
        readyDraft()
        assertFalse(state.old)
        TodoLink.close()
        TodoLink.open(context, "b".repeat(16))
        assertFalse(state.old)
        TodoLink.look(context)
        answer(ok = false, why = "old") // signed in to an older one
        TodoLink.close()
        TodoLink.open(context, TODO.id)
        assertTrue(state.old)
    }

    @Test
    fun markedOffThePageClosesAndNothingIsKept() {
        readyDraft()
        TodoLink.press(context, "reject")
        answer()
        assertTrue(state.gone)
        TodoLink.close()
        assertEquals(TodoOpen(), state)
    }

    private fun looks(kind: String) {
        TodoLink.look(context)
        answer(body = JSONObject().put("title", "x").put("mood", "needs").put("lead", JSONObject().put("kind", kind).put("what", "signin")))
    }

    private fun ended(id: String = TODO.id) = RunEnd.arrived(context, JSONObject().put("id", id).put("title", "Order the green mug").put("body", "Toyshop wants you to sign in."))

    private val notices get() = shadowOf(context.getSystemService(NotificationManager::class.java))

    @Test
    fun aRunStartedHereIsFeltOnceWhenItEnds() {
        looks("phone")
        assertEquals("nothing was started here", 0, buzzes)
        assertEquals("signin" to "needs", state.detail!!.phoneFor to state.detail!!.mood)
        RunEnd.onScreen(context, TODO.id)
        TodoLink.say(context, "Ask the seller")
        assertEquals("1", asked.last().getString("tells"))
        answer()
        looks("working")
        assertEquals(0, buzzes)
        looks("phone")
        looks("phone")
        ended() // the phone's word for the same end
        assertEquals(1, buzzes)
        assertEquals(0, notices.size())
    }

    @Test
    fun awayFromItsPageTheReasonIsANotificationThatGoesOnceItIsOpened() {
        ended()
        val shown = notices.getNotification(TODO.id, 0)
        assertEquals("Toyshop wants you to sign in.", shown.extras.getCharSequence("android.text").toString())
        assertEquals("nothing of it while locked", "The Machine", shown.publicVersion.extras.getCharSequence("android.title").toString())
        ended("../x")
        assertEquals(1, notices.size())
        RunEnd.onScreen(context, TODO.id)
        assertEquals(0, notices.size())
    }

    @Test
    fun aDraftIsReadFromItsTopToItsEndForAMoment() {
        val gate = ReadGate()
        assertFalse(gate.look(true, false, 5_000L))
        assertTrue(gate.look(false, true, 0L))
        assertFalse(ReadGate().look(true, true, 1_000L))
    }
}
