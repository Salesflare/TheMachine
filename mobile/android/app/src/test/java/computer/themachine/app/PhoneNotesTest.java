package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.concurrent.atomic.AtomicInteger;
import org.junit.Test;

/** The phone's notifications for its Machine (PhoneNotes). All names and words are made up. */
public class PhoneNotesTest {

    private static final String OWN = "computer.themachine.app";

    @Test
    public void theAppsOwnOngoingSystemAndEmptyOnesStayOnThePhone() {
        assertTrue(PhoneNotes.skip(OWN, OWN, false, false, null, "To-do", "Ready", false));
        assertTrue(PhoneNotes.skip("com.spotify.music", OWN, true, false, null, "Song", "Artist", false));
        assertTrue(PhoneNotes.skip("com.example.chat", OWN, false, true, null, "3 new messages", "", false));
        assertTrue(PhoneNotes.skip("android", OWN, false, false, null, "USB debugging connected", "", false));
        assertTrue(PhoneNotes.skip("com.android.systemui", OWN, false, false, null, "Battery low", "", false));
        assertTrue(PhoneNotes.skip("com.example.maps", OWN, false, false, "navigation", "Turn left", "", false));
        assertTrue(PhoneNotes.skip("com.example.chat", OWN, false, false, null, " ", null, false));
        assertFalse(PhoneNotes.skip("com.example.chat", OWN, false, false, "msg", "Robin", "Lunch at noon?", false));
        assertFalse(PhoneNotes.skip("com.example.chat", OWN, false, false, null, "", "", true)); // its removal still goes
    }

    @Test
    public void anItemIsOneJsonLineAndARemovalCarriesNoWords() {
        String line = PhoneNotes.item("0|com.example.chat|7|null|10", "com.example.chat", 1764500000000L, false, "Robin \"R\"", "Line one\nline two");
        assertEquals("{\"key\":\"0|com.example.chat|7|null|10\",\"package\":\"com.example.chat\",\"posted_at_ms\":1764500000000,"
            + "\"change\":\"posted\",\"category\":null,\"title\":\"Robin \\\"R\\\"\",\"text\":\"Line one\\nline two\"}", line);
        assertFalse(line.contains("\n"));
        String gone = PhoneNotes.item("k", "com.example.chat", 5L, true, "Robin", "Lunch");
        assertEquals("{\"key\":\"k\",\"package\":\"com.example.chat\",\"posted_at_ms\":5,\"change\":\"removed\",\"category\":null}", gone);
        assertTrue(PhoneNotes.item("k", "com.example.mail", 5L, false, "Robin", "Lunch", " robin@example.com ")
            .endsWith(",\"subtext\":\"robin@example.com\"}"));
        assertFalse(PhoneNotes.item("k", "com.example.mail", 5L, true, "Robin", "Lunch", "robin@example.com").contains("subtext"));
        assertEquals("\"\\u0001\\u2028\"", PhoneNotes.quote("\u0001 "));
    }

    @Test
    public void eachItemCarriesAndroidsCategoryOrNull() {
        assertTrue(PhoneNotes.item("k", "com.example.mail", 5L, false, "Robin", "Lunch", null, "email").contains(",\"category\":\"email\","));
        assertTrue(PhoneNotes.item("k", "com.example.chat", 5L, true, "Robin", "Lunch", null, "msg").endsWith(",\"category\":\"msg\"}"));
        assertTrue(PhoneNotes.item("k", "com.example.chat", 5L, false, "Robin", "Lunch", null, null).contains(",\"category\":null,"));
        assertTrue(PhoneNotes.item("k", "com.example.chat", 5L, false, "Robin", "Lunch", null, " ").contains(",\"category\":null,"));
        String odd = PhoneNotes.item("k", "com.example.chat", 5L, false, "Robin", "Lunch", null, "x\"" + "y".repeat(100));
        assertTrue(odd.contains(",\"category\":\"x\\\"" + "y".repeat(62) + "\","));  // quoted and capped; the Machine checks it
    }

    @Test
    public void longWordsAreCutWithoutSplittingACharacter() {
        char[] many = new char[PhoneNotes.TEXT_MAX + 50];
        Arrays.fill(many, 'a');
        assertEquals(PhoneNotes.TEXT_MAX, PhoneNotes.cut(new String(many), PhoneNotes.TEXT_MAX).length());
        String emoji = "ab😀";
        assertEquals("ab", PhoneNotes.cut(emoji, 3));
    }

    @Test
    public void aBatchStaysUnderTheMachinesLimits() {
        List<String> lines = new ArrayList<>();
        for (int i = 0; i < 250; i++) lines.add(PhoneNotes.item("k" + i, "com.example.chat", i + 1, false, "Robin", "Hello"));
        assertEquals(PhoneNotes.BATCH_MAX, PhoneNotes.take(lines, PhoneNotes.BATCH_MAX));
        assertEquals(12, PhoneNotes.take(lines, 12));
        char[] big = new char[3900];
        Arrays.fill(big, 'x');
        List<String> heavy = new ArrayList<>();
        for (int i = 0; i < 100; i++) heavy.add(PhoneNotes.item("k" + i, "com.example.mail", i + 1, false, "Subject", new String(big)));
        int n = PhoneNotes.take(heavy, PhoneNotes.BATCH_MAX);
        assertTrue(n > 0 && n < 100);
        assertTrue(PhoneNotes.batch(heavy, n).length() <= PhoneNotes.BATCH_BYTES);
        assertEquals("{\"notifications\":[]}", PhoneNotes.batch(lines, 0)); // the hourly "still here"
        assertEquals(0, PhoneNotes.take(new ArrayList<>(), PhoneNotes.BATCH_MAX));
    }

    @Test
    public void theMachinesAnswerSaysWhatHappensToTheQueue() {
        assertEquals(PhoneNotes.Next.SENT, PhoneNotes.next(200));
        assertEquals(PhoneNotes.Next.DROP, PhoneNotes.next(400));
        assertEquals(PhoneNotes.Next.SMALLER, PhoneNotes.next(413));
        assertEquals(PhoneNotes.Next.ENDED, PhoneNotes.next(401, "{\"error\":\"unknown_phone\"}"));
        assertEquals(PhoneNotes.Next.ENDED, PhoneNotes.next(410, "{\"error\":\"turned_off\"}"));
        // the same codes from a sign-in page or a proxy in between keep the token
        assertEquals(PhoneNotes.Next.RETRY, PhoneNotes.next(401, "<html>Sign in</html>"));
        assertEquals(PhoneNotes.Next.RETRY, PhoneNotes.next(410));
        assertEquals(PhoneNotes.Next.LATER, PhoneNotes.next(429));
        assertEquals(PhoneNotes.Next.LATER, PhoneNotes.next(503));
        for (int status : new int[] {0, 302, 403, 500}) assertEquals(PhoneNotes.Next.RETRY, PhoneNotes.next(status));
        assertEquals(600, PhoneNotes.retryAfter("{\"error\":\"too_many_notifications\",\"retry_after\":600}", 300));
        assertEquals(300, PhoneNotes.retryAfter("{\"error\":\"busy\"}", 300));
        assertEquals(60, PhoneNotes.retryAfter("{\"retry_after\":1}", 300));
        assertEquals(3600, PhoneNotes.retryAfter("{\"retry_after\":999999}", 300));
    }

    @Test
    public void onlyTheSentLinesLeaveTheQueue() {
        List<String> queue = new ArrayList<>(Arrays.asList("a", "b", "c", "d"));
        assertEquals(Arrays.asList("c", "d"), PhoneNotes.remaining(queue, Arrays.asList("a", "b")));
        // a second run already took a and b, and new ones came: dropping again never takes lines that weren't sent
        assertEquals(Arrays.asList("c", "d", "e"), PhoneNotes.remaining(Arrays.asList("c", "d", "e"), Arrays.asList("a", "b")));
        // the oldest made room meanwhile: what was sent goes, wherever it is now
        assertEquals(Arrays.asList("c", "x"), PhoneNotes.remaining(Arrays.asList("b", "c", "x"), Arrays.asList("a", "b")));
        assertEquals(queue, PhoneNotes.remaining(queue, new ArrayList<>()));
    }

    @Test
    public void twoJobsAtOnceSendOneAfterTheOther() throws Exception {
        PhoneNotes.Single single = new PhoneNotes.Single();
        AtomicBoolean stop = new AtomicBoolean();
        AtomicInteger inside = new AtomicInteger(), most = new AtomicInteger(), runs = new AtomicInteger();
        CountDownLatch started = new CountDownLatch(1), second = new CountDownLatch(1);
        Thread first = new Thread(() -> single.run(() -> {
            most.accumulateAndGet(inside.incrementAndGet(), Math::max);
            if (runs.incrementAndGet() == 1) {
                started.countDown();
                try {
                    second.await(5, TimeUnit.SECONDS);
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                }
            }
            inside.decrementAndGet();
            return false;
        }, stop));
        first.start();
        assertTrue(started.await(5, TimeUnit.SECONDS));
        // the heartbeat starts while the first run is sending: it doesn't send, it asks the first to go on once more
        assertFalse(single.run(() -> {
            most.accumulateAndGet(inside.incrementAndGet(), Math::max);
            inside.decrementAndGet();
            return false;
        }, stop));
        second.countDown();
        first.join(5000);
        assertEquals(1, most.get());
        assertEquals(2, runs.get());
        // Android stops the job: the run ends and asks to be tried again
        assertTrue(single.run(() -> {
            stop.set(true);
            return false;
        }, stop));
    }

    @Test
    public void aNotificationDuringARunGoesOutInThatRun() throws Exception {
        PhoneNotes.Single single = new PhoneNotes.Single();
        AtomicBoolean stop = new AtomicBoolean();
        AtomicInteger runs = new AtomicInteger();
        CountDownLatch started = new CountDownLatch(1), poked = new CountDownLatch(1);
        assertFalse(single.poke()); // nothing running: the caller schedules a job
        Thread first = new Thread(() -> single.run(() -> {
            if (runs.incrementAndGet() == 1) {
                started.countDown();
                try {
                    poked.await(5, TimeUnit.SECONDS);
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                }
            }
            return false;
        }, stop));
        first.start();
        assertTrue(started.await(5, TimeUnit.SECONDS));
        assertTrue(single.poke()); // a run is going: it goes round once more, no job needed
        poked.countDown();
        first.join(5000);
        assertEquals(2, runs.get());
        assertFalse(single.poke()); // the run ended: the next notification schedules a job again
    }

    @Test
    public void anErrorInARunNeverLeavesItRunning() {
        PhoneNotes.Single single = new PhoneNotes.Single();
        AtomicBoolean stop = new AtomicBoolean();
        try {
            single.run(() -> { throw new StackOverflowError(); }, stop);
        } catch (StackOverflowError expected) {
            // thrown on to the job, which Android ends
        }
        assertFalse(single.poke()); // not left running: the next notification schedules a job
        AtomicInteger runs = new AtomicInteger();
        assertFalse(single.run(() -> { runs.incrementAndGet(); return false; }, stop));
        assertEquals(1, runs.get());
    }

    @Test
    public void aMailAppsLinesAreTheText() {
        assertEquals("Long text", PhoneNotes.body("Long text", Arrays.asList("x"), "short"));
        assertEquals("Robin: Lunch?\nSam: Invoice", PhoneNotes.body("", Arrays.asList("Robin: Lunch?", " ", "Sam: Invoice"), "2 new messages"));
        assertEquals("short", PhoneNotes.body(null, null, "short"));
        assertEquals("{\"notifications\":[],\"access\":\"off\"}", PhoneNotes.batch(new ArrayList<>(), 0, "off"));
        assertEquals("{\"notifications\":[],\"access\":\"off\",\"notes\":\"declined\"}", PhoneNotes.batch(new ArrayList<>(), 0, "none"));
    }

    @Test
    public void theQueueKeepsTheNewestWhenFull() {
        assertEquals(0, PhoneNotes.overflow(10, 1));
        assertEquals(1, PhoneNotes.overflow(PhoneNotes.QUEUE_MAX, 1));
    }

    @Test
    public void onlyTheMachinesTokenAndDeviceShapesAreKept() {
        assertTrue(PhoneNotes.TOKEN.matcher("tmph1_" + new String(new char[43]).replace('\0', 'a')).matches());
        assertFalse(PhoneNotes.TOKEN.matcher("tmph1_short").matches());
        assertTrue(PhoneNotes.DEVICE.matcher("ph_0123456789abcdef").matches());
        assertFalse(PhoneNotes.DEVICE.matcher("../x").matches());
    }
}
