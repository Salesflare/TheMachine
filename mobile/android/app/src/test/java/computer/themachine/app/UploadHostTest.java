package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

/** Where the phone's uploads go (UploadHost). All names and slugs are made up. */
public class UploadHostTest {

    private static final String NAME = "https://sam.app.themachine.computer/";
    private static final String SLUG = "m7k2q9x4.app.themachine.computer";
    private static final String OWN = "https://machine.tail1234.ts.net/";
    private static final String NOTES = "api/phone/notifications";

    @Test
    public void onlyAHostedMachineIsAskedForItsUploadHost() {
        assertEquals("https://sam.app.themachine.computer/_machine/upload-host", UploadHost.askUrl(NAME));
        assertNull(UploadHost.askUrl(OWN));
        assertNull(UploadHost.askUrl("https://my.themachine.computer/"));
        assertNull(UploadHost.askUrl("https://desk.example.com:8443/assistant/"));
        assertNull(UploadHost.askUrl(null));
    }

    @Test
    public void theAnswerIsTakenOnlyAsOneHostUnderTheHostedDomain() {
        assertEquals(SLUG, UploadHost.parse(NAME, "{\"host\": \"" + SLUG + "\"}"));
        assertEquals(SLUG, UploadHost.parse(NAME, "{\"host\":\"" + SLUG + "\"}\n"));
        for (String bad : new String[] {
            "{\"host\": \"evil.example.com\"}",
            "{\"host\": \"app.themachine.computer\"}",
            "{\"host\": \"a.b.app.themachine.computer\"}",
            "{\"host\": \"m7k2q9x4.app.themachine.computer.example.com\"}",
            "{\"host\": \"m7k2q9x4.app.themachine.computer:8443\"}",
            "{\"host\": \"M7K2Q9X4.app.themachine.computer\"}",
            "{\"host\": \"-x.app.themachine.computer\"}",
            "{\"host\": \"" + SLUG + "\", \"other\": 1}",
            "{\"error\": \"signed out\"}",
            "<!doctype html><title>The Machine</title>",
            "",
        }) assertNull(bad, UploadHost.parse(NAME, bad));
    }

    @Test
    public void a404OrAnyOtherNoKeepsTheCurrentHost() {
        // MachinePushService.request gives null for anything but a 200: a 404 (no gate, or a cloud without the route), 401, a redirect
        assertNull(UploadHost.parse(NAME, null));
        assertEquals(NAME + NOTES, UploadHost.url(NAME, null, NOTES));
        // a Machine of the owner's own never takes one, even if something answered
        assertNull(UploadHost.parse(OWN, "{\"host\": \"" + SLUG + "\"}"));
        assertEquals(OWN + NOTES, UploadHost.url(OWN, SLUG, NOTES));
    }

    @Test
    public void onceSavedUploadsNeverGoToTheName() {
        String saved = UploadHost.saved(NAME, SLUG, NAME);
        assertEquals(SLUG, saved);
        assertEquals("https://" + SLUG + "/" + NOTES, UploadHost.url(NAME, saved, NOTES));
        assertFalse(UploadHost.url(NAME, saved, NOTES).contains("sam."));
        assertFalse(UploadHost.due(NAME, saved, 0L, 1_000L)); // never asked again: a slug is the Machine's for good
        // the same Machine moved to another name (PhoneUpload.moved carries upload_for along): still its slug
        String moved = "https://robin.app.themachine.computer/";
        assertEquals("https://" + SLUG + "/" + NOTES, UploadHost.url(moved, UploadHost.saved(moved, SLUG, moved), NOTES));
    }

    @Test
    public void aSavedHostIsOnlyForTheMachineItWasGivenFor() {
        assertNull(UploadHost.saved("https://robin.app.themachine.computer/", SLUG, NAME)); // another Machine saved since
        assertNull(UploadHost.saved(NAME, SLUG, null));
        assertNull(UploadHost.saved(NAME, "evil.example.com", NAME)); // a file edited by hand: never used
        assertNull(UploadHost.saved(OWN, SLUG, OWN));
    }

    @Test
    public void aPhonePairedBeforeAsksAtItsNextUploadThenHourly() {
        // an earlier version's link: a token for the name, nothing saved about the upload host
        assertTrue(UploadHost.due(NAME, null, 0L, 1_700_000_000_000L));
        long tried = 1_700_000_000_000L;
        assertFalse(UploadHost.due(NAME, null, tried, tried + UploadHost.RETRY - 1)); // signed out or no route yet: an hour
        assertTrue(UploadHost.due(NAME, null, tried, tried + UploadHost.RETRY));
        assertTrue(UploadHost.due(NAME, null, tried, tried - 1)); // the clock went back: asked again
        assertFalse(UploadHost.due(OWN, null, 0L, tried)); // a Machine of the owner's own: never asked
        // until it has one, its uploads still go where they went (the cloud takes them on the name for now)
        assertEquals(NAME + NOTES, UploadHost.url(NAME, UploadHost.saved(NAME, null, null), NOTES));
    }
}
