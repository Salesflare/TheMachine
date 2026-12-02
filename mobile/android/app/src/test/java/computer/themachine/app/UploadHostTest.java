package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

/** Hosted addresses and the upload host's answer (UploadHost). All names and slugs are made up. */
public class UploadHostTest {

    private static final String NAME = "https://sam.app.themachine.computer/";
    private static final String SLUG = "m7k2q9x4.app.themachine.computer";
    private static final String OWN = "https://machine.tail1234.ts.net/";

    @Test
    public void onlyAHostedMachineIsAskedForItsUploadHost() {
        assertEquals("https://sam.app.themachine.computer/_machine/upload-host", UploadHost.askUrl(NAME));
        assertNull(UploadHost.askUrl(OWN));
        assertNull(UploadHost.askUrl("https://my.themachine.computer/"));
        assertNull(UploadHost.askUrl("https://desk.example.com:8443/assistant/"));
        assertNull(UploadHost.askUrl("https://sam.app.themachine.computer/x/"));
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
        assertNull(UploadHost.parse(NAME, null));
        assertNull(UploadHost.parse(OWN, "{\"host\": \"" + SLUG + "\"}")); // a Machine of the owner's own never takes one
    }

    @Test
    public void onlyTheCloudsNoOrItsSignInPageMeanSignedOut() {
        assertTrue(UploadHost.signedOut(401));
        assertTrue(UploadHost.signedOut(302));
        assertFalse(UploadHost.signedOut(404)); // a cloud without the route yet, or a Machine of the owner's own
        assertFalse(UploadHost.signedOut(0)); // offline
        assertFalse(UploadHost.signedOut(500));
    }

    @Test
    public void hostedHostsAreOneLabelUnderTheHostedDomain() {
        assertTrue(UploadHost.hostedHost("sam.app.themachine.computer"));
        assertFalse(UploadHost.hostedHost("app.themachine.computer"));
        assertFalse(UploadHost.hostedHost("a.sam.app.themachine.computer"));
        assertFalse(UploadHost.hostedHost("sam.app.themachine.computer.evil.com"));
        assertFalse(UploadHost.hostedHost(null));
    }
}
