package computer.themachine.app;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/**
 * The phone started: a phone that sends its calls sets their jobs again (CallLogReader.revive), since none of them
 * outlives a restart. Without this, calls would wait until the owner opened the app. Notifications need nothing here:
 * Android reconnects NotificationReader by itself. Any phone with a token gets its hourly upload again too.
 */
public class PhoneBoot extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        if (!Intent.ACTION_BOOT_COMPLETED.equals(intent.getAction())) return;
        Context c = context.getApplicationContext();
        CallLogReader.revive(c);
        // any phone with a token: the hourly upload again (it says when the call log permission went while it was off)
        if (PhoneUpload.token(c) != null) {
            PhoneUpload.heartbeat(c);
            PhoneUpload.soon(c);
        }
    }
}
