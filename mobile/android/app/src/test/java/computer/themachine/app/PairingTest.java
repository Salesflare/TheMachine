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
    private static final String TOKEN = "tmph1_" + "A".repeat(43), TOKEN2 = "tmph1_" + "B".repeat(43);
    private static final String ID1 = "pr_" + "1".repeat(32), ID2 = "pr_" + "2".repeat(32), ID3 = "pr_" + "3".repeat(32);
    private static final String LINE = "{\"key\":\"k1\",\"package\":\"com.example.chat\",\"posted_at_ms\":1}";
    private static final String UNKNOWN = "{\"error\": \"unknown_phone\"}";
    private static final long NOW = 1_700_000_000_000L;

    private static String answer(String host) {
        return "{\"host\": \"" + host + "\"}";
    }

    /** A phone the owner paired with this Machine: their yes, then the token from the signed-in page. */
    private static Map<String, Object> paired(String machine, String token, String id) {
        Map<String, Object> link = new HashMap<>();
        link.put("consent", machine);
        Pairing.keep(link, token, "ph_00000000000000aa", machine, id);
        return link;
    }

    /** The slug found: the dashboard names it, the Machine there takes the token (or it confirms the one kept). */
    private static Pairing confirmed(Map<String, Object> link, String machine, String slug) {
        Pairing p = Pairing.of(link, machine, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        Pairing.Lookup said = Pairing.answer(link, p, 200, answer(slug));
        if (said == Pairing.Lookup.CANDIDATE) {
            Pairing q = Pairing.of(link, machine, "unused");
            assertEquals("https://" + slug + "/" + UPLOAD, q.probe(UPLOAD));
            assertEquals(Pairing.Probe.CONFIRMED, Pairing.probed(link, q, 200, "{\"accepted\": 0, \"duplicates\": 0}"));
        } else assertEquals(Pairing.Lookup.SAVED, said);
        return Pairing.of(link, machine, "unused");
    }

    private static Pairing confirmed(Map<String, Object> link, String machine) {
        return confirmed(link, machine, SLUG);
    }

    @Test
    public void aNewHostedPairingUploadsNothingUntilTheMachineThereTakesItsToken() {
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(p.needsLookup());
        assertNull(p.target(UPLOAD)); // held: never the name
        assertNull(p.probe(UPLOAD));
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals(Pairing.Lookup.CANDIDATE, Pairing.answer(link, p, 200, answer(SLUG)));
        Pairing q = Pairing.of(link, NAME, "unused");
        assertNull(q.target(UPLOAD)); // named by the dashboard only: still held
        assertEquals("https://" + SLUG + "/" + UPLOAD, q.probe(UPLOAD)); // the probe goes to the slug, never the name
        assertEquals(Pairing.Probe.CONFIRMED, Pairing.probed(link, q, 200, "{}"));
        Pairing r = Pairing.of(link, NAME, "unused");
        assertEquals("https://" + SLUG + "/" + UPLOAD, r.target(UPLOAD));
        assertFalse(r.needsLookup());
        assertFalse(Pairing.ask(link, r, NOW + 10 * UploadHost.RETRY)); // never asked again
    }

    @Test
    public void aFailedLookupHoldsTheUploadsKeepsTheTokenAndSaysSignInOnce() {
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals(Pairing.Lookup.SIGNED_OUT, Pairing.answer(link, p, 401, "{\"error\": \"signed out\"}"));
        assertNull(Pairing.of(link, NAME, "unused").target(UPLOAD));
        assertNull(Pairing.of(link, NAME, "unused").probe(UPLOAD)); // and no probe either: nothing goes anywhere
        assertEquals(TOKEN, Pairing.text(link, Pairing.TOKEN)); // nothing ended: the queue and token stay
        assertFalse(Pairing.ask(link, p, NOW + UploadHost.RETRY - 1)); // an hour between asks
        assertTrue(Pairing.ask(link, p, NOW + UploadHost.RETRY));
        assertEquals(Pairing.Lookup.WAIT, Pairing.answer(link, p, 302, "")); // said once
        // a cloud without the route yet, or offline: waits quietly, no sign-in asked
        Map<String, Object> quiet = paired(NAME, TOKEN, ID2);
        Pairing r = Pairing.of(quiet, NAME, "unused");
        assertEquals(Pairing.Lookup.WAIT, Pairing.answer(quiet, r, 404, ""));
        assertEquals(Pairing.Lookup.WAIT, Pairing.answer(quiet, r, 0, ""));
        assertFalse(Pairing.flag(quiet, Pairing.SIGNIN));
        assertNull(Pairing.of(quiet, NAME, "unused").target(UPLOAD));
        // signed in again: the fresh look goes past the hourly wait, and the notice goes once the slug is known
        Pairing.signingIn(link);
        Pairing.signedIn(link);
        assertTrue(Pairing.opened(link, NAME, "unused", NOW + 1));
        Pairing s = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, s, NOW + 1));
        assertEquals(Pairing.Lookup.CANDIDATE, Pairing.answer(link, s, 200, answer(SLUG)));
        assertFalse(Pairing.flag(link, Pairing.SIGNIN));
    }

    /** Codex's case: a phone paired by an earlier version (no slug kept), its Machine's name passed to another account,
     *  and that account signed in on the phone. The dashboard names the other account's slug; its Machine doesn't know
     *  the token, so nothing of the queue goes, nothing is cleared, and the owner is asked to pair again. */
    @Test
    public void aReassignedNameWithAnotherAccountSignedInNeverGetsAnEarlierPhonesQueue() {
        Map<String, Object> link = new HashMap<>();
        link.put("consent", NAME);
        link.put("token", TOKEN);
        link.put("machine", NAME);
        Pairing.of(link, NAME, ID1); // the earlier version's link gets its id
        String queued = LINE; // queued by the earlier version: no tag
        Pairing.signingIn(link); // the other account signs in on the phone
        assertNull(Pairing.of(link, NAME, "unused").target(UPLOAD));
        Pairing.signedIn(link);
        assertTrue(Pairing.opened(link, NAME, "unused", NOW));
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals(Pairing.Lookup.CANDIDATE, Pairing.answer(link, p, 200, answer(OTHER_SLUG))); // the session's slug
        Pairing q = Pairing.of(link, NAME, "unused");
        assertTrue(q.owns(queued));
        assertNull(q.target(UPLOAD)); // the queue never goes on the session's word alone
        assertEquals("https://" + OTHER_SLUG + "/" + UPLOAD, q.probe(UPLOAD)); // the token alone, no queued line
        assertEquals(Pairing.Probe.REPAIR, Pairing.probed(link, q, 401, UNKNOWN));
        assertEquals(TOKEN, Pairing.text(link, Pairing.TOKEN)); // nothing cleared
        assertNull(Pairing.text(link, Pairing.HOST));
        assertTrue(Pairing.kept(link, queued));
        Pairing r = Pairing.of(link, NAME, "unused");
        assertNull(r.target(UPLOAD));
        assertNull(r.probe(UPLOAD));
        // asked again later: the same answer holds everything, said once
        assertTrue(Pairing.ask(link, r, NOW + UploadHost.RETRY));
        assertEquals(Pairing.Lookup.CANDIDATE, Pairing.answer(link, r, 200, answer(OTHER_SLUG)));
        assertEquals(Pairing.Probe.WAIT, Pairing.probed(link, Pairing.of(link, NAME, "unused"), 410, "{\"error\": \"turned_off\"}"));
        assertNull(Pairing.of(link, NAME, "unused").target(UPLOAD));
        // set up again with the account signed in now: a new pairing; the earlier one's lines never reach it
        Pairing.keep(link, TOKEN2, "ph_00000000000000aa", NAME, ID2);
        assertTrue(Pairing.kept(link, queued)); // aside until the new pairing's slug is known
        Pairing s = confirmed(link, NAME, OTHER_SLUG);
        assertFalse(s.owns(queued));
        assertFalse(Pairing.kept(link, queued)); // another Machine's slug: they go (PhoneQueue.sweep)
    }

    @Test
    public void aPhonePairedByAnEarlierVersionGetsAnIdAndItsQueueOnceTheMachineTakesItsToken() {
        Map<String, Object> link = new HashMap<>();
        link.put("consent", NAME);
        link.put("token", TOKEN);
        link.put("machine", NAME);
        Pairing p = Pairing.of(link, NAME, ID1);
        assertEquals(ID1, p.id);
        assertEquals(ID1, Pairing.text(link, Pairing.ID));
        assertNull(p.target(UPLOAD)); // no longer to the name
        assertTrue(Pairing.opened(link, NAME, "unused", NOW)); // opening the app asks
        Pairing q = confirmed(link, NAME);
        assertEquals("https://" + SLUG + "/" + UPLOAD, q.target(UPLOAD));
        assertTrue(q.owns(LINE)); // what the earlier version queued goes with its own token
        assertTrue(q.owns(Pairing.tag(ID1, LINE)));
    }

    @Test
    public void anAnswerForAnEarlierPairingOrFromBeforeASignInCountsForNothing() {
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        Pairing.keep(link, TOKEN2, "ph_00000000000000aa", NAME, ID2); // set up again meanwhile
        assertEquals(Pairing.Lookup.STALE, Pairing.answer(link, p, 200, answer(SLUG)));
        assertNull(Pairing.text(link, Pairing.HOST));
        assertFalse(p.current(link)); // the old pairing's upload answers (unknown_phone too) end nothing
        Pairing.forget(link, true);
        assertEquals(Pairing.Lookup.STALE, Pairing.answer(link, p, 200, answer(SLUG)));
        // a probe whose pairing changed: nothing kept either
        Map<String, Object> other = paired(NAME, TOKEN, ID1);
        Pairing a = Pairing.of(other, NAME, "unused");
        Pairing.ask(other, a, NOW);
        Pairing.answer(other, a, 200, answer(SLUG));
        Pairing b = Pairing.of(other, NAME, "unused");
        Pairing.keep(other, TOKEN2, "ph_00000000000000aa", NAME, ID2);
        assertEquals(Pairing.Probe.STALE, Pairing.probed(other, b, 200, "{}"));
        assertNull(Pairing.text(other, Pairing.HOST));
    }

    /** Sign-in race: a lookup on its way when a sign-in starts counts for nothing, nothing is asked or sent until the
     *  dashboard loads with the new sign-in, and only then the fresh attempt goes. */
    @Test
    public void nothingIsAskedOrSentWhileASignInIsUnderWay() {
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        confirmed(link, NAME);
        Pairing.signedIn(link); // an earlier sign-in's check
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, p, NOW)); // on its way with the old session
        Pairing.signingIn(link);
        assertEquals(Pairing.Lookup.STALE, Pairing.answer(link, p, 200, answer(SLUG)));
        Pairing held = Pairing.of(link, NAME, "unused");
        assertNull(held.target(UPLOAD)); // even with a slug kept: held
        assertFalse(held.needsLookup());
        assertFalse(Pairing.ask(link, held, NOW + 10 * UploadHost.RETRY));
        Pairing.signedIn(link); // back from the sign-in, the dashboard not loaded yet: the session isn't there
        assertNull(Pairing.of(link, NAME, "unused").target(UPLOAD));
        assertFalse(Pairing.ask(link, Pairing.of(link, NAME, "unused"), NOW));
        assertTrue(Pairing.opened(link, NAME, "unused", NOW + 1)); // the dashboard loaded: the fresh attempt, at once
        Pairing q = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, q, NOW + 1));
        assertEquals(Pairing.Lookup.SAVED, Pairing.answer(link, q, 200, answer(SLUG)));
        assertEquals("https://" + SLUG + "/" + UPLOAD, Pairing.of(link, NAME, "unused").target(UPLOAD));
    }

    /** A run of one pairing never sends, acknowledges or reads what was queued for another. */
    @Test
    public void queuedLinesGoOnlyWithThePairingTheyWereQueuedFor() {
        String a = Pairing.tag(ID1, LINE), b = Pairing.tag(ID2, LINE.replace("k1", "k2"));
        assertEquals(ID1, Pairing.tagOf(a));
        assertEquals(LINE, Pairing.lineOf(a));
        assertEquals("", Pairing.tagOf(LINE));
        assertEquals(LINE, Pairing.lineOf(LINE));
        assertTrue(Pairing.wellFormed(a));
        assertTrue(Pairing.wellFormed(LINE));
        assertFalse(Pairing.wellFormed("pr_x " + LINE));
        assertFalse(Pairing.wellFormed(ID1 + " not json"));
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        Pairing old = confirmed(link, NAME);
        Pairing.signingIn(link);
        Pairing.signedIn(link);
        Pairing.opened(link, NAME, "unused", NOW);
        Pairing p = Pairing.of(link, NAME, "unused");
        Pairing.ask(link, p, NOW);
        assertEquals(Pairing.Lookup.OTHER_MACHINE, Pairing.answer(link, p, 200, answer(OTHER_SLUG)));
        Pairing.unlink(link);
        link.put("consent", NAME);
        Pairing.keep(link, TOKEN2, "ph_00000000000000aa", NAME, ID2); // the other account's pairing
        Pairing now = confirmed(link, NAME, OTHER_SLUG);
        assertTrue(old.owns(a));
        assertFalse(old.owns(b)); // the old run's snapshot never takes the new pairing's line
        assertFalse(old.current(link)); // and its answers, acknowledgments and cleanup count for nothing
        assertTrue(now.owns(b));
        assertFalse(now.owns(a));
        assertFalse(Pairing.kept(link, a)); // the old pairing's lines go
        assertTrue(Pairing.kept(link, b));
    }

    @Test
    public void aNewPairingTakesTheQueueBeforeItOnlyForTheSameMachine() {
        String a = Pairing.tag(ID1, LINE);
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        confirmed(link, NAME);
        Pairing.keep(link, TOKEN2, "ph_00000000000000aa", NAME, ID2);
        Pairing p = Pairing.of(link, NAME, "unused");
        assertEquals(ID2, p.id);
        assertNull(p.host); // its slug found afresh
        assertNull(p.target(UPLOAD));
        assertFalse(p.owns(a)); // not before the slug is known
        assertTrue(Pairing.kept(link, a));
        Pairing q = confirmed(link, NAME); // the same slug: the same Machine
        assertTrue(q.owns(a));
        // a Machine of the owner's own at the same address: at once; at another address: never
        Map<String, Object> own = paired(OWN, TOKEN, ID1);
        Pairing.keep(own, TOKEN2, "ph_00000000000000aa", OWN, ID2);
        assertTrue(Pairing.of(own, OWN, "unused").owns(a));
        Map<String, Object> moved = paired(OWN, TOKEN, ID1);
        moved.put("consent", "https://other.tail1234.ts.net/");
        Pairing.keep(moved, TOKEN2, "ph_00000000000000aa", "https://other.tail1234.ts.net/", ID3);
        assertFalse(Pairing.kept(moved, a));
    }

    /** A rename, or a sign-in at the new name after it: the pairing and its queue stay, held until the same slug shows. */
    @Test
    public void aRenameKeepsThePairingAndQueueAndUploadsNothingUntilTheSameSlugShowsThere() {
        String a = Pairing.tag(ID1, LINE);
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        Pairing before = confirmed(link, NAME);
        // the race: the app saved the new name, the link not yet moved: no pairing, so nothing goes anywhere
        assertNull(Pairing.of(link, RENAMED, "unused"));
        Pairing.signingIn(link);
        Pairing.moved(link, NAME, RENAMED); // MachineShellPlugin.saveMachine: hosted to hosted
        Pairing.signedIn(link);
        assertEquals(RENAMED, Pairing.text(link, "consent"));
        assertTrue(Pairing.kept(link, a)); // nothing dropped
        Pairing p = Pairing.of(link, RENAMED, "unused");
        assertNull(p.target(UPLOAD)); // not confirmed yet: no fallback to either name
        assertEquals("https://" + SLUG + "/" + UPLOAD, before.target(UPLOAD)); // an earlier snapshot: still only the slug
        assertTrue(Pairing.opened(link, RENAMED, "unused", NOW));
        p = Pairing.of(link, RENAMED, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals("https://robin.app.themachine.computer/_machine/upload-host", UploadHost.askUrl(p.machine));
        assertEquals(Pairing.Lookup.SAVED, Pairing.answer(link, p, 200, answer(SLUG)));
        Pairing q = Pairing.of(link, RENAMED, "unused");
        assertEquals("https://" + SLUG + "/" + UPLOAD, q.target(UPLOAD));
        assertTrue(q.owns(a));
    }

    @Test
    public void aRenameToAnotherMachineEndsThePairing() {
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        confirmed(link, NAME);
        Pairing.moved(link, NAME, RENAMED);
        Pairing p = Pairing.of(link, RENAMED, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals(Pairing.Lookup.OTHER_MACHINE, Pairing.answer(link, p, 200, answer(OTHER_SLUG)));
        assertEquals(SLUG, Pairing.text(link, Pairing.HOST)); // never swapped for the other one
        assertNull(Pairing.of(link, RENAMED, "unused").target(UPLOAD));
        Pairing.unlink(link);
        assertNull(Pairing.of(link, RENAMED, "unused"));
        assertNull(Pairing.text(link, "consent")); // the new owner says yes for themselves
        assertFalse(Pairing.kept(link, Pairing.tag(ID1, LINE)));
    }

    @Test
    public void anotherAccountSignedInAtTheSameAddressNeverGetsTheUploads() {
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        confirmed(link, NAME);
        Pairing.signingIn(link);
        Pairing.signedIn(link);
        assertNull(Pairing.of(link, NAME, "unused").target(UPLOAD)); // held until the cloud shows this sign-in's slug
        assertTrue(Pairing.opened(link, NAME, "unused", NOW));
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals(Pairing.Lookup.OTHER_MACHINE, Pairing.answer(link, p, 200, answer(OTHER_SLUG)));
        Pairing.unlink(link);
        assertNull(Pairing.of(link, NAME, "unused"));
        assertNull(Pairing.text(link, Pairing.HOST));
        // the same account signing in again: confirmed, and on it goes to the same slug
        Map<String, Object> same = paired(NAME, TOKEN, ID1);
        confirmed(same, NAME);
        Pairing.signingIn(same);
        Pairing.signedIn(same);
        assertTrue(Pairing.opened(same, NAME, "unused", NOW));
        Pairing s = Pairing.of(same, NAME, "unused");
        assertTrue(Pairing.ask(same, s, NOW));
        assertEquals(Pairing.Lookup.SAVED, Pairing.answer(same, s, 200, answer(SLUG)));
        assertEquals("https://" + SLUG + "/" + UPLOAD, Pairing.of(same, NAME, "unused").target(UPLOAD));
    }

    @Test
    public void signingOutDropsTheTokenSlugQueueAndCallsTogether() {
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        confirmed(link, NAME);
        PhoneCalls.consent(Pairing.calls(link), NAME, NOW);
        PhoneCalls.taken(Pairing.calls(link), 42);
        assertEquals("42", Pairing.text(link, "calls_after"));
        Pairing.unlink(link);
        for (String key : new String[] {Pairing.TOKEN, Pairing.ID, Pairing.HOST, Pairing.MACHINE, "consent", Pairing.DEVICE,
            "calls", "calls_machine", "calls_after", "calls_since"}) {
            assertNull(key, Pairing.text(link, key));
        }
        assertTrue(Pairing.flag(link, "ended"));
        assertFalse(Pairing.kept(link, Pairing.tag(ID1, LINE)));
    }

    @Test
    public void aMachineOfTheirOwnUploadsToItsAddressAndIsNeverAsked() {
        Map<String, Object> link = paired(OWN, TOKEN, ID1);
        Pairing p = Pairing.of(link, OWN, "unused");
        assertFalse(p.needsLookup());
        assertEquals(OWN + UPLOAD, p.target(UPLOAD));
        assertFalse(Pairing.ask(link, p, NOW));
        Pairing.signingIn(link);
        Pairing.signedIn(link);
        assertEquals(OWN + UPLOAD, Pairing.of(link, OWN, "unused").target(UPLOAD));
        assertFalse(Pairing.opened(link, OWN, "unused", NOW));
    }

    @Test
    public void noTokenNoYesOrAnotherMachineSavedMeansNoPairing() {
        Map<String, Object> link = paired(NAME, TOKEN, ID1);
        assertNull(Pairing.of(link, OWN, "unused"));
        link.remove("consent");
        assertNull(Pairing.of(link, NAME, "unused"));
        Map<String, Object> bad = paired(NAME, "not-a-token", ID1);
        assertNull(Pairing.of(bad, NAME, "unused"));
        assertNull(Pairing.of(new HashMap<>(), NAME, "unused"));
    }
}
