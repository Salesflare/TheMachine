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

    private static final long AT_ONCE = 7_000; // Android kills the app when a button's work takes 10 s, and one try can take 20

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
                if (!NoticePress.keep(c, press)) { // a full phone
                    MachinePushService.after(c, press.tag, press.title, press.failed, true);
                    return;
                }
                Thread send = new Thread(() -> NoticePress.send(c, press.tag, AT_ONCE));
                send.start();
                send.join(AT_ONCE);
                if (send.isAlive()) NoticePress.waits(c, press); // that try goes on while the app lives; the job is behind it
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            } finally {
                pending.finish();
            }
        }).start();
    }

    private static String text(String value) {
        return value == null ? "" : value;
    }
}
