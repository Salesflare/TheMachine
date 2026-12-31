package computer.themachine.app;

import android.app.Activity;
import android.app.KeyguardManager;
import android.content.Intent;
import android.os.Build;
import android.os.Bundle;

/**
 * The phone's assistant gesture, once the owner picked The Machine as their digital assistant app (this activity puts it
 * in Android's list), and the icon's Talk shortcut: the app at Talk, or at New to-do with the microphone where Talk
 * doesn't work (dashboard/assist.js). It shows nothing itself. A locked phone asks to be unlocked first.
 * What Android hands an assistant about the app on screen is never read or passed on.
 */
public class AssistActivity extends Activity {

    static final String TALK = "computer.themachine.app.TALK", HERE = "here";
    private boolean here;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        here = MainActivity.onScreen; // the gesture inside the app itself: Back then stays in it
        KeyguardManager lock = getSystemService(KeyguardManager.class);
        if (Build.VERSION.SDK_INT < 27 || lock == null || !lock.isKeyguardLocked()) {
            open();
            return;
        }
        // Not shown over the lock itself: that makes Android cancel its own question for the PIN
        lock.requestDismissKeyguard(this, new KeyguardManager.KeyguardDismissCallback() {
            @Override
            public void onDismissSucceeded() {
                open();
            }

            @Override
            public void onDismissCancelled() {
                finish();
            }

            @Override
            public void onDismissError() {
                finish();
            }
        });
    }

    private void open() {
        startActivity(new Intent(this, MainActivity.class).setAction(TALK).putExtra(HERE, here).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
        finish();
        overridePendingTransition(0, 0);
    }
}
