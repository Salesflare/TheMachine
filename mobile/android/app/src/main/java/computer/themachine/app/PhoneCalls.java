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
    static String batch(List<String> calls, int n, boolean accessOff) {
        StringBuilder out = new StringBuilder("{\"notifications\":[],\"calls\":[");
        for (int i = 0; i < n; i++) {
            if (i > 0) out.append(',');
            out.append(calls.get(i));
        }
        out.append(']');
        if (accessOff) out.append(",\"access\":\"off\"");
        return out.append('}').toString();
    }

    /** Where the first read starts: BACKFILL_MS before the owner's yes. */
    static long since(long yesAt) {
        return Math.max(0, yesAt - BACKFILL_MS);
    }
}
