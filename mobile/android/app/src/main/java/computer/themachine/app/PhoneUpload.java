package computer.themachine.app;

import android.app.job.JobInfo;
import android.app.job.JobParameters;
import android.app.job.JobScheduler;
import android.app.job.JobService;
import android.content.ComponentName;
import android.content.Context;
import android.webkit.CookieManager;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.atomic.AtomicBoolean;

/**
 * Sends the waiting notifications (PhoneQueue) to the saved Machine in batches: POST api/phone/notifications over
 * https, with the WebView's own sign-in (or Tailscale for a Machine of the owner's own) and the phone's token
 * (X-Phone-Token), both, as phone_app.accept checks them. A JobScheduler job that needs a network, so Android runs it
 * when it allows (Doze's windows) and backs off when the Machine can't be reached. Once an hour it says the phone is
 * still there, with an empty batch, and whether Android's notification access is off. Nothing it sends is logged.
 * A hosted Machine's uploads go to its slug host, never its name, once the app has it (uploadUrl, UploadHost).
 *
 * One run at a time (RUNNING): the jobs can start together (after Doze, or when the network is back), and a second
 * run asks the first to go on (AGAIN) instead of sending the same lines. Sent lines leave the queue by their content.
 *
 * The token comes from the signed-in dashboard (www/inject.js, phone_notifications_register), only for the Machine the
 * owner said yes to on the app's own screen, and lives in PhoneLink with that Machine. The phone removed on the
 * Machine, Android turned off there, another Machine saved or the app signed out: the token and the queue go, and the
 * app asks again only when the owner taps Allow notification access.
 *
 * It also sends the phone's calls (CallLogReader, PhoneCalls), first in each run, read from Android's call log itself,
 * once the owner said yes to them for this Machine and Android allowed it.
 */
public class PhoneUpload extends JobService {

    private static final int JOB = 7311, HEARTBEAT_JOB = 7312, LATER_JOB = 7313;
    private static final long SOON = 20_000, BACKOFF = 60_000, HOUR = 3_600_000;
    private static final int TIMEOUT = 20_000, ROUNDS = 20;

    private static final PhoneNotes.Single SINGLE = new PhoneNotes.Single();
    private static final AtomicBoolean STOP = new AtomicBoolean();

    /** The token, only for the Machine it was given by and the owner said yes to, for notifications or for calls (a
     *  different Machine saved since: none). Each is its own connection: notifications go only with their own yes
     *  (notesOn), calls only with theirs (CallLogReader.on). */
    static String token(Context c) {
        String token = PhoneLink.get(c, "token"), machine = MachinePushService.machine(c);
        if (token == null || machine == null || !machine.equals(PhoneLink.get(c, "machine")) || !linked(c, machine)) return null;
        return PhoneNotes.TOKEN.matcher(token).matches() ? token : null;
    }

    /** Whether the owner said yes to this Machine on the notifications screen or on the calls screen, or said yes to
     *  calls before Android's permission went (calls_off, CallLogReader.check): the token stays so the hourly upload
     *  keeps saying "call_log": "off", until the phone is removed there, another Machine is saved or the app signs out. */
    static boolean linked(Context c, String machine) {
        return machine != null && (machine.equals(PhoneLink.get(c, "consent")) || machine.equals(PhoneLink.get(c, "calls"))
            || machine.equals(PhoneLink.get(c, "calls_off")));
    }

    /** Notifications go to the Machine: the phone has its token and the owner said yes to notifications for it. */
    static boolean notesOn(Context c) {
        return consented(c) && token(c) != null;
    }

    static String device(Context c) {
        return PhoneLink.get(c, "device");
    }

    /** Whether the phone was removed on the Machine (or Android turned off there): only a tap asks again. */
    static boolean ended(Context c) {
        return PhoneLink.flag(c, "ended");
    }

    /** Whether the owner said yes on the app's own screen for the Machine saved now. */
    static boolean consented(Context c) {
        String machine = MachinePushService.machine(c);
        return machine != null && machine.equals(PhoneLink.get(c, "consent"));
    }

    /** The owner said yes on the app's own screen: for this Machine only. */
    static void consent(Context c) {
        String machine = MachinePushService.machine(c);
        if (machine != null) PhoneLink.put(c, "consent", machine, "ended", null);
    }

    /** Keeps the token the Machine gave, only for the Machine the owner said yes to (notifications or calls). */
    static boolean keep(Context c, String token, String device, String machine) {
        if (!linked(c, machine)) return false;
        // upload_tried cleared: the first upload, seconds from now with the owner's sign-in fresh, asks for the upload host
        PhoneLink.put(c, "token", token, "device", device, "machine", machine, "ended", null, "batch", null, "upload_tried", null);
        heartbeat(c);
        now(c);
        return true;
    }

    /** A hosted Machine moved to its owner's name: the same Machine, so its token and the owner's yes stay good there. */
    static void moved(Context c, String from, String to) {
        if (from == null || to == null) return;
        if (from.equals(PhoneLink.get(c, "machine"))) PhoneLink.put(c, "machine", to);
        if (from.equals(PhoneLink.get(c, "consent"))) PhoneLink.put(c, "consent", to);
        if (from.equals(PhoneLink.get(c, "calls"))) PhoneLink.put(c, "calls", to);
        if (from.equals(PhoneLink.get(c, "calls_machine"))) PhoneLink.put(c, "calls_machine", to);
        if (from.equals(PhoneLink.get(c, "calls_off"))) PhoneLink.put(c, "calls_off", to);
        if (from.equals(PhoneLink.get(c, "upload_for"))) PhoneLink.put(c, "upload_for", to); // its slug host is still its own
    }

    /** Where this phone's uploads go (UploadHost): for a hosted Machine its slug host, asked for once it has none (the
     *  first upload after pairing, and a phone paired by an earlier version at its next upload), at most once an hour
     *  while the answer is no host; until then, and for a Machine of the owner's own, the saved Machine's address. */
    static String uploadUrl(Context c, String machine, String path) {
        String saved = UploadHost.saved(machine, PhoneLink.get(c, "upload_host"), PhoneLink.get(c, "upload_for"));
        long now = System.currentTimeMillis();
        if (UploadHost.due(machine, saved, PhoneLink.time(c, "upload_tried"), now)) {
            PhoneLink.put(c, "upload_tried", now);
            String host = UploadHost.parse(machine, MachinePushService.request(c, UploadHost.askUrl(machine), null, null, null));
            if (host != null && machine.equals(MachinePushService.machine(c))) {
                PhoneLink.put(c, "upload_host", host, "upload_for", machine, "upload_tried", null);
                saved = host;
            }
        }
        return UploadHost.url(machine, saved, path);
    }

    /** The token and the waiting notifications go (the phone removed on the Machine, or Android turned off there), and
     *  then the yes to calls and where reading them stood too: the calls screen asks again. */
    static void forget(Context c, boolean ended) {
        PhoneLink.put(c, "token", null, "machine", null, "batch", null, "ended", ended ? Boolean.TRUE : null, "calls_off", null,
            "upload_host", null, "upload_for", null, "upload_tried", null);
        PhoneQueue.clear(c);
        if (ended) CallLogReader.unlink(c);
        JobScheduler scheduler = c.getSystemService(JobScheduler.class);
        if (scheduler != null) {
            scheduler.cancel(JOB);
            scheduler.cancel(HEARTBEAT_JOB);
            scheduler.cancel(LATER_JOB);
        }
    }

    /** The Machine ended the token this upload went with: forgotten, unless the phone was set up again meanwhile (a new
     *  token kept while the old one's upload was on its way, which the Machine ended by that set-up). */
    private static void ended(Context c, String token) {
        if (token.equals(PhoneLink.get(c, "token"))) forget(c, true);
    }

    /** Another Machine saved, or the app signed out: all of it, the owner's yes too. Only a tap starts it again. */
    static void unlink(Context c) {
        forget(c, true); // the yes to calls and where reading them stood go with it (CallLogReader.unlink)
        PhoneLink.put(c, "consent", null, "device", null);
    }

    /** A new token: the first upload goes now, not after SOON, so the Machine (and the page waiting for the phone) hears
     *  from it at once. Set up again with notification access allowed long ago, nothing else would start it: the
     *  listener stays connected (onListenerConnected doesn't come again), and a periodic heartbeat may wait its hour. */
    static void now(Context c) {
        if (SINGLE.poke()) return;
        schedule(c, new JobInfo.Builder(JOB, new ComponentName(c, PhoneUpload.class)), true);
    }

    /** A notification is waiting: sent within a short while, together with the ones that come after it. While a run
     *  is going (its job still counts as pending, so no new one would be scheduled), that run goes round once more. */
    static void soon(Context c) {
        if (SINGLE.poke()) return;
        schedule(c, new JobInfo.Builder(JOB, new ComponentName(c, PhoneUpload.class)).setMinimumLatency(SOON), false);
    }

    /** The Machine asked to wait, or a long queue goes on: its own job, so the one running now is never replaced. */
    private static void later(Context c, long seconds) {
        schedule(c, new JobInfo.Builder(LATER_JOB, new ComponentName(c, PhoneUpload.class)).setMinimumLatency(seconds * 1000), true);
    }

    /** Once an hour while the phone has its token (again after a restart of the phone, from NotificationReader or, for calls, CallLogReader.revive). */
    static void heartbeat(Context c) {
        JobScheduler scheduler = c.getSystemService(JobScheduler.class);
        if (scheduler == null || scheduler.getPendingJob(HEARTBEAT_JOB) != null) return;
        schedule(c, new JobInfo.Builder(HEARTBEAT_JOB, new ComponentName(c, PhoneUpload.class)).setPeriodic(HOUR).setPersisted(false), true);
    }

    private static void schedule(Context c, JobInfo.Builder job, boolean replace) {
        JobScheduler scheduler = c.getSystemService(JobScheduler.class);
        if (scheduler == null) return;
        JobInfo info = job.setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY).build();
        if (!replace && scheduler.getPendingJob(info.getId()) != null) return; // one already waits: it takes this one too
        if (!info.isPeriodic()) info = job.setBackoffCriteria(BACKOFF, JobInfo.BACKOFF_POLICY_EXPONENTIAL).build();
        try {
            scheduler.schedule(info);
        } catch (RuntimeException e) {
            // too many jobs right now: the next notification schedules it again
        }
    }

    @Override
    public boolean onStartJob(JobParameters params) {
        Context c = getApplicationContext();
        new Thread(() -> {
            jobFinished(params, run(c));
            CallLogReader.watch(c); // the call log's own trigger is one-shot: set again once this run is done
        }).start();
        return true;
    }

    @Override
    public boolean onStopJob(JobParameters params) {
        STOP.set(true); // the running batch ends, nothing more starts; once the network is back it goes on
        return true;
    }

    /** One run at a time (PhoneNotes.Single): true to try again later. Each run (the hourly one too) also asks Android
     *  to bind the listener again if it let go of it: no foreground service, no ongoing notification. */
    static boolean run(Context c) {
        NotificationReader.reattach(c);
        return SINGLE.run(() -> send(c), STOP);
    }

    /** Batches until the queue is empty: true to try again later with backoff. */
    private static boolean send(Context c) {
        String token = token(c), machine = MachinePushService.machine(c);
        if (token == null || machine == null) return false;
        String url = uploadUrl(c, machine, "api/phone/notifications");
        if (url == null) return false;
        Boolean calls = sendCalls(c, url, token);
        if (calls != null) return calls;
        int max = Math.max(1, Math.min(PhoneNotes.BATCH_MAX, PhoneLink.number(c, "batch", PhoneNotes.BATCH_MAX)));
        for (int round = 0; round < ROUNDS; round++) {
            if (STOP.get()) return true;
            List<String> lines = PhoneQueue.peek(c);
            int n = PhoneNotes.take(lines, max);
            List<String> sent = new ArrayList<>(lines.subList(0, n));
            String[] answer = post(url, token, PhoneCalls.said(PhoneNotes.batch(sent, n, access(c)), CallLogReader.on(c)));
            switch (PhoneNotes.next(Integer.parseInt(answer[0]), answer[1])) {
                case SENT:
                    PhoneQueue.drop(c, sent);
                    if (n >= lines.size()) return false;
                    break;
                case DROP:
                    if (n <= 1) PhoneQueue.drop(c, sent); // the one notification the Machine can't read: only it goes
                    else max = Math.max(1, n / 2); // halves until it is found, the rest of the batch still goes
                    break;
                case SMALLER:
                    if (n <= 1) PhoneQueue.drop(c, sent); // one notification the Machine won't take: it goes
                    max = Math.max(1, n / 2);
                    PhoneLink.put(c, "batch", max);
                    break;
                case ENDED:
                    ended(c, token);
                    return false;
                case LATER:
                    later(c, PhoneNotes.retryAfter(answer[1], 300));
                    return false;
                default:
                    return true;
            }
        }
        later(c, SOON / 1000); // a long queue: the rest in the next run
        return false;
    }

    /**
     * The calls since the last one the Machine took (CallLogReader), before the notifications: null
     * to go on with those, else what send returns (true: try again later). The call log is its own queue: where reading
     * stands moves on only once the Machine took the calls. A 400 halves the batch until the one call the Machine
     * can't read is found, and only that one is passed; a 413 halves it.
     */
    private static Boolean sendCalls(Context c, String url, String token) {
        CallLogReader.check(c); // Android's permission taken away: the yes and where reading stood go
        if (!CallLogReader.on(c)) return null;
        int max = PhoneCalls.BATCH_MAX;
        for (int round = 0; round < ROUNDS; round++) {
            if (STOP.get()) return true;
            CallLogReader.Read read = CallLogReader.next(c, max);
            if (read.last < 0) return null; // nothing since the last call taken
            if (read.lines.isEmpty()) { // only calls that never go (voicemail, blocked): past them
                CallLogReader.taken(c, read.last);
                continue;
            }
            int n = read.lines.size();
            String[] answer = post(url, token, PhoneCalls.said(PhoneCalls.batch(read.lines, n, access(c)), CallLogReader.on(c)));
            PhoneNotes.Next next = PhoneNotes.next(Integer.parseInt(answer[0]), answer[1]);
            if (PhoneCalls.moves(next, n)) CallLogReader.taken(c, read.last); // only once the Machine answered for them
            switch (next) {
                case SENT:
                    if (n < max) return null;
                    break;
                case DROP:
                case SMALLER:
                    if (n > 1) max = Math.max(1, n / 2); // else the one call the Machine won't take: past it
                    break;
                case ENDED:
                    ended(c, token);
                    return false;
                case LATER:
                    later(c, PhoneNotes.retryAfter(answer[1], 300));
                    return false;
                default:
                    return true;
            }
        }
        later(c, SOON / 1000); // a long call log: the rest in the next run
        return false;
    }

    /** This phone's notifications for the Machine: "none" with no yes to them (a phone that only sends its calls),
     *  "off" when Android's access went off after the yes, else "on". The card and tile show both as off; only "off"
     *  asks in Needs you (phone_app.access_off_items), so a phone whose owner said no is never nagged. */
    static String access(Context c) {
        return !consented(c) ? "none" : NotificationReader.allowed(c) ? "on" : "off";
    }

    /** {status, body}: "0" when the Machine couldn't be reached. Never follows a redirect (signed out). */
    private static String[] post(String url, String token, String body) {
        HttpURLConnection conn = null;
        try {
            conn = (HttpURLConnection) new URL(url).openConnection();
            conn.setInstanceFollowRedirects(false);
            conn.setConnectTimeout(TIMEOUT);
            conn.setReadTimeout(TIMEOUT);
            conn.setUseCaches(false);
            conn.setRequestMethod("POST");
            conn.setDoOutput(true);
            conn.setRequestProperty("Accept", "application/json");
            conn.setRequestProperty("Content-Type", "application/json");
            conn.setRequestProperty("X-Phone-Token", token);
            String cookies = null;
            try {
                cookies = CookieManager.getInstance().getCookie(url);
            } catch (RuntimeException e) {
                // no WebView right now: a Machine of their own still answers over Tailscale
            }
            if (cookies != null && !cookies.isEmpty()) conn.setRequestProperty("Cookie", cookies);
            byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
            conn.setFixedLengthStreamingMode(bytes.length);
            try (OutputStream out = conn.getOutputStream()) {
                out.write(bytes);
            }
            int status = conn.getResponseCode();
            InputStream in = status >= 400 ? conn.getErrorStream() : conn.getInputStream();
            ByteArrayOutputStream got = new ByteArrayOutputStream();
            if (in != null) {
                try (InputStream stream = in) {
                    byte[] buf = new byte[1024];
                    int n;
                    while ((n = stream.read(buf)) > 0 && got.size() < 4096) got.write(buf, 0, n);
                }
            }
            return new String[] {String.valueOf(status), got.toString(StandardCharsets.UTF_8.name())};
        } catch (Exception e) {
            return new String[] {"0", ""};
        } finally {
            if (conn != null) conn.disconnect();
        }
    }
}
