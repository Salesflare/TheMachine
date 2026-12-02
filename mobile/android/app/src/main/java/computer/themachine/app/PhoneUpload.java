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
import java.security.SecureRandom;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.atomic.AtomicBoolean;

/**
 * Sends the waiting notifications (PhoneQueue) to the saved Machine in batches: POST api/phone/notifications over
 * https, with the WebView's own sign-in (or Tailscale for a Machine of the owner's own) and the phone's token
 * (X-Phone-Token), both, as phone_app.accept checks them. A JobScheduler job that needs a network, so Android runs it
 * when it allows (Doze's windows) and backs off when the Machine can't be reached. Once an hour it says the phone is
 * still there, with an empty batch, and whether Android's notification access is off. Nothing it sends is logged.
 * A hosted Machine's uploads go only to its confirmed slug host, never its name (Pairing, UploadHost): until then
 * they wait on the phone.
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
    private static final String UPLOAD = "api/phone/notifications";

    private static final PhoneNotes.Single SINGLE = new PhoneNotes.Single();
    private static final AtomicBoolean STOP = new AtomicBoolean();

    /** The token, only for the Machine it was given by and the owner said yes to, for notifications or for calls (a
     *  different Machine saved since: none). Each is its own connection: notifications go only with their own yes
     *  (notesOn), calls only with theirs (CallLogReader.on). */
    static String token(Context c) {
        Pairing p = pairing(c);
        return p == null ? null : p.token;
    }

    /** This run's one look at the pairing (Pairing.of): token, address and slug read together. */
    static Pairing pairing(Context c) {
        String machine = MachinePushService.machine(c);
        return PhoneLink.edit(c, link -> Pairing.of(link, machine, newId()));
    }

    private static String newId() {
        byte[] raw = new byte[16];
        new SecureRandom().nextBytes(raw);
        StringBuilder id = new StringBuilder("pr_");
        for (byte b : raw) id.append(String.format("%02x", b & 0xff));
        return id.toString();
    }

    /** Whether the owner said yes to this Machine on the notifications screen or on the calls screen, or said yes to
     *  calls before Android's permission went (calls_off, CallLogReader.check): the token stays so the hourly upload
     *  keeps saying "call_log": "off", until the phone is removed there, another Machine is saved or the app signs out. */
    static boolean linked(Context c, String machine) {
        return PhoneLink.edit(c, link -> Pairing.linked(link, machine));
    }

    /** Notifications go to the Machine: the phone has its token and the owner said yes to notifications for it. */
    static boolean notesOn(Context c) {
        return notesPairing(c) != null;
    }

    /** The pairing a notification queued now is for (PhoneQueue.add tags it), or null when none goes. */
    static String notesPairing(Context c) {
        Pairing p = pairing(c);
        return p != null && consented(c) ? p.id : null;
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

    /** Keeps the token the Machine gave, only for the Machine the owner said yes to (notifications or calls): a new
     *  pairing (Pairing.keep), whose slug the first upload, seconds from now with the owner's sign-in fresh, asks for. */
    static boolean keep(Context c, String token, String device, String machine) {
        String id = newId();
        boolean kept = PhoneLink.edit(c, link -> {
            if (!Pairing.linked(link, machine)) return false;
            Pairing.keep(link, token, device, machine, id);
            return true;
        });
        if (!kept) return false;
        PhoneQueue.sweep(c); // lines of a pairing before the one before go; that one's wait for the slug (Pairing.keep)
        SyncNotice.cancel(c);
        heartbeat(c);
        now(c);
        return true;
    }

    /** The saved hosted Machine's page loaded at another hosted name (MachineShellPlugin.onMachinePage): the owner's yes
     *  follows; the pairing uploads nothing there until the cloud shows the same slug (Pairing.moved). */
    static void moved(Context c, String from, String to) {
        PhoneLink.edit(c, link -> {
            Pairing.moved(link, from, to);
            return null;
        });
    }

    /** A sign-in started on the phone (MachineShellPlugin.startSignIn): nothing is asked or sent until the dashboard
     *  loads with it (opened), and a lookup on its way counts for nothing (Pairing.signingIn). */
    static void signingIn(Context c) {
        PhoneLink.edit(c, link -> {
            Pairing.signingIn(link);
            return null;
        });
    }

    /** The owner signed in again on the phone: the pairing waits for the cloud to show the same slug for this sign-in,
     *  asked once the dashboard loads (opened), past the hourly wait. */
    static void signedIn(Context c) {
        PhoneLink.edit(c, link -> {
            Pairing.signedIn(link);
            return null;
        });
    }

    /** The Machine's dashboard loaded with the owner's sign-in: a pairing that still needs its slug asks now. */
    static void opened(Context c) {
        String machine = MachinePushService.machine(c), id = newId();
        long time = System.currentTimeMillis();
        if (PhoneLink.edit(c, link -> Pairing.opened(link, machine, id, time))) now(c);
    }

    /**
     * Asks the cloud for this pairing's slug host (GET /_machine/upload-host with the WebView's sign-in, Pairing.ask:
     * at most hourly while no host comes) and keeps the answer only while the pairing is still p. True when it
     * confirmed the slug this pairing has, or named one for the probe. A sign-in that ran out says so once
     * (SyncNotice); another slug there ends the pairing.
     */
    private static boolean lookup(Context c, Pairing p) {
        long time = System.currentTimeMillis();
        if (!PhoneLink.edit(c, link -> Pairing.ask(link, p, time))) return false;
        String[] got = call(UploadHost.askUrl(p.machine), null, null);
        Pairing.Lookup said = PhoneLink.edit(c, link -> {
            Pairing.Lookup a = Pairing.answer(link, p, Integer.parseInt(got[0]), got[1]);
            if (a == Pairing.Lookup.OTHER_MACHINE) Pairing.unlink(link); // only while p is current (answer checked)
            return a;
        });
        switch (said) {
            case SAVED:
                SyncNotice.cancel(c);
                return true;
            case CANDIDATE:
                return true;
            case SIGNED_OUT:
                SyncNotice.show(c);
                return false;
            case OTHER_MACHINE:
                cleared(c); // unlinked above, once: the queue's lines, the notice and the jobs follow
                return false;
            default:
                return false;
        }
    }

    /**
     * The token-only probe of the slug the dashboard named (Pairing.probed): an upload with nothing queued in it, to
     * that slug host only. True once the Machine there took the token: the slug is this pairing's. A token it doesn't
     * know holds everything and asks for the phone to be paired again (SyncNotice.repair); nothing is cleared.
     */
    private static boolean probe(Context c, Pairing p) {
        String url = p.probe(UPLOAD);
        if (url == null) return false;
        String[] got = call(url, p.token, PhoneCalls.said(PhoneNotes.batch(new ArrayList<>(), 0, access(c)), CallLogReader.on(c)));
        Pairing.Probe said = PhoneLink.edit(c, link -> Pairing.probed(link, p, Integer.parseInt(got[0]), got[1]));
        switch (said) {
            case CONFIRMED:
                SyncNotice.cancel(c);
                PhoneQueue.sweep(c); // the pairing before's lines: kept for this one, or gone (another Machine's)
                return true;
            case REPAIR:
                SyncNotice.repair(c);
                return false;
            default:
                return false;
        }
    }

    /** The token and the waiting notifications go (the phone removed on the Machine, or Android turned off there), and
     *  then the yes to calls and where reading them stood too: the calls screen asks again. The pairing and its slug go. */
    static void forget(Context c, boolean ended) {
        PhoneLink.edit(c, link -> {
            Pairing.forget(link, ended);
            return null;
        });
        cleared(c);
    }

    /** After the link let go of a pairing (in its own step, Pairing.forget or unlink): the queued lines no pairing
     *  claims go, and, while no other pairing started meanwhile, the notice and the jobs. */
    private static void cleared(Context c) {
        PhoneQueue.sweep(c);
        if (!PhoneLink.edit(c, link -> Pairing.text(link, Pairing.TOKEN) == null)) return; // a new pairing: its own
        SyncNotice.cancel(c);
        CallLogReader.stop(c);
        JobScheduler scheduler = c.getSystemService(JobScheduler.class);
        if (scheduler != null) {
            scheduler.cancel(JOB);
            scheduler.cancel(HEARTBEAT_JOB);
            scheduler.cancel(LATER_JOB);
        }
    }

    /** The Machine ended the pairing this upload went with: forgotten, unless the phone was set up again meanwhile (a
     *  new token kept while the old one's upload was on its way, which the Machine ended by that set-up). */
    private static void ended(Context c, Pairing p) {
        boolean gone = PhoneLink.edit(c, link -> {
            if (!p.current(link)) return false;
            Pairing.forget(link, true);
            return true;
        });
        if (gone) cleared(c);
    }

    /** Another Machine saved, the app or the dashboard signed out, or another Machine at the same address: all of it,
     *  the owner's yes and the yes to calls too. Only a tap starts it again. */
    static void unlink(Context c) {
        PhoneLink.edit(c, link -> {
            Pairing.unlink(link);
            return null;
        });
        cleared(c);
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
        Pairing p = pairing(c); // one look: the token and where it goes, together
        if (p == null) return false;
        if (p.needsLookup()) {
            // a hosted Machine without its confirmed slug: nothing goes, the queue stays until it is known
            if (p.candidate == null && (!lookup(c, p) || (p = pairing(c)) == null)) return false;
            if (p.candidate != null && (!probe(c, p) || (p = pairing(c)) == null)) return false;
        }
        return upload(c, p);
    }

    /** The calls, then the notifications of pairing p, only where p says (Pairing.target). */
    private static boolean upload(Context c, Pairing p) {
        String url = p.target(UPLOAD);
        if (url == null) return false;
        Boolean calls = sendCalls(c, p, url);
        if (calls != null) return calls;
        int max = Math.max(1, Math.min(PhoneNotes.BATCH_MAX, PhoneLink.number(c, "batch", PhoneNotes.BATCH_MAX)));
        for (int round = 0; round < ROUNDS; round++) {
            if (STOP.get()) return true;
            List<String> mine = new ArrayList<>(), lines = new ArrayList<>(); // only this pairing's lines (Pairing.owns)
            for (String kept : PhoneQueue.peek(c)) {
                if (!p.owns(kept)) continue;
                mine.add(kept);
                lines.add(Pairing.lineOf(kept));
            }
            int n = PhoneNotes.take(lines, max);
            List<String> sent = new ArrayList<>(mine.subList(0, n));
            String[] answer = post(c, p, url, PhoneCalls.said(PhoneNotes.batch(lines, n, access(c)), CallLogReader.on(c)));
            if (answer == null) return false; // the pairing changed meanwhile: this answer counts for nothing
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
                    int size = max;
                    PhoneLink.edit(c, link -> p.current(link) ? link.put("batch", size) : null);
                    break;
                case ENDED:
                    ended(c, p);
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
    private static Boolean sendCalls(Context c, Pairing p, String url) {
        CallLogReader.check(c); // Android's permission taken away: the yes and where reading stood go
        if (!CallLogReader.on(c)) return null;
        int max = PhoneCalls.BATCH_MAX;
        for (int round = 0; round < ROUNDS; round++) {
            if (STOP.get()) return true;
            // read while the pairing is still p, under the link's lock: never the calls of a pairing that came after
            int size = max;
            CallLogReader.Read read = PhoneLink.edit(c, link -> p.current(link) ? CallLogReader.next(c, size) : null);
            if (read == null) return false;
            if (read.last < 0) return null; // nothing since the last call taken
            if (read.lines.isEmpty()) { // only calls that never go (voicemail, blocked): past them
                if (!taken(c, p, read.last)) return false;
                continue;
            }
            int n = read.lines.size();
            String[] answer = post(c, p, url, PhoneCalls.said(PhoneCalls.batch(read.lines, n, access(c)), CallLogReader.on(c)));
            if (answer == null) return false; // the pairing changed meanwhile: where reading stands stays
            PhoneNotes.Next next = PhoneNotes.next(Integer.parseInt(answer[0]), answer[1]);
            if (PhoneCalls.moves(next, n) && !taken(c, p, read.last)) return false; // only once the Machine answered for them
            switch (next) {
                case SENT:
                    if (n < max) return null;
                    break;
                case DROP:
                case SMALLER:
                    if (n > 1) max = Math.max(1, n / 2); // else the one call the Machine won't take: past it
                    break;
                case ENDED:
                    ended(c, p);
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

    /** An upload with pairing p: its answer, or null when the pairing changed before it went or while it was on its
     *  way (then nothing it answered counts: no line acknowledged, nothing cleared). */
    private static String[] post(Context c, Pairing p, String url, String body) {
        if (!PhoneLink.edit(c, p::current)) return null;
        String[] answer = call(url, p.token, body);
        return PhoneLink.edit(c, p::current) ? answer : null;
    }

    /** Where reading the call log stands moves past `last`, only while the pairing is still p: false otherwise. */
    private static boolean taken(Context c, Pairing p, long last) {
        return PhoneLink.edit(c, link -> {
            if (!p.current(link)) return false;
            PhoneCalls.taken(Pairing.calls(link), last);
            return true;
        });
    }

    /** {status, body}: "0" when the Machine couldn't be reached. Never follows a redirect (signed out). With a body, a
     *  POST with the phone's token; without, a GET with the WebView's sign-in alone (the upload host's ask). */
    private static String[] call(String url, String token, String body) {
        if (url == null) return new String[] {"0", ""};
        HttpURLConnection conn = null;
        try {
            conn = (HttpURLConnection) new URL(url).openConnection();
            conn.setInstanceFollowRedirects(false);
            conn.setConnectTimeout(TIMEOUT);
            conn.setReadTimeout(TIMEOUT);
            conn.setUseCaches(false);
            conn.setRequestProperty("Accept", "application/json");
            if (body != null) {
                conn.setRequestMethod("POST");
                conn.setDoOutput(true);
                conn.setRequestProperty("Content-Type", "application/json");
                conn.setRequestProperty("X-Phone-Token", token);
            }
            String cookies = null;
            try {
                cookies = CookieManager.getInstance().getCookie(url);
            } catch (RuntimeException e) {
                // no WebView right now: a Machine of their own still answers over Tailscale
            }
            if (cookies != null && !cookies.isEmpty()) conn.setRequestProperty("Cookie", cookies);
            if (body != null) {
                byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
                conn.setFixedLengthStreamingMode(bytes.length);
                try (OutputStream out = conn.getOutputStream()) {
                    out.write(bytes);
                }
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
