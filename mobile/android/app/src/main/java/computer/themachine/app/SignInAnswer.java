package computer.themachine.app;

import java.io.IOException;
import java.io.InputStream;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.net.URI;
import java.net.URLDecoder;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Consumer;

/**
 * The owner's sign-in to ChatGPT, or to Google with their own Google app, started in the Machine's dashboard in this app.
 * That page comes back only to 127.0.0.1, which is this phone: so the app listens there, at the port the Machine put in the
 * address, from the moment that address leaves for the browser until the one answer with its state is in, 10 minutes at
 * most, as long as the Machine waits for it. The dashboard hands the answer to the Machine (settings-chatgpt.js, connections-google.js). Only a one-time code passes here: the verifier it is worth
 * something with, and the tokens, stay on the Machine. Nothing is kept or logged. Pure: no Android, so SignInAnswerTest
 * runs anywhere. Same as ios/App/Shared/SignInAnswer.swift and desktop/src/chatgpt.rs.
 */
final class SignInAnswer {
    static final int LASTS = 10 * 60 * 1000;
    static final int BIGGEST = 16 * 1024;
    static final int MOST = 16; // connections at once
    static final int FREES = 1000; // ms: a listener just stopped keeps its port until its own thread is out of accept()
    private static final String BACK = "http://127.0.0.1:";
    // The page's host, where on this phone it comes back to, and the dashboard's event for it
    private static final String[][] PAGES = {{"auth.openai.com", "/auth/callback", "machinesignin"},
        {"accounts.google.com", "/oauth2/callback", "machinegoogle"}};

    /** What the dashboard goes to on Cancel: nobody waits for the answer any more. */
    static final String STOPPED = "computer.themachine.app://sign-in-stopped";

    int lasts = LASTS;
    final int port;
    final String event;
    private final String path, state;
    private final AtomicInteger open = new AtomicInteger();
    private volatile boolean over;
    private ServerSocket server;

    private SignInAnswer(int port, String path, String event, String state) {
        this.port = port;
        this.path = path;
        this.event = event;
        this.state = state;
    }

    /** For OpenAI's or Google's sign-in page that comes back to this phone; null for any other address. */
    static SignInAnswer of(String url) {
        try {
            URI u = new URI(url);
            String[] page = null;
            for (String[] one : PAGES) if (one[0].equals(u.getRawAuthority())) page = one;
            if (!"https".equals(u.getScheme()) || page == null) return null;
            String back = part(u.getRawQuery(), "redirect_uri"), state = part(u.getRawQuery(), "state");
            if (back == null || state == null || state.length() < 32 || !back.startsWith(BACK) || !back.endsWith(page[1])) return null;
            String port = back.substring(BACK.length(), back.length() - page[1].length());
            if (!port.matches("[0-9]{4,5}")) return null;
            int n = Integer.parseInt(port);
            return n < 1024 || n > 65535 ? null : new SignInAnswer(n, page[1], page[2], state);
        } catch (Exception e) {
            return null;
        }
    }

    /** The one value of that name in a query; null without it, or with two. */
    static String part(String query, String name) {
        String found = null;
        for (String pair : query == null ? new String[0] : query.split("&")) {
            int at = pair.indexOf('=');
            if (at < 0 || !pair.substring(0, at).equals(name)) continue;
            if (found != null) return null;
            try {
                found = URLDecoder.decode(pair.substring(at + 1), "UTF-8");
            } catch (Exception e) {
                return null;
            }
        }
        return found;
    }

    /** The query of this sign-in's own answer, from the head of a request; null for anything else. */
    String asked(String head) {
        String[] lines = head.split("\r\n");
        String[] first = lines[0].split(" ");
        if (first.length != 3 || !"GET".equals(first[0]) || !first[2].startsWith("HTTP/1.") || !first[1].startsWith(path + "?")) return null;
        int hosts = 0;
        for (int i = 1; i < lines.length && !lines[i].isEmpty(); i++) {
            int at = lines[i].indexOf(':');
            if (at < 0 || !lines[i].substring(0, at).equalsIgnoreCase("host")) continue;
            if (hosts++ > 0 || !lines[i].substring(at + 1).trim().equals("127.0.0.1:" + port)) return null;
        }
        String query = first[1].substring(path.length() + 1);
        return hosts == 1 && state.equals(part(query, "state")) ? query : null;
    }

    /**
     * Listens until the answer, the end of its time or stop(). page: what the browser shows then. came: the answer's
     * query, once, on this listener's own thread; ended: always, last, true when its time ran out. False when the port is
     * taken, and stays so for a second: a sign-in pressed again right after Cancel gets the port of the one just stopped.
     */
    boolean listen(String page, Consumer<String> came, Consumer<Boolean> ended) {
        for (long end = System.nanoTime() + FREES * 1_000_000L; server == null; ) {
            ServerSocket one = null;
            try {
                one = new ServerSocket();
                one.setReuseAddress(true);
                one.bind(new InetSocketAddress(InetAddress.getByName("127.0.0.1"), port), 16);
                one.setSoTimeout(1000);
                server = one;
            } catch (IOException e) {
                try {
                    if (one != null) one.close();
                    if (System.nanoTime() < end) Thread.sleep(20);
                } catch (IOException | InterruptedException closed) {
                    // on to the next try
                }
                if (System.nanoTime() >= end) {
                    over = true;
                    return false;
                }
            }
        }
        long until = System.nanoTime() + lasts * 1_000_000L;
        Thread thread = new Thread(() -> {
            try {
                while (!over && System.nanoTime() < until) {
                    try {
                        Socket socket = server.accept();
                        // Each on its own: a browser opens connections it says nothing on
                        if (open.incrementAndGet() > MOST) {
                            open.decrementAndGet();
                            socket.close();
                            continue;
                        }
                        Thread one = new Thread(() -> {
                            try {
                                answer(socket, page, came);
                            } finally {
                                open.decrementAndGet();
                            }
                        }, "sign-in-answer");
                        one.setDaemon(true);
                        one.start();
                    } catch (SocketTimeoutException e) {
                        // look at the time again
                    }
                }
            } catch (IOException e) {
                // stopped
            } finally {
                boolean late;
                synchronized (this) { // an answer that is just in is not late
                    late = !over;
                    over = true;
                }
                stop();
                ended.accept(late);
            }
        }, "sign-in-listener");
        thread.setDaemon(true);
        thread.start();
        return true;
    }

    void stop() {
        over = true;
        try {
            if (server != null) server.close();
        } catch (IOException e) {
            // closed
        }
    }

    private void answer(Socket socket, String page, Consumer<String> came) {
        try (Socket s = socket) {
            s.setSoTimeout(5000);
            InputStream in = s.getInputStream();
            StringBuilder head = new StringBuilder();
            byte[] some = new byte[2048];
            while (head.indexOf("\r\n\r\n") < 0) {
                int n = in.read(some);
                if (n < 0 || head.length() + n > BIGGEST) return;
                head.append(new String(some, 0, n, StandardCharsets.ISO_8859_1));
            }
            String query = asked(head.toString());
            synchronized (this) { // once
                if (over) query = null;
                else if (query != null) over = true;
            }
            byte[] body = (query == null ? "" : page).getBytes(StandardCharsets.UTF_8);
            s.getOutputStream().write(("HTTP/1.1 " + (query == null ? "404 Not Found" : "200 OK")
                + "\r\nContent-Type: text/html; charset=utf-8\r\nContent-Length: " + body.length
                + "\r\nCache-Control: no-store\r\nReferrer-Policy: no-referrer\r\nX-Content-Type-Options: nosniff"
                + "\r\nConnection: close\r\n\r\n").getBytes(StandardCharsets.US_ASCII));
            s.getOutputStream().write(body);
            s.getOutputStream().flush();
            if (query != null) came.accept(query);
        } catch (IOException e) {
            // the browser is gone, or said nothing
        }
    }
}
