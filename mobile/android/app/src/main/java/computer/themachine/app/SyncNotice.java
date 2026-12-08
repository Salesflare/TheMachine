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
 * "Pair this phone again", said once, quietly; a tap opens the app. A hosted pairing made before slugs (Pairing.repair)
 * still uploads to its Machine's name, and a fresh pairing binds the slug its uploads go to from then on. It goes once
 * the phone is paired again, or with the pairing.
 */
final class SyncNotice {

    private SyncNotice() {}

    private static final String CHANNEL = "sync", TAG = "sync-repair";

    static void repair(Context c) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) { // no channels before Android 8
            NotificationManager manager = c.getSystemService(NotificationManager.class);
            if (manager != null && manager.getNotificationChannel(CHANNEL) == null) {
                manager.createNotificationChannel(new NotificationChannel(CHANNEL, c.getString(R.string.sync_channel), NotificationManager.IMPORTANCE_LOW));
            }
        }
        Intent open = new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        PendingIntent pending = PendingIntent.getActivity(c, TAG.hashCode(), open, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        NotificationCompat.Builder b = new NotificationCompat.Builder(c, CHANNEL)
            .setSmallIcon(R.drawable.ic_stat_notify)
            .setColor(ContextCompat.getColor(c, R.color.colorPrimary))
            .setContentTitle(c.getString(R.string.sync_repair))
            .setContentText(c.getString(R.string.push_open))
            .setContentIntent(pending)
            .setAutoCancel(true)
            .setOnlyAlertOnce(true)
            .setSilent(true);
        try {
            NotificationManagerCompat.from(c).notify(TAG, 0, b.build());
        } catch (SecurityException e) {
            // notifications are off for the app: the uploads still go to the name until the phone is paired again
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
