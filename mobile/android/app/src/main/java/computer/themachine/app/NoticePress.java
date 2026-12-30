package computer.themachine.app;

import android.app.job.JobInfo;
import android.app.job.JobParameters;
import android.app.job.JobScheduler;
import android.app.job.JobService;
import android.content.ComponentName;
import android.content.Context;
import android.content.SharedPreferences;
import android.os.PersistableBundle;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import org.json.JSONException;
import org.json.JSONObject;

/**
 * A press on a notification's Do it, Snooze or Mark done (NotificationActions), kept on the phone from the moment of the
 * press until the Machine has it, and the job that sends it again. Its key is the decision's id: the Machine counts one id
 * once, so it goes again with the same one when no answer came. It is given up only when it means nothing any more
 * (PushText.pressOver); only then does the notification say the Machine couldn't be reached. The same as the iPhone's
 * PressBox.swift. One press per to-do: a newer one takes the older one's place.
 */
public class NoticePress extends JobService {

    private static final String PREFS = "machine_presses";
    private static final long BACKOFF = 30_000;
    private static final long AGAIN = 2_000;
    private static final Set<String> SENDING = new HashSet<>(); // keys under way

    /** One press: what it is, for which Machine, and what its notification says after. */
    static final class Press {
        String tag = "", action = "", key = "", machine = "", title = "", event = "", failed = "";
        long at;
        boolean told; // the owner was told it isn't through yet

        String json() {
            try {
                return new JSONObject().put("tag", tag).put("action", action).put("key", key).put("machine", machine).put("title", title)
                    .put("event", event).put("failed", failed).put("at", at).put("told", told).toString();
            } catch (JSONException e) {
                return "";
            }
        }

        static Press of(String json) {
            try {
                JSONObject o = new JSONObject(json);
                Press p = new Press();
                p.tag = o.getString("tag");
                p.action = o.getString("action");
                p.key = o.getString("key");
                p.machine = o.optString("machine", "");
                p.title = o.optString("title", "");
                p.event = o.optString("event", "");
                p.failed = o.optString("failed", "");
                p.at = o.getLong("at");
                p.told = o.optBoolean("told", false);
                return p;
            } catch (JSONException | NullPointerException e) {
                return null;
            }
        }
    }

    private static SharedPreferences prefs(Context c) {
        return c.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
    }

    /** On the phone before the first try (written at once), with a job behind it for when the app is stopped meanwhile. */
    static boolean keep(Context c, Press press) {
        boolean kept = prefs(c).edit().putString(press.tag, press.json()).commit();
        if (kept) schedule(c, press.tag);
        return kept;
    }

    static Press waiting(Context c, String tag) {
        return Press.of(prefs(c).getString(tag, null));
    }

    /** Only this press goes, never a newer one on the same to-do. */
    private static synchronized void drop(Context c, Press press) {
        Press now = waiting(c, press.tag);
        if (now == null || !now.key.equals(press.key)) return;
        prefs(c).edit().remove(press.tag).commit();
        JobScheduler scheduler = c.getSystemService(JobScheduler.class);
        if (scheduler != null) scheduler.cancel(id(press.tag));
    }

    /** The phone leaves its Machine: nothing waits for it any more. */
    static void forget(Context c) {
        JobScheduler scheduler = c.getSystemService(JobScheduler.class);
        for (String tag : prefs(c).getAll().keySet()) if (scheduler != null) scheduler.cancel(id(tag));
        prefs(c).edit().clear().commit();
    }

    /** The app is in front again or a push came: what waits goes now, not at the job's next turn. */
    static void flush(Context context) {
        Context c = context.getApplicationContext();
        List<String> tags = new ArrayList<>(prefs(c).getAll().keySet());
        if (tags.isEmpty()) return;
        new Thread(() -> {
            for (String tag : tags) send(c, tag, 0);
        }).start();
    }

    /**
     * Sends what waits for a to-do, for `span` milliseconds at most and once at least. True when nothing of it waits any
     * more: the Machine has it, won't do it (it says why), or it was given up. A try under way ends first: it may be
     * stuck on a network that is gone. Not on the main thread.
     */
    static boolean send(Context c, String tag, long span) {
        long end = System.currentTimeMillis() + span;
        Press press = waiting(c, tag);
        if (press == null) return true;
        synchronized (SENDING) {
            try {
                while (SENDING.contains(press.key)) SENDING.wait();
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                return false;
            }
            SENDING.add(press.key);
        }
        try {
            while (true) {
                Press now = waiting(c, tag);
                if (now == null || !now.key.equals(press.key)) return true; // a newer press took its place and goes by itself
                String machine = MachinePushService.machine(c);
                if (machine != null && !press.machine.isEmpty() && !machine.equals(press.machine)) { // another Machine now
                    drop(c, press);
                    return true;
                }
                long time = System.currentTimeMillis();
                if (PushText.pressOver(press.action, press.at, time, java.util.TimeZone.getDefault())) {
                    drop(c, press);
                    MachinePushService.after(c, tag, press.title, press.failed, true);
                    return true;
                }
                MachinePushService.Answer answer = decide(c, machine, PushText.decide(tag, press.action, press.key, PushText.pressUntil(press.action, press.at, time)));
                if (answer.status == 200) {
                    drop(c, press);
                    took(c, press);
                    return true;
                }
                if (answer.status == 400) {
                    drop(c, press);
                    String why = why(answer.text);
                    MachinePushService.after(c, tag, press.title, why.isEmpty() ? press.failed : why, true);
                    return true;
                }
                if (System.currentTimeMillis() + AGAIN >= end) {
                    waits(c, press);
                    return false;
                }
                Thread.sleep(AGAIN);
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return false;
        } finally {
            synchronized (SENDING) {
                SENDING.remove(press.key);
                SENDING.notifyAll();
            }
        }
    }

    private static MachinePushService.Answer decide(Context c, String machine, String body) {
        MachinePushService.Answer none = new MachinePushService.Answer(0, null);
        if (machine == null || body == null) return none;
        String session = MachinePushService.request(c, PushText.route(machine, "api/session"), null, null, null);
        if (session == null) return none;
        try {
            String csrf = new JSONObject(session).optString("csrf", "");
            if (csrf.isEmpty()) return none;
            MachinePushService.Answer answer = MachinePushService.answer(c, PushText.route(machine, "api/action"), body, PushText.origin(machine), csrf);
            if (answer.text == null) return none;
            new JSONObject(answer.text); // the Machine's own answer, not a page on the way
            return answer;
        } catch (JSONException e) {
            return none;
        }
    }

    private static String why(String answer) {
        try {
            return PushText.clip(new JSONObject(answer).optString("error", ""), PushText.BODY);
        } catch (JSONException e) {
            return "";
        }
    }

    private static void took(Context c, Press press) {
        boolean prepare = "prepare".equals(press.action);
        if (!prepare) MachinePushService.clear(c, press.tag);
        WearSync.onPush(c);
        // Prepare: "Preparing: <title>" and "Preparing it" stay until the Ready notification replaces it
        String now = prepare ? MachinePushService.title(c, press.tag) : null;
        MachinePushService.after(c, press.tag, now != null ? now : press.title, press.event, prepare);
    }

    /** Not through yet: the owner hears that once. */
    static synchronized void waits(Context c, Press press) {
        Press now = waiting(c, press.tag);
        if (now == null || now.told || !now.key.equals(press.key)) return;
        now.told = true;
        prefs(c).edit().putString(now.tag, now.json()).commit();
        MachinePushService.after(c, now.tag, now.title, c.getString(R.string.press_waiting), true);
    }

    private static void schedule(Context c, String tag) {
        PersistableBundle extras = new PersistableBundle();
        extras.putString("tag", tag);
        JobInfo job = new JobInfo.Builder(id(tag), new ComponentName(c, NoticePress.class))
            .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
            .setMinimumLatency(BACKOFF) // the press itself tries first
            .setBackoffCriteria(BACKOFF, JobInfo.BACKOFF_POLICY_EXPONENTIAL)
            .setPersisted(true) // the phone may restart meanwhile
            .setExtras(extras)
            .build();
        JobScheduler scheduler = c.getSystemService(JobScheduler.class);
        try {
            if (scheduler != null) scheduler.schedule(job);
        } catch (RuntimeException e) {
            // too many jobs right now: it goes when the app opens or a push comes
        }
    }

    private static int id(String tag) {
        return ("machine-press:" + tag).hashCode();
    }

    @Override
    public boolean onStartJob(JobParameters params) {
        String tag = params.getExtras().getString("tag", "");
        Context c = getApplicationContext();
        new Thread(() -> jobFinished(params, !send(c, tag, 0))).start(); // no answer: later, backing off
        return true;
    }

    @Override
    public boolean onStopJob(JobParameters params) {
        return true; // the network went again mid-way: once it is back
    }
}
