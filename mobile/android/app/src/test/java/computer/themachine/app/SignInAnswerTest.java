package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNotNull;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.URLEncoder;
import java.util.Random;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;

import org.junit.Test;

/** SignInAnswer: OpenAI's or Google's page comes back to this phone, once, and nothing else is heard. No network but 127.0.0.1. */
public class SignInAnswerTest {
    private static final String STATE = "abcdefghijklmnopqrstuvwxyz0123456789_-";

    /** Below the ports the system gives out by itself (32768 and up): there another program could take it before the listener does. */
    private static int freePort() throws Exception {
        for (int i = 0; ; i++) {
            int port = 20000 + new Random().nextInt(12000);
            try (ServerSocket free = new ServerSocket(port, 1, InetAddress.getByName("127.0.0.1"))) {
                return port;
            } catch (IOException e) {
                if (i > 20) throw e;
            }
        }
    }

    private static String page(String host, String back, String state) throws Exception {
        return "https://" + host + "/api/accounts/authorize?client_id=x&redirect_uri=" + URLEncoder.encode(back, "UTF-8") + "&state=" + state;
    }

    /** The port is free again, within five seconds: on a busy computer its listener's own thread may still be letting go of it. */
    private static void assertFree(int port) throws Exception {
        for (long end = System.nanoTime() + TimeUnit.SECONDS.toNanos(5); ; Thread.sleep(20)) {
            try {
                new ServerSocket(port, 1, InetAddress.getByName("127.0.0.1")).close();
                return;
            } catch (IOException taken) {
                if (System.nanoTime() > end) throw taken;
            }
        }
    }

    private static String get(int port, String target, String host) throws Exception {
        try (Socket s = new Socket(InetAddress.getByName("127.0.0.1"), port)) {
            s.setSoTimeout(5000);
            s.getOutputStream().write(("GET " + target + " HTTP/1.1\r\nHost: " + host + "\r\n\r\n").getBytes("US-ASCII"));
            ByteArrayOutputStream all = new ByteArrayOutputStream();
            byte[] some = new byte[1024];
            for (int n; (n = s.getInputStream().read(some)) > 0; ) all.write(some, 0, n);
            return all.toString("UTF-8");
        }
    }

    @Test
    public void onlyOpenAisPageThatComesBackHere() throws Exception {
        assertEquals(23456, SignInAnswer.of(page("auth.openai.com", "http://127.0.0.1:23456/auth/callback", STATE)).port);
        for (String[] no : new String[][] {
            {"auth.openai.com.evil.example", "http://127.0.0.1:23456/auth/callback", STATE},
            {"auth.openai.com:444", "http://127.0.0.1:23456/auth/callback", STATE},
            {"a@auth.openai.com", "http://127.0.0.1:23456/auth/callback", STATE},
            {"auth.openai.com", "http://127.0.0.1:0080/auth/callback", STATE},
            {"auth.openai.com", "http://127.0.0.1:99999/auth/callback", STATE},
            {"auth.openai.com", "http://127.0.0.1:23456/other", STATE},
            {"auth.openai.com", "http://localhost:23456/auth/callback", STATE},
            {"auth.openai.com", "https://example.com/auth/callback", STATE},
            {"auth.openai.com", "http://127.0.0.1:23456/auth/callback", "short"},
        }) assertNull(String.join(" ", no), SignInAnswer.of(page(no[0], no[1], no[2])));
        for (String no : new String[] {null, "", "not an address", "https://auth.openai.com/", "http://auth.openai.com/?state=" + STATE}) assertNull(SignInAnswer.of(no));
    }

    @Test
    public void googlesPageComesBackToItsOwnPlace() throws Exception {
        SignInAnswer google = SignInAnswer.of(page("accounts.google.com", "http://127.0.0.1:43599/oauth2/callback", STATE));
        assertEquals(43599, google.port);
        assertEquals("machinegoogle", google.event);
        assertEquals("machinesignin", SignInAnswer.of(page("auth.openai.com", "http://127.0.0.1:43599/auth/callback", STATE)).event);
        String host = " HTTP/1.1\r\nHost: 127.0.0.1:43599\r\n\r\n";
        assertEquals("code=x&state=" + STATE, google.asked("GET /oauth2/callback?code=x&state=" + STATE + host));
        assertNull(google.asked("GET /auth/callback?code=x&state=" + STATE + host));
        for (String[] no : new String[][] {
            {"accounts.google.com.evil.example", "http://127.0.0.1:43599/oauth2/callback", STATE},
            {"accounts.google.com:444", "http://127.0.0.1:43599/oauth2/callback", STATE},
            {"a@accounts.google.com", "http://127.0.0.1:43599/oauth2/callback", STATE},
            {"myaccount.google.com", "http://127.0.0.1:43599/oauth2/callback", STATE},
            {"accounts.google.com", "http://127.0.0.1:43599/auth/callback", STATE},
            {"auth.openai.com", "http://127.0.0.1:43599/oauth2/callback", STATE},
            {"accounts.google.com", "http://localhost:43599/oauth2/callback", STATE},
            {"accounts.google.com", "https://example.com/oauth2/callback", STATE},
            {"accounts.google.com", "http://127.0.0.1:43599/oauth2/callback", "short"},
        }) assertNull(String.join(" ", no), SignInAnswer.of(page(no[0], no[1], no[2])));
    }

    @Test
    public void saysWhenItsTimeRanOutButNotWhenItWasStopped() throws Exception {
        assertEquals(600000, SignInAnswer.LASTS); // as long as the Machine's own question
        for (boolean stopped : new boolean[] {false, true}) {
            int port = freePort();
            SignInAnswer sign = SignInAnswer.of(page("accounts.google.com", "http://127.0.0.1:" + port + "/oauth2/callback", STATE));
            sign.lasts = stopped ? 60000 : 100;
            LinkedBlockingQueue<Boolean> late = new LinkedBlockingQueue<>();
            assertTrue(sign.listen("", q -> {}, late::add));
            if (stopped) {
                sign.stop();
                SignInAnswer again = SignInAnswer.of(page("accounts.google.com", "http://127.0.0.1:" + port + "/oauth2/callback", STATE));
                assertTrue(again.listen("", q -> {}, l -> {})); // opened again at once: the same port
                again.stop();
            }
            assertEquals(!stopped, late.poll(5, TimeUnit.SECONDS));
            assertFree(port);
        }
    }

    @Test
    public void aPortLetGoOfAMomentLaterIsStillListenedOn() throws Exception {
        int port = freePort();
        ServerSocket before = new ServerSocket(port, 1, InetAddress.getByName("127.0.0.1"));
        Thread goes = new Thread(() -> {
            try (before) {
                Thread.sleep(150);
            } catch (IOException | InterruptedException e) {
                throw new IllegalStateException(e);
            }
        });
        goes.start();
        SignInAnswer sign = SignInAnswer.of(page("auth.openai.com", "http://127.0.0.1:" + port + "/auth/callback", STATE));
        assertTrue(sign.listen("", q -> {}, l -> {}));
        sign.stop();
        goes.join();
    }

    @Test
    public void oneAnswerWithItsStateThenNobodyListens() throws Exception {
        int port = freePort();
        SignInAnswer sign = SignInAnswer.of(page("auth.openai.com", "http://127.0.0.1:" + port + "/auth/callback", STATE));
        LinkedBlockingQueue<String> came = new LinkedBlockingQueue<>();
        CountDownLatch ended = new CountDownLatch(1);
        LinkedBlockingQueue<Boolean> late = new LinkedBlockingQueue<>();
        assertTrue(sign.listen("<p>Back", came::add, l -> {
            late.add(l);
            ended.countDown();
        }));
        String here = "127.0.0.1:" + port, good = "/auth/callback?code=c%2F1&state=" + STATE;
        Socket quiet = new Socket(InetAddress.getByName("127.0.0.1"), port); // a browser opens more than it uses
        for (String no : new String[] {"/favicon.ico", "/auth/callback", "/auth/callback?code=x", "/auth/callback?code=x&state=y",
            "/auth/done?code=x&state=" + STATE, good + "&state=y"}) assertTrue(no, get(port, no, here).startsWith("HTTP/1.1 404 "));
        assertTrue(get(port, good, "evil.example:" + port).startsWith("HTTP/1.1 404 "));
        assertTrue(get(port, good, here + "\r\nHost: evil.example").startsWith("HTTP/1.1 404 "));
        assertTrue(came.isEmpty());
        String said = get(port, good, here);
        assertTrue(said, said.startsWith("HTTP/1.1 200 ") && said.endsWith("<p>Back") && said.contains("no-store") && !said.contains(STATE));
        assertEquals("code=c%2F1&state=" + STATE, came.poll(5, TimeUnit.SECONDS));
        assertTrue(ended.await(5, TimeUnit.SECONDS));
        assertEquals(false, late.poll()); // answered
        quiet.close();
        assertTrue(came.isEmpty());
        try (ServerSocket again = new ServerSocket(port, 1, InetAddress.getByName("127.0.0.1"))) {
            assertNotNull(again); // its port is free again
            SignInAnswer taken = SignInAnswer.of(page("auth.openai.com", "http://127.0.0.1:" + port + "/auth/callback", STATE));
            assertFalse(taken.listen("", came::add, l -> {}));
        }
    }
}
