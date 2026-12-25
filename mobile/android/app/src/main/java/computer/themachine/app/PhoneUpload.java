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
import org.json.JSONException;
import org.json.JSONObject;

/**
 * Sends the waiting notifications (PhoneQueue) to the saved Machine in batches: POST api/phone/notifications over
 * https, with the WebView's own sign-in (or Tailscale for a Machine of the owner's own) and the phone's token
 * (X-Phone-Token), both, as phone_app.accept checks them. A JobScheduler job that needs a network, so Android runs it
 * when it allows (Doze's windows) and backs off when the Machine can't be reached. Once an hour it says the phone is
 * still there, with an empty batch, and whether Android's notification access is off. Nothing it sends is logged.
 * A hosted Machine's uploads go only to the slug host bound when the phone was paired, never its name (Pairing,
 * UploadHost); a pairing made before slugs uploads to the name, as before, until the phone is paired again.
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

    /** The owner also said yes, on its own screen, to Messenger and Instagram chats with this Machine: their messages go
     *  with their notifications, and replies they approve there go out through them. Never without notifications on. */
    static boolean chatsOn(Context c) {
        String machine = MachinePushService.machine(c);
        return machine != null && machine.equals(PhoneLink.get(c, "chats")) && notesOn(c) && NotificationReader.allowed(c);
    }

    /** Whether message lists go now: also not while the Machine says it doesn't take them (its flag is off). */
    static boolean chatsSent(Context c) {
        return chatsOn(c) && !PhoneLink.flag(c, "chats_unwanted");
    }

    static void chats(Context c, boolean on) {
        PhoneLink.put(c, "chats", on ? MachinePushService.machine(c) : null, "chats_unwanted", null);
        if (!on) PhoneQueue.withoutChats(c); // off means off, also for what still waits here
        now(c); // the Machine hears it at once
    }

    /** What came of the replies this phone took, until an upload said so (this process only: never sent twice). */
    private static final List<String> REPLIED = new ArrayList<>();

    /** Each answer says whether the Machine takes chats ("chats": "on"). When it doesn't, only plain notifications go,
     *  until an answer says so again (the hourly upload asks). */
    private static void wanted(Context c, String answer) {
        if (!chatsOn(c)) return;
        boolean off;
        try {
            off = !"on".equals(new JSONObject(answer).optString("chats"));
        } catch (JSONException e) {
            return;
        }
        if (off == PhoneLink.flag(c, "chats_unwanted")) return;
        PhoneLink.put(c, "chats_unwanted", off ? Boolean.TRUE : null);
        if (off) PhoneQueue.withoutChats(c);
    }

    /** The reply an upload's answer hands over: run once, its outcome said with the next upload. True when there was one. */
    private static boolean replied(Context c, String answer) {
        try {
            JSONObject reply = new JSONObject(answer).optJSONObject("reply");
            if (reply == null) return false;
            PhoneChats.Outcome outcome = chatsOn(c) ? NotificationReader.reply(c, reply.getString("chat"), reply.getString("body"),
                    reply.optLong("at_ms"), reply.optString("sender"))
                : PhoneChats.Outcome.OFF;
            REPLIED.add(PhoneChats.outcomeOf(reply.getString("id"), outcome));
            return true;
        } catch (JSONException e) {
            return false;
        }
    }

    /** The owner said yes on the app's own screen: for this Machine only. */
    static void consent(Context c) {
        String machine = MachinePushService.machine(c);
        if (machine != null) PhoneLink.put(c, "consent", machine, "ended", null);
    }

    /** The owner said yes on the app's own screen just now (notes or calls): a pairing with another Machine may take it
     *  (Pairing.said, keep). */
    static void said(Context c, String kind) {
        long time = System.currentTimeMillis();
        PhoneLink.edit(c, link -> {
            Pairing.said(link, kind, time);
            return null;
        });
    }

    /** Whether a yes said before may go straight on (Pairing.bound): else the app's own screen asks again. */
    static boolean bound(Context c) {
        return PhoneLink.edit(c, Pairing::bound);
    }

    /**
     * Keeps the token the Machine gave, only for the Machine the owner said yes to (notifications or calls) and, for a
     * hosted one, with the slug host the dashboard got from the cloud around the register (host): a new pairing bound to
     * that Machine (Pairing.keep). Another Machine without a yes said just now ends the pairing before and asks again.
     */
    static boolean keep(Context c, String token, String device, String machine, String host) {
        String id = newId();
        long time = System.currentTimeMillis();
        Pairing.Kept kept = PhoneLink.edit(c, link -> Pairing.keep(link, token, device, machine, host, id, time));
        if (kept == Pairing.Kept.ASK_AGAIN) cleared(c);
        if (kept != Pairing.Kept.SAME && kept != Pairing.Kept.OTHER) return false;
        PhoneQueue.sweep(c); // another Machine's: the lines queued before never go to it
        SyncNotice.cancel(c);
        heartbeat(c);
        now(c);
        return true;
    }

    /** The saved hosted Machine at another hosted name (a sign-in there, or MachineShellPlugin.onMachinePage): the
     *  owner's yes follows; uploads wait until the phone is paired again there, said once (Pairing.moved). */
    static void moved(Context c, String from, String to) {
        if (PhoneLink.edit(c, link -> Pairing.moved(link, from, to))) SyncNotice.repair(c);
    }

    /** A sign-in started on the phone (MachineShellPlugin.startSignIn): nothing is sent until the dashboard loads with
     *  it (opened), and a run on its way stops at its next request (Pairing.signingIn). */
    static void signingIn(Context c) {
        PhoneLink.edit(c, link -> {
            Pairing.signingIn(link);
            return null;
        });
    }

    /** The Machine's dashboard loaded with the owner's sign-in: uploads held for a sign-in go now, and a paired phone
     *  checks in at once. Otherwise a phone that was out of reach (its network or VPN off) stays "not connected" on the
     *  Machine until its hourly call, while Needs you asks the owner to open the app they already have open. */
    static void opened(Context c) {
        boolean held = PhoneLink.edit(c, Pairing::opened);
        if (held || pairing(c) != null) now(c);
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
        if (PhoneLink.edit(c, link -> Pairing.repairDue(link, p))) SyncNotice.repair(c); // a legacy pairing: once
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
            boolean on = chatsOn(c), lists = chatsSent(c); // looked at once: a request that says off never holds a list
            List<String> mine = new ArrayList<>(), lines = new ArrayList<>(); // only this pairing's lines (Pairing.owns)
            for (String kept : PhoneQueue.peek(c)) {
                if (!p.owns(kept)) continue;
                mine.add(kept);
                lines.add(lists ? Pairing.lineOf(kept) : PhoneChats.without(Pairing.lineOf(kept)));
            }
            int n = PhoneNotes.take(lines, max);
            List<String> sent = new ArrayList<>(mine.subList(0, n));
            List<String> told = new ArrayList<>(REPLIED);
            String[] answer = post(c, p, url, PhoneChats.said(PhoneCalls.said(PhoneNotes.batch(lines, n, access(c)), CallLogReader.on(c)), on, told));
            if (answer == null) return false; // the pairing changed meanwhile: this answer counts for nothing
            switch (PhoneNotes.next(Integer.parseInt(answer[0]), answer[1])) {
                case SENT:
                    PhoneQueue.drop(c, sent);
                    REPLIED.removeAll(told);
                    wanted(c, answer[1]);
                    if (!replied(c, answer[1]) && n >= lines.size()) return false;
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
            CallLogReader.Read read = PhoneLink.edit(c, link -> p.fresh(link) ? CallLogReader.next(c, size) : null);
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

    /** An upload with pairing p: its answer, or null when the pairing, the sign-in or the address changed before it
     *  went or while it was on its way (Pairing.fresh: then nothing it answered counts, no line acknowledged, nothing
     *  cleared, and the run ends). */
    private static String[] post(Context c, Pairing p, String url, String body) {
        if (!PhoneLink.edit(c, p::fresh) || !url.equals(p.target(UPLOAD))) return null;
        String[] answer = call(url, p.token, body);
        return PhoneLink.edit(c, p::fresh) ? answer : null;
    }

    /** Where reading the call log stands moves past `last`, only while the pairing is still p: false otherwise. */
    private static boolean taken(Context c, Pairing p, long last) {
        return PhoneLink.edit(c, link -> {
            if (!p.fresh(link)) return false;
            PhoneCalls.taken(Pairing.calls(link), last);
            return true;
        });
    }

    /** {status, body}: "0" when the Machine couldn't be reached. Never follows a redirect (signed out). A POST with the
     *  phone's token. */
    private static String[] call(String url, String token, String body) {
        HttpURLConnection conn = null;
        try {
            conn = (HttpURLConnection) new URL(url).openConnection();
            conn.setInstanceFollowRedirects(false);
            conn.setConnectTimeout(TIMEOUT);
            conn.setReadTimeout(TIMEOUT);
            conn.setUseCaches(false);
            conn.setRequestProperty("Accept", "application/json");
            conn.setRequestMethod("POST");
            conn.setDoOutput(true);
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
                    while ((n = stream.read(buf)) > 0 && got.size() < 65536) got.write(buf, 0, n);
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
