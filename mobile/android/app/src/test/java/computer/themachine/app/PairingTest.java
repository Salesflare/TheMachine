package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import java.util.HashMap;
import java.util.Map;
import org.junit.Test;

/** The phone's pairing with its Machine and where its uploads go (Pairing), over the link file's keys as PhoneLink
 *  keeps them. All names, slugs and tokens are made up. */
public class PairingTest {

    private static final String NAME = "https://sam.app.themachine.computer/";
    private static final String RENAMED = "https://robin.app.themachine.computer/";
    private static final String SLUG = "m7k2q9x4.app.themachine.computer";
    private static final String OTHER_SLUG = "z9z9z9z9.app.themachine.computer";
    private static final String OWN = "https://machine.tail1234.ts.net/";
    private static final String UPLOAD = "api/phone/notifications";
    private static final String TOKEN = "tmph1_" + "A".repeat(43), TOKEN2 = "tmph1_" + "B".repeat(43);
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

    private static Pairing confirmed(Map<String, Object> link, String machine) {
        Pairing p = Pairing.of(link, machine, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals(Pairing.Lookup.SAVED, Pairing.answer(link, p, 200, answer(SLUG)));
        return Pairing.of(link, machine, "unused");
    }

    @Test
    public void aNewHostedPairingUploadsNothingUntilItsSlugIsKnownThenOnlyThere() {
        Map<String, Object> link = paired(NAME, TOKEN, "pr_1");
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(p.needsLookup());
        assertNull(p.target(UPLOAD)); // held: never the name
        Pairing q = confirmed(link, NAME);
        assertEquals("https://" + SLUG + "/" + UPLOAD, q.target(UPLOAD));
        assertFalse(q.needsLookup());
        assertFalse(Pairing.ask(link, q, NOW + 10 * UploadHost.RETRY)); // never asked again
    }

    @Test
    public void aFailedLookupHoldsTheUploadsKeepsTheTokenAndSaysSignInOnce() {
        Map<String, Object> link = paired(NAME, TOKEN, "pr_1");
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals(Pairing.Lookup.SIGNED_OUT, Pairing.answer(link, p, 401, "{\"error\": \"signed out\"}"));
        assertNull(Pairing.of(link, NAME, "unused").target(UPLOAD));
        assertEquals(TOKEN, Pairing.text(link, Pairing.TOKEN)); // nothing ended: the queue and token stay
        assertFalse(Pairing.ask(link, p, NOW + UploadHost.RETRY - 1)); // an hour between asks
        assertTrue(Pairing.ask(link, p, NOW + UploadHost.RETRY));
        assertEquals(Pairing.Lookup.WAIT, Pairing.answer(link, p, 302, "")); // said once
        // a cloud without the route yet, or offline: waits quietly, no sign-in asked
        Map<String, Object> quiet = paired(NAME, TOKEN, "pr_2");
        Pairing r = Pairing.of(quiet, NAME, "unused");
        assertEquals(Pairing.Lookup.WAIT, Pairing.answer(quiet, r, 404, ""));
        assertEquals(Pairing.Lookup.WAIT, Pairing.answer(quiet, r, 0, ""));
        assertFalse(Pairing.flag(quiet, Pairing.SIGNIN));
        assertNull(Pairing.of(quiet, NAME, "unused").target(UPLOAD));
        // signed in again: the fresh look goes past the hourly wait, and the notice goes once the slug is known
        Pairing.signedIn(link);
        assertTrue(Pairing.opened(link, NAME, "unused", NOW + 1));
        Pairing s = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, s, NOW + 1));
        assertEquals(Pairing.Lookup.SAVED, Pairing.answer(link, s, 200, answer(SLUG)));
        assertFalse(Pairing.flag(link, Pairing.SIGNIN));
    }

    @Test
    public void aPhonePairedByAnEarlierVersionGetsAnIdAndWaitsForItsSlug() {
        Map<String, Object> link = new HashMap<>();
        link.put("consent", NAME);
        link.put("token", TOKEN);
        link.put("machine", NAME);
        Pairing p = Pairing.of(link, NAME, "pr_new");
        assertEquals("pr_new", p.id);
        assertEquals("pr_new", Pairing.text(link, Pairing.ID));
        assertNull(p.target(UPLOAD)); // no longer to the name
        assertTrue(Pairing.opened(link, NAME, "unused", NOW)); // opening the app asks
        assertEquals("https://" + SLUG + "/" + UPLOAD, confirmed(link, NAME).target(UPLOAD));
    }

    @Test
    public void anAnswerForAnEarlierPairingCountsForNothing() {
        Map<String, Object> link = paired(NAME, TOKEN, "pr_1");
        Pairing p = Pairing.of(link, NAME, "unused");
        assertTrue(Pairing.ask(link, p, NOW));
        Pairing.keep(link, TOKEN2, "ph_00000000000000aa", NAME, "pr_2"); // set up again meanwhile
        assertEquals(Pairing.Lookup.STALE, Pairing.answer(link, p, 200, answer(SLUG)));
        assertNull(Pairing.text(link, Pairing.HOST));
        assertFalse(p.current(link)); // the old pairing's upload answers (unknown_phone too) end nothing
        Pairing.forget(link, true);
        assertEquals(Pairing.Lookup.STALE, Pairing.answer(link, p, 200, answer(SLUG)));
    }

    @Test
    public void aNewPairingAtTheSameAddressAsksForItsSlugAfresh() {
        Map<String, Object> link = paired(NAME, TOKEN, "pr_1");
        confirmed(link, NAME);
        Pairing.keep(link, TOKEN2, "ph_00000000000000aa", NAME, "pr_2");
        Pairing p = Pairing.of(link, NAME, "unused");
        assertEquals("pr_2", p.id);
        assertNull(p.host);
        assertNull(p.target(UPLOAD));
    }

    @Test
    public void aRenameUploadsNothingUntilTheSameSlugShowsThere() {
        Map<String, Object> link = paired(NAME, TOKEN, "pr_1");
        Pairing before = confirmed(link, NAME);
        // the race: the app saved the new name, the link not yet moved: no pairing, so nothing goes anywhere
        assertNull(Pairing.of(link, RENAMED, "unused"));
        Pairing.moved(link, NAME, RENAMED);
        assertEquals(RENAMED, Pairing.text(link, "consent"));
        Pairing p = Pairing.of(link, RENAMED, "unused");
        assertNull(p.target(UPLOAD)); // not confirmed yet: no fallback to either name
        assertEquals("https://" + SLUG + "/" + UPLOAD, before.target(UPLOAD)); // an earlier snapshot: still only the slug
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals("https://robin.app.themachine.computer/_machine/upload-host", UploadHost.askUrl(p.machine));
        assertEquals(Pairing.Lookup.SAVED, Pairing.answer(link, p, 200, answer(SLUG)));
        assertEquals("https://" + SLUG + "/" + UPLOAD, Pairing.of(link, RENAMED, "unused").target(UPLOAD));
    }

    @Test
    public void aRenameToAnotherMachineEndsThePairing() {
        Map<String, Object> link = paired(NAME, TOKEN, "pr_1");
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
    }

    @Test
    public void anotherAccountSignedInAtTheSameAddressNeverGetsTheUploads() {
        Map<String, Object> link = paired(NAME, TOKEN, "pr_1");
        confirmed(link, NAME);
        Pairing.signedIn(link);
        Pairing p = Pairing.of(link, NAME, "unused");
        assertNull(p.target(UPLOAD)); // held until the cloud shows this sign-in's slug
        assertTrue(Pairing.opened(link, NAME, "unused", NOW));
        assertTrue(Pairing.ask(link, p, NOW));
        assertEquals(Pairing.Lookup.OTHER_MACHINE, Pairing.answer(link, p, 200, answer(OTHER_SLUG)));
        Pairing.unlink(link);
        assertNull(Pairing.of(link, NAME, "unused"));
        assertNull(Pairing.text(link, Pairing.HOST));
        // the same account signing in again: confirmed, and on it goes to the same slug
        Map<String, Object> same = paired(NAME, TOKEN, "pr_1");
        confirmed(same, NAME);
        Pairing.signedIn(same);
        Pairing s = Pairing.of(same, NAME, "unused");
        assertTrue(Pairing.ask(same, s, NOW));
        assertEquals(Pairing.Lookup.SAVED, Pairing.answer(same, s, 200, answer(SLUG)));
        assertEquals("https://" + SLUG + "/" + UPLOAD, Pairing.of(same, NAME, "unused").target(UPLOAD));
    }

    @Test
    public void signingOutDropsTheTokenAndTheSlugTogether() {
        Map<String, Object> link = paired(NAME, TOKEN, "pr_1");
        confirmed(link, NAME);
        Pairing.unlink(link);
        for (String key : new String[] {Pairing.TOKEN, Pairing.ID, Pairing.HOST, Pairing.MACHINE, "consent", Pairing.DEVICE}) {
            assertNull(key, Pairing.text(link, key));
        }
        assertTrue(Pairing.flag(link, "ended"));
    }

    @Test
    public void aMachineOfTheirOwnUploadsToItsAddressAndIsNeverAsked() {
        Map<String, Object> link = paired(OWN, TOKEN, "pr_1");
        Pairing p = Pairing.of(link, OWN, "unused");
        assertFalse(p.needsLookup());
        assertEquals(OWN + UPLOAD, p.target(UPLOAD));
        assertFalse(Pairing.ask(link, p, NOW));
        Pairing.signedIn(link);
        assertEquals(OWN + UPLOAD, Pairing.of(link, OWN, "unused").target(UPLOAD));
        assertFalse(Pairing.opened(link, OWN, "unused", NOW));
    }

    @Test
    public void noTokenNoYesOrAnotherMachineSavedMeansNoPairing() {
        Map<String, Object> link = paired(NAME, TOKEN, "pr_1");
        assertNull(Pairing.of(link, OWN, "unused"));
        link.remove("consent");
        assertNull(Pairing.of(link, NAME, "unused"));
        Map<String, Object> bad = paired(NAME, "not-a-token", "pr_1");
        assertNull(Pairing.of(bad, NAME, "unused"));
        assertNull(Pairing.of(new HashMap<>(), NAME, "unused"));
    }
}
