package computer.themachine.app;

import android.content.Context;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Iterator;
import java.util.Map;
import java.util.function.Function;
import org.json.JSONException;
import org.json.JSONObject;

/**
 * The phone's link to its Machine for notifications, in one small file in the app's storage that is never backed up
 * or moved to a new phone (noBackupFilesDir): the token and device id the Machine gave (www/inject.js,
 * phone_notifications_register), the Machine they are for, the Machine the owner said yes to on the app's own screen
 * (consent: one Machine, never carried to another), ended (removed on the Machine: only a tap asks again), the batch
 * size the Machine last took and the pairing (Pairing: its id and, for a hosted Machine, the slug host its uploads go to).
 */
final class PhoneLink {

    private PhoneLink() {}

    private static final Object LOCK = new Object();

    private static File file(Context c) {
        return new File(c.getApplicationContext().getNoBackupFilesDir(), "phone-link.json");
    }

    static String get(Context c, String key) {
        synchronized (LOCK) {
            String v = read(c).optString(key, "");
            return v.isEmpty() ? null : v;
        }
    }

    static boolean flag(Context c, String key) {
        synchronized (LOCK) {
            return read(c).optBoolean(key, false);
        }
    }

    static int number(Context c, String key, int fallback) {
        synchronized (LOCK) {
            return read(c).optInt(key, fallback);
        }
    }

    /** Reads, changes and writes the link in one step under its lock (Pairing): what `change` returns. Written only
     *  when something changed. */
    static <T> T edit(Context c, Function<Map<String, Object>, T> change) {
        synchronized (LOCK) {
            JSONObject o = read(c);
            Map<String, Object> link = new HashMap<>();
            for (Iterator<String> keys = o.keys(); keys.hasNext(); ) {
                String key = keys.next();
                link.put(key, o.opt(key));
            }
            Map<String, Object> before = new HashMap<>(link);
            T result = change.apply(link);
            if (!link.equals(before)) write(c, new JSONObject(link));
            return result;
        }
    }

    /** Sets each key to its value (null removes it), in one write. */
    static void put(Context c, Object... pairs) {
        synchronized (LOCK) {
            JSONObject o = read(c);
            for (int i = 0; i + 1 < pairs.length; i += 2) {
                String key = (String) pairs[i];
                Object value = pairs[i + 1];
                if (value == null) o.remove(key);
                else {
                    try {
                        o.put(key, value);
                    } catch (JSONException e) {
                        // a plain value always fits
                    }
                }
            }
            write(c, o);
        }
    }

    private static JSONObject cache; // the file, once read: the listener asks on every notification

    private static JSONObject read(Context c) {
        if (cache != null) return cache;
        File f = file(c);
        cache = new JSONObject();
        if (!f.exists()) return cache;
        try (FileInputStream in = new FileInputStream(f)) {
            byte[] bytes = new byte[(int) Math.min(f.length(), 16 * 1024)];
            int n = 0, got;
            while (n < bytes.length && (got = in.read(bytes, n, bytes.length - n)) > 0) n += got;
            cache = new JSONObject(new String(bytes, 0, n, StandardCharsets.UTF_8));
        } catch (IOException | JSONException e) {
            // unreadable: as if never linked
        }
        return cache;
    }

    private static void write(Context c, JSONObject o) {
        cache = o;
        File f = file(c), next = new File(f.getPath() + ".new");
        try (OutputStream out = new FileOutputStream(next)) {
            out.write(o.toString().getBytes(StandardCharsets.UTF_8));
        } catch (IOException e) {
            //noinspection ResultOfMethodCallIgnored
            next.delete();
            return;
        }
        //noinspection ResultOfMethodCallIgnored
        next.renameTo(f);
    }
}
