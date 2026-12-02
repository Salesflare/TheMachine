package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import java.util.HashMap;
import java.util.Map;
import org.junit.Test;

/** The phone's pairing with its Machine, where its uploads go and which queued lines they take (Pairing), over the
 *  link file's keys as PhoneLink keeps them. All names, slugs, tokens and notifications are made up. */
public class PairingTest {

    private static final String NAME = "https://sam.app.themachine.computer/";
    private static final String RENAMED = "https://robin.app.themachine.computer/";
    private static final String SLUG = "m7k2q9x4.app.themachine.computer";
    private static final String OTHER_SLUG = "z9z9z9z9.app.themachine.computer";
    private static final String OWN = "https://machine.tail1234.ts.net/";
    private static final String UPLOAD = "api/phone/notifications";
    private static final String TOKEN = "tmph1_" + "A".repeat(43), TOKEN2 = "tmph1_" + "B".repeat(43), TOKEN3 = "tmph1_" + "C".repeat(43);
    private static final String ID1 = "pr_" + "1".repeat(32), ID2 = "pr_" + "2".repeat(32), ID3 = "pr_" + "3".repeat(32);
    private static final String DEVICE = "ph_00000000000000aa";
    private static final String LINE = "{\"key\":\"k1\",\"package\":\"com.example.chat\",\"posted_at_ms\":1}";
    private static final long NOW = 1_700_000_000_000L;

    /** A phone the owner paired with this Machine: their yes on the app's screen, then the token from the signed-in
     *  page with the slug the cloud named around the register. */
    private static Map<String, Object> paired(String machine, String slug, String token, String id) {
        Map<String, Object> link = new HashMap<>();
        link.put("consent", machine);
        Pairing.said(link, "notes", NOW);
        assertEquals(Pairing.Kept.OTHER, Pairing.keep(link, token, DEVICE, machine, slug, id, NOW));
        return link;
    }

    @Test
    public void aNewHostedPairingIsBoundToTheSlugItWasRegisteredWith() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        Pairing p = Pairing.of(link, NAME, "unused");
        assertEquals("https://" + SLUG + "/" + UPLOAD, p.target(UPLOAD));
        assertFalse(p.repair());
        assertTrue(Pairing.bound(link));
        assertFalse(Pairing.repairDue(link, p));
    }

    @Test
    public void aHostedTokenWithoutASlugIsNeverKept() {
        Map<String, Object> link = new HashMap<>();
        link.put("consent", NAME);
        Pairing.said(link, "notes", NOW);
        for (String bad : new String[] {null, "", "evil.example.com", "a.b.app.themachine.computer"}) {
            assertEquals(bad, Pairing.Kept.REFUSED, Pairing.keep(link, TOKEN, DEVICE, NAME, bad, ID1, NOW));
        }
        assertNull(Pairing.text(link, Pairing.TOKEN));
        assertNull(Pairing.of(link, NAME, "unused"));
        // no yes for this Machine at all: nothing kept either
        Map<String, Object> none = new HashMap<>();
        assertEquals(Pairing.Kept.REFUSED, Pairing.keep(none, TOKEN, DEVICE, NAME, SLUG, ID1, NOW));
    }

    @Test
    public void aLegacyHostedPairingKeepsUploadingToItsNameAndAsksOnceToBePairedAgain() {
        Map<String, Object> link = new HashMap<>(); // as an earlier version kept it: no id, no slug
        link.put("consent", NAME);
        link.put("token", TOKEN);
        link.put("machine", NAME);
        Pairing p = Pairing.of(link, NAME, ID1);
        assertEquals(ID1, p.id);
        assertTrue(p.repair());
        assertEquals("https://sam.app.themachine.computer/" + UPLOAD, p.target(UPLOAD)); // as before: never anywhere new
        assertTrue(p.owns(LINE)); // its untagged lines are its own
        assertTrue(Pairing.repairDue(link, p));
        assertFalse(Pairing.repairDue(link, Pairing.of(link, NAME, "unused"))); // once
        assertFalse(Pairing.bound(link)); // a yes said before doesn't go straight on: the app's screen asks again
    }

    @Test
    public void rePairingALegacyPhoneNeedsAFreshYesAndTakesItsBacklogAlong() {
        Map<String, Object> link = new HashMap<>();
        link.put("consent", NAME);
        link.put("token", TOKEN);
        link.put("machine", NAME);
        Pairing.of(link, NAME, ID1);
        // a register without the app's screen just now: asked again; the legacy pairing and its backlog stay
        assertEquals(Pairing.Kept.ASK_AGAIN, Pairing.keep(link, TOKEN2, DEVICE, NAME, SLUG, ID2, NOW));
        assertNull(Pairing.text(link, "consent"));
        assertTrue(Pairing.kept(link, LINE));
        // with the yes said on the screen: a new pairing, bound to the slug, and the backlog goes on to it (the same
        // account; its Machine wasn't known to be another)
        link.put("consent", NAME);
        Pairing.said(link, "notes", NOW);
        assertEquals(Pairing.Kept.OTHER, Pairing.keep(link, TOKEN2, DEVICE, NAME, SLUG, ID2, NOW + 1000));
        Pairing p = Pairing.of(link, NAME, "unused");
        assertEquals("https://" + SLUG + "/" + UPLOAD, p.target(UPLOAD));
        assertTrue(p.owns(LINE));
        assertTrue(p.owns(Pairing.tag(ID1, LINE)));
        assertTrue(p.owns(Pairing.tag(ID2, LINE)));
        assertTrue(Pairing.kept(link, LINE));
    }

    @Test
    public void rePairingToAnotherMachineAsksAgainResetsCallsAndLeavesTheQueueBehind() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        link.put("calls", NAME);
        link.put("calls_machine", NAME);
        link.put("calls_after", "41");
        link.put("calls_since", "1");
        String queued = Pairing.tag(ID1, LINE);
        // the name now shows another Machine; the page registers there with a yes said before: nothing of it is kept
        assertEquals(Pairing.Kept.ASK_AGAIN, Pairing.keep(link, TOKEN2, DEVICE, NAME, OTHER_SLUG, ID2, NOW));
        assertNull(Pairing.text(link, Pairing.TOKEN));
        assertNull(Pairing.text(link, "consent"));
        assertNull(Pairing.text(link, "calls_after"));
        assertFalse(Pairing.kept(link, queued));
        // the owner says yes to notifications and calls again, on the app's screens, just now
        link.put("consent", NAME);
        Pairing.said(link, "notes", NOW);
        PhoneCalls.consent(Pairing.calls(link), NAME, NOW);
        link.put("calls_after", "41"); // as if where the Machine before stood were still there
        Pairing.said(link, "calls", NOW);
        assertEquals(Pairing.Kept.OTHER, Pairing.keep(link, TOKEN2, DEVICE, NAME, OTHER_SLUG, ID2, NOW + 1000));
        assertNull(Pairing.text(link, "calls_after")); // where reading stands starts afresh
        assertEquals(NAME, Pairing.text(link, "calls"));
        Pairing p = Pairing.of(link, NAME, "unused");
        assertEquals("https://" + OTHER_SLUG + "/" + UPLOAD, p.target(UPLOAD));
        assertFalse(p.owns(queued));
        assertFalse(Pairing.kept(link, queued));
    }

    @Test
    public void onlyTheYesSaidJustNowGoesToAnotherMachine() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        link.put("calls", NAME);
        link.put("calls_machine", NAME);
        // only the calls screen just now (the notes yes is from before): notifications don't go to the new Machine
        Pairing.said(link, "calls", NOW);
        assertEquals(Pairing.Kept.OTHER, Pairing.keep(link, TOKEN2, DEVICE, NAME, OTHER_SLUG, ID2, NOW));
        assertNull(Pairing.text(link, "consent"));
        assertEquals(NAME, Pairing.text(link, "calls"));
        assertFalse(Pairing.kept(link, Pairing.tag(ID1, LINE))); // the Machine before's queue never goes to it
        // a yes said too long ago counts for nothing
        Map<String, Object> old = paired(NAME, SLUG, TOKEN, ID1);
        Pairing.said(old, "notes", NOW);
        assertEquals(Pairing.Kept.ASK_AGAIN, Pairing.keep(old, TOKEN2, DEVICE, NAME, OTHER_SLUG, ID2, NOW + Pairing.SAID_FOR));
    }

    @Test
    public void aNewTokenForTheSameSlugKeepsTheYesCallsAndEveryEarlierPairingsQueue() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        link.put("calls", NAME);
        link.put("calls_machine", NAME);
        link.put("calls_after", "41");
        String first = Pairing.tag(ID1, LINE);
        // set up again twice on the same Machine, no screen in between
        assertEquals(Pairing.Kept.SAME, Pairing.keep(link, TOKEN2, DEVICE, NAME, SLUG, ID2, NOW));
        String second = Pairing.tag(ID2, LINE);
        assertEquals(Pairing.Kept.SAME, Pairing.keep(link, TOKEN3, DEVICE, NAME, SLUG, ID3, NOW));
        Pairing p = Pairing.of(link, NAME, "unused");
        assertEquals(ID3, p.id);
        assertTrue(p.owns(first));
        assertTrue(p.owns(second));
        assertTrue(Pairing.kept(link, first));
        assertEquals("41", Pairing.text(link, "calls_after"));
        assertEquals(NAME, Pairing.text(link, "consent"));
        // never more than OWN_MAX pairings back
        for (int i = 0; i < Pairing.OWN_MAX; i++) Pairing.keep(link, TOKEN2, DEVICE, NAME, SLUG, "pr_" + String.format("%032x", i + 9), NOW);
        assertFalse(Pairing.kept(link, first));
    }

    @Test
    public void queuedLinesGoOnlyWithThePairingTheyWereQueuedFor() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(p.owns(Pairing.tag(ID1, LINE)));
        assertFalse(p.owns(Pairing.tag(ID2, LINE)));
        assertFalse(p.owns(LINE)); // untagged lines belong only to a legacy pairing
        assertEquals(LINE, Pairing.lineOf(Pairing.tag(ID1, LINE)));
        assertTrue(Pairing.wellFormed(Pairing.tag(ID1, LINE)));
        assertTrue(Pairing.wellFormed(LINE));
        assertFalse(Pairing.wellFormed("pr_x " + LINE));
        assertFalse(Pairing.wellFormed(ID1 + " not json"));
    }

    @Test
    public void aStartedSignInStopsTheRunAtItsNextRequestAndHoldsTheUploads() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        Pairing p = Pairing.of(link, NAME, "unused"); // a run took its snapshot, then paused between batches
        assertTrue(p.fresh(link));
        Pairing.signingIn(link);
        assertFalse(p.fresh(link)); // its next request (or the answer of the one on its way) counts for nothing
        Pairing held = Pairing.of(link, NAME, "unused");
        assertNull(held.target(UPLOAD)); // nothing goes during the sign-in
        assertTrue(Pairing.opened(link)); // the dashboard loaded signed in: a run goes now
        assertFalse(p.fresh(link)); // the run from before the sign-in stays stopped
        assertFalse(held.fresh(link));
        Pairing after = Pairing.of(link, NAME, "unused");
        assertTrue(after.fresh(link));
        assertEquals("https://" + SLUG + "/" + UPLOAD, after.target(UPLOAD));
        assertFalse(Pairing.opened(link)); // no sign-in under way: nothing
    }

    @Test
    public void anAddressOrPairingChangeStopsARunOnItsWay() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        Pairing p = Pairing.of(link, NAME, "unused");
        Pairing.moved(link, NAME, RENAMED);
        assertFalse(p.fresh(link));
        Map<String, Object> again = paired(NAME, SLUG, TOKEN, ID1);
        Pairing q = Pairing.of(again, NAME, "unused");
        Pairing.keep(again, TOKEN2, DEVICE, NAME, SLUG, ID2, NOW);
        assertFalse(q.fresh(again));
        assertFalse(q.current(again));
    }

    @Test
    public void aSignInAtAnotherNamePausesUntilThePhoneIsPairedAgainThere() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        assertTrue(Pairing.moved(link, NAME, RENAMED)); // not taken as a rename: the caller says "pair again" once
        Pairing p = Pairing.of(link, RENAMED, "unused");
        assertNull(p.target(UPLOAD)); // nothing goes, not even to the slug
        assertTrue(Pairing.kept(link, Pairing.tag(ID1, LINE))); // the queue stays
        assertEquals(RENAMED, Pairing.text(link, "consent"));
        // paired again there: the same slug picks up where it stopped
        assertEquals(Pairing.Kept.SAME, Pairing.keep(link, TOKEN2, DEVICE, RENAMED, SLUG, ID2, NOW));
        Pairing q = Pairing.of(link, RENAMED, "unused");
        assertEquals("https://" + SLUG + "/" + UPLOAD, q.target(UPLOAD));
        assertTrue(q.owns(Pairing.tag(ID1, LINE)));
    }

    @Test
    public void aSignInAtAnotherNamePausesALegacyPairingSoItsTokenNeverGoesThere() {
        Map<String, Object> link = new HashMap<>();
        link.put("consent", NAME);
        link.put("token", TOKEN);
        link.put("machine", NAME);
        Pairing.of(link, NAME, ID1);
        assertTrue(Pairing.moved(link, NAME, RENAMED));
        assertNull(Pairing.of(link, RENAMED, "unused").target(UPLOAD));
        assertTrue(Pairing.kept(link, LINE));
    }

    @Test
    public void signingOutDropsTheTokenSlugQueueYesAndCallsTogether() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        link.put("calls", NAME);
        link.put("calls_after", "41");
        Pairing.unlink(link);
        for (String key : new String[] {Pairing.TOKEN, Pairing.ID, Pairing.HOST, Pairing.BOUND, Pairing.OWN, "consent", "calls", "calls_after", "device"}) {
            assertNull(key, link.get(key));
        }
        assertFalse(Pairing.kept(link, Pairing.tag(ID1, LINE)));
    }

    @Test
    public void aPhoneRemovedOnTheMachineKeepsTheBoundMachineSoPairingItAgainNeedsNoNewScreen() {
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        Pairing.forget(link, true);
        assertNull(Pairing.of(link, NAME, "unused"));
        assertFalse(Pairing.kept(link, Pairing.tag(ID1, LINE)));
        assertEquals(Pairing.Kept.SAME, Pairing.keep(link, TOKEN2, DEVICE, NAME, SLUG, ID2, NOW));
    }

    @Test
    public void aMachineOfTheirOwnUploadsToItsAddressBoundToIt() {
        Map<String, Object> link = paired(OWN, null, TOKEN, ID1);
        Pairing p = Pairing.of(link, OWN, "unused");
        assertEquals(PushText.route(OWN, UPLOAD), p.target(UPLOAD));
        assertFalse(p.repair());
        assertEquals(Pairing.Kept.SAME, Pairing.keep(link, TOKEN2, DEVICE, OWN, "ignored.app.themachine.computer", ID2, NOW));
        assertNull(Pairing.text(link, Pairing.HOST));
        assertTrue(Pairing.of(link, OWN, "unused").owns(Pairing.tag(ID1, LINE)));
    }

    @Test
    public void noTokenNoYesOrAnotherMachineSavedMeansNoPairing() {
        assertNull(Pairing.of(new HashMap<>(), NAME, "unused"));
        Map<String, Object> link = paired(NAME, SLUG, TOKEN, ID1);
        assertNull(Pairing.of(link, OWN, "unused"));
        assertNull(Pairing.of(link, null, "unused"));
        link.remove("consent");
        assertNull(Pairing.of(link, NAME, "unused"));
    }
}
