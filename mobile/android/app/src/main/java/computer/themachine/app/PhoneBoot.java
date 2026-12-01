package computer.themachine.app;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/**
 * The phone started: a phone that sends its calls sets their jobs again (CallLogReader.revive), since none of them
 * outlives a restart. Without this, calls would wait until the owner opened the app. Notifications need nothing here:
 * Android reconnects NotificationReader by itself. Does nothing for a phone that doesn't send its calls.
 */
public class PhoneBoot extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        if (!Intent.ACTION_BOOT_COMPLETED.equals(intent.getAction())) return;
        CallLogReader.revive(context.getApplicationContext());
    }
}
