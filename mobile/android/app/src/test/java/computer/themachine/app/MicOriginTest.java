package computer.themachine.app;

import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

/**
 * Which pages get the WebView's microphone (MicOrigin): audio only, and exactly the saved Machine's
 * origin, whatever Capacitor's server.allowNavigation lists. Its "*.ts.net" matches one label only and it lists no
 * custom domain, so going by it refused the usual Tailscale and custom-domain Machines.
 */
public class MicOriginTest {

    private static final String[] AUDIO = { "android.webkit.resource.AUDIO_CAPTURE" };

    @Test
    public void everyKindOfMachineGetsItsOwnMicrophone() {
        assertTrue(MicOrigin.allowed(AUDIO, "https://sam.app.themachine.computer", "https", "sam.app.themachine.computer", -1));
        assertTrue(MicOrigin.allowed(AUDIO, "https://desk.tail1234.ts.net", "https", "desk.tail1234.ts.net", -1));
        assertTrue(MicOrigin.allowed(AUDIO, "https://desk.tail1234.ts.net", "https", "desk.tail1234.ts.net", 443));
        assertTrue(MicOrigin.allowed(AUDIO, "https://desk.tail1234.ts.net:8443", "https", "desk.tail1234.ts.net", 8443));
        assertTrue(MicOrigin.allowed(AUDIO, "https://machine.example.co.uk", "https", "Machine.Example.co.uk", -1));
        assertTrue(MicOrigin.allowed(AUDIO, "https://my.themachine.computer:8443", "https", "my.themachine.computer", 8443));
    }

    @Test
    public void onlyTheSavedOriginExactly() {
        String want = "https://desk.tail1234.ts.net";
        assertFalse(MicOrigin.allowed(AUDIO, null, "https", "desk.tail1234.ts.net", -1));
        assertFalse(MicOrigin.allowed(AUDIO, want, "http", "desk.tail1234.ts.net", -1));
        assertFalse(MicOrigin.allowed(AUDIO, want, null, "desk.tail1234.ts.net", -1));
        assertFalse(MicOrigin.allowed(AUDIO, want, "https", null, -1));
        assertFalse(MicOrigin.allowed(AUDIO, want, "https", "desk.tail1234.ts.net", 8443));
        assertFalse(MicOrigin.allowed(AUDIO, want, "https", "other.tail1234.ts.net", -1));
        assertFalse(MicOrigin.allowed(AUDIO, want, "https", "evil.desk.tail1234.ts.net", -1));
        assertFalse(MicOrigin.allowed(AUDIO, want, "https", "desk.tail1234.ts.net.evil.com", -1));
        assertFalse(MicOrigin.allowed(AUDIO, want, "https", "localhost", -1));
        // another Machine that allowNavigation would let in is still not the saved one
        assertFalse(MicOrigin.allowed(AUDIO, "https://sam.app.themachine.computer", "https", "kim.app.themachine.computer", -1));
        assertFalse(MicOrigin.allowed(AUDIO, "https://machine.example.com", "https", "example.com", -1));
    }

    @Test
    public void audioAlone() {
        String want = "https://desk.tail1234.ts.net";
        String[][] bad = {
            null, {}, { "android.webkit.resource.VIDEO_CAPTURE" },
            { "android.webkit.resource.AUDIO_CAPTURE", "android.webkit.resource.VIDEO_CAPTURE" },
            { "android.webkit.resource.PROTECTED_MEDIA_ID" }, { "android.webkit.resource.MIDI_SYSEX" },
        };
        for (String[] r : bad) assertFalse(MicOrigin.allowed(r, want, "https", "desk.tail1234.ts.net", -1));
    }
}
