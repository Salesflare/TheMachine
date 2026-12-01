package computer.themachine.app;

import java.util.List;

/**
 * The phone's calls for its Machine (mobile/README.md, Calls; machine/sources/phone_calls.py on the Machine): which
 * calls go, each one's line in the upload, and where the next read starts. Plain Java, no Android classes, so the unit
 * tests run it as it is. CallLogReader reads Android's call log, PhoneUpload sends the calls in the same batches as the
 * notifications. READ_CALL_LOG is declared to Google Play under its CRM use (mobile/README.md, Calls).
 */
final class PhoneCalls {

    private PhoneCalls() {}

    /** The Machine's own limit (phone_calls.CALLS_MAX). */
    static final int BATCH_MAX = 100;
    /** The first read goes back this far: older calls stay on the phone. */
    static final long BACKFILL_MS = 30L * 24 * 3600 * 1000;
    static final int NUMBER_MAX = 64, NAME_MAX = 200;

    // Android's CallLog.Calls.TYPE values
    static final int INCOMING = 1, OUTGOING = 2, MISSED = 3, VOICEMAIL = 4, REJECTED = 5, BLOCKED = 6, ANSWERED_EXTERNALLY = 7;
    // Android's CallLog.Calls.NUMBER_PRESENTATION values
    static final int ALLOWED = 1, RESTRICTED = 2, UNKNOWN = 3, PAYPHONE = 4;
    /** The phone's own calling apps (PHONE_ACCOUNT_COMPONENT_NAME): a call through them went through no other app. */
    static final String[] TELEPHONY = {"com.android.phone", "com.android.server.telecom", "com.google.android.dialer", "com.samsung.android.incallui"};

    /** The word the Machine reads for a call type, or null for one that never goes: a voicemail, a blocked call (the
     *  phone already judged it spam), one answered on another device (that device has it). */
    static String direction(int type) {
        switch (type) {
            case INCOMING: return "incoming";
            case OUTGOING: return "outgoing";
            case MISSED: return "missed";
            case REJECTED: return "declined";
            default: return null;
        }
    }

    static String presentation(int value) {
        switch (value) {
            case RESTRICTED: return "restricted";
            case UNKNOWN: return "unknown";
            case PAYPHONE: return "payphone";
            default: return "allowed";
        }
    }

    /** The app a call went through, from PHONE_ACCOUNT_COMPONENT_NAME ("com.aircall/.Service"), or "" for the phone's
     *  own (SIM) calls and anything unreadable. */
    static String via(String component) {
        if (PhoneNotes.blank(component)) return "";
        String pkg = component.split("/", 2)[0].trim();
        if (!pkg.matches("[A-Za-z][A-Za-z0-9_]*(\\.[A-Za-z0-9_]+)+") || pkg.length() > 255) return "";
        for (String own : TELEPHONY) if (own.equals(pkg)) return "";
        return pkg;
    }

    /** One call as the upload carries it (phone_calls.envelope reads it), or null for one that never goes. */
    static String item(long id, long at, int type, long durationSeconds, String number, String name, String countryIso,
                       int presentation, String component) {
        String direction = direction(type);
        if (direction == null || id < 0 || at <= 0) return null;
        String country = countryIso == null ? "" : countryIso.trim().toUpperCase(java.util.Locale.ROOT);
        StringBuilder out = new StringBuilder(96);
        out.append("{\"id\":").append(id)
            .append(",\"at_ms\":").append(at)
            .append(",\"direction\":\"").append(direction).append('"')
            .append(",\"duration_s\":").append(Math.max(0, Math.min(durationSeconds, 9_999_999)))
            .append(",\"number\":").append(PhoneNotes.quote(PhoneNotes.cut(number == null ? "" : number.trim(), NUMBER_MAX)))
            .append(",\"name\":").append(PhoneNotes.quote(PhoneNotes.cut(name == null ? "" : name.trim(), NAME_MAX)))
            .append(",\"presentation\":\"").append(presentation(presentation)).append('"');
        if (country.matches("[A-Z]{2}")) out.append(",\"country_iso\":\"").append(country).append('"');
        String app = via(component);
        if (!app.isEmpty()) out.append(",\"via\":").append(PhoneNotes.quote(app));
        return out.append('}').toString();
    }

    /** The upload's body for these calls, with no notifications (they go in their own batches). */
    static String batch(List<String> calls, int n, String access) {
        StringBuilder out = new StringBuilder("{\"notifications\":[],\"calls\":[");
        for (int i = 0; i < n; i++) {
            if (i > 0) out.append(',');
            out.append(calls.get(i));
        }
        out.append(']');
        return PhoneNotes.access(out, access);
    }

    /** Every upload (notifications, calls, the hourly one) says whether this phone sends its calls now (CallLogReader.on):
     *  the Machine's Android calls tile goes by it, so a permission taken back in Android's settings shows there too
     *  (machine/sources/phone_calls.py state). A Machine from before reads past it. */
    static String said(String body, boolean on) {
        return body.substring(0, body.length() - 1) + ",\"call_log\":\"" + (on ? "on" : "off") + "\"}";
    }

    /** Where the first read starts: BACKFILL_MS before the owner's yes. */
    static long since(long yesAt) {
        return Math.max(0, yesAt - BACKFILL_MS);
    }

    /** Where the owner's yes and the reading stand (PhoneLink on the phone, a map in the tests). */
    interface Link {
        String get(String key);

        /** Sets each key to its value (null removes it), in one write. */
        void put(Object... pairs);
    }

    /** Whether the owner said yes to calls on the app's own screen for this Machine. */
    static boolean consented(Link link, String machine) {
        return machine != null && machine.equals(link.get("calls"));
    }

    /** The owner's yes, for this Machine only; for a Machine new to calls, the first read goes back BACKFILL_MS. */
    static void consent(Link link, String machine, long now) {
        if (machine == null) return;
        if (!machine.equals(link.get("calls_machine"))) {
            link.put("calls_machine", machine, "calls_after", null, "calls_since", String.valueOf(since(now)));
        }
        link.put("calls", machine);
    }

    /** The yes and where reading stood go: the next yes starts afresh, BACKFILL_MS back. */
    static void unlink(Link link) {
        link.put("calls", null, "calls_machine", null, "calls_after", null, "calls_since", null);
    }

    /** The last call id the Machine took, -1 for none yet. */
    static long after(Link link) {
        return longOf(link.get("calls_after"), -1);
    }

    /** The earliest call a read takes: never more than BACKFILL_MS back from now, whenever the yes was. */
    static long from(Link link, long now) {
        return Math.max(longOf(link.get("calls_since"), 0), since(now));
    }

    /** The Machine took the calls up to this id. */
    static void taken(Link link, long last) {
        if (last >= 0) link.put("calls_after", String.valueOf(last));
    }

    /** Whether reading moves past a batch of n calls after this answer: the Machine took them (200), or it won't
     *  take the one call left (400, 413), so that call never holds up the rest. Never offline, signed out or ended. */
    static boolean moves(PhoneNotes.Next answer, int n) {
        return answer == PhoneNotes.Next.SENT || (n <= 1 && (answer == PhoneNotes.Next.DROP || answer == PhoneNotes.Next.SMALLER));
    }

    private static long longOf(String value, long fallback) {
        try {
            return value == null ? fallback : Long.parseLong(value);
        } catch (NumberFormatException e) {
            return fallback;
        }
    }
}
