package computer.themachine.app;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import java.util.UUID;

/**
 * A notification's button (MachinePushService.button): Do it, Snooze or Mark done, as the dashboard's own decision,
 * sent to the saved Machine with the owner's sign-in. The press is kept first (NoticePress) and goes again until the Machine
 * has it. The notification then says what happened ("Snoozed it"), or that the Machine didn't answer yet. Nothing is ever
 * sent to anyone from here: a draft or a final step opens the app.
 */
public class NotificationActions extends BroadcastReceiver {

    private static final long AT_ONCE = 12_000; // Android stops a button's work after a minute, and one try can take 20 s

    @Override
    public void onReceive(Context context, Intent intent) {
        Context c = context.getApplicationContext();
        NoticePress.Press press = new NoticePress.Press();
        press.tag = text(intent.getStringExtra("tag"));
        press.action = text(intent.getStringExtra("action"));
        press.title = text(intent.getStringExtra("title"));
        press.event = text(intent.getStringExtra("event"));
        press.failed = text(intent.getStringExtra("failed"));
        press.key = "notify-" + UUID.randomUUID();
        press.at = System.currentTimeMillis();
        press.machine = text(MachinePushService.machine(c));
        if (PushText.decide(press.tag, press.action, press.key) == null) return;
        PendingResult pending = goAsync();
        new Thread(() -> {
            try {
                if (NoticePress.keep(c, press)) NoticePress.send(c, press.tag, AT_ONCE);
                else MachinePushService.after(c, press.tag, press.title, press.failed, true); // it couldn't be kept (a full phone)
            } finally {
                pending.finish();
            }
        }).start();
    }

    private static String text(String value) {
        return value == null ? "" : value;
    }
}
