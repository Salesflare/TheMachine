package computer.themachine.app;

import android.app.Notification;
import android.content.ComponentName;
import android.content.Context;
import android.os.Bundle;
import android.provider.Settings;
import android.service.notification.NotificationListenerService;
import android.service.notification.StatusBarNotification;
import java.util.ArrayList;
import java.util.List;

/**
 * Android's notification access for The Machine (mobile/README.md, Notifications): each notification the phone
 * shows, and each one it takes away, goes in the queue for the owner's Machine (PhoneQueue, PhoneUpload). Only once the
 * owner said yes on the app's own screen and the phone has its token from the signed-in app (www/inject.js), and never
 * the app's own, ongoing or system ones (PhoneNotes.skip). Each callback only hands the line to PhoneQueue's own
 * thread: no file is read or written on Android's main thread (PhoneLink is kept in memory once read). Nothing is
 * logged.
 */
public class NotificationReader extends NotificationListenerService {

    /** Whether the owner allowed notification access for this app in Android's settings. */
    static boolean allowed(Context c) {
        String on = Settings.Secure.getString(c.getContentResolver(), "enabled_notification_listeners");
        ComponentName me = new ComponentName(c, NotificationReader.class);
        if (on == null) return false;
        for (String name : on.split(":")) {
            if (me.equals(ComponentName.unflattenFromString(name))) return true;
        }
        return false;
    }

    /** Android sometimes lets go of a listener (an update, memory, a battery saver): ask it to take this one again. */
    static void reattach(Context c) {
        if (!allowed(c)) return;
        try {
            requestRebind(new ComponentName(c, NotificationReader.class));
        } catch (RuntimeException e) {
            // already attached
        }
    }

    @Override
    public void onListenerConnected() {
        if (!PhoneUpload.notesOn(this)) return;
        PhoneUpload.heartbeat(this);
        PhoneUpload.soon(this);
    }

    @Override
    public void onListenerDisconnected() {
        reattach(this);
    }

    @Override
    public void onNotificationPosted(StatusBarNotification sbn) {
        note(sbn, false);
    }

    @Override
    public void onNotificationRemoved(StatusBarNotification sbn) {
        note(sbn, true);
    }

    private void note(StatusBarNotification sbn, boolean removed) {
        // the pairing this notification is for, taken now: it is queued only while that one is still the pairing
        String pairing = sbn == null ? null : PhoneUpload.notesPairing(this);
        if (pairing == null) return;
        Notification n = sbn.getNotification();
        if (n == null) return;
        Bundle extras = n.extras;
        String title = text(extras, Notification.EXTRA_TITLE);
        String body = PhoneNotes.body(text(extras, Notification.EXTRA_BIG_TEXT), lines(extras), text(extras, Notification.EXTRA_TEXT));
        boolean ongoing = sbn.isOngoing() || !sbn.isClearable() || (n.flags & Notification.FLAG_FOREGROUND_SERVICE) != 0;
        boolean summary = (n.flags & Notification.FLAG_GROUP_SUMMARY) != 0;
        if (PhoneNotes.skip(sbn.getPackageName(), getPackageName(), ongoing, summary, n.category, title, body, removed)) return;
        Context app = getApplicationContext();
        String sub = text(extras, Notification.EXTRA_SUB_TEXT);
        PhoneQueue.add(app, pairing, PhoneNotes.item(sbn.getKey(), sbn.getPackageName(), sbn.getPostTime(), removed, title, body, sub, n.category),
            () -> PhoneUpload.soon(app));
    }

    private static String text(Bundle extras, String key) {
        if (extras == null) return "";
        CharSequence value = extras.getCharSequence(key);
        return value == null ? "" : value.toString();
    }

    /** An inbox-style notification's lines (EXTRA_TEXT_LINES), one per message. */
    private static List<String> lines(Bundle extras) {
        List<String> out = new ArrayList<>();
        CharSequence[] lines = extras == null ? null : extras.getCharSequenceArray(Notification.EXTRA_TEXT_LINES);
        if (lines != null) for (CharSequence line : lines) if (line != null) out.add(line.toString());
        return out;
    }
}
