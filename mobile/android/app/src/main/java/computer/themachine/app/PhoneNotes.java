package computer.themachine.app;

import java.util.List;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.function.BooleanSupplier;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * The phone's notifications for its Machine (mobile/README.md, Notifications; machine/sources/phone_app.py on the
 * Machine): which ones go, each one's line in the upload, and what an upload's answer means. Plain Java, no Android
 * classes, so the unit tests run it as it is. NotificationReader reads them, PhoneQueue keeps them, PhoneUpload sends.
 */
final class PhoneNotes {

    private PhoneNotes() {}

    static final Pattern TOKEN = Pattern.compile("tmph1_[A-Za-z0-9_-]{43}");
    static final Pattern DEVICE = Pattern.compile("ph_[0-9a-f]{16}");
    /** The Machine's own limits (phone_app.BATCH_MAX, BATCH_BYTES): a batch stays under both. */
    static final int BATCH_MAX = 100, BATCH_BYTES = 200 * 1024;
    static final int TITLE_MAX = 1000, TEXT_MAX = 4000, KEY_MAX = 512, SUBTEXT_MAX = 200, CATEGORY_MAX = 64;
    /** What the phone keeps while the Machine can't be reached: the oldest go first beyond it. */
    static final int QUEUE_MAX = 2000;
    /** Android's own and the system's notifications (charging, USB, the status bar) never go. */
    static final String[] SYSTEM = {"android", "com.android.systemui", "com.android.providers.downloads", "com.android.vending"};
    /** Notification kinds that are the phone at work, not a message: a service, progress, playback, a system notice. */
    static final String[] SYSTEM_KINDS = {"sys", "service", "progress", "transport", "status", "navigation", "stopwatch", "location_sharing"};

    /**
     * Whether a notification stays on the phone: the app's own, an ongoing one (music, navigation, a download), a
     * group's summary (its messages come one by one), the system's, or one with nothing to say.
     */
    static boolean skip(String pkg, String own, boolean ongoing, boolean summary, String category, String title, String text, boolean removed) {
        if (pkg == null || pkg.isEmpty() || pkg.equals(own) || ongoing || summary) return true;
        for (String s : SYSTEM) if (s.equals(pkg)) return true;
        if (category != null) for (String k : SYSTEM_KINDS) if (k.equals(category)) return true;
        return !removed && blank(title) && blank(text);
    }

    /** One notification as the upload carries it (phone_app.envelope reads it): key, package, time, change, words. */
    static String item(String key, String pkg, long postedAt, boolean removed, String title, String text) {
        return item(key, pkg, postedAt, removed, title, text, null);
    }

    /**
     * With subText, the account line an app shows (an address, a workspace): the Machine leaves out a notification
     * only when it is for an account that is connected there itself.
     */
    static String item(String key, String pkg, long postedAt, boolean removed, String title, String text, String subText) {
        return item(key, pkg, postedAt, removed, title, text, subText, null);
    }

    /**
     * With Android's category (Notification.category: "email", "msg", "call", "event", ...; null when the app sets
     * none): the Machine leaves out only the kinds a connection there brings in itself (mail, chat messages).
     */
    static String item(String key, String pkg, long postedAt, boolean removed, String title, String text, String subText, String category) {
        StringBuilder out = new StringBuilder(64);
        out.append("{\"key\":").append(quote(cut(key, KEY_MAX)))
            .append(",\"package\":").append(quote(pkg))
            .append(",\"posted_at_ms\":").append(postedAt)
            .append(",\"change\":").append(removed ? "\"removed\"" : "\"posted\"")
            .append(",\"category\":").append(blank(category) ? "null" : quote(cut(category.trim(), CATEGORY_MAX)));
        if (!removed) {
            out.append(",\"title\":").append(quote(cut(title, TITLE_MAX)))
                .append(",\"text\":").append(quote(cut(text, TEXT_MAX)));
            if (!blank(subText)) out.append(",\"subtext\":").append(quote(cut(subText.trim(), SUBTEXT_MAX)));
        }
        return out.append('}').toString();
    }

    /** How many of the queued lines (oldest first) one batch takes: at most `max` and BATCH_BYTES. */
    static int take(List<String> lines, int max) {
        int n = 0, bytes = 32;
        for (String line : lines) {
            bytes += utf8Length(line) + 1;
            if (n >= max || (n > 0 && bytes > BATCH_BYTES)) break;
            n++;
        }
        return n;
    }

    /** The upload's body for the first `n` lines; none says the phone is still there. */
    static String batch(List<String> lines, int n) {
        return batch(lines, n, "on");
    }

    /** access (PhoneUpload.access): "off" says Android's notification access for the app went off, "none" that the
     *  owner never said yes to notifications on this phone (calls only); the Machine shows both, and only "off" asks. */
    static String batch(List<String> lines, int n, String access) {
        StringBuilder out = new StringBuilder("{\"notifications\":[");
        for (int i = 0; i < n; i++) {
            if (i > 0) out.append(',');
            out.append(lines.get(i));
        }
        out.append(']');
        return access(out, access);
    }

    /** "none" goes as "off" plus "notes":"declined": a Machine from before reads it as off, as it always did. */
    static String access(StringBuilder out, String access) {
        if ("off".equals(access) || "none".equals(access)) out.append(",\"access\":\"off\"");
        if ("none".equals(access)) out.append(",\"notes\":\"declined\"");
        return out.append('}').toString();
    }

    /**
     * What a notification says: its long text, else its lines (a mail app's inbox style, one per message), else its
     * short text.
     */
    static String body(String big, List<String> lines, String text) {
        if (!blank(big)) return big;
        if (lines != null) {
            StringBuilder out = new StringBuilder();
            for (String line : lines) {
                if (blank(line)) continue;
                if (out.length() > 0) out.append('\n');
                out.append(line);
            }
            if (out.length() > 0) return out.toString();
        }
        return text == null ? "" : text;
    }

    /**
     * The queue after `sent` went: its head when the queue still starts with them (the usual case), else each sent
     * line once wherever it is now (the oldest made room meanwhile), so a line that wasn't sent is never dropped.
     */
    static List<String> remaining(List<String> queue, List<String> sent) {
        if (sent.isEmpty()) return new java.util.ArrayList<>(queue);
        if (queue.size() >= sent.size() && queue.subList(0, sent.size()).equals(sent)) {
            return new java.util.ArrayList<>(queue.subList(sent.size(), queue.size()));
        }
        List<String> left = new java.util.ArrayList<>(queue);
        for (String line : sent) left.remove(line);
        return left;
    }

    /**
     * One upload at a time: the jobs can start together (after Doze, or when the network is back). A run that finds
     * another going asks it to go on once more (it may have missed the newest lines) and returns at once.
     */
    static final class Single {
        private boolean running, again;

        /** body: true to try again later. stop: set by Android to end the run (it then tries again later). */
        boolean run(BooleanSupplier body, AtomicBoolean stop) {
            synchronized (this) {
                if (running) {
                    again = true;
                    return false;
                }
                running = true;
                again = false;
                stop.set(false);
            }
            boolean ended = false;
            try {
                while (true) {
                    boolean retry = body.getAsBoolean();
                    synchronized (this) { // decided under the lock: a poke either lands before this or finds no run
                        if (retry || !again || stop.get()) {
                            running = false;
                            ended = true;
                            return retry || stop.get();
                        }
                        again = false;
                    }
                }
            } finally { // any Throwable too (an Error): never left running, which would stop every later run
                if (!ended) {
                    synchronized (this) {
                        running = false;
                    }
                }
            }
        }

        /** A new notification is queued: true when a run is going now and takes it before it ends (no job needed). */
        synchronized boolean poke() {
            if (running) again = true;
            return running;
        }
    }

    enum Next { SENT, DROP, SMALLER, ENDED, LATER, RETRY }

    /**
     * What an upload's answer means: SENT (taken: the lines go), DROP (one notification the Machine can't read: it
     * goes, so it never blocks the rest; in a bigger batch, SMALLER first finds it), SMALLER (too big: half next time),
     * ENDED (the phone was removed, or Android turned off on the Machine: the token and the queue go), LATER (the
     * Machine asks to wait: Retry-After), else RETRY (offline, signed out, a redirect: kept, tried again with backoff).
     */
    static Next next(int status) {
        return next(status, "");
    }

    /**
     * 401 and 410 end the phone only when the Machine itself says so (unknown_phone, turned_off): a sign-in page or a
     * proxy in between answers the same codes, and the token stays for when the Machine is reached again.
     */
    static Next next(int status, String body) {
        String b = body == null ? "" : body;
        switch (status) {
            case 200: return Next.SENT;
            case 400: return Next.DROP;
            case 413: return Next.SMALLER;
            case 401: return b.contains("\"unknown_phone\"") ? Next.ENDED : Next.RETRY;
            case 410: return b.contains("\"turned_off\"") ? Next.ENDED : Next.RETRY;
            case 429:
            case 503: return Next.LATER;
            default: return Next.RETRY;
        }
    }

    private static final Pattern RETRY_AFTER = Pattern.compile("\"retry_after\"\\s*:\\s*(\\d{1,6})");

    /** Seconds to wait from the answer's retry_after, between a minute and an hour. */
    static long retryAfter(String body, long fallback) {
        Matcher m = RETRY_AFTER.matcher(body == null ? "" : body);
        long s = m.find() ? Long.parseLong(m.group(1)) : fallback;
        return Math.max(60, Math.min(3600, s));
    }

    /** Lines beyond QUEUE_MAX, oldest first, that make room for `adding` more. */
    static int overflow(int queued, int adding) {
        return Math.max(0, queued + adding - QUEUE_MAX);
    }

    static boolean blank(String s) {
        return s == null || s.trim().isEmpty();
    }

    static String cut(String s, int max) {
        if (s == null) return "";
        if (s.length() <= max) return s;
        int end = Character.isHighSurrogate(s.charAt(max - 1)) ? max - 1 : max;
        return s.substring(0, end);
    }

    /** A JSON string, for any text a notification has. */
    static String quote(String s) {
        StringBuilder out = new StringBuilder(s == null ? 2 : s.length() + 2).append('"');
        if (s != null) {
            for (int i = 0; i < s.length(); i++) {
                char c = s.charAt(i);
                switch (c) {
                    case '"': out.append("\\\""); break;
                    case '\\': out.append("\\\\"); break;
                    case '\n': out.append("\\n"); break;
                    case '\r': out.append("\\r"); break;
                    case '\t': out.append("\\t"); break;
                    default:
                        if (c < 0x20 || c == 0x2028 || c == 0x2029) out.append(String.format("\\u%04x", (int) c));
                        else out.append(c);
                }
            }
        }
        return out.append('"').toString();
    }

    private static int utf8Length(String s) {
        int n = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c < 0x80) n += 1;
            else if (c < 0x800) n += 2;
            else if (Character.isHighSurrogate(c)) { n += 4; i++; }
            else n += 3;
        }
        return n;
    }
}
