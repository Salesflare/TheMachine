package computer.themachine.app;

import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.os.Build;
import androidx.core.app.NotificationCompat;
import androidx.core.app.NotificationManagerCompat;
import androidx.core.content.ContextCompat;

/**
 * Why the phone's notifications and calls wait on the phone, said once per wait, quietly; a tap opens the app. "Sign in
 * to keep syncing": the cloud no longer knows the owner's sign-in on it, so the app can't learn or confirm where its
 * uploads go (Pairing, SIGNED_OUT). "Pair this phone again": the Machine the dashboard names doesn't know this phone's
 * token (Pairing, REPAIR), so nothing goes until it is set up again. Either goes once the slug host is known, or with
 * the pairing.
 */
final class SyncNotice {

    private SyncNotice() {}

    private static final String CHANNEL = "sync", TAG = "sync-signin";

    static void show(Context c) {
        show(c, R.string.sync_signin);
    }

    static void repair(Context c) {
        show(c, R.string.sync_repair);
    }

    private static void show(Context c, int title) {
        NotificationManager manager = Build.VERSION.SDK_INT >= Build.VERSION_CODES.O ? c.getSystemService(NotificationManager.class) : null;
        if (manager != null && manager.getNotificationChannel(CHANNEL) == null) {
            manager.createNotificationChannel(new NotificationChannel(CHANNEL, c.getString(R.string.sync_channel), NotificationManager.IMPORTANCE_LOW));
        }
        Intent open = new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        PendingIntent pending = PendingIntent.getActivity(c, TAG.hashCode(), open, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        NotificationCompat.Builder b = new NotificationCompat.Builder(c, CHANNEL)
            .setSmallIcon(R.drawable.ic_stat_notify)
            .setColor(ContextCompat.getColor(c, R.color.colorPrimary))
            .setContentTitle(c.getString(title))
            .setContentText(c.getString(R.string.push_open))
            .setContentIntent(pending)
            .setAutoCancel(true)
            .setOnlyAlertOnce(true)
            .setSilent(true);
        try {
            NotificationManagerCompat.from(c).notify(TAG, 0, b.build());
        } catch (SecurityException e) {
            // notifications are off for the app: the uploads still wait, and go once the owner opens it signed in
        }
    }

    static void cancel(Context c) {
        try {
            NotificationManagerCompat.from(c).cancel(TAG, 0);
        } catch (RuntimeException e) {
            // nothing to take away
        }
    }
}
