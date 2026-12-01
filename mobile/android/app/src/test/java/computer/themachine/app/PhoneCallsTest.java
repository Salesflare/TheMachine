package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;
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
    public void everyUploadSaysWhetherCallsAreOn() {
        assertEquals("{\"notifications\":[],\"access\":\"off\",\"notes\":\"declined\",\"call_log\":\"on\"}",
            PhoneCalls.said(PhoneNotes.batch(Arrays.<String>asList(), 0, "none"), true));
        assertEquals("{\"notifications\":[],\"calls\":[],\"call_log\":\"off\"}", PhoneCalls.said(PhoneCalls.batch(Arrays.<String>asList(), 0, "on"), false));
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
            PhoneCalls.batch(Arrays.asList("{\"id\":1}", "{\"id\":2}", "{\"id\":3}"), 2, "off"));
        // a phone that only sends its calls: its notifications were never said yes to
        assertEquals("{\"notifications\":[],\"calls\":[{\"id\":1}],\"access\":\"off\",\"notes\":\"declined\"}",
            PhoneCalls.batch(Arrays.asList("{\"id\":1}"), 1, "none"));
        assertEquals("{\"notifications\":[],\"calls\":[{\"id\":1}]}", PhoneCalls.batch(Arrays.asList("{\"id\":1}"), 1, "on"));
    }

    @Test
    public void theFirstReadGoesBackThirtyDays() {
        assertEquals(1_000L, PhoneCalls.since(1_000L + 30L * 24 * 3600 * 1000));
        assertEquals(0L, PhoneCalls.since(5));
    }

    private static final long DAY = 24L * 3600 * 1000, NOW = 1_796_040_000_000L;

    /** PhoneLink as a map. */
    private static final class Link implements PhoneCalls.Link {
        final Map<String, String> keys = new HashMap<>();

        @Override
        public String get(String key) {
            return keys.get(key);
        }

        @Override
        public void put(Object... pairs) {
            for (int i = 0; i + 1 < pairs.length; i += 2) {
                if (pairs[i + 1] == null) keys.remove((String) pairs[i]);
                else keys.put((String) pairs[i], String.valueOf(pairs[i + 1]));
            }
        }
    }

    @Test
    public void theYesIsForOneMachineOnly() {
        Link link = new Link();
        assertFalse(PhoneCalls.consented(link, "a.example"));
        PhoneCalls.consent(link, "a.example", NOW);
        assertTrue(PhoneCalls.consented(link, "a.example"));
        assertFalse(PhoneCalls.consented(link, "b.example"));
        assertFalse(PhoneCalls.consented(link, null));
        PhoneCalls.taken(link, 41);
        PhoneCalls.consent(link, "a.example", NOW + DAY); // the same Machine again: reading goes on where it stood
        assertEquals(41, PhoneCalls.after(link));
        PhoneCalls.consent(link, "b.example", NOW); // another Machine starts afresh
        assertEquals(-1, PhoneCalls.after(link));
        assertFalse(PhoneCalls.consented(link, "a.example"));
    }

    @Test
    public void unlinkClearsTheYesAndWhereReadingStood() {
        Link link = new Link();
        PhoneCalls.consent(link, "a.example", NOW);
        PhoneCalls.taken(link, 41);
        PhoneCalls.unlink(link);
        assertTrue(link.keys.isEmpty());
        assertFalse(PhoneCalls.consented(link, "a.example"));
        assertEquals(-1, PhoneCalls.after(link));
        PhoneCalls.consent(link, "a.example", NOW + 90 * DAY); // a yes again: the first read is 30 days back from then
        assertEquals(NOW + 60 * DAY, PhoneCalls.from(link, NOW + 90 * DAY));
    }

    @Test
    public void aReadNeverGoesBackMoreThanThirtyDays() {
        Link link = new Link();
        PhoneCalls.consent(link, "a.example", NOW); // yes on the app's screen, Android's permission only granted 3 months later
        assertEquals(NOW - 30 * DAY, PhoneCalls.from(link, NOW));
        assertEquals(NOW + 60 * DAY, PhoneCalls.from(link, NOW + 90 * DAY));
        link.put("calls_since", "not a number");
        assertEquals(NOW - 30 * DAY, PhoneCalls.from(link, NOW));
    }

    @Test
    public void readingMovesOnlyOnceTheMachineAnswered() {
        assertTrue(PhoneCalls.moves(PhoneNotes.next(200), 100));
        for (int status : new int[] {0, 302, 401, 410, 429, 500, 503}) {
            assertFalse(String.valueOf(status), PhoneCalls.moves(PhoneNotes.next(status), 100));
            assertFalse(String.valueOf(status), PhoneCalls.moves(PhoneNotes.next(status), 1));
        }
        assertFalse(PhoneCalls.moves(PhoneNotes.next(401, "{\"error\":\"unknown_phone\"}"), 1)); // ended: the yes goes instead
        assertFalse(PhoneCalls.moves(PhoneNotes.next(400), 2)); // halved until the one call is found
        assertTrue(PhoneCalls.moves(PhoneNotes.next(400), 1)); // the one call the Machine can't read: past it
        assertTrue(PhoneCalls.moves(PhoneNotes.next(413), 1));
    }
}
