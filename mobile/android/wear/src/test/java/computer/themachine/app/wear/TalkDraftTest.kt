package computer.themachine.app.wear

import android.graphics.Bitmap
import android.graphics.Canvas
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.assertIsEnabled
import androidx.compose.ui.test.assertIsNotEnabled
import androidx.compose.ui.test.hasScrollAction
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollToNode
import androidx.test.core.app.ApplicationProvider
import java.io.File
import java.io.FileOutputStream
import org.json.JSONArray
import org.json.JSONObject
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/** The voice's service ended the call while a draft waited for an OK: Talk goes on, and the draft's page opens over it. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
abstract class TalkDraftTest(private val size: String) {
    @get:Rule
    val rule = createAndroidComposeRule<MainActivity>()

    private val id = "a".repeat(16)
    private val asked = mutableListOf<JSONObject>()
    private val carry = TodoLink.carry
    private val live = LiveTalkUiState.Live(main = true, todoId = id, todoTitle = "Reply to Sam about Friday", elapsedSecs = 252, startedElapsedMs = 1L)

    @Before
    fun setUp() {
        TodoLink.close()
        TodoLink.carry = { _, body, _ -> asked += body }
        rule.runOnIdle {
            WatchStore.setLiveTalkState(live)
            WatchStore.addTalkWords(
                listOf(TalkLine.Said("t1", true, "Read it to me and send it."), TalkLine.Said("t2", false, "Shall I send this to Sam by email?")), "",
            )
        }
    }

    @After
    fun tearDown() {
        TodoLink.close()
        TodoLink.carry = carry
        WatchStore.setLiveTalkState(LiveTalkUiState.Idle)
        WatchStore.setTalkOpen(false)
    }

    private fun shot(name: String) {
        rule.waitForIdle()
        if (System.getProperty("captureShots") != "true") return
        val root = rule.activity.window.decorView.rootView
        val out = Bitmap.createBitmap(root.width, root.height, Bitmap.Config.ARGB_8888)
        rule.runOnIdle { Canvas(out).also { it.drawColor(0xFF000000.toInt()) }.let { root.draw(it) } }
        val dir = File(System.getProperty("shotsDir") ?: "shots").also { it.mkdirs() }
        FileOutputStream(File(dir, "draft-$size-$name.png")).use { out.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    private fun answer(kind: String, body: JSONObject) {
        rule.waitUntil(5_000L) { asked.any { it.getString("kind") == kind } }
        val ask = asked.last { it.getString("kind") == kind }
        rule.runOnIdle { TodoLink.onAnswer(JSONObject().put("rid", ask.getString("rid")).put("kind", kind).put("ok", true).put("body", body)) }
        rule.waitForIdle()
    }

    private fun todo(vararg drafts: String) = JSONObject().put("title", "Reply to Sam about Friday").put("about", "Sam asks if Friday at 14:00 still works.")
        .put("lead", JSONObject().put("kind", "draft").put("label", "Review and send reply"))
        .put("drafts", JSONArray().apply {
            for (rev in drafts) put(
                JSONObject().put("revision", rev).put("digest", "d$rev").put("label", "Reply $rev").put("to", JSONArray().put("Sam Okafor"))
                    .put("subject", "Re: Friday at the studio").put("text", "Hi Sam,\n\nFriday at 14:00 works for me. I'll bring the samples.\n\nSee you then!"),
            )
        })

    @Test
    fun theDraftOpensOverTalkAndOnlyItsOwnSendSendsIt() {
        // The call ended: the same screen, the words stay
        rule.runOnIdle { WatchStore.setLiveTalkState(LiveTalkLogic.reducePhoneState(live, PhoneTalkStateUpdate("connecting", again = true), 1L)) }
        rule.runOnIdle { WatchStore.setTalkDraft(id) }
        rule.onNodeWithText("Shall I send this to Sam by email?").assertIsDisplayed()
        rule.onNodeWithText("4:12", substring = true).assertExists() // the time stays where it was
        shot("1-back")
        rule.runOnIdle { WatchStore.setLiveTalkState(live) }
        answer("open", todo("r1"))
        assertEquals("", WatchStore.talkDraft.value)
        assertTrue(WatchStore.liveTalkState.value is LiveTalkUiState.Live)
        shot("2-draft")
        rule.onNode(hasScrollAction()).performScrollToNode(hasText("Send"))
        rule.onNodeWithText("Send").assertIsNotEnabled()
        answer("seen", JSONObject().put("ok", true))
        assertTrue("nothing went by itself", asked.none { it.getString("kind") == "send" })
        shot("3-draft-read")
        rule.onNodeWithText("Send").assertIsEnabled().performClick()
        assertEquals(1, asked.count { it.getString("kind") == "send" })
        answer("send", JSONObject().put("status", "queued").put("seconds", 10))
        rule.onNodeWithText("Undo").assertIsDisplayed() // the to-do's page, also when the watch's list doesn't have it
        shot("4-sending")
        // Back is Talk, with its words
        rule.runOnIdle { rule.activity.onBackPressedDispatcher.onBackPressed() }
        rule.onNodeWithText("Shall I send this to Sam by email?").assertIsDisplayed()
        assertEquals(live, WatchStore.liveTalkState.value)
    }

    @Test
    fun backFromTheDraftIsTalkAndSeveralDraftsShowTheTodo() {
        rule.runOnIdle { WatchStore.setTalkDraft(id) }
        answer("open", todo("r1"))
        rule.onNodeWithText("Shall I send this to Sam by email?").assertDoesNotExist()
        rule.runOnIdle { rule.activity.onBackPressedDispatcher.onBackPressed() }
        rule.onNodeWithText("Shall I send this to Sam by email?").assertIsDisplayed()
        asked.clear()
        rule.runOnIdle { WatchStore.setTalkDraft(id) }
        answer("open", todo("r1", "r2"))
        rule.onNodeWithText("Reply r1").assertExists()
    }
}

@Config(sdk = [34], qualifiers = "w204dp-h204dp-round-watch-night-xhdpi")
class TalkDraft41Test : TalkDraftTest("41")

@Config(sdk = [34], qualifiers = "w228dp-h228dp-round-watch-night-xhdpi")
class TalkDraft45Test : TalkDraftTest("45")
