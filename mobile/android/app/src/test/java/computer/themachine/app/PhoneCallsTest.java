package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import java.util.Arrays;
import org.junit.Test;

public class PhoneCallsTest {

    @Test
    public void aCallGoesWithWhatTheMachineReads() {
        String line = PhoneCalls.item(42, 1_764_500_000_000L, PhoneCalls.OUTGOING, 252, " 0470 12 34 56 ", "Ada Example", "be",
            PhoneCalls.ALLOWED, "com.android.phone/com.android.services.telephony.TelephonyConnectionService");
        assertEquals("{\"id\":42,\"at_ms\":1764500000000,\"direction\":\"outgoing\",\"duration_s\":252,\"number\":\"0470 12 34 56\","
            + "\"name\":\"Ada Example\",\"presentation\":\"allowed\",\"country_iso\":\"BE\"}", line);
    }

    @Test
    public void voicemailBlockedAndAnsweredElsewhereNeverGo() {
        for (int type : new int[] {PhoneCalls.VOICEMAIL, PhoneCalls.BLOCKED, PhoneCalls.ANSWERED_EXTERNALLY, 99}) {
            assertNull(PhoneCalls.item(1, 1000, type, 0, "+15550100", "", "US", PhoneCalls.ALLOWED, null));
        }
        assertEquals("declined", PhoneCalls.direction(PhoneCalls.REJECTED));
        assertEquals("missed", PhoneCalls.direction(PhoneCalls.MISSED));
    }

    @Test
    public void aPrivateNumberAndAnotherAppSayWhatTheyAre() {
        String line = PhoneCalls.item(7, 1000, PhoneCalls.MISSED, 0, "", null, null, PhoneCalls.RESTRICTED, "com.example.voip/.CallService");
        assertTrue(line, line.contains("\"presentation\":\"restricted\""));
        assertTrue(line, line.contains("\"via\":\"com.example.voip\""));
        assertTrue(line, line.contains("\"number\":\"\""));
        assertEquals("", PhoneCalls.via("not a component"));
        assertEquals("", PhoneCalls.via("com.google.android.dialer/.Something"));
    }

    @Test
    public void aContactNameIsQuotedAndCut() {
        String name = "Quote \" and \\ and a very long name " + new String(new char[300]).replace('\0', 'x');
        String line = PhoneCalls.item(1, 1000, PhoneCalls.INCOMING, 5, "+15550100", name, "", PhoneCalls.ALLOWED, "");
        assertTrue(line, line.contains("\"name\":\"Quote \\\" and \\\\ and"));
        assertTrue(line.length() < 400);
    }

    @Test
    public void aBatchCarriesCallsAndNoNotifications() {
        assertEquals("{\"notifications\":[],\"calls\":[{\"id\":1},{\"id\":2}],\"access\":\"off\"}",
            PhoneCalls.batch(Arrays.asList("{\"id\":1}", "{\"id\":2}", "{\"id\":3}"), 2, true));
    }

    @Test
    public void theFirstReadGoesBackThirtyDays() {
        assertEquals(1_000L, PhoneCalls.since(1_000L + 30L * 24 * 3600 * 1000));
        assertEquals(0L, PhoneCalls.since(5));
    }
}
