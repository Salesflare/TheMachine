package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

/** Hosted addresses (UploadHost). All names and slugs are made up. */
public class UploadHostTest {

    private static final String NAME = "https://sam.app.themachine.computer/";
    private static final String OWN = "https://machine.tail1234.ts.net/";

    @Test
    public void onlyAHostedMachinesRootIsHosted() {
        assertEquals("sam.app.themachine.computer", UploadHost.hostOf(NAME));
        assertTrue(UploadHost.hosted(NAME));
        assertFalse(UploadHost.hosted(OWN));
        assertFalse(UploadHost.hosted("https://my.themachine.computer/"));
        assertFalse(UploadHost.hosted("https://desk.example.com:8443/assistant/"));
        assertFalse(UploadHost.hosted("https://sam.app.themachine.computer/x/"));
        assertFalse(UploadHost.hosted("http://sam.app.themachine.computer/"));
        assertNull(UploadHost.hostOf(null));
    }

    @Test
    public void hostedHostsAreOneLabelUnderTheHostedDomain() {
        assertTrue(UploadHost.hostedHost("sam.app.themachine.computer"));
        assertTrue(UploadHost.hostedHost("m7k2q9x4.app.themachine.computer"));
        for (String bad : new String[] {
            "app.themachine.computer", "a.sam.app.themachine.computer", "sam.app.themachine.computer.evil.com",
            "m7k2q9x4.app.themachine.computer:8443", "M7K2Q9X4.app.themachine.computer", "-x.app.themachine.computer",
            "evil.example.com", "",
        }) assertFalse(bad, UploadHost.hostedHost(bad));
        assertFalse(UploadHost.hostedHost(null));
    }
}
