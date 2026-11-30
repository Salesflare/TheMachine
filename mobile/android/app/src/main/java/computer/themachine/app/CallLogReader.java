package computer.themachine.app;

import android.Manifest;
import android.app.job.JobInfo;
import android.app.job.JobScheduler;
import android.content.ComponentName;
import android.content.Context;
import android.content.pm.PackageManager;
import android.database.Cursor;
import android.os.Bundle;
import android.provider.CallLog;
import android.content.ContentResolver;
import androidx.core.content.ContextCompat;
import java.util.ArrayList;
import java.util.List;

/**
 * Android's call log for the owner's Machine (mobile/README.md, Calls): the calls since the last one the Machine took,
 * oldest first, read only by PhoneUpload's job (never on Android's main thread). Only once the owner said yes on the
 * app's own screen for the Machine saved now (PhoneLink "calls"), Android allowed the permission, and the phone has its token. Where the next
 * read starts (PhoneLink "calls_after", the last call id taken) stays with the Machine: a new token for the same
 * Machine goes on from there, another Machine starts afresh. Nothing a call says is logged.
 */
final class CallLogReader {

    private CallLogReader() {}

    private static final int WATCH_JOB = 7314;
    private static final String[] COLUMNS = {CallLog.Calls._ID, CallLog.Calls.DATE, CallLog.Calls.TYPE, CallLog.Calls.DURATION,
        CallLog.Calls.NUMBER, CallLog.Calls.CACHED_NAME, CallLog.Calls.COUNTRY_ISO, CallLog.Calls.NUMBER_PRESENTATION,
        CallLog.Calls.PHONE_ACCOUNT_COMPONENT_NAME};

    static boolean allowed(Context c) {
        return ContextCompat.checkSelfPermission(c, Manifest.permission.READ_CALL_LOG) == PackageManager.PERMISSION_GRANTED;
    }

    /** Whether the owner said yes to calls on the app's own screen for the Machine saved now. */
    static boolean consented(Context c) {
        String machine = MachinePushService.machine(c);
        return machine != null && machine.equals(PhoneLink.get(c, "calls"));
    }

    /** The owner's yes, for this Machine only; the first read goes back PhoneCalls.BACKFILL_MS from now. */
    static void consent(Context c) {
        String machine = MachinePushService.machine(c);
        if (machine == null) return;
        if (!machine.equals(PhoneLink.get(c, "calls_machine"))) {
            PhoneLink.put(c, "calls_machine", machine, "calls_after", null, "calls_since", String.valueOf(PhoneCalls.since(System.currentTimeMillis())));
        }
        PhoneLink.put(c, "calls", machine);
    }

    /** Another Machine saved, or the app signed out: the yes and where reading stood go. */
    static void unlink(Context c) {
        PhoneLink.put(c, "calls", null, "calls_machine", null, "calls_after", null, "calls_since", null);
        JobScheduler scheduler = c.getSystemService(JobScheduler.class);
        if (scheduler != null) scheduler.cancel(WATCH_JOB);
    }

    /** All of it holds: the owner's yes, Android's permission and the phone's token. */
    static boolean on(Context c) {
        return consented(c) && allowed(c) && PhoneUpload.token(c) != null;
    }

    /** One read: the calls' lines (oldest first) and the last call id it went past, skipped ones too. */
    static final class Read {
        final List<String> lines = new ArrayList<>();
        long last = -1;
    }

    /** Up to `max` calls after the last one taken (and not before calls_since). Empty when it can't read. */
    static Read next(Context c, int max) {
        Read out = new Read();
        long after = longOf(PhoneLink.get(c, "calls_after"), -1), since = longOf(PhoneLink.get(c, "calls_since"), 0);
        Bundle args = new Bundle();
        args.putString(ContentResolver.QUERY_ARG_SQL_SELECTION, CallLog.Calls._ID + ">? AND " + CallLog.Calls.DATE + ">=?");
        args.putStringArray(ContentResolver.QUERY_ARG_SQL_SELECTION_ARGS, new String[] {String.valueOf(after), String.valueOf(since)});
        args.putStringArray(ContentResolver.QUERY_ARG_SORT_COLUMNS, new String[] {CallLog.Calls._ID});
        args.putInt(ContentResolver.QUERY_ARG_SORT_DIRECTION, ContentResolver.QUERY_SORT_DIRECTION_ASCENDING);
        args.putInt(ContentResolver.QUERY_ARG_LIMIT, max);
        try (Cursor row = query(c, args, after, since, max)) {
            if (row == null) return out;
            while (row.moveToNext()) {
                long id = row.getLong(0);
                String line = PhoneCalls.item(id, row.getLong(1), row.getInt(2), row.getLong(3), row.getString(4), row.getString(5),
                    row.getString(6), row.getInt(7), row.getString(8));
                if (line != null) out.lines.add(line);
                out.last = Math.max(out.last, id);
                if (out.lines.size() >= max) break;
            }
        } catch (RuntimeException e) {
            // the permission was taken away meanwhile, or the provider is busy: the next run tries again
            return new Read();
        }
        return out;
    }

    /** Bundle query arguments from Android 8 (API 26); before that, the same as a selection and a sort with a limit. */
    private static Cursor query(Context c, Bundle args, long after, long since, int max) {
        ContentResolver resolver = c.getContentResolver();
        if (android.os.Build.VERSION.SDK_INT >= 26) return resolver.query(CallLog.Calls.CONTENT_URI, COLUMNS, args, null);
        return resolver.query(CallLog.Calls.CONTENT_URI, COLUMNS, CallLog.Calls._ID + ">? AND " + CallLog.Calls.DATE + ">=?",
            new String[] {String.valueOf(after), String.valueOf(since)}, CallLog.Calls._ID + " ASC LIMIT " + max);
    }

    /** The Machine took the calls up to this id. */
    static void taken(Context c, long last) {
        if (last >= 0) PhoneLink.put(c, "calls_after", String.valueOf(last));
    }

    /**
     * Runs PhoneUpload once the call log changes (a call ended), without a service of its own: a JobScheduler job
     * triggered by the call log's content, scheduled again after each run.
     */
    static void watch(Context c) {
        if (!on(c)) return;
        JobScheduler scheduler = c.getSystemService(JobScheduler.class);
        if (scheduler == null || scheduler.getPendingJob(WATCH_JOB) != null) return;
        JobInfo job = new JobInfo.Builder(WATCH_JOB, new ComponentName(c, PhoneUpload.class))
            .addTriggerContentUri(new JobInfo.TriggerContentUri(CallLog.Calls.CONTENT_URI, JobInfo.TriggerContentUri.FLAG_NOTIFY_FOR_DESCENDANTS))
            .setTriggerContentUpdateDelay(10_000)
            .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
            .build();
        try {
            scheduler.schedule(job);
        } catch (RuntimeException e) {
            // too many jobs right now: the hourly run reads the calls too
        }
    }

    private static long longOf(String value, long fallback) {
        try {
            return value == null ? fallback : Long.parseLong(value);
        } catch (NumberFormatException e) {
            return fallback;
        }
    }
}
