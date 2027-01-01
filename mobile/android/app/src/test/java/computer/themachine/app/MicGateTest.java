package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

/**
 * MicGate: a microphone request only right after the Machine's main frame said so (Android's PermissionRequest names
 * no frame, so a same-origin iframe asking on its own is refused), and the phone's answer only for the request it was
 * asked for.
 */
public class MicGateTest {

    private static final String[] AUDIO = { MicOrigin.AUDIO };
    private static final String WANT = "https://desk.tail1234.ts.net";
    private static final String HOST = "desk.tail1234.ts.net";

    private static MicGate.Step ask(MicGate g, Object req, long now, boolean permitted) {
        return g.request(req, AUDIO, WANT, "https", HOST, -1, now, permitted);
    }

    @Test
    public void onlyRightAfterTheMainFrameSaidSo() {
        MicGate g = new MicGate();
        assertEquals(MicGate.Step.DENY, ask(g, "frame", 1000, true)); // an iframe asking on its own
        g.intent(1000);
        assertEquals(MicGate.Step.GRANT, ask(g, "main", 1010, true));
        assertEquals(MicGate.Step.DENY, ask(g, "frame", 1020, true)); // one request per word
        g.intent(2000);
        assertEquals(MicGate.Step.DENY, ask(g, "late", 2000 + MicGate.INTENT_MS + 1, true));
        g.intent(5000);
        assertEquals(MicGate.Step.DENY, ask(g, "clock", 4999, true));
    }

    @Test
    public void theWordNeverWidensTheOriginRule() {
        MicGate g = new MicGate();
        g.intent(0);
        assertEquals(MicGate.Step.DENY, g.request("x", AUDIO, WANT, "https", "other.tail1234.ts.net", -1, 1, true));
        g.intent(0);
        assertEquals(MicGate.Step.DENY, g.request("x", new String[] { "android.webkit.resource.VIDEO_CAPTURE" }, WANT, "https", HOST, -1, 1, true));
        g.intent(0);
        assertEquals(MicGate.Step.DENY, g.request("x", AUDIO, null, "https", HOST, -1, 1, true));
    }

    @Test
    public void theAnswerGoesOnlyToTheRequestItWasFor() {
        MicGate g = new MicGate();
        g.intent(0);
        assertEquals(MicGate.Step.ASK, ask(g, "first", 1, false));
        g.intent(2);
        assertEquals(MicGate.Step.DENY, ask(g, "second", 3, false)); // while the phone asks, nobody else
        g.intent(4);
        assertEquals(MicGate.Step.DENY, ask(g, "third", 5, true));
        MicGate.Answer a = g.answered(true, WANT);
        assertEquals("first", a.request);
        assertTrue(a.grant);
        g.intent(6);
        assertEquals(MicGate.Step.GRANT, ask(g, "next", 7, true)); // the question is over
    }

    @Test
    public void aCanceledRequestGetsNothingAndStillBlocksUntilTheAnswer() {
        MicGate g = new MicGate();
        g.intent(0);
        assertEquals(MicGate.Step.ASK, ask(g, "first", 1, false));
        g.canceled("someone else");
        g.canceled("first");
        g.intent(2);
        assertEquals(MicGate.Step.DENY, ask(g, "second", 3, false));
        MicGate.Answer a = g.answered(true, WANT);
        assertNull(a.request);
        assertFalse(a.grant);
    }

    @Test
    public void aNoOrAnotherSavedMachineDenies() {
        MicGate g = new MicGate();
        g.intent(0);
        assertEquals(MicGate.Step.ASK, ask(g, "first", 1, false));
        MicGate.Answer no = g.answered(false, WANT);
        assertEquals("first", no.request);
        assertFalse(no.grant);
        g.intent(2);
        assertEquals(MicGate.Step.ASK, ask(g, "again", 3, false));
        MicGate.Answer moved = g.answered(true, "https://sam.app.themachine.computer");
        assertEquals("again", moved.request);
        assertFalse(moved.grant);
        g.intent(4);
        assertEquals(MicGate.Step.ASK, ask(g, "gone", 5, false));
        assertFalse(g.answered(true, null).grant);
        assertNull(g.answered(true, WANT).request); // no question open: nothing to answer
    }

    @Test
    public void theCameraHasItsOwnGateForVideoAlone() {
        String[] video = { MicOrigin.VIDEO };
        MicGate c = new MicGate(MicOrigin.VIDEO);
        assertEquals(MicGate.Step.DENY, c.request("frame", video, WANT, "https", HOST, -1, 1, true)); // nobody said so
        c.intent(0);
        assertEquals(MicGate.Step.GRANT, c.request("main", video, WANT, "https", HOST, -1, 1, true));
        c.intent(0);
        assertEquals(MicGate.Step.DENY, c.request("sound", new String[] { MicOrigin.VIDEO, MicOrigin.AUDIO }, WANT, "https", HOST, -1, 1, true));
        c.intent(0);
        assertEquals(MicGate.Step.DENY, c.request("mic", AUDIO, WANT, "https", HOST, -1, 1, true));
        c.intent(0);
        assertEquals(MicGate.Step.DENY, c.request("other", video, WANT, "https", "other.tail1234.ts.net", -1, 1, true));
        c.intent(0);
        assertEquals(MicGate.Step.ASK, c.request("first", video, WANT, "https", HOST, -1, 1, false));
        assertFalse(c.answered(false, WANT).grant);
    }
}
